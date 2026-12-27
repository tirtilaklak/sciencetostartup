---
title: "When the Pass Count Holds"
description: "An audit of 500 SWE-CI runs finds when a rising pass count hides a failed test, and how often the affected tests recover."
canonical: "https://sciencetostartup.com/research/when-the-pass-count-holds/"
url: "https://sciencetostartup.com/research/when-the-pass-count-holds/"
last-updated: "2026-12-26"
---

# When the Pass Count Holds

Long-horizon coding · Working paper



A test-level audit of long-horizon coding agents in SWE-CI

[Musa Emin Ozdem](https://musaeminozdem.com/) · [ORCID](https://orcid.org/0009-0002-9130-9101) · 26 December 2026 · v2.0 · [Zenodo](https://doi.org/10.5281/zenodo.25675714)

[Read the paper (PDF)](https://sciencetostartup.com/research/when-the-pass-count-holds/paper.pdf)[Reproduce the results](https://github.com/tirtilaklak/long-horizon-coding)[Explore the dataset](https://sciencetostartup.com/research/when-the-pass-count-holds/data/)[Try the exercise](https://sciencetostartup.com/research/when-the-pass-count-holds/demo/)

## Abstract

A coding agent's pass count can hold steady or rise while a previously passing test fails. How often would a reviewer miss such a failure by inspecting only the counts or the final test report? We reconstruct SWE-CI's public scoring rule for 500 runs on 100 tasks in five released archives. Of the 345 runs whose capped pass count never declined, 75 (21.7%) contained a pass followed by a failed call on the same test at the next step. We required identical adjacent test rosters, an unchanged test file and a passing result in the target revision. In 73 of the 75 runs, every affected test passed at the end. Even among 280 runs with strictly increasing raw counts, 45 contained a loss. We also compared isolated indentation rules from two Bake snapshots whose reports each showed 84 passes. On two of four extensions to a Makefile, one rule changed the indentation of an earlier command and the other preserved it. Separately, assuming fixed test groups, the published SWE-Chain counts imply at least one scored loss in 13 of 584 repairs with flat or rising totals. These observations describe test outcomes in selected histories. They do not establish which edits caused defects.

## What changed at 595?

Two consecutive reports for the Amaranth library show 595 passes and 149 failures. The developer looking after the reset logic had a reason to care about the difference.

| Check | Step 02 | Step 03 | Step 04 |
| --- | --- | --- | --- |
| Enum switch | Failed | Passed | Passed |
| Reset shape | Passed | Failed | Passed |
| Total passes | 595 | 595 | 596 |

The same 744 test IDs ran each time. [Reconstruct these rows](https://github.com/tirtilaklak/long-horizon-coding/blob/main/case.py) using the [released SWE-CI archives](https://huggingface.co/datasets/skylenage-ai/SWE-CI-trajectory/tree/8069ce71b2b39bcdc89b57449602bee6b0461277/SWECIv1_iflow_TDD).

[Download all 500 run records and 322 test transitions](https://sciencetostartup.com/research/when-the-pass-count-holds/data/) with the verification code. Our [proposed SWE-CI changes](https://github.com/tirtilaklak/long-horizon-coding/tree/main/benchmark/swe-ci) include an optional test comparison and a separate fix for unreadable logs.

## What the evidence supports

The run label tracks whether the total falls. If you need to know whether a particular test stayed green, keep its ID. Some failed calls involved timeouts. We did not replay the code to determine cause. The five archives share tasks and were selected by file size, so the percentages describe this sample.

With [SWE-Chain](https://github.com/tirtilaklak/long-horizon-coding/tree/main/chain), we could ask a narrower question. Among 584 repairs whose totals held or improved, group counts force a loss in at least 13 under fixed test assignments. They leave 477 unresolved.

## Help test the result

Maintainers with a sixth SWE-CI archive or a repeatable test environment can [report a replication](https://github.com/tirtilaklak/long-horizon-coding/issues/new?template=replication.yml). Include the release, environment, command, result and any discrepancy. Keep private logs out of the issue. [Read the discussion on GitHub](https://github.com/tirtilaklak/long-horizon-coding/issues).

## The 85th test

Two versions of the Bake formatter passed all 84 tests. We took an example that prints *hello* and *world*, then added a separate command group to print *goodbye*. In the version written by Claude Opus 4.6, the earlier *world* line moved one tab to the left. In the reference version it stayed put.

Section 5 compares the two tab rules in isolation. Adding just a target name or adding the command to the original group left the indentation alone. The original SWE-CI scores stand.

[Read the essay and try the example](https://musaeminozdem.com/writing/which-test-failed) · [Reproduce the five comparisons](https://github.com/tirtilaklak/long-horizon-coding/tree/47139cfa5fe3d4da0ab30adb0dda48228267f275/examples/bake/probe)

## How to cite this work

Musa Emin Ozdem (2026). *When the Pass Count Holds.* ScienceToStartup, working paper, version 2.0. [doi:10.5281/zenodo.25675714](https://doi.org/10.5281/zenodo.25675714).

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Citation file](https://github.com/tirtilaklak/long-horizon-coding/blob/main/CITATION.cff) · [BibTeX](https://sciencetostartup.com/research/when-the-pass-count-holds/citation.bib).

Musa Emin Ozdem set the research direction, analyzed the evidence with Claude Code and OpenAI Codex, and takes responsibility for the findings. Codex agents designed and ran the analyses and drafted the manuscript. Claude reviewed earlier proposals. This working paper has not undergone peer review.
