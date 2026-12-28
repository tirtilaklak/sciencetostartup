---
title: "Who gets another 30 attempts?"
description: "Nine proposed edits stopped early in RSIBench. Test how a different choice of comparison attempt can change which edits get a full evaluation."
canonical: "https://sciencetostartup.com/research/recursive-self-improvement/demo/"
url: "https://sciencetostartup.com/research/recursive-self-improvement/demo/"
last-updated: "2026-12-28"
---

# Who gets another 30 attempts?

RSIBench · Interactive example



Two proposals pass 11 tasks out of 15. You have enough time to finish one. Which would you choose to test whether the stopping rule overlooked a winner?

This scorecard is fictional. The rule comes from [RSIBench](https://arxiv.org/pdf/2612.41450v1#page=19). Each row groups tasks with identical results.

## Count the losses

A loss is a pass by the incumbent paired with a failure by the challenger. In this example, every task has a valid result. The test stops only at three or more paired losses.

The published rule uses column 1. Compare the losses against columns 2 and 3 to see how much that choice matters.

| Tasks | I · 1 | I · 2 | I · 3 | A | B |
| --- | --- | --- | --- | --- | --- |
| 1–4 | Pass | Fail | Fail | Fail | Pass |
| 5 | Pass | Pass | Fail | Pass | Pass |
| 6–9 | Pass | Pass | Pass | Pass | Fail |
| 10–15 | Pass | Pass | Pass | Pass | Pass |

Each task in a group counts separately.

A loses four comparisons against column 1 and none against columns 2 or 3. B loses four against every column. Both stop under the official rule.

## Spend the budget

Choose a follow-up to investigate column choice.

You can spend 30 attempts outside the official search. The original decisions stay on record.

To test whether the choice of column hid a winner, finish A. Its decision changes when you switch columns. A could still fail the full test.

**What would prove a missed win?**

Both proposals began with 11 successes. To beat 36 they each need at least 26 more. They must also improve at least two tasks, and every task the incumbent passed three times must get at least two passes.

One full win after an early stop demonstrates a missed win under those outcomes. Estimating the rate calls for a representative sample of stopped proposals, with follow-up results kept out of later edits.

## Try a different assumption

In the study, nine proposals stopped early. With all 15 tasks counted, finishing the nine would add 270 attempts.

Assumed chance of a pass on each independent try **80%** Assume each try succeeds independently with probability 80%. The expected number of full-test wins across nine proposals is 0.257 to 0.898.

Imagine repeating the nine follow-ups 100 times. If 50 proposals won in total, that would average half a win per set of nine. The range covers task patterns that fit the published scores. The study did not measure the chance on the slider. If failures tend to repeat on the same task, the range can change.

[Read the study and check the calculations](https://sciencetostartup.com/research/recursive-self-improvement/) · [Working paper 1.1 on Zenodo](https://doi.org/10.5281/zenodo.25708582)
