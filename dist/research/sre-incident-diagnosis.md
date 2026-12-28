---
title: "What a Mitigation Pass Tells Us About Diagnosis"
description: "Which SREGym faults account for the gap between mitigation and diagnosis? Check all 78 fault pairs and compare two later submissions."
canonical: "https://sciencetostartup.com/research/sre-incident-diagnosis/"
url: "https://sciencetostartup.com/research/sre-incident-diagnosis/"
last-updated: "2026-12-27"
---

# What a Mitigation Pass Tells Us About Diagnosis

SRE and incident diagnosis



[Musa Emin Ozdem](https://musaeminozdem.com/) · [ORCID](https://orcid.org/0009-0002-9130-9101) · 27 December 2026 · Working paper

[Read the paper (PDF)](https://sciencetostartup.com/research/sre-incident-diagnosis/paper.pdf)[Reproduce with v0.3.0](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0)[Dataset](https://huggingface.co/datasets/muse26/sregym-mitigation-bounds)[Try the rollout decision](https://sciencetostartup.com/research/sre-incident-diagnosis/demo/)

 [Zenodo · 10.5281/zenodo.25703136](https://doi.org/10.5281/zenodo.25703136) · Version 1.1 · This working paper has not been peer reviewed. Page 12 describes the use of AI.

## Abstract

Site reliability engineering agents passed the SREGym mitigation check in 1,348 attempts. In 370 of those attempts the initial diagnosis failed. How many of those outcomes could fall on particular faults? We combine published totals with joint passes per fault to derive sharp bounds. Among 13 new faults, two hotel problems selected after inspection account for 39 of the 63 joint passes. At most eight of the 72 passing mitigations with a failed diagnosis can fall on the pair. The share among passing mitigations is 0-17.0% on the pair and 72.7-75.0% on the other eleven. Keeping eight configurations separate raises the minimum gap from 53.66 to 55.71 percentage points. Across all 78 pairs, it raises the number with a guaranteed positive gap from eight to fifteen. On the same eleven identifiers, a later submission records three failed diagnoses among 18 passing mitigations. A separate leaderboard entry implies an upper bound of 9.1% under its reported roster and rounding. The systems, versions and grading procedures can differ. These comparisons cannot establish the cause of the difference.

## Two hotel faults

One changes application images. The other changes database images. Both use the same injection method and the same type of mitigation check. Together they account for 39 of 63 passes on both stages among SREGym’s 13 new faults.

Two image faults**39 of 48**

Other eleven faults**24 of 264**

Fraction of attempts passing both checks. Each problem had three attempts in eight configurations. [Original figures](https://arxiv.org/pdf/2605.07161v4#page=24) · [All 78 pairs](https://github.com/tirtilaklak/sre-incident-diagnosis/blob/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/bounds/results/all_pairs.csv)

**Why at most eight other passes fit on the pair**

There are nine places left after 39 joint passes in 48 attempts. Two of those places belong to clean Stratus with Kimi. That configuration has just one mitigation-only outcome on the entire group. So at most eight of the group’s 72 mitigation-only outcomes can fit on the pair. At least 64 must have occurred on the other eleven problems.

The pair was selected after inspecting the published results. [Read the proof and limitations.](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/bounds/)

## What changes when we keep the configurations separate?

Most of the difference was already visible in the pooled counts. Among passing mitigations, the share with a failed diagnosis was at least 53.66 percentage points higher on the other eleven faults than on the hotel pair. Keeping the eight configurations separate raises that minimum to 55.71 points. The gain is 2.04 points before rounding.

Across all 78 pairs, the number with a guaranteed gap in that direction rises from eight to fifteen. Each of the seven additional pairs contains one of the same two hotel faults.

[Compare all 78 pairs](https://github.com/tirtilaklak/sre-incident-diagnosis/blob/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/bounds/results/pair_sensitivity.csv)

## What happened on the same eleven faults in later runs?

We looked for the same eleven identifiers in later runs. In the original study without added noise, the share of passing mitigations with a failed diagnosis was between 43/50 and 45/52. [MeldHQ recorded 3/18](https://github.com/tirtilaklak/sre-incident-diagnosis/blob/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/later/shared.csv). Nine attempts lacked mitigation grades. All possible completions put the share between 3/25 and 8/23.

For [Radar](https://github.com/SREGym/SREGym-website/blob/3e1bc26527af5c67a0fc23f74931336043c55b05/lib/leaderboard-data.ts#L63-L81), the upper bound is 2/22, assuming the reported roster and rounding. The actual share is unknown. The systems, software versions and graders can differ. These comparisons leave the reason for the change open.

## How much would the grades have to change?

Suppose a second reviewer could change the diagnosis grades while keeping the mitigation grades fixed. It would take at least 27 changes among the 135 passing mitigations to close the gap between the two groups. That tells us how much the comparison depends on the labels. It cannot tell us how many grades were wrong.

[Check the label calculation](https://github.com/tirtilaklak/sre-incident-diagnosis/blob/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/manuscript/check-labels.py)

## Which files reproduce the result?

Page 10 of [version 1.0](https://doi.org/10.5281/zenodo.25697234) cites [27db2a0 for the original bounds](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/27db2a068aac2396a0875d8192720ce07300222a). The sensitivity program first appeared in c838fc8. [The source for version 1.1](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/e055cb71d6687d36f217a51bb6e6f3ba757d2466/manuscript/v1.1/) includes the comparison with later runs. Use [software v0.3.0 (06e3b0d)](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0) to check the results today.

[Software history and corrections](https://github.com/tirtilaklak/sre-incident-diagnosis/blob/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/VERSIONS.md) · [All paper versions](https://doi.org/10.5281/zenodo.25697233)

## Which came first?

The full [MeldHQ submission](https://github.com/SREGym/SREGym/issues/1298) records 255 attempts on 85 problems. Five passed mitigation after failing diagnosis. In two of those five the agent tried to change a workload before its first visible submission. Both concerned the same fault. The records do not establish whether either action succeeded.

[Inspect the timing](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/later/) · [Test the companion prototype](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/benchmark/)

## Should the rollout continue?

In this fictional exercise, checkout has recovered. The next twenty orders might bring the load to sixty requests a second, or to a hundred. The limit is eighty. Would you pay for an exact replay?

Launch records show the same order IDs repeated under both explanations. The IDs alone cannot distinguish queued work from new client retries. Check a reliable origin field, or isolate a fresh group and count attempts before deduplication.

[Make your decision in the simulation](https://sciencetostartup.com/research/sre-incident-diagnosis/demo/) · [The next twenty customers](https://musaeminozdem.com/writing/the-next-twenty-customers)

## Help test the explanation

Can you name one field available before the replay that would distinguish a one-time backlog from repeated client retries? Include when it becomes visible and how it would change your call. Please use synthetic examples.

[Share a counterexample on GitHub](https://github.com/tirtilaklak/sre-incident-diagnosis/issues/new)
