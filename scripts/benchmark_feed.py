"""Refresh the public OpenAlex sample. Site builds only read the checked-in JSON."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPSConnection
from datetime import date, datetime, timedelta, timezone
from itertools import zip_longest
import json
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen

DIRECTORY = Path(__file__).resolve().parents[1] / "data" / "observatory"
SEEDS = DIRECTORY / "seeds.json"
FEED = DIRECTORY / "feed.json"
MAX_PAPERS = 320
API = "https://api.openalex.org/"
WORK = re.compile(r"https://openalex\.org/(W[0-9]+)")
DOI = re.compile(r"https://doi\.org/10\.[0-9]{4,9}/[a-zA-Z0-9./_():;-]+")
PDF = re.compile(
    r"https://(?:arxiv\.org/pdf/[0-9]{4}\.[0-9]{4,5}(?:v\d+)?(?:\.pdf)?"
    r"|aclanthology\.org/[\w.-]+\.pdf|zenodo\.org/records/\d+/files/[\w.-]+\.pdf"
    r"|openreview\.net/pdf\?id=[\w-]+)"
)
REPOSITORY = re.compile(r"https://(?:github\.com|huggingface\.co/datasets)/[A-Za-z0-9_-]+/[A-Za-z0-9_-][A-Za-z0-9_.-]*")
CORE = "id,title,doi,cited_by_count,publication_date"
CANDIDATE = CORE + ",type,authorships,best_oa_location,referenced_works,abstract_inverted_index"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fetch(url):
    req = Request(url, headers={"User-Agent": "ScienceToStartup/1.0 (+https://sciencetostartup.com/research/)"})
    for attempt in range(3):
        try:
            with urlopen(req, timeout=30) as response:
                require(response.url == url, "Unexpected API redirect")
                return json.load(response)
        except (URLError, TimeoutError) as error:
            if attempt == 2 or (isinstance(error, HTTPError) and error.code < 500 and error.code != 429):
                raise
            time.sleep(2 ** (attempt + 1))


def work_id(uri):
    match = WORK.fullmatch(uri)
    require(match, "Invalid OpenAlex work ID")
    return match[1]


def count(value):
    require(type(value) is int and value >= 0, "Invalid result count")
    return value


def query(key, kind, label, filters, limit, fields=None):
    params = {"filter": filters, "per_page": limit}
    if fields:
        params.update(corpus="all", select=fields)
    if fields == CANDIDATE:
        params["sort"] = "publication_date:desc,cited_by_count:desc"
    endpoint = "links" if kind == "review" else "works"
    return dict(id=key, kind=kind, label=label, url=API + endpoint + "?" + urlencode(params), limit=limit)


def lookups(seeds):
    dois = "|".join(row["doi"].split("doi.org/")[1] for row in seeds["studies"])
    ids = "|".join(row["id"] for row in seeds["sources"])
    return [
        query("studies", "lookup", "ScienceToStartup study DOIs", "doi:" + dois, 100,
              CORE + ",locations,referenced_works"),
        query("sources", "lookup", "Benchmark papers", "openalex_id:" + ids, 100, CORE)
    ]


def review_query(study):
    key = study["openalex"]
    return query("review-" + key, "review", "Reviews by " + study["title"],
                 f"origin:{key},link_type:review", 100)


def discovery(seeds, studies, day):
    common = f"is_retracted:false,to_publication_date:{day}"
    targets = [(s["id"], s["name"]) for s in seeds["sources"]]
    targets.extend((s["openalex"], s["title"]) for s in studies if s["openalex"])
    for wid, label in targets:
        yield query(wid, "citation", "Cites " + label, f"cites:{wid},{common}",
                    100 if wid == "W7160843318" else 32, CANDIDATE)
    start = day - timedelta(days=179)
    for item in seeds["searches"]:
        phrase = item["phrase"]
        filters = (f'title.search:benchmark AND "{phrase}",from_publication_date:{start},'
                   f'type:article|conference-paper|preprint|report|review,{common}')
        yield query(item["id"], "search", item["label"], filters, 32, CANDIDATE)


def study_rows(seeds, records, load):
    # Zenodo edition DOIs are often secondary locations of a concept DOI.
    by_doi = {}
    for record in records:
        aliases = {record["doi"]} | {loc.get("doi") for loc in record["locations"]}
        matches = [s for s in seeds["studies"] if s["doi"] in aliases and s["title"] == record["title"]]
        require(len(matches) == 1 and matches[0]["doi"] not in by_doi, "Ambiguous study DOI or title")
        by_doi[matches[0]["doi"]] = record
    for seed in seeds["studies"]:
        row = dict(seed, openalex=None, citations=None, reviewedSources=[], citedSources=[])
        record = by_doi.get(seed["doi"])
        if record:
            row.update(openalex=work_id(record["id"]), citations=count(record["cited_by_count"]))
            refs = {work_id(uri) for uri in record["referenced_works"]}
            row["citedSources"] = sorted(refs.intersection(seed["sources"]))
            for link in load(review_query(row)):
                require(link["origin"] == record["id"] and
                        link["link_type"] == "https://openalex.org/link-types/review", "Invalid review link")
                target = work_id(link["target"])
                if target in seed["sources"]:
                    row["reviewedSources"].append(target)
            row["reviewedSources"].sort()
        yield row


def leads(abstract):
    """Read literal repository URLs only. Never fetch the links or republish abstracts."""
    links = {"code": None, "data": None}
    for token in sorted(abstract or {}):
        url = token.strip("()<>[]{}.,;:!\"'")
        if REPOSITORY.fullmatch(url):
            key = "code" if url.startswith("https://github.com/") else "data"
            if not links[key]:
                links[key] = url
    return links


def candidate(record, targets):
    wid = work_id(record["id"])
    refs = {work_id(uri) for uri in record["referenced_works"]}
    authors = [a["author"]["display_name"] for a in record["authorships"] if a["author"].get("display_name")]
    pdf = (record["best_oa_location"] or {}).get("pdf_url")
    doi = record["doi"]
    links = leads(record["abstract_inverted_index"])
    if record["type"] == "dataset" and doi and DOI.fullmatch(doi):
        links["data"] = doi.lower()
    return dict(id=wid, title=" ".join(record["title"].split()), type=record["type"],
                date=record["publication_date"], citations=count(record["cited_by_count"]),
                authors=authors[:3], authorCount=len(record["authorships"]),
                doi=doi.lower() if doi and DOI.fullmatch(doi) else None,
                pdf=pdf if pdf and PDF.fullmatch(pdf) and "/../" not in pdf else None,
                cites=sorted(refs.intersection(targets)), searches=[], **links)


def sample(batches, targets, excluded_dois):
    # Interleave results so a single prolific source cannot crowd out the others.
    papers, aliases = {}, {}
    for rows in zip_longest(*(records for spec, records in batches)):
        for (spec, _), record in zip(batches, rows):
            if not record:
                continue
            paper = candidate(record, targets)
            wid, doi = paper["id"], paper["doi"]
            if wid in targets or doi in excluded_dois:
                continue
            if spec["kind"] == "citation":
                require(spec["id"] in paper["cites"], "Citation lacks corresponding reference")
            else:
                paper["searches"].append(spec["id"])
            key = aliases.get(doi, wid)
            if key in papers:
                for field in ("cites", "searches"):
                    papers[key][field] = sorted(set(papers[key][field] + paper[field]))
            elif len(papers) < MAX_PAPERS:
                papers[wid] = paper
                if doi:
                    aliases[doi] = wid
    return sorted(papers.values(), key=lambda item: (item["date"], item["id"]), reverse=True)


def build(seeds, day, request=fetch):
    queries = []

    def load(spec):
        payload = request(spec["url"])
        rows = payload["results"]
        total = count(payload["meta"]["count"])
        require(isinstance(rows, list) and len(rows) == min(spec["limit"], total),
                "Incomplete response for " + spec["id"])
        queries.append(dict(spec, total=total, returned=len(rows)))
        return rows

    study_query, source_query = lookups(seeds)
    studies = list(study_rows(seeds, load(study_query), load))
    records = {work_id(r["id"]): r for r in load(source_query)}
    sources = []
    for seed in seeds["sources"]:
        r = records[seed["id"]]
        require(r["title"] == seed["title"] and r["doi"] == seed["doi"], "Benchmark identity changed")
        sources.append(dict(seed, date=r["publication_date"], citations=count(r["cited_by_count"])))
    batches = [(spec, load(spec)) for spec in discovery(seeds, studies, day)]
    targets = set(records) | {s["openalex"] for s in studies if s["openalex"]}
    papers = sample(batches, targets, {s["doi"] for s in sources + studies})
    feed = dict(date=day.isoformat(), studies=studies, sources=sources, papers=papers, queries=queries)
    validate(feed, seeds)
    return feed


def validate(feed, seeds):
    day = date.fromisoformat(feed["date"])
    studies, sources, papers = feed["studies"], feed["sources"], feed["papers"]
    for field in ("studies", "sources"):
        require(len(feed[field]) == len(seeds[field]), "Seed count mismatch")
        for row, seed in zip(feed[field], seeds[field]):
            require(all(row[k] == v for k, v in seed.items()), "Seed changed")
            require(DOI.fullmatch(row["doi"]), "Invalid seed DOI")
    targets = {s["id"] for s in sources}
    searches = {s["id"] for s in seeds["searches"]}
    for row in studies:
        require(set(row["sources"]) <= targets and set(row["searchKeys"]) <= searches, "Unknown study link")
        require(set(row["citedSources"] + row["reviewedSources"]) <= set(row["sources"]), "Unknown source")
        require((row["openalex"] is None) == (row["citations"] is None), "Missing index status")
        require(row["url"] == "https://sciencetostartup.com/research/" + row["id"] + "/" and
                row["review"] == row["url"] + "demo/", "Invalid study address")
    targets.update(s["openalex"] for s in studies if s["openalex"])
    ids, dois = set(), set()
    require(0 < len(papers) <= MAX_PAPERS, "Invalid sample size")
    for row in studies + sources + papers:
        require(date.fromisoformat(row["date"]) <= day and row["title"].strip(), "Invalid date or title")
        wid = row.get("openalex", row["id"])
        if wid is not None:
            require(re.fullmatch(r"W\d+", wid) and wid not in ids, "Duplicate or malformed OpenAlex ID")
            ids.add(wid)
            count(row["citations"])
        if row["doi"]:
            require(DOI.fullmatch(row["doi"]) and row["doi"].lower() not in dois, "Invalid or duplicate DOI")
            dois.add(row["doi"].lower())
        for key, prefix in (("code", "https://github.com/"), ("data", "https://huggingface.co/datasets/")):
            if key == "data" and row.get("type") == "dataset" and row["data"] == row["doi"]:
                continue
            if row.get(key):
                require(row[key].startswith(prefix) and REPOSITORY.fullmatch(row[key]), "Invalid repository URL")
    for row in papers:
        require(row["pdf"] is None or PDF.fullmatch(row["pdf"]), "Invalid PDF URL")
        require(row["searches"] or row["cites"], "Missing discovery route")
        require(set(row["searches"]) <= searches and set(row["cites"]) <= targets, "Unknown discovery route")
    expected = lookups(seeds)
    expected[1:1] = [review_query(s) for s in studies if s["openalex"]]
    expected.extend(discovery(seeds, studies, day))
    require(len(expected) == len(feed["queries"]), "Missing queries")
    for spec, row in zip(expected, feed["queries"]):
        require(row == dict(spec, total=count(row["total"]), returned=min(spec["limit"], row["total"])),
                "Query or result count changed")


def accessible(url):
    """Probe only the two allowed hosts. Never follow a redirect from a repository."""
    require(REPOSITORY.fullmatch(url), "Invalid repository URL")
    parts = urlsplit(url)
    client = HTTPSConnection(parts.hostname, timeout=12)
    try:
        client.request("HEAD", parts.path, headers={"User-Agent": "ScienceToStartup/1.0"})
        status = client.getresponse().status
        if status in (401, 403, 404, 410):
            return False
        require(status < 400, f"Repository status {status} at {parts.hostname}")
        return status == 200
    finally:
        client.close()


def refresh(path, seeds, day, request=fetch, probe=accessible):
    feed = build(seeds, day, request)
    if path.exists():
        previous = json.loads(path.read_text(encoding="utf-8"))
        indexed = {s["doi"] for s in previous["studies"] if s["openalex"]}
        require(not any(s["doi"] in indexed and not s["openalex"] for s in feed["studies"]),
                "A previously indexed study is missing")
    links = sorted({p[k] for p in feed["papers"] for k in ("code", "data")
                    if p[k] and REPOSITORY.fullmatch(p[k])})
    with ThreadPoolExecutor(max_workers=3) as pool:
        unavailable = {url for url, ok in zip(links, pool.map(probe, links)) if not ok}
    for paper in feed["papers"]:
        for key in ("code", "data"):
            if paper[key] in unavailable:
                paper[key] = None
    with NamedTemporaryFile(dir=path.parent, delete=False) as out:
        temp = Path(out.name)
    try:
        temp.write_text(json.dumps(feed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temp.chmod(0o644)
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)
    return feed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the saved snapshot offline.")
    args = parser.parse_args()
    seeds = json.loads(SEEDS.read_text(encoding="utf-8"))
    if args.check:
        feed = json.loads(FEED.read_text(encoding="utf-8"))
        validate(feed, seeds)
    else:
        feed = refresh(FEED, seeds, datetime.now(timezone.utc).date())
    print(feed["date"], len(feed["papers"]), "works from", len(feed["queries"]), "OpenAlex queries")


if __name__ == "__main__":
    main()
