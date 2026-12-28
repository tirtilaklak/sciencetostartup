---
title: "Research"
description: "Musa Emin Ozdem’s research on recursive self-improvement, incident diagnosis, long-horizon coding agents and the people who train and evaluate AI models."
canonical: "https://sciencetostartup.com/research/"
url: "https://sciencetostartup.com/research/"
last-updated: "2026-12-28"
---

# Research

## SRE and Incident Diagnosis

Working paper · 27 Dec 2026 · Version 1.1 · Musa Emin Ozdem

### [What a Mitigation Pass Tells Us About Diagnosis](https://sciencetostartup.com/research/sre-incident-diagnosis/)

An agent passes the mitigation check after its initial diagnosis fails. Is it safe to resume the rollout?

Two hotel faults account for 39 of 63 attempts that passed both checks. Among passing mitigations on the other eleven faults, the share with a failed diagnosis is lower in two later comparisons. The reason remains open.

#### Read the study

- [Abstract](https://sciencetostartup.com/research/sre-incident-diagnosis/)
- [Research paper (PDF)](https://sciencetostartup.com/research/sre-incident-diagnosis/paper.pdf)
- [Companion essay](https://musaeminozdem.com/writing/the-next-twenty-customers)
- [Zenodo record](https://doi.org/10.5281/zenodo.25703136)
- [Summary in Markdown](https://sciencetostartup.com/research/sre-incident-diagnosis/paper.md)
- [BibTeX](https://sciencetostartup.com/research/sre-incident-diagnosis/citation.bib)

#### Check the results

- [Interactive exercise](https://sciencetostartup.com/research/sre-incident-diagnosis/demo/)
- [Dataset](https://huggingface.co/datasets/muse26/sregym-mitigation-bounds)
- [Software v0.3.0](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0)
- [GitHub repository](https://github.com/tirtilaklak/sre-incident-diagnosis)
- [Dataset metadata](https://sciencetostartup.com/research/sre-incident-diagnosis/dataset.jsonld)

| Faults | Attempts | Passed both checks |
| --- | --- | --- |
| Two hotel image faults | 48 | 39 |
| Other 11 faults | 264 | 24 |
| All 13 faults | 312 | 63 |

Each fault had three attempts in each of eight configurations. The two hotel faults were grouped after inspecting the results.

Can you reproduce the result? [Share your command and what you found](https://github.com/tirtilaklak/sre-incident-diagnosis/issues/new). Leave private logs out. [Read the discussion on GitHub](https://github.com/tirtilaklak/sre-incident-diagnosis/issues).

## Long Horizon Coding

Working paper · 26 Dec 2026 · Musa Emin Ozdem

### [When the Pass Count Holds](https://sciencetostartup.com/research/when-the-pass-count-holds/)

A coding agent passed 595 tests. After its next edit, it passed 595 again. Did the same tests pass?

In 75 of 345 SWE-CI runs where the capped pass count never fell, a previously passing test failed. In 73 of those runs, every affected test passed again by the end.

#### Read the study

- [Abstract](https://sciencetostartup.com/research/when-the-pass-count-holds/)
- [Research paper (PDF)](https://sciencetostartup.com/research/when-the-pass-count-holds/paper.pdf)
- [Companion essay](https://musaeminozdem.com/writing/which-test-failed)
- [Zenodo record](https://doi.org/10.5281/zenodo.25675714)

#### Check the results

- [Interactive demo](https://sciencetostartup.com/research/when-the-pass-count-holds/demo/)
- [Dataset](https://sciencetostartup.com/research/when-the-pass-count-holds/data/)
- [GitHub repository](https://github.com/tirtilaklak/long-horizon-coding)
- [SWE-CI patches](https://github.com/tirtilaklak/long-horizon-coding/tree/main/benchmark/swe-ci)

| Test | Step 2 | Step 3 | Step 4 |
| --- | --- | --- | --- |
| Enum switch | Fail | Pass | Pass |
| Reset shape | Pass | Fail | Pass |
| Total passes | 595 | 595 | 596 |

Only these two tests changed between steps 2 and 3. One gain offset one loss.

Can you reproduce the result? [Share your command and what you found](https://github.com/tirtilaklak/long-horizon-coding/issues/new?template=replication.yml). Leave private logs out. [Read the discussion on GitHub](https://github.com/tirtilaklak/long-horizon-coding/issues).

## Recursive self-improvement

Working paper · 28 Dec 2026 · Version 1.1 · Musa Emin Ozdem

### [What the First Attempt Decides in RSIBench](https://sciencetostartup.com/research/recursive-self-improvement/)

Round nine and round thirty both scored 73.33%. With all tasks counted, that means 11 passes in 15 attempts and 33 in 45. Which one still had a chance?

Nine proposals stopped early. Assume 15 fully scored tasks, a fixed history after round four and a screen based only on three or more paired losses. Switching the saved attempt could reopen all nine evaluations or none.

#### Read the study

- [Abstract](https://sciencetostartup.com/research/recursive-self-improvement/)
- [Research paper (PDF)](https://sciencetostartup.com/research/recursive-self-improvement/paper.pdf)
- [Companion essay](https://musaeminozdem.com/writing/the-first-column)
- [Zenodo record](https://doi.org/10.5281/zenodo.25708582)
- [Summary in Markdown](https://sciencetostartup.com/research/recursive-self-improvement/paper.md)
- [BibTeX](https://sciencetostartup.com/research/recursive-self-improvement/citation.bib)

#### Check the results

- [Interactive exercise](https://sciencetostartup.com/research/recursive-self-improvement/demo/)
- [Dataset](https://huggingface.co/datasets/muse26/rsibench-first-attempt)
- [Software v1.1.0](https://github.com/tirtilaklak/rsibench-first-attempt/tree/48562483a08a23dd65ee87c350b2477d744b45a2)
- [GitHub repository](https://github.com/tirtilaklak/rsibench-first-attempt)
- [Dataset metadata](https://sciencetostartup.com/research/recursive-self-improvement/dataset.jsonld)

| Evaluation | Proposals | Attempts per task |
| --- | --- | --- |
| Stopped early | 9 | 1 |
| Completed | 17 | 3 |

Reopening a test gives the proposal another chance. The published scores cannot tell us whether it would have passed.

Can you reproduce the result? [Share your command and what you found](https://github.com/tirtilaklak/rsibench-first-attempt/issues/new?template=decision.yml). Leave private logs out. [Read the discussion on GitHub](https://github.com/tirtilaklak/rsibench-first-attempt/issues).

Published 15 Nov 2026 · Evidence snapshot 12 Nov 2026 · [Next edition date not set](https://sciencetostartup.com/research/#next-edition)

## State of AI Data Labs and Human Feedback

See what AI data suppliers sell. Check which claims buyers can verify.

[Read the report →](https://sciencetostartup.com/research/state-of-ai-data-labs/) [Data & sources](https://sciencetostartup.com/research/data/)

[Read the archived executive brief](https://sciencetostartup.com/publication/executive-brief.html). Prepared before DOI registration.

**Report contents 12 chapters**

1. [1. Executive assessment](https://sciencetostartup.com/research/state-of-ai-data-labs/)
2. [2. Weekly developments and edition discipline](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/weekly-developments/)
3. [3. Market definition, structure and provider categories](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/market-structure/)
4. [4. Technical landscape: from supervision to executable evaluation](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/)
5. [5. Provider dossiers: offerings, delivery, differentiation and limits](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/provider-dossiers/)
6. [6. Dataset and benchmark landscape: provenance, versions and use limits](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/datasets-and-benchmarks/)
7. [7. Human expertise, recruitment, disagreement and labor](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/human-expertise-and-operations/)
8. [8. Commercial evidence and procurement economics](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/commercial-evidence/)
9. [9. Rights, security, privacy and attribution governance](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/governance/)
10. [10. Buyer decision guides: use cases, pilot designs and acceptance](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/buyer-decision-guides/)
11. [11. Research outlook: testable judgments and open questions](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/research-outlook/)
12. [12. Methods, coverage, bibliography and reproducible appendices](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/methods-and-appendices/)

## Research index

- [**Papers** Papers, source versions and the findings they support. 377 approved works and versions · 79 candidates](https://sciencetostartup.com/research/papers/)
- [**Datasets** Dataset families, provenance, access and limits. 154 approved catalog records](https://sciencetostartup.com/research/datasets/)
- [**Benchmarks** Benchmark tasks, versions and test conditions. 118 approved records](https://sciencetostartup.com/research/benchmarks/)
- [**Workflows** Recruitment, labeling, review and evaluation. 6 approved records · 5 candidates](https://sciencetostartup.com/research/workflows/)

As of 25 December 2026, the next edition date isn’t set, and we have missed six Monday editions: 16, 23, and 30 November, and 7, 14, and 21 December. The research review and source checks aren’t finished. New editions are also on hold until we fix our publishing tool.

For individual papers and company news, see the [Daily scan](https://sciencetostartup.com/daily/).

**Publication status and coverage**

Published research edition

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

This comprehensive synthesis covers the selected approved corpus of 73 qualifying supplier groups, 225 distinct reviewed paper works, 85 dataset families and 87 benchmark families. Twelve chapters connect disclosed offerings and delivery roles, technical methods, human operations, commercial units, rights and security with ten original proposed buyer pilots and explicit acceptance conditions. The bounded eligible core contains 416 source-qualified identities, with 389 deeply dispositioned (93.5096%); 102 named Unknown targets and unresolved discovery and family-identity capacities remain retained. The accepted finite 200-hypothesis reference audit and the separate screening requirement are distinct quality gates. Publication and archival status are reported separately from source and review dates. Separate AI review is not human peer review; this report claims neither a market census nor independently measured provider performance.

Publication totals count suppliers, distinct paper works and dataset or benchmark families. Browse counts also include individual versions. Only approved, source-reviewed records meet the publication requirements.

**Legacy inclusion audits**

**39** / 39

**Qualifying suppliers**

**73** / 60

**Distinct reviewed papers**

**225** / 150

**Dataset families**

**85** / 60

**Benchmark families**

**87** / 20

**Frozen core disposition**

**94%** / 90%

2548 approved assertions · 195 candidate assertions · 39 historical descriptions

[Coverage, sources & downloads →](https://sciencetostartup.com/research/data/)

Found something to correct? [Review a claim or suggest a source →](https://sciencetostartup.com/review/)

## Published editions

- [research-2026-11-12.1](https://sciencetostartup.com/research/editions/2026-11-12/) · Published 15 Nov 2026
