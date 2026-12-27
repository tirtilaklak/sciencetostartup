---
title: "Test transitions in 500 SWE-CI runs"
description: "Follow the individual tests behind the pass count. This dataset links 500 long-horizon coding runs to 322 pass-to-fail observations across 100 tasks."
canonical: "https://sciencetostartup.com/research/when-the-pass-count-holds/data/"
url: "https://sciencetostartup.com/research/when-the-pass-count-holds/data/"
last-updated: "2026-12-26"
---

# Test transitions in 500 SWE-CI runs

Public dataset · Version 1.0



[Musa Emin Ozdem](https://orcid.org/0009-0002-9130-9101) · 26 December 2026

The two reports each showed 595 passing tests. A reset check failed just as a switch check started passing. You can follow those two tests in [the exercise](https://sciencetostartup.com/research/when-the-pass-count-holds/demo/) or check the whole sample here.

 [Original ZIP · 32 KB](https://sciencetostartup.com/research/when-the-pass-count-holds/data/Long-Horizon-Coding-Dataset.zip)

The original ZIP preserves the published files, including the first checker. That checker can miss an inconsistent record.

## Check the results with version 1.1.0

The new checker verifies all four published tables against the same paper, version 2.0. It also checks the [uncapped totals and logged gaps](https://sciencetostartup.com/research/when-the-pass-count-holds/data/supplement/raw_counts.csv) for all 500 runs. The tables match the original release byte for byte.

 [Checker 1.1.0 ZIP · 215 KB](https://sciencetostartup.com/research/when-the-pass-count-holds/data/swe-ci-test-transitions-1.1.0.zip)

[SHA-256 checksum](https://sciencetostartup.com/research/when-the-pass-count-holds/data/swe-ci-test-transitions-1.1.0.zip.sha256) · [Release notes and instructions](https://sciencetostartup.com/research/when-the-pass-count-holds/data/1.1.0/README.md)

Unpack the ZIP and run `python3 verify.py` in that folder with Python 3.11 or later. To check the original test names, file versions and rosters, [rebuild the tables from the source reports](https://github.com/tirtilaklak/long-horizon-coding/blob/v1.1.0/docs/verification.md).

## How often did an earlier pass fail?

In 345 runs the capped number of passes never fell. Of those, 75 had at least one test that passed and then failed. In 73 of the 75, every affected test passed again by the final report.

| Archive | No drop | With loss | Recovered |
| --- | --- | --- | --- |
| Claude Opus 4.6 | 76 | 22 | 22 |
| Claude Opus 4.7 | 79 | 12 | 12 |
| GLM-5.1 | 60 | 16 | 15 |
| GPT-5.5 | 68 | 13 | 13 |
| Qwen3.7-Max | 62 | 12 | 11 |
| All archives | 345 | 75 | 73 |

Each column narrows the previous group. The five archives repeat the same 100 tasks. We selected the smallest files by compressed size, so these counts cannot rank models.

## Reproduce the count

To check the main fraction yourself, open `runs.csv` and filter to `zero = 1`. Count the rows where `strict = 1`. The other 155 runs were outside this analysis. Their blank fields are intentional.

```
import csv
with open("results/runs.csv", newline="") as f:
    runs = [r for r in csv.DictReader(f) if r["zero"] == "1"]
losses = [r for r in runs if r["strict"] == "1"]
print(len(losses), len(runs))  # 75 345
```

## Download individual files

- Run records [runs.csv](https://sciencetostartup.com/research/when-the-pass-count-holds/data/runs.csv)
- Test transitions [witnesses.csv](https://sciencetostartup.com/research/when-the-pass-count-holds/data/witnesses.csv)
- Sensitivity by repository [leave_one_out.csv](https://sciencetostartup.com/research/when-the-pass-count-holds/data/leave_one_out.csv)
- Study summary [summary.json](https://sciencetostartup.com/research/when-the-pass-count-holds/data/summary.json)
- Field definitions [fields.md](https://sciencetostartup.com/research/when-the-pass-count-holds/data/fields.md)

Join each event to a run using both `model` and `task`. The 322 events occurred across 145 adjacent pairs. A single test can fail, recover and fail again. Counting each distinct test once per run leaves 246 observations.

The comparison required an unchanged test file and matching rosters, with ordinary setup and teardown. A call that timed out can still appear as a failure. The data do not establish which edits caused defects.

## Source and citation

Musa Emin Ozdem (2026). *Test transitions in 500 SWE-CI runs.* Version 1.0. ScienceToStartup. [Machine-readable record](https://sciencetostartup.com/research/when-the-pass-count-holds/data/dataset.jsonld) · [Dataset card](https://sciencetostartup.com/research/when-the-pass-count-holds/data/README.md)

Derived from [SWE-CI trajectories](https://huggingface.co/datasets/skylenage-ai/SWE-CI-trajectory/tree/8069ce71b2b39bcdc89b57449602bee6b0461277/SWECIv1_iflow_TDD) by Chen and colleagues. [Analysis code and provenance](https://github.com/tirtilaklak/long-horizon-coding) describe the selections and transformations. The source dataset lists Apache 2.0. No interaction transcripts or program snapshots are included.

Original ZIP file SHA-256
`10b8afe4dc6f8b6588b153f750be42b62a6cab2d0cc9c663b283c2d01bed9dac`

## Replicate one archive

If you can check a sixth archive, [send its revision and digest](https://github.com/tirtilaklak/long-horizon-coding/issues/new?template=replication.yml) with the eligible run count and the number with an observed loss. Include how you handled missing reports so we can compare the denominators. Omit private logs. [Read the discussion on GitHub](https://github.com/tirtilaklak/long-horizon-coding/issues).
