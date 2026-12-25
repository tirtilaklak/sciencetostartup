"""Synthetic operational fixtures ONLY; no real publication or research claims.

The replay-verification boundary is explicitly mocked. These tiny contexts and
opaque report/archive bytes contain no research counts, audits or live inputs.
"""
import copy
from datetime import datetime, timezone
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import research_edition_replay as replay
import research_operating_status as operating

NOW = datetime(2026, 11, 16, 18, tzinfo=timezone.utc)
CHRISTMAS = datetime(2026, 12, 25, 10, tzinfo=timezone.utc)
MISSED = ["2026-11-16", "2026-11-23", "2026-11-30", "2026-12-07", "2026-12-14", "2026-12-21"]
SCHEMA = json.loads((ROOT / "schema/research-operating-status.schema.json").read_text())


def synthetic_context(root):
    receipt = {"status": "published", "verified": True, "anonymous_verified": True,
        "api_origin": "https://zenodo.org", "environment": "production", "record_id": 999999999,
        "doi": "10.5281/zenodo.999999999", "concept_doi": "10.5281/zenodo.888888888",
        "record_url": "https://zenodo.org/records/999999999", "confirmed_on": "2026-11-12T20:00:00Z",
        "artifact_sha256": "b" * 64, "release_id": "SYNTHETIC-NEVER-PUBLISHED"}
    return {"root": Path(root),
        "report": {"release_id": receipt["release_id"], "status": "published",
                   "edition_date": "2026-11-12", "archive": receipt, "editions": [],
                   "updated_on": "2026-11-12", "reviewed_on": "2026-11-11T19:00:00Z"},
        "gate": {"ready": True, "archival_ready": False, "status": "published_frozen_replay"},
        replay.MARKER: {"release_id": receipt["release_id"], "archive_receipt": copy.deepcopy(receipt)},
        replay.SOURCE_MARKER: {"schema_version": replay.SOURCE_VERSION, "sha256": "a" * 64},
        replay.SOURCE_LEDGER: [{"release_id": receipt["release_id"], "status": "published"}]}


def synthetic_status(**changes):
    value = {"schema_version": operating.VERSION, "state": "held",
        "observed_on": "2026-11-16T17:10:00Z", "published_source_sha256": "a" * 64,
        "current_release_id": "SYNTHETIC-NEVER-PUBLISHED", "current_edition_date": "2026-11-12",
        "next_edition_date": "2026-11-16", "reason_codes": ["research_review"]}
    return {**value, **changes}


def unscheduled_status(**changes):
    value = {**synthetic_status(), "schema_version": operating.UNSCHEDULED_VERSION, "state": "unscheduled",
             "observed_on": "2026-12-25T09:00:00Z", "next_edition_date": None, "missed_edition_dates": MISSED,
             "reason_codes": ["research_review", "source_checks", "publishing_paused"]}
    return {**value, **changes}


class VisibleText(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.text = []
        self.tags = []
        self.feed(html)

    def handle_data(self, data):
        self.text.append(data)

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)


class OperatingStatusTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.context = synthetic_context(self.root)
        self.status_path = self.root / operating.STATUS_PATH
        self.status_path.parent.mkdir(parents=True)

    def write_status(self, value=None):
        self.status_path.write_text(json.dumps(synthetic_status() if value is None else value))

    def validate(self, value=None, *, context=None, now=NOW):
        return operating.validate_operating_status(synthetic_status() if value is None else value,
                                                 self.context if context is None else context, now=now)

    def test_absence_is_exact_noop_without_clock_or_replay_reads(self):
        with patch.object(replay, "edition_entries", side_effect=AssertionError("must not verify")):
            self.assertIsNone(operating.load_operating_status(self.root, self.context))
            self.assertIs(operating.with_operating_status(self.context), self.context)
        self.assertEqual(operating.operating_status_notice(self.context), "")

    def test_frozen_replay_not_fresh_archival_readiness_authorizes_notice(self):
        self.assertFalse(self.context["gate"]["archival_ready"])
        self.write_status()
        with patch.object(replay, "edition_entries", return_value=self.context[replay.SOURCE_LEDGER]) as verify:
            selected = operating.with_operating_status(self.context, now=NOW)
        verify.assert_called_once_with(self.context)
        html = operating.operating_status_notice(selected)
        parsed = VisibleText(html)
        text = " ".join(parsed.text)
        self.assertEqual(parsed.tags[:2], ["details", "summary"])
        self.assertIn('<details class="r-section r-disclosure r-operating-status">', html)
        self.assertIn('<summary>As of <time datetime="2026-11-16T17:10:00Z">November 16, 2026</time>, '
                      'the scheduled edition was delayed.</summary>', html)
        self.assertIn("November 16, 2026 at 9:00 a.m. Pacific", text)
        self.assertIn("Research review was still in progress.", text)
        self.assertIn("The latest published edition was dated November 12, 2026", text)
        self.assertIn("Status observed", text)
        self.assertNotIn("script", parsed.tags)
        self.assertNotIn("gate", text.lower())
        self.assertNotIn("doi", text.lower())
        self.assertIn('<time datetime="2026-11-16T17:10:00Z">', html)

    def test_later_check_retains_missed_target_and_does_not_claim_active_work(self):
        checked = datetime(2026, 12, 19, 19, tzinfo=timezone.utc)
        status = self.validate(synthetic_status(observed_on=checked.isoformat(),
                                               reason_codes=["source_checks", "research_review"]), now=checked)
        html = operating.operating_status_notice({operating.CONTEXT_KEY: status})
        self.assertIn("December 19, 2026", html)
        self.assertIn("November 16, 2026 at 9:00 a.m. Pacific", html)
        self.assertIn("The research review and source checks were incomplete.", html)
        self.assertNotIn("in progress", html)
        self.assertIn('<a href="/daily/">Daily scan</a>', html)

    def test_notice_leaves_last_published_report_and_archive_bytes_untouched(self):
        frozen = self.root / "SYNTHETIC-frozen-publication"
        frozen.mkdir()
        files = {"report.html": b"SYNTHETIC immutable report bytes; never actual science\n",
                 "report.pdf": b"SYNTHETIC immutable PDF bytes\n",
                 "archive.zip": b"SYNTHETIC opaque archive bytes\n",
                 "source-context.json": b"SYNTHETIC frozen source bytes\n"}
        for name, blob in files.items():
            (frozen / name).write_bytes(blob)
        before_context = copy.deepcopy(self.context)
        before = {name: hashlib.sha256((frozen / name).read_bytes()).hexdigest() for name in files}
        self.write_status()
        with patch.object(replay, "edition_entries", return_value=self.context[replay.SOURCE_LEDGER]):
            selected = operating.with_operating_status(self.context, now=NOW)
            first = operating.operating_status_notice(selected)
            second = operating.operating_status_notice(operating.with_operating_status(
                self.context, now=datetime(2026, 11, 17, 18, tzinfo=timezone.utc)))
        self.assertEqual(first, second)
        self.assertEqual(self.context, before_context)
        self.assertIs(selected["report"], self.context["report"])
        self.assertNotIn(operating.CONTEXT_KEY, self.context)
        self.assertEqual(before, {name: hashlib.sha256((frozen / name).read_bytes()).hexdigest() for name in files})
        self.assertEqual({p.name for p in frozen.iterdir()}, set(files))
        self.assertEqual(selected["report"]["editions"], [])
        self.assertEqual(selected["report"]["reviewed_on"], before_context["report"]["reviewed_on"])

    def test_loader_requires_actual_replay_verification_and_never_falls_back(self):
        self.write_status()
        with patch.object(replay, "edition_entries", side_effect=ValueError("Synthetic missing archive")):
            with self.assertRaisesRegex(ValueError, "missing archive"):
                operating.load_operating_status(self.root, self.context, now=NOW)
        with patch.object(replay, "edition_entries", return_value=[]):
            for marker in (replay.SOURCE_MARKER, replay.SOURCE_LEDGER):
                context = copy.deepcopy(self.context)
                del context[marker]
                with self.subTest(marker=marker), self.assertRaises(ValueError):
                    operating.load_operating_status(self.root, context, now=NOW)

    def test_status_without_a_real_public_selector_cannot_establish_publication(self):
        self.write_status()
        # No selector or capsule exists in this invented root. The real replay
        # boundary refuses the notice, without opening private authoring inputs.
        with self.assertRaisesRegex(ValueError, "selection or verified edition ledger"):
            operating.load_operating_status(self.root, self.context, now=NOW)

    def test_wrong_published_binding_or_prepared_state_cannot_invent_publication(self):
        variants = [synthetic_status(current_release_id="SYNTHETIC-NEW-EDITION"),
                    synthetic_status(current_edition_date="2026-11-16"),
                    synthetic_status(published_source_sha256="c" * 64),
                    synthetic_status(next_edition_date="2026-11-23"),
                    synthetic_status(next_edition_date="2026-11-17")]
        for value in variants:
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.validate(value)
        for field, value in (("status", "prepared"), ("archive", {"status": "reserved"})):
            context = copy.deepcopy(self.context)
            context["report"][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.validate(context=context)
        context = copy.deepcopy(self.context)
        context["gate"]["ready"] = 1
        with self.assertRaises(ValueError):
            self.validate(context=context)

    def test_unknown_fields_free_reason_contacts_paths_and_boolean_reasons_refused(self):
        variants = [synthetic_status(reason="Private contact person@example.invalid"),
                    synthetic_status(candidate_release_id="PRIVATE"),
                    synthetic_status(reason_codes=[True]), synthetic_status(reason_codes=True),
                    synthetic_status(reason_codes=["person@example.invalid"]),
                    synthetic_status(reason_codes=["/Users/private/cache"]),
                    synthetic_status(reason_codes=["research_review", "research_review"]),
                    synthetic_status(reason_codes=[]), synthetic_status(state="published"),
                    synthetic_status(state=[]), synthetic_status(current_release_id="<script>")]
        for value in variants:
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.validate(value)
        for value in (True, [], None, {"schema_version": operating.VERSION}):
            with self.subTest(value=value), self.assertRaises(ValueError):
                operating.validate_operating_status(value, self.context, now=NOW)
        with self.assertRaises(ValueError):
            operating.operating_status_notice({operating.CONTEXT_KEY: synthetic_status()})

    def test_explicit_aware_clock_and_actual_observation_required(self):
        for observed in ("2026-11-16", "2026-11-16T17:10:00", "2026-11-16T19:00:00Z",
                         "2026-11-12T19:59:59Z", "2026-02-30T18:00:00Z", True):
            with self.subTest(observed=observed), self.assertRaises(ValueError):
                self.validate(synthetic_status(observed_on=observed))
        for now in (None, "2026-11-16T18:00:00Z", datetime(2026, 11, 16, 18)):
            with self.subTest(now=now), self.assertRaises(ValueError):
                self.validate(now=now)
        self.assertEqual(self.validate(synthetic_status(observed_on="2026-11-16T09:10:00-08:00")),
                         self.validate())

    def test_preparing_and_held_must_agree_with_target_and_actual_clock(self):
        before = datetime(2026, 11, 15, 18, tzinfo=timezone.utc)
        preparing = synthetic_status(state="preparing", observed_on="2026-11-15T17:00:00Z", reason_codes=[])
        result = self.validate(preparing, now=before)
        html = operating.operating_status_notice({operating.CONTEXT_KEY: result})
        self.assertIn('<summary>As of <time datetime="2026-11-15T17:00:00Z">November 15, 2026</time>, '
                      'the next edition was in preparation.</summary>', html)
        self.assertEqual(result, self.validate(preparing))
        self.assertEqual(html, operating.operating_status_notice({
            operating.CONTEXT_KEY: self.validate(preparing)}))
        self.assertIn('Status observed <time datetime="2026-11-15T17:00:00Z">', html)
        with self.assertRaises(ValueError):
            self.validate({**preparing, "reason_codes": ["technical_checks"]}, now=before)
        with self.assertRaises(ValueError):
            self.validate(synthetic_status(observed_on="2026-11-15T17:00:00Z"), now=before)

    def test_target_uses_pacific_calendar_across_dst_and_at_exact_boundary(self):
        context = copy.deepcopy(self.context)
        context["report"]["edition_date"] = "2026-10-29"
        context["report"]["archive"]["confirmed_on"] = "2026-10-29T19:00:00Z"
        context[replay.MARKER]["archive_receipt"] = copy.deepcopy(context["report"]["archive"])
        value = synthetic_status(current_edition_date="2026-10-29", next_edition_date="2026-11-02",
                                 observed_on="2026-11-02T17:00:00Z")
        status = self.validate(value, context=context)
        self.assertIn('datetime="2026-11-02T09:00:00-08:00"',
                      operating.operating_status_notice({operating.CONTEXT_KEY: status}))
        with self.assertRaises(ValueError):
            self.validate({**value, "observed_on": "2026-11-02T16:59:59Z"}, context=context)
        with self.assertRaises(ValueError):
            self.validate({**value, "state": "preparing", "reason_codes": []}, context=context)

    def test_fixed_preparing_source_replays_identically_after_target_without_mutations(self):
        preparing = synthetic_status(state="preparing", observed_on="2026-11-15T17:00:00Z", reason_codes=[])
        self.write_status(preparing)
        files = {"report.html": b"SYNTHETIC frozen report", "report.pdf": b"SYNTHETIC frozen PDF",
                 "archive.zip": b"SYNTHETIC frozen ZIP", "source-context.json": b"SYNTHETIC frozen context"}
        for name, blob in files.items():
            (self.root / name).write_bytes(blob)
        source_bytes = self.status_path.read_bytes()
        context_before = copy.deepcopy(self.context)
        before_target = datetime(2026, 11, 15, 18, tzinfo=timezone.utc)
        after_target = datetime(2026, 12, 15, 18, tzinfo=timezone.utc)
        with patch.object(replay, "edition_entries", return_value=self.context[replay.SOURCE_LEDGER]):
            before = operating.operating_status_notice(operating.with_operating_status(self.context, now=before_target))
            after = operating.operating_status_notice(operating.with_operating_status(self.context, now=after_target))
        self.assertEqual(before.encode(), after.encode())
        self.assertEqual(self.status_path.read_bytes(), source_bytes)
        self.assertEqual(self.context, context_before)
        self.assertEqual({name: (self.root / name).read_bytes() for name in files}, files)
        self.assertIn("November 16, 2026 at 9:00 a.m. Pacific", after)
        self.assertIn("November 15, 2026 at 17:00:00 UTC", after)
        self.assertIn('Status observed <time datetime="2026-11-15T17:00:00Z">', after)
        self.assertNotIn("published on time", after)

    def test_malformed_duplicate_symlink_oversized_and_nonfinite_status_refused(self):
        for blob in (b'{"state":', b'{"state":"held","state":"held"}', b'{"state":NaN}', b'\xff'):
            self.status_path.write_bytes(blob)
            with self.subTest(blob=blob), self.assertRaises(ValueError):
                operating.load_operating_status(self.root, self.context, now=NOW)
        self.status_path.write_bytes(b" " * 8193)
        with self.assertRaises(ValueError):
            operating.load_operating_status(self.root, self.context, now=NOW)
        self.status_path.unlink()
        self.status_path.symlink_to(self.root / "missing.json")
        with self.assertRaises(ValueError):
            operating.load_operating_status(self.root, self.context, now=NOW)

    def test_open_notice_names_the_missed_mondays_and_every_reason(self):
        status = self.validate(unscheduled_status(), now=CHRISTMAS)
        html = operating.operating_status_notice({operating.CONTEXT_KEY: status})
        parsed = VisibleText(html)
        self.assertEqual("".join(parsed.text),
            "As of 25 December 2026, the next edition date isn’t set, and we have missed six Monday editions: "
            "16, 23, and 30 November, and 7, 14, and 21 December. "
            "The research review and source checks aren’t finished. "
            "We have also paused publishing while we fix the tool that releases new pages."
            "For individual papers and company news, see the Daily scan.")
        self.assertNotIn("details", parsed.tags)
        self.assertTrue(html.startswith('<section class="r-section r-operating-status" id="next-edition" aria-label="Next edition">'))
        self.assertIn('<time datetime="2026-12-25T09:00:00Z">25 December 2026</time>', html)
        self.assertIn('<a href="/daily/">Daily scan</a>', html)
        self.assertEqual(html, operating.operating_status_notice({
            operating.CONTEXT_KEY: self.validate(unscheduled_status(), now=datetime(2027, 3, 1, tzinfo=timezone.utc))}))

    def test_open_notice_wording_follows_the_recorded_dates_and_reasons(self):
        def text(**changes):
            status = self.validate(unscheduled_status(**changes), now=datetime(2027, 2, 1, tzinfo=timezone.utc))
            return "".join(VisibleText(operating.operating_status_notice({operating.CONTEXT_KEY: status})).text)
        one = text(observed_on="2026-11-16T17:00:00Z", missed_edition_dates=MISSED[:1], reason_codes=["publishing_paused"])
        self.assertIn("As of 16 November 2026, the next edition date isn’t set, and we have missed one Monday edition: "
                      "16 November. We have paused publishing while we fix the tool", one)
        two = text(observed_on="2026-11-23T17:00:00Z", missed_edition_dates=MISSED[:2], reason_codes=["research_review"])
        self.assertIn("missed two Monday editions: 16 and 23 November. The research review isn’t finished.For", two)
        self.assertNotIn("paused", two)
        year = text(observed_on="2027-01-05T09:00:00Z", missed_edition_dates=[*MISSED, "2026-12-28", "2027-01-04"],
                    reason_codes=["technical_checks", "source_checks", "publication_preparation"])
        self.assertIn("missed eight Monday editions: 16, 23, and 30 November 2026; 7, 14, 21, and 28 December 2026; "
                      "and 4 January 2027. The final publication preparation, source checks, and final file and website "
                      "checks aren’t finished.", year)

    def test_missed_dates_must_be_every_passed_monday_and_nothing_else(self):
        for missed in ([], MISSED[:-1], MISSED[1:], [*MISSED, "2026-12-28"], [*MISSED, MISSED[-1]], MISSED[::-1],
                       ["2026-11-17", *MISSED[1:]], [MISSED[0], *MISSED[2:]], tuple(MISSED), "2026-11-16", None, True,
                       [*MISSED[:-1], 20261221], [*MISSED[:-1], "2026-12-21T09:00:00Z"]):
            with self.subTest(missed=missed), self.assertRaises(ValueError):
                self.validate(unscheduled_status(missed_edition_dates=missed), now=CHRISTMAS)
        monday = [*MISSED, "2026-12-28"]
        late = datetime(2027, 1, 1, tzinfo=timezone.utc)
        self.assertEqual(len(self.validate(unscheduled_status(observed_on="2026-12-28T17:00:00Z",
            missed_edition_dates=monday), now=late).missed_edition_dates), 7)
        with self.assertRaises(ValueError):
            self.validate(unscheduled_status(observed_on="2026-12-28T16:59:59Z", missed_edition_dates=monday), now=late)

    def test_unscheduled_status_keeps_every_binding_reason_and_clock_check(self):
        variants = [dict(next_edition_date="2026-12-28"), dict(next_edition_date=""), dict(state="held"),
                    dict(state="preparing"), dict(reason_codes=[]), dict(reason_codes=["person@example.invalid"]),
                    dict(reason_codes=["publishing_paused", "publishing_paused"]), dict(reason_codes=True),
                    dict(note="Private contact"), dict(current_release_id="SYNTHETIC-NEW-EDITION"),
                    dict(current_edition_date="2026-11-13"), dict(published_source_sha256="c" * 64),
                    dict(observed_on="2026-12-25T10:00:01Z"), dict(observed_on="2026-12-25T09:00:00"),
                    dict(observed_on="2026-11-16T16:59:59Z", missed_edition_dates=[]),
                    dict(schema_version=operating.VERSION), dict(schema_version="research-operating-status-v3")]
        for changes in variants:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.validate(unscheduled_status(**changes), now=CHRISTMAS)
        value = unscheduled_status()
        del value["missed_edition_dates"]
        with self.assertRaises(ValueError):
            self.validate(value, now=CHRISTMAS)
        for changes in (dict(reason_codes=["publishing_paused"]), dict(missed_edition_dates=MISSED[:1]),
                        dict(next_edition_date=None), dict(state="unscheduled")):
            with self.subTest(version_1=changes), self.assertRaises(ValueError):
                self.validate(synthetic_status(**changes))
        with self.assertRaises(ValueError):
            operating.operating_status_notice({operating.CONTEXT_KEY: unscheduled_status()})

    def test_source_schema_has_same_exact_fields_and_reason_enums(self):
        self.assertEqual(SCHEMA["oneOf"], [{"$ref": "#/$defs/scheduled"}, {"$ref": "#/$defs/unscheduled"}])
        for name, version in (("scheduled", operating.VERSION), ("unscheduled", operating.UNSCHEDULED_VERSION)):
            schema, (fields, states, reasons) = SCHEMA["$defs"][name], operating.CONTRACTS[version]
            with self.subTest(version=version):
                self.assertEqual(schema["properties"]["schema_version"], {"const": version})
                self.assertEqual(set(schema["required"]), fields)
                self.assertEqual(set(schema["properties"]), fields)
                self.assertFalse(schema["additionalProperties"])
                state = schema["properties"]["state"]
                self.assertEqual(set(state.get("enum", [state.get("const")])), states)
                self.assertEqual(set(schema["properties"]["reason_codes"]["items"]["enum"]), reasons)
                self.assertEqual(schema["properties"]["reason_codes"]["maxItems"], len(reasons))
        self.assertEqual(operating.CONTRACTS[operating.VERSION],
                         (operating.FIELDS, {"held", "preparing"}, set(operating.REASONS)))
        self.assertEqual(operating.UNSCHEDULED_REASONS - set(operating.REASONS), {"publishing_paused"})

    def test_schema_and_code_accept_and_refuse_the_same_shapes(self):
        Draft202012Validator.check_schema(SCHEMA)
        schema = Draft202012Validator(SCHEMA)
        preparing = synthetic_status(state="preparing", observed_on="2026-11-15T17:00:00Z", reason_codes=[])
        for value in (synthetic_status(), preparing, unscheduled_status()):
            with self.subTest(accepted=value):
                self.assertEqual(list(schema.iter_errors(value)), [])
                self.validate(value, now=CHRISTMAS)
        refused = [synthetic_status(reason_codes=[]), {**preparing, "reason_codes": ["source_checks"]},
                   synthetic_status(reason_codes=["publishing_paused"]), synthetic_status(next_edition_date=None),
                   synthetic_status(missed_edition_dates=MISSED[:1]), synthetic_status(state="unscheduled"),
                   unscheduled_status(reason_codes=[]), unscheduled_status(reason_codes=["other"]),
                   unscheduled_status(next_edition_date="2026-12-28"), unscheduled_status(missed_edition_dates=[]),
                   unscheduled_status(missed_edition_dates=[MISSED[0], MISSED[0]]), unscheduled_status(state="held"),
                   unscheduled_status(note="free text"), unscheduled_status(observed_on="2026-12-25")]
        for value in refused:
            with self.subTest(refused=value):
                self.assertNotEqual(list(schema.iter_errors(value)), [])
                with self.assertRaises(ValueError):
                    self.validate(value, now=CHRISTMAS)

    def test_source_file_satisfies_the_schema_and_every_date_and_reason_rule(self):
        path = ROOT / operating.STATUS_PATH
        if not path.exists():
            return  # Absence is a valid state: no notice.
        value = json.loads(path.read_text())
        self.assertEqual(list(Draft202012Validator(SCHEMA).iter_errors(value)), [])
        context = copy.deepcopy(self.context)
        context["report"].update(release_id=value["current_release_id"], edition_date=value["current_edition_date"])
        context[replay.MARKER]["release_id"] = context[replay.SOURCE_LEDGER][0]["release_id"] = value["current_release_id"]
        context[replay.SOURCE_MARKER]["sha256"] = value["published_source_sha256"]
        for receipt in (context["report"]["archive"], context[replay.MARKER]["archive_receipt"]):
            receipt["release_id"] = value["current_release_id"]
        self.validate(value, context=context, now=datetime.now(timezone.utc))


if __name__ == "__main__":
    unittest.main()
