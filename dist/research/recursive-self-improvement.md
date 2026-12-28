---
title: "What the First Attempt Decides in RSIBench"
description: "Two proposals scored 73.33% in RSIBench. One stopped early. See why a different saved attempt can change the decision and what it takes to prove a missed win."
canonical: "https://sciencetostartup.com/research/recursive-self-improvement/"
url: "https://sciencetostartup.com/research/recursive-self-improvement/"
last-updated: "2026-12-28"
---

# What the First Attempt Decides in RSIBench

Recursive self-improvement



[Musa Emin Ozdem](https://musaeminozdem.com/) · [ORCID](https://orcid.org/0009-0002-9130-9101) · 28 December 2026 · Working paper 1.1

Round nine and round thirty both scored 73.33%. With all tasks counted, that means 11 passes in 15 attempts and 33 in 45. Which one still had a chance?

[Read the paper (PDF)](https://sciencetostartup.com/research/recursive-self-improvement/paper.pdf)[Try the scorecard](https://sciencetostartup.com/research/recursive-self-improvement/demo/)[Read the story behind the two scores](https://musaeminozdem.com/writing/the-first-column)[Code and tests](https://github.com/tirtilaklak/rsibench-first-attempt/tree/v1.1.0)[Dataset](https://huggingface.co/datasets/muse26/rsibench-first-attempt)[Zenodo](https://doi.org/10.5281/zenodo.25708582)[BibTeX](https://sciencetostartup.com/research/recursive-self-improvement/citation.bib)

## Abstract

In a 30-round study of recursive self-improvement, RSIBench stopped nine proposals after one attempt per task. Would any have continued if the controller had used another of the incumbent's three saved attempts? We hold the proposals and the incumbent fixed after round four. We assume 15 common tasks, complete binary results for all scheduled attempts and a screen that stops exactly when it counts at least three paired losses against the first incumbent attempt. Under these conditions the published summaries allow either alternative column to reopen anywhere from zero to nine evaluations. Across both alternatives the sharp maximum is 17 of 18 comparisons, even with all 17 completed decisions unchanged. Finishing the nine proposals would require 270 additional scheduled attempts. If the remaining attempts within each proposal succeed independently with probability 0.80, the expected number of full-rule wins lies between 0.257 and 0.898. Dependence between attempts can change that conclusion. Paired task records would settle which proposals could reopen. Only follow-up outcomes could establish a missed win.

This working paper reanalyzes the published scores. It reports no new model trials.

## Why 17 is the limit

Of the 26 proposals after round four, 17 got a full test. None beat the version already in use. Nine stopped early. Comparing those nine against each of the other two saved attempts gives 18 decisions to check.

Hold the proposals and incumbent fixed after round four. The bound of 17 requires valid pass or fail results for every scheduled try on the same 15 tasks. The screen must stop a proposal exactly when at least three tasks pass for the incumbent and fail for the proposal. Table 13 gives neither the valid task lists nor the exact controller revision. Deferred tasks could change the counts.

At most 17 of 18 alternative comparisons could reopen. Each square is one comparison in a constructed example. The dashed square stays closed.

With all 15 tasks scored, round 29 missed seven. To reopen, the incumbent would need to have missed at least five of those same tasks in the comparison column. Doing that twice would take ten misses. It had only nine across all three columns.

Changing the comparison could buy a proposal another 30 attempts. If it still failed the full test, the early stop saved work.

[Compare two proposals with 11 passes each](https://sciencetostartup.com/research/recursive-self-improvement/demo/)

## Check the evidence

Start with [Zhang et al., Table 13](https://arxiv.org/pdf/2612.41450v1#page=27) and the [screening rule](https://arxiv.org/pdf/2612.41450v1#page=19). The [replication code](https://github.com/tirtilaklak/rsibench-first-attempt/tree/v1.1.0) checks 30 rounds and enumerates the 109 possible profiles of the incumbent. Two counting methods agree on all 4,979 placements.

Of the 5,673 rows, 30 describe published rounds. The rest are calculations or examples. In the sensitivity table 69 positive values round to zero at 12 decimal places. Use the integer coefficients for very small values. See the [data dictionary](https://huggingface.co/datasets/muse26/rsibench-first-attempt/blob/b281bd9bd1c6438199a8569d80795796575454a5/README.md).

The [public controller](https://github.com/AgentExams/RSIBench/blob/f4801adeb15c1274b773211faae27c38a45e24ce/rsibench/pi_source/performance_gate.py#L415-L445) counts paired losses at the first screen. Its written feedback also mentions a mean score. A [proposed correction](https://github.com/AgentExams/RSIBench/pull/6) changes the explanation and leaves the scoring rule intact.

Version 1.1 clarifies which comparisons the scores support and what changes if attempts depend on one another. All five tables are unchanged. [Archived version 1.0](https://doi.org/10.5281/zenodo.25705642).

Musa Emin Ozdem checked the scorecards and chose a targeted follow-up. ChatGPT and Claude critiqued the initial plan. OpenAI Codex and parallel agents performed the extraction, derivation, programming, testing and drafting. This working paper has not been peer reviewed.

## Replicate the test

Can you reproduce the decision in a second search? Report a match or a discrepancy. Include the controller revision, the ordered attempt IDs, anonymous task keys and validity masks, both denominators, any deferred or reused results and the loss count for each column. Keep raw logs and protected task content private.

[See an example record](https://github.com/tirtilaklak/rsibench-first-attempt/blob/v1.1.0/examples/decision-v1.json) · [Report a replication on GitHub](https://github.com/tirtilaklak/rsibench-first-attempt/issues/new?template=decision.yml)

## Related studies

[When the Pass Count Holds](https://sciencetostartup.com/research/when-the-pass-count-holds/) follows individual tests through a coding project. [What a Mitigation Pass Tells Us About Diagnosis](https://sciencetostartup.com/research/sre-incident-diagnosis/) examines whether a repair and its explanation pass together.
