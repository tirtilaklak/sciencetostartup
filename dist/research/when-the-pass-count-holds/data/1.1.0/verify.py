"""Check the published inventory and independently reconcile the study ledgers."""

import csv
import hashlib
import itertools
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VERSION = "1.1.0"
MANUSCRIPT = "9b95381555d1eaf822179a205a5009efcba5f21d"
# Fingerprints of complete, ordered manifests with the self-referential
# verify.py digest replaced by zeros. Check the verifier itself externally.
REPO_PIN = "bae5819e284e77c49a7c2258928b5df2413825d22f7d04987c1f197adce733e7"
DATASET_PIN = "5c84cb4f5524916d1f3e4b4cb2ee8a44fee4121e3c945c8e8680835d15882eae"
TASK_PIN = "6af7b1042ad0f40697941ab202aedd350748901a8c8cfe2dd6617b02c1ff95b7"
MODELS = {"claude-opus-4.6", "claude-opus-4.7", "glm-5.1", "gpt-5.5", "qwen3.7-max"}
TABLES = {"runs.csv", "witnesses.csv", "summary.json", "leave_one_out.csv"}
OBS = ("paired stable_pairs any_call strict events tree_loss fixed_path reference_path "
       "initial_loss unrecovered increasing flat").split()
TOTALS = "attempts missing zero zrr".split() + OBS
RUN = "model task repository attempts missing zero zrr counts".split() + OBS + [
    "raw_monotone", "raw_rising", "final_gap"
]
EVENT = ("model task repository before after passes_before passes_after id_sha256 "
         "file_sha256 tree_match initial_pass final_pass").split()
DIGEST = re.compile("[0-9a-f]{64}")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(manifest):
    normalized = re.sub(rb"(?m)^[0-9a-f]{64}  verify\.py$", b"0" * 64 + b"  verify.py", manifest)
    return sha(normalized)


def inventory(root):
    for name, expected in (("results", TABLES), ("supplement", {"raw_counts.csv"})):
        folder = root / name
        require(folder.is_dir() and not folder.is_symlink(), f"invalid ledger folder {name}")
        actual = {p.name for p in folder.iterdir()}
        require(actual == expected, f"{name} inventory mismatch: {sorted(actual ^ expected)}")
        for path in folder.iterdir():
            require(path.is_file() and not path.is_symlink(), f"invalid member {path.name}")


def integrity(root):
    manifest = root / "checksums.sha256"
    require(not manifest.is_symlink(), "invalid checksum manifest")
    data = manifest.read_bytes()
    entries = {}
    for line in data.decode("utf-8").splitlines():
        digest, sep, name = line.partition("  ")
        require(sep and name and DIGEST.fullmatch(digest), "malformed manifest line")
        require(name not in entries, f"duplicate manifest member {name}")
        entries[name] = digest
    require(fingerprint(data) in {REPO_PIN, DATASET_PIN}, "manifest differs from the release pin")
    for name, expected in entries.items():
        path = root / name
        require(path.is_file() and not path.is_symlink() and path.resolve() == path,
                f"missing or linked member {name}")
        require(sha(path.read_bytes()) == expected, f"SHA-256 mismatch for {name}")
    inventory(root)
    return len(entries)


def unique_object(items):
    result = {}
    for name, value in items:
        require(name not in result, f"duplicate JSON key {name}")
        result[name] = value
    return result


def document(path):
    obj = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    require(isinstance(obj, dict), f"expected an object in {path.name}")
    return obj


def read(path, columns):
    with path.open(newline="", encoding="utf-8") as handle:
        rows = csv.reader(handle, strict=True)
        require(next(rows, None) == columns, f"invalid {path.name} header")
        for line, values in enumerate(rows, start=2):
            require(len(values) == len(columns), f"wrong column count in {path.name} line {line}")
            yield dict(zip(columns, values))


def number(value, field, gap=False):
    if gap and value == "-1":
        return -1
    require(re.fullmatch(r"0|[1-9][0-9]*", value), f"invalid integer in {field}")
    return int(value)


def sequence(value, field, length):
    items = value.split(" ")
    require(len(items) == length, f"{field} length disagrees with attempts plus baseline")
    return [number(x, field, field == "gaps") for x in items]


def flags(row, fields):
    for field in fields:
        require(row[field] in ("0", "1"), f"invalid flag {field}")
        row[field] = int(row[field])


def key(row):
    return row["model"], row["task"]


def indexed(rows):
    found = {}
    for row in rows:
        require(key(row) not in found, f"duplicate run {key(row)}")
        found[key(row)] = row
    return found


def check_run(row, source):
    require(row["repository"] == "__".join(row["task"].split("__")[:2]), "wrong run repository")
    flags(row, ["zero", "zrr", "raw_monotone", "raw_rising"])
    for field in ("attempts", "missing", "final_gap"):
        row[field] = number(row[field], field, field == "final_gap")
    n = row["attempts"]
    require(1 <= n <= 20, "attempt count outside 1 to 20")
    counts = sequence(row["counts"], "counts", n + 1)
    raw = sequence(source["raw_counts"], "raw_counts", n + 1)
    gaps = sequence(source["gaps"], "gaps", n + 1)
    require(gaps[0] >= 0 and gaps[-1] == row["final_gap"], "invalid baseline or final gap")
    require(gaps.count(-1) == row["missing"], "wrong missing-attempt count")
    cap = raw[0] + gaps[0]
    require(counts == [min(x, cap) for x in raw], "capped totals disagree with raw counts")
    row["counts"] = counts
    zero = counts == sorted(counts)
    require(row["zero"] == zero, "wrong zero flag")
    require(row["zrr"] == (zero and counts[-1] == cap), "wrong zrr flag")
    require(row["raw_monotone"] == (raw == sorted(raw)), "wrong raw_monotone flag")
    require(row["raw_rising"] == (raw == sorted(set(raw))), "wrong raw_rising flag")
    if not zero:
        require(all(row[k] == "" for k in OBS), "unassessed outcomes must be blank")
        return
    require(row["missing"] == 0, "missing step in an assessed run")
    for field in ["paired", "stable_pairs", "events", "increasing", "flat"]:
        row[field] = number(row[field], field)
    flags(row, "any_call strict tree_loss fixed_path reference_path initial_loss unrecovered".split())
    require(row["paired"] == n and row["stable_pairs"] <= n, "pair coverage mismatch")
    require(row["strict"] <= row["any_call"], "strict loss without matched call")
    require(row["reference_path"] <= row["fixed_path"], "reference path requires a fixed path")
    require(not row["fixed_path"] or row["stable_pairs"] == n, "fixed path with roster change")


def check_events(run, events):
    if not run["zero"]:
        require(not events, "witness on an unassessed run")
        return 0
    steps, endpoints, seen = {}, {}, set()
    counts = run["counts"]
    for event in events:
        require(event["repository"] == run["repository"], "wrong witness repository")
        flags(event, ["tree_match", "initial_pass", "final_pass"])
        for field in ["id_sha256", "file_sha256"]:
            require(DIGEST.fullmatch(event[field]), f"invalid {field}")
        require(re.fullmatch(r"Iter_[0-9]{2}", event["after"]), "invalid attempt label")
        j = int(event["after"][-2:])
        require(1 <= j <= run["attempts"] and event["before"] == f"Iter_{j-1:02}",
                "witness must join consecutive observed attempts")
        require([number(event[k], k) for k in ("passes_before", "passes_after")] == counts[j-1:j+1],
                "witness pass totals disagree with run")
        node = event["id_sha256"]
        require((j, node) not in seen, "duplicate witness")
        require((j-1, node) not in seen and (j+1, node) not in seen, "consecutive losses of one test")
        seen.add((j, node))
        state = event["initial_pass"], event["final_pass"], event["file_sha256"]
        require(endpoints.setdefault(node, state) == state, "inconsistent repeated ID endpoints or file")
        require(j != 1 or state[0], "first-step loss requires an initial pass")
        require(j != run["attempts"] or not state[1], "last-step loss cannot end in a pass")
        require(steps.setdefault(j, event["tree_match"]) == event["tree_match"], "conflicting tree flags")
    require(len(steps) <= run["stable_pairs"], "more affected steps than stable pairs")
    increasing = sum(counts[j] > counts[j-1] for j in steps)
    expected = dict(events=len(events), strict=bool(events), tree_loss=any(steps.values()),
                    increasing=increasing, flat=len(steps)-increasing,
                    initial_loss=any(x[0] for x in endpoints.values()),
                    unrecovered=any(not x[1] for x in endpoints.values()))
    for field, value in expected.items():
        require(run[field] == value, f"{field} disagrees with witnesses")
    return len(endpoints)


def summarize(rows):
    cohort = [x for x in rows if x["zero"]]
    losses = [x for x in cohort if x["strict"]]
    out = {k: sum(x[k] or 0 for x in rows) for k in TOTALS}
    out.update(n=len(rows), tasks=len({x["task"] for x in rows}),
               clean_tasks=len({x["task"] for x in cohort}), loss_tasks=len({x["task"] for x in losses}),
               repos=len({x["repository"] for x in cohort}), loss_repos=len({x["repository"] for x in losses}))
    for field, numerator in [("reference_path", "reference_losses"), ("fixed_path", "fixed_losses"),
                             ("zrr", "zrr_losses"), ("raw_monotone", "raw_losses"), ("raw_rising", "rising_losses")]:
        out[numerator] = sum(x[field] for x in losses)
    out.update(raw_monotone=sum(x["raw_monotone"] for x in cohort), rising=sum(x["raw_rising"] for x in cohort),
               single_step=sum(x["attempts"] == 1 for x in cohort), single_losses=sum(x["attempts"] == 1 for x in losses))
    return out


def content(root):
    inventory(root)
    folder = root / "results"
    inputs = document(root / "inputs.json")
    require(inputs.keys() == {m + ".tar.zst" for m in MODELS}, "archive roster mismatch")
    for desc in inputs.values():
        require(isinstance(desc, dict) and desc.keys() == {"sha256", "bytes"}
                and type(desc["bytes"]) is int and desc["bytes"] > 0
                and isinstance(desc["sha256"], str) and DIGEST.fullmatch(desc["sha256"]), "invalid archive record")
    runs = indexed(read(folder / "runs.csv", RUN))
    tasks = {task for model, task in runs}
    require(sha(("\n".join(sorted(tasks)) + "\n").encode()) == TASK_PIN, "task roster mismatch")
    require(runs.keys() == set(itertools.product(MODELS, tasks)), "archive and task cross-product mismatch")
    source = indexed(read(root / "supplement/raw_counts.csv", ["model", "task", "raw_counts", "gaps"]))
    require(source.keys() == runs.keys(), "raw sequence inventory mismatch")
    events = defaultdict(list)
    for event in read(folder / "witnesses.csv", EVENT):
        require(key(event) in runs, "witness for unknown run")
        events[key(event)].append(event)
    identities = 0
    for k, row in runs.items():
        try:
            check_run(row, source[k])
            identities += check_events(row, events[k])
        except ValueError as exc:
            raise ValueError(f"{k[0]} / {k[1]}: {exc}") from exc
    stats = document(folder / "summary.json")
    require(stats.keys() == MODELS | {"all"}, "summary group inventory mismatch")
    for model, actual in stats.items():
        expected = summarize([x for x in runs.values() if model in ("all", x["model"])])
        require(isinstance(actual, dict) and actual.keys() == expected.keys(), f"summary fields differ for {model}")
        for field, value in expected.items():
            require(type(actual[field]) is int and actual[field] == value, f"wrong summary {model}.{field}")
    remaining = {r["repository"] for r in runs.values()}
    require(len(remaining) == 68, "expected 68 distinct repositories")
    for row in read(folder / "leave_one_out.csv", ["omitted", "strict", "zero"]):
        name = row["omitted"]
        require(name in remaining, "duplicate or unknown omission")
        remaining.remove(name)
        kept = [r for r in runs.values() if r["zero"] and r["repository"] != name]
        require(number(row["zero"], "zero") == len(kept) and
                number(row["strict"], "strict") == sum(x["strict"] for x in kept), f"wrong omission totals for {name}")
    require(not remaining, "missing omission rows")
    all_runs = stats["all"]
    return (f'{all_runs["n"]} runs | {all_runs["zero"]} eligible | {all_runs["n"]-all_runs["zero"]} unassessed | '
            f'{all_runs["strict"]} affected | {all_runs["events"]} events at {all_runs["increasing"]+all_runs["flat"]} steps | '
            f'{identities} run-test pairs | {all_runs["strict"]-all_runs["unrecovered"]} with full final recovery')


def check(root=ROOT):
    errors = []
    for label, function in (("Integrity", integrity), ("Content", content)):
        try:
            result = function(root)
        except (OSError, csv.Error, ValueError, RecursionError) as exc:
            errors.append(f"{label} failed: {exc}")
        else:
            if label == "Integrity":
                size = result
            else:
                stats = result
    if errors:
        raise ValueError("\n".join(errors))
    print(f"Integrity OK | checker {VERSION} | {size} matching files")
    print(f"Content OK | {stats}")


if __name__ == "__main__":
    try:
        check()
    except ValueError as error:
        sys.exit(str(error))
