# What the First Attempt Decides in RSIBench

Musa Emin Ozdem · ScienceToStartup · 28 December 2026 · Working paper 1.1 · [ORCID](https://orcid.org/0009-0002-9130-9101)

In a 30-round study of recursive self-improvement, RSIBench stopped nine proposals after one attempt per task. Would any have continued if the controller had used another of the incumbent's three saved attempts? We hold the proposals and the incumbent fixed after round four. We assume 15 common tasks, complete binary results for all scheduled attempts and a screen that stops exactly when it counts at least three paired losses against the first incumbent attempt. Under these conditions the published summaries allow either alternative column to reopen anywhere from zero to nine evaluations. Across both alternatives the sharp maximum is 17 of 18 comparisons, even with all 17 completed decisions unchanged. Finishing the nine proposals would require 270 additional scheduled attempts. If the remaining attempts within each proposal succeed independently with probability 0.80, the expected number of full-rule wins lies between 0.257 and 0.898. Dependence between attempts can change that conclusion. Paired task records would settle which proposals could reopen. Only follow-up outcomes could establish a missed win.

Hold the proposals and incumbent fixed after round four. The bound of 17 requires valid pass or fail results for every scheduled try on the same 15 tasks. The screen must stop a proposal exactly when at least three tasks pass for the incumbent and fail for the proposal. Table 13 gives neither the valid task lists nor the exact controller revision. Deferred tasks could change the counts.

Of the 5,673 rows, 30 describe published rounds. The rest are calculations or examples. In the sensitivity table 69 positive values round to zero at 12 decimal places. Use the integer coefficients for very small values. [Data dictionary](https://huggingface.co/datasets/muse26/rsibench-first-attempt/blob/b281bd9bd1c6438199a8569d80795796575454a5/README.md)

Version 1.1 clarifies which comparisons the scores support and what changes if attempts depend on one another. All five tables are unchanged. [Archived version 1.0](https://doi.org/10.5281/zenodo.25705642)

Musa Emin Ozdem checked the scorecards and selected a targeted follow-up. OpenAI Codex and parallel agents assisted with analysis, coding, testing and drafting. This working paper reports no new trials and has not been peer reviewed.

[Abstract](https://sciencetostartup.com/research/recursive-self-improvement/) · [Paper](https://sciencetostartup.com/research/recursive-self-improvement/paper.pdf) · [Zenodo](https://doi.org/10.5281/zenodo.25708582) · [Scorecards](https://sciencetostartup.com/research/recursive-self-improvement/demo/) · [Code](https://github.com/tirtilaklak/rsibench-first-attempt/tree/v1.1.0) · [Data](https://huggingface.co/datasets/muse26/rsibench-first-attempt) · [BibTeX](https://sciencetostartup.com/research/recursive-self-improvement/citation.bib)

[Read the story behind the two scores](https://musaeminozdem.com/writing/the-first-column)

Can you reproduce the decision in a second search? Report a match or a discrepancy. Include the controller revision, the ordered attempt IDs, anonymous task keys and validity masks, both denominators, any deferred or reused results and the loss count for each column. Keep raw logs and protected task content private.

[Example record](https://github.com/tirtilaklak/rsibench-first-attempt/blob/v1.1.0/examples/decision-v1.json) · [Report a replication](https://github.com/tirtilaklak/rsibench-first-attempt/issues/new?template=decision.yml)
