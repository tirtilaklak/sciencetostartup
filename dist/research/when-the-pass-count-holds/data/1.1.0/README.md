---
pretty_name: "When the Pass Count Holds — test transitions in 500 SWE-CI runs"
language:
  - en
size_categories:
  - n<1K
tags:
  - software-engineering
  - evaluation
  - reproducibility
  - coding-agents
  - regression-testing
configs:
  - config_name: runs
    default: true
    data_files:
      - split: test
        path: results/runs.csv
  - config_name: transitions
    data_files:
      - split: test
        path: results/witnesses.csv
  - config_name: leave_one_out
    data_files:
      - split: test
        path: results/leave_one_out.csv
---

# When the Pass Count Holds

**Musa Emin Ozdem** · [ORCID](https://orcid.org/0009-0002-9130-9101) · Checker 1.1.0 · [Paper 2.0](https://doi.org/10.5281/zenodo.25675714)

[Research paper](https://sciencetostartup.com/research/when-the-pass-count-holds/) · [Explore the data](https://sciencetostartup.com/research/when-the-pass-count-holds/data/) · [Reproduce the analysis](https://github.com/tirtilaklak/long-horizon-coding/tree/v1.1.0)

Two successive versions of Amaranth passed 595 of 744 tests each. A reset test that had passed now failed. A switch test made the opposite move. What does a pass count tell a maintainer about the tests that stayed green?

This release lets you ask that question across 500 coding-agent runs. Of the 345 that satisfied the public capped-count rule, 75 contained at least one matched pass followed by a failed call. Every affected test passed at the end in 73 of those runs.

## Read the files

| File | One row per | Records |
| --- | --- | ---: |
| [runs.csv](results/runs.csv) | Archive and task | 500 |
| [witnesses.csv](results/witnesses.csv) | Matched pass-to-fail event | 322 |
| [leave_one_out.csv](results/leave_one_out.csv) | Repository omitted in turn | 68 |

Join events to runs on both model and task. A test ID can appear repeatedly. The 322 events represent 246 unique run–test pairs and 145 distinct steps. The full sample covers 68 repositories. Of those, 66 have at least one eligible run. Removing either of the remaining two leaves the estimate unchanged.

[Field definitions](fields.md) · [Summary](results/summary.json) · [Upstream file hashes](inputs.json) · [Local file hashes](checksums.sha256)

## Check the download

Use the [release checksums](https://github.com/tirtilaklak/long-horizon-coding/releases/download/v1.1.0/SHA256SUMS) to check the ZIP before unpacking. The four original tables match the [paper commit](https://github.com/tirtilaklak/long-horizon-coding/tree/9b95381555d1eaf822179a205a5009efcba5f21d). Checker 1.1.0 adds [uncapped totals and logged gaps](supplement/raw_counts.csv) for all 500 runs. Use Python 3.11 or later. Run `python verify.py` in the unpacked folder.

The checker verifies a pinned file inventory and independently reconciles the counts, witnesses, recoveries, summaries and all 68 omissions. A [source rebuild](https://github.com/tirtilaklak/long-horizon-coding/blob/v1.1.0/docs/verification.md) still has to check the original test IDs, stages, rosters and file bytes. The included MIT license covers the analysis code. The data retain their source terms.

## Reproduce the first result

Unpack the ZIP, then run the following in its top directory using Python 3.

```python
import csv
with open("results/runs.csv", newline="") as f:
    eligible = [r for r in csv.DictReader(f) if r["zero"] == "1"]
affected = [r for r in eligible if r["strict"] == "1"]
print(len(affected), len(eligible), sum(r["unrecovered"] == "0" for r in affected))
# 75 345 73
```

## Study design

Five model archives share 100 tasks. We selected the five smallest compressed v1 iFlow TDD archives. A qualifying event requires an identical roster on adjacent evaluations, a normal call that passed then failed, ordinary setup and teardown, the same test-file bytes in both evaluations and the target, and a target pass. The match uses the full pytest ID before hashing it for publication.

Blank test-level entries outside the 345 eligible runs mean unassessed. Do not recode them as zeros. A zero in strict means we observed no qualifying transition. Omitted, skipped, or changed tests can still matter. Timing or environmental effects can fail a test. No code was replayed to determine causation. The selection and task overlap preclude treating these data as an independent model ranking.

## Attribution

Derived observations based on [Chen et al., SWE-CI](https://arxiv.org/abs/2603.03823), [the pinned trajectory dataset](https://huggingface.co/datasets/skylenage-ai/SWE-CI-trajectory/tree/8069ce71b2b39bcdc89b57449602bee6b0461277/SWECIv1_iflow_TDD) and [public scoring code](https://github.com/SKYLENAGE-AI/SWE-CI/blob/b2a0620f0168a5a89681be7919a98d9a49ab22af/src/swe_ci/benchmark/summarize.py#L47-L113). The source dataset card identifies Apache-2.0. The source authors retain their rights. We selected archives, joined adjacent observations, computed count and recovery flags and hashed test identifiers. No raw transcripts or test source files are included.

Musa Emin Ozdem set the research direction. OpenAI Codex agents wrote the code, processed the archived observations and drafted the text. Claude reviewed earlier proposals. The companion working paper has not been peer reviewed.

## Replicate one more archive

Please [report a replication](https://github.com/tirtilaklak/long-horizon-coding/issues/new?template=replication.yml) with a previously unused archive digest, the pinned score implementation, the denominator and the number of qualifying transitions. If a dependency change or a timeout changes your classification, include a minimal example that is safe to share. Leave private logs out of the issue.
