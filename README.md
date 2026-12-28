# sciencetostartup

ScienceToStartup is a static, evidence-linked field guide to AI data organizations.
The current public site is https://sciencetostartup.com.

`/daily/` is the daily reading list for RLHF, data, evaluation and company news.
Dated snapshots begin on 2026-11-16, with topic/type/search filters, source dates,
expandable findings and limits, and links to original sources. The daily local
automation targets 08:00 Pacific. See [daily scan operations](docs/daily-scan.md).

## Work CSV

The Work, Compare and Explore downloads use the same columns. The legacy
`original_application_url` can contain a careers board, description or other
source. Parse the `original_url_details` JSON to get `legacy_url_purpose` and
`current_action_purpose` for the two URL columns. Use `application_url` for the
recorded role-specific application and `archived_source_url` for an exact former
listing. Either may be empty. `checked_destinations` identifies other checked
application, registration or network URLs and their source IDs.

Source dates appear in `source_observations` for archived records and former
applications. Look in `review_evidence` for later checks by exact URL and for
access limits such as closure, migration or sign-in.

## Research publication

The new `/research/` hub connects readable paper, dataset, benchmark and workflow
records with claim-level evidence, original source versions and reusable exports.
`/research/state-of-ai-data-labs/` opens the living report, with twelve complete
native chapter views and single-document HTML/PDF downloads;
`/research/data/` contains the evidence ledger, citations and prepared archive,
and `/review/` accepts source-backed corrections, section review and reuse.
Essential content and downloads work without JavaScript. Both site search
implementations link directly to native research and organization pages.

Research source acceptance, DOI reservation, archive publication, mirror sync and
website activation have separate verified states. Use the served `/research/`
hub, `/publication/package-status.json` and `/publication/current-metadata.json`
for that edition's identity, archive status and citation. Website and mirror
receipts establish their respective release outcomes. A prepared download, a
reserved DOI or a passing scientific gate does not establish publication.

The accepted first-launch scientific checkpoint contains 2,548 approved and 39
historical assertions, covering 225 reviewed paper works, 73 qualifying supplier
groups, 85 dataset families and 87 benchmark families, with inclusion audits of
all 39 existing organizations. An inclusion audit does not establish supplier
qualification. Each approved assertion has separate author, source-verifier and
adversarial AI source-content reviews at its exact digest. Reading scopes remain
explicit; this does not imply cover-to-cover paper reading, experiment
reproduction or an operational supplier audit. These source-checkpoint counts
must not be substituted for an older served edition's own frozen coverage.

Original unsuccessful hypotheses, correction histories and earlier frozen
packages retain their actual review bindings, bytes, dates and labels. Approved
corrections receive their own exact review bindings. A named task collection, a
benchmark and a composite evaluation protocol remain distinct research objects;
internal task groups and release versions do not add families. Unresolved
dataset-family boundaries remain pending and do not inflate coverage.

The complete 532-target inventory has actual separate whole-scope AI review and
coordinator coapproval. Its 416 source-qualified resolved units are frozen without
narrowing for coverage; 389 have qualifying deep disposition (93.51%). All 102
named Unknowns, 13 aliases/manifestations, one source container and the unresolved
identity and discovery registers remain retained. Unknowns are not exclusions
or zero cardinalities. This is a bounded declared inventory, not a world census;
newly qualified logical units require additive expansion.

The exact actual 200-assertion reference audit has separate independent AI
admission and passes its unchanged thresholds: 185 true positives, zero false
positives, seven false negatives and eight true negatives; precision is 100%
and recall is 96.35%. This finite panel evaluates the disposition of original,
source-bound hypotheses. It does not measure extraction, discovery or population
recall, or the precision of all final corrected outputs. Fifteen inputs were
genuinely withheld, including seven supported opportunities. Prior failed
validation and all original truth, prediction, correction and review histories
remain retained.

The separately admitted screening7 audit is a known-reference post-remediation
repeat: 197/200 recovered, with benchmark 25/25, paper 65/65, supplier-lead 50/50
and dataset 57/60. Selected-panel and full-frame critical-attribution and
unresolved-conclusive counters are zero. This is not an
unseen-reference holdout, a population precision/recall estimate, discovery
recall or final supplier qualification. The original200 sensitivity contract
remains false; the original thirteen Unknown cases are not all declared resolved,
and earlier held runs remain retained. Acceptance discloses prior coordinator
byte hashing and Source1's execute-only/helper access violation. Strict access-mode
compliance, global blindness, complete historical transcripts and independent
engine attestation are not claimed. See the
[first-edition screening review](docs/research/first-edition-screening-review.md)
for the admission's operational deviations, scope and evidence limits.

The first-launch scientific checkpoint passed the declared coverage, frozen-core,
reference, screening and exact report-synthesis gates. The matching twelve-chapter
report received separate evidence-auditor and adversarial AI synthesis approvals;
prior holds and superseded reviews remain retained. These are separate AI reviews,
not human peer review, and the research is a bounded declared inventory rather
than a comprehensive market census. Each release still requires matching PDF,
archive, privacy, exact-build, browser and deployment checks. The PDF renderer
provides linked printed contents and stable chapter/finding bookmarks; an older
PDF or passing diagnostic run cannot certify a different final artifact.

New research is versioned under `data/research/`, independently of canonical
v2.5.0. The public projection excludes private fields and personal contact data.
One release manifest generates citations, Zenodo/GitHub/Hugging Face metadata,
schemas, JSON/CSV/SQLite exports, checksums and a standalone reproduction package.
The optional PDF preparation uses ReportLab; ordinary builds only verify and
copy its prepared bytes and require no network, credentials or extra Python
packages. Independent source review is identified as **Separate AI review**.

The committed prepared-package registry selects a frozen compressed archive,
including a readable offline evidence appendix. New packages bind every owned
schema, validator, reproducer and license; verified published editions retain
their exact pinned recipe for historical replay. Builders verify and copy frozen
bytes, without regenerating their PDF, SQLite projection or ZIP. Publication and
website preparation reject any file above Cloudflare's 25 MiB static asset limit.

Daily preparation targets 16:00 Pacific. The authorized first launch may publish
as soon as all research, privacy and technical gates pass, using its recorded
release identity and actual source cutoff. Subsequent weekly release checks target
Monday 09:00, with the preceding Friday 17:00 captured-source cutoff. Native
Codex automations in the implementation chat run on the available local host;
missed runs are handled as delayed catch-up, never backdated publications.
The legacy authoring policy retained in `data/research/policy.json` remains
`prepare_only`. The authorized first launch uses a separate private
`publish_enabled` policy, and its reviewed adapters act only after their
applicable gates pass. After verified publication, public builds use
`data/research/published-source.json` to select an authenticated frozen edition
in `replay_only` mode; the retained legacy policy does not authorize publication.
Account authentication, draft writes, public archive verification and mirror
writes each need their own evidence. A Sandbox result never establishes a
production publication. Credentials and account state stay in private user
configuration outside this repository. Archive publication, website activation
and mirror status are recorded separately, using locked, recoverable journals.

See [the shared contract](docs/research/CONTRACT.md),
[operations](docs/research/operations.md),
[archival publication](docs/research/publication.md),
[evidence methods](docs/research/evidence.md),
[external identity updates](docs/research/external-profile-updates.md) and
[contribution policy](CONTRIBUTING.md). No reviewer invitations are sent by the
implementation or daily preparation.

The homepage links to company profiles and paid AI training work. Research has its
own entry point. A dated company disclosure sits alongside a work listing for up to
three days after its terms review. After the promotion expires or when JavaScript
is disabled, the work card shows a dated network record.

The interactive guide lives at `/explore/`; existing root hash links redirect there.
A compact, versioned summary powers discovery. Company evidence loads on demand,
with release identity, integrity and navigation guards. The full research JSON and
SQLite remain unchanged downloads. Script and evidence failures offer retry and
plain company, work and method pages rather than misleading empty results.

Current browser research views use presentation privacy projection 1.0.0, which
redacts nested contact references in a copy of the canonical input. Public logo
provenance excludes the local visual-review filename. Canonical download bytes
stay unchanged. The two prior runtime generations are retained at their exact
already-public hashes for cached-client compatibility; their historical payloads
can retain the original canonical contact reference until normal generation
rotation replaces them. Those preservation exceptions do not apply to current
views or the separately filtered research archive. The publisher's existing
correction contact and verified company role contacts remain available.

## Where this source came from

This repository began with the reviewed public source and distribution for Sites
version 31. That source snapshot comes from commit
`65e67210b80abc2b93d5f84a34a3975abbb03cc0`; `SOURCE_PROVENANCE.json` records
the source-file hashes at that import. Later commits changed the pages and
menus, so those hashes describe the starting point only. The GitHub history
starts with this repository's existing initial commit. Earlier Sites Git
history was not imported.

The snapshot includes the already-public research data, official assets and
their provenance. See License below for what each license covers. The alumni
outreach directory is no longer published or tracked here. It excludes raw research archives, unpublished personal records,
internal reports, credentials and browser output. `deployment.json` records only
sanitized public deployment settings; credentials never enter the repository.

## Files

- `web/`: editable HTML, CSS, JavaScript and local assets.
- `data/canonical.json`: authoritative research dataset 2.5.0.
- `data/work-routes.json`: curated Work routes, including reviewed additions and availability checks.
- `data/editorial-release.json`: separately versioned review identity, approved counts and publication policy; canonical v2.5.0 stays byte-identical.
- `EDITORIAL.md`: the approved 5–7 hour weekly review workflow and candidate-only checks.
- `scripts/presentation.py`, `scripts/home.py`: reproducible summaries, evidence graphs and promotion templates.
- `web/data-runtime.js`: the single asynchronous route owner and guarded evidence loading.
- `release-assets/`: checksummed assets from the prior two public runtime generations.
- `deployment.json`, `scripts/release_artifact.py`: exact-artifact upload preparation and short-lived asset upload authorization.
- `data/company-events.json`: dated lawsuits, incidents, customer and workforce changes and filings, reviewed after dataset 2.5.0.
- `data/business-health.json`: sourced business observations, reporting cohorts and calculations for the interactive dashboard.
- Other `data/*.json`: public profiles, editorial context and source updates.
- `schema/`: data and relational contracts.
- `scripts/observatory.py`, `scripts/schema_def.py`: research and export builder.
- `scripts/static_pages.py`: plain pages for search engines and link previews, plus `sitemap.xml`.
- `scripts/build_public_snapshot.py`: build the approved public snapshot.
- `dist/`: the built site. It must match a fresh build byte for byte. It holds
  `index.html`, its script bundles in `js/`, the plain pages (`company/<id>/`,
  `companies/`, `work/`, `method/`, `404.html`), assets, JSON/CSV exports and
  a portable SQLite database.
- `docs/research-id-crosswalk.json`: public profile aliases required by the builder.
- `design-system/`, `scripts/design_system.py`: design system tokens and the build of its stylesheet; see `design-system/README.md`.

## How the page is built

The current `/companies/` directory also reads `data/current-companies.json`.
This additive registry selects existing research organization profiles and
source-bound current-only profiles without changing canonical v2.5.0, the
published research graph or archived packages. Its 71 current additions bring the directory to 110 entries. There are
145 organization profiles in total, including research organizations outside the directory; the
historical research cohort and financial model coverage remain 39. Current cards and profile
supplements retain exact Wikipedia sentences, permanent revisions, author-history
links, CC BY-SA 4.0 attribution, and separately sourced current offering labels.
Their review dates do not renew older research claims. A Wikipedia response hash
identifies the captured revision API response containing the article wikitext;
primary-source hashes identify the stated HTTP body or saved web-tool excerpt.
The exported `/current-companies.json` preserves this provenance and licensing.
Separately dated structured updates cite their own primary sources and do not
refresh the Wikipedia excerpt or offering observation dates.
An optional row-level `reviewed_on` preserves an earlier field review when a
later observation joins the same block. Earlier dates remain visible beside
those fields; cited evidence cannot be newer than the field review.
An explicit `current_identity` binds each new current-only profile to its
official identity sources, names and website. It cannot replace an existing
profile or research identity. A `website_supplement` can fill a missing official
website on an approved organization while retaining its reviewed names. A
`website_update` records a changed current domain for an approved organization.
It preserves the recorded `previous_website`, requires the same reviewed names
and cited sources on both official domains, and leaves the research identity
and historical source claims unchanged. Current
profiles are included in native search and the sitemap, with no additions to
the frozen research graph or its coverage counts.
Homepage coverage follows the current directory. **Historical company data**
retains dataset v2.5.0 and its 15 October snapshot; **Current supporting data**
keeps paid-work and editorial files separate, with their own source dates.
**Research data** identifies its research release and evidence cutoff separately.
See [Wikipedia excerpt licensing](LICENSE-WIKIPEDIA.md); archived research license
documents retain their original bytes.

`build()` in `scripts/observatory.py` turns `web/` and the data into `dist/`.

- CSS is inlined into `dist/explore/index.html`: `style.css` first, then the files in
  `REDESIGN_CSS`, then `icons.css`. Between two equally specific rules, the
  later file wins.
- `icons.js` runs first in its own tag. The other scripts join into one
  classic script in this order: `link-health.js`, `app.js`, `editorial.js`,
  `work-v3.js`, then `INITIAL_PRESENTATION_JS` (`work-v4.js`,
  `profiles-v2.js`, `source-updates.js`, `site-nav.js`).
  When two files declare a function with the same name, the later one is the
  one that runs. `data-runtime.js` owns asynchronous navigation, validated
  context installation and readiness. The logical test order in `PRESENTATION_JS`
  also includes `business-health.js`; production loads it as an inert, hashed
  factory with native subresource integrity. Company, overview and archive routes
  initialize it once before installing full evidence. Directory and work browsing
  use the compiled financial models without downloading the dashboard module.
- That script and the page data go to content-hashed files,
  `dist/js/app.<hash>.js` and `dist/js/data.<hash>.js` (the name changes when
  the content changes). Head preloads discover them early; execution remains
  sequential after the first paint. A compact bootstrap stays inline in the
  interactive page. Search text, company evidence and the full archive load
  through versioned presentation assets when requested.
  Small route hints in the document head overlap the initial research route's
  byte request with app loading. They cannot install or render evidence;
  the route owner still verifies the digest, release and current navigation.
- `scripts/static_pages.py` writes the plain pages from the same data.

## View or reproduce

Viewing the checked-in static site requires only a file server. Rebuilding uses
Python and Node.js 22 or later. Run `npm ci` once to install the pinned frontend
packager and QA tools. Python builds the research exports and presentation models;
esbuild minifies the classic JavaScript without bundling or hiding its globals.
The deployed site remains static and requires no application server or API key.

The builder explicitly enables SQLite secure deletion so different library
defaults do not leave different bytes in unused database space. Exact snapshot
verification passes with SQLite 3.46.1 and 3.53.1.

```sh
python3 -m http.server 8765 --directory dist
npm ci
python3 scripts/build_public_snapshot.py --verify
python3 scripts/build_public_snapshot.py --output build/public-snapshot
```

`--verify` builds in a temporary directory and requires it to match
`dist/manifest.json` byte for byte. It then hashes every file in `dist/` against
that manifest and fails on any changed, extra or missing file, so `dist/` holds
exactly what the builder produces. Normal output must use an empty directory;
the command never writes to `dist/`. After you change `web/` or `data/`,
rebuild `dist/` and commit it with your change:

```sh
rm -rf build/snap && python3 scripts/build_public_snapshot.py --output build/snap
rm -rf dist && cp -r build/snap dist && rm -rf build
python3 scripts/build_public_snapshot.py --verify
```

The original `observatory.py build` command is a research-release operation. It
requires the exact original raw research files, which are deliberately excluded
from this public repository. The public snapshot wrapper calls the same
validated `build()` function without changing or weakening that release check.
It reproduces an approved snapshot; it does not attest to a new research release.

CI runs the same checks on pushes to `main` and on pull requests:

```sh
python3 -m pip install -r requirements-qa.txt
python3 -m unittest discover -s tests -p 'test_*.py'
python3 scripts/build_public_snapshot.py --verify
python3 tests/js_logic.py
python3 tests/company_search_prefix_logic.py
python3 tests/redesign_checks.py
python3 tests/revision_app_logic.py
python3 tests/revision_work_logic.py
python3 tests/work_route_summary_logic.py
python3 tests/reliability_copy_context_logic.py
python3 tests/reliability_failure_state_logic.py
python3 tests/risk_section_logic.py
```

The unit tests cover the pipeline, the build, the design system tokens
(the same check as `python3 scripts/design_system.py --check`), download sizes,
static pages, company events, the business health data, Work routes, the Paid
work page, site search, link health and a privacy scan of every file in `dist/`.
The nine logic checks run the page scripts in Node against a DOM stub; they are
not browser proof. Some of them pin counts
from the current data, so a research update may need new expected values.
Historical comparison tests and local audit reports remain in the research
repository.

## Cloud Daily candidate builds

A source-only Daily pull request can use the
[candidate builder](docs/candidate-builder.md) to prepare and commit matching
`dist/` on its isolated branch. It accepts one reviewed dated JSON file, preserves
the supplied compilation time and prior runtime generations, and leaves all
existing CI and publication gates in place. It never merges `main` or deploys
the website.

## Hosting

The live website is served by the `sciencetostartup` Cloudflare Worker with Static
Assets on the apex and www custom domains. Deployment publishes the reviewed
`dist/` build; a GitHub push alone does not trigger deployment.

A deploy must upload all manifested public assets, including `dist/js/` and
`dist/presentation/`. The homepage and `/explore/` use different entry points;
company evidence and the full search index load on demand. Hashed file names
change with their content, so `web/_headers` lets browsers cache them for a year.

The Worker staging omits the domain-level `_redirects` file because Workers
Static Assets accepts relative source paths. Equivalent zone redirects enforce
HTTPS and the apex hostname while preserving paths and queries. `_headers` is
passed unchanged as asset configuration, rather than served as a public file.

The release sequence is deliberate:

1. Freeze one complete build and run unit, logic, exact-build, payload, browser
   and three-run mobile performance gates against that directory. Record manual
   accessibility checks separately; an automated score does not certify VoiceOver.
2. Commit the matching source and `dist/`. Prepare the upload with
   `python3 scripts/release_artifact.py prepare --dist <frozen-directory> --output <receipt-directory> --source-commit <commit>`.
   The receipt binds source, build, editorial release, manifest and sanitized
   deployment configuration. Preparation and upload both verify every asset.
3. Create an asset upload session through the connected Cloudflare API. Keep
   short-lived authorization files outside this repository. Upload those exact
   bytes once and create the version with its prepared metadata, the ASSETS binding,
   and the Worker module identified by path and SHA-256 in the receipt. Test its immutable version URL.
   Preserve `deployment.json`'s existing non-versioned logs and analytics settings.
4. Confirm the current production predecessor, then promote that tested version
   to 100 percent. Verify identity, routes, source dialogs, downloads, redirects
   and headers again. If a functional or identity check fails, immediately restore
   the predecessor at 100 percent and record the failure.

Keep the prior two production generations in `release-assets/generations.json`,
including their hashed JavaScript and presentation JSON. Add the outgoing
generation before the next build; never prune assets from a frozen artifact.
The release receipt must add the Cloudflare version, deployment and post-release
check results. A GitHub push or a successful upload is not a production release.

Cloudflare Web Analytics is injected at the edge and sets no cookies.

## Business health dashboard

The overview starts with a revenue ledger: actual revenue, annualized pace and
growth. Each row keeps its period, business scope and source type. Select a figure
to inspect the evidence and history. Advanced opens the full metric charts.
Reporting periods, currencies and business scopes stay separate. The complete 39-organization
coverage grid and detailed evidence remain available in disclosures. There is no
composite score or hypothetical financial calculator in the interface.

The evidence layer contains 119 dated observations across 28 organizations, linked
to 69 source records. On 28 October 2026, selected financial documents were read
again and thirteen new source claims added with exact excerpts, locators, response
hashes and separately validated quantities. The source-check ledger records 28
checks: 25 content checks, one availability-only check and two unavailable sources.
The November 16 TaskUs check adds Q3 and nine-month 2026 results, with AI Services
observations kept separate from whole-company revenue. Appen Q3 and nine-month
2026 revenue were separately reviewed on 18 November from its 29 October issuer
report. Earlier receipts remain intact.

Paid-work verification requested all 135 recorded route URLs. Of these, 67 received
content review, including 55 compensation checks; 61 had link-only checks and seven
were blocked. Link reachability does not establish hiring or current pay. Each
route retains its own review scope, date and response receipt.

The underlying research remains dataset v2.5.0. New evidence is a validated
supplement, not a claim that the entire historical dataset has been re-audited.
See [dashboard definitions and evidence limits](docs/business-health-dashboard.md)
and [financial source checks](data/fresh-source-checks.json).

Cards, profiles, Compare and plain company pages use the same supplemental
financial selection. Mercor’s H1 $614M figure is identified as a Sacra estimate;
its $2B annualized figure retains an undisclosed gross/net basis. Operating
activity and registered networks stay separate from revenue and paid delivery.
