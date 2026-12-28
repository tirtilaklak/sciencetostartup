---
title: "What a Mitigation Pass Tells Us About Diagnosis"
description: "How two hotel faults account for 39 of 63 joint passes in SREGym’s New group. Reproduce the bounds and decide when to resume a rollout."
canonical: "https://sciencetostartup.com/research/sre-incident-diagnosis/"
url: "https://sciencetostartup.com/research/sre-incident-diagnosis/"
last-updated: "2026-12-27"
---

# What a Mitigation Pass Tells Us About Diagnosis

SRE and incident diagnosis



[Musa Emin Ozdem](https://musaeminozdem.com/) · [ORCID](https://orcid.org/0009-0002-9130-9101) · 27 December 2026 · Working paper

[Read the paper (PDF)](https://sciencetostartup.com/research/sre-incident-diagnosis/paper.pdf)[Reproduce with v0.3.0](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0)[Dataset](https://huggingface.co/datasets/muse26/sregym-mitigation-bounds)[Try the rollout decision](https://sciencetostartup.com/research/sre-incident-diagnosis/demo/)

 [Zenodo · 10.5281/zenodo.25697234](https://doi.org/10.5281/zenodo.25697234) · Version 1.0 · This working paper has not been peer reviewed. Page 10 describes the use of AI.

## Abstract

SREGym evaluates how well site reliability engineering agents diagnose and mitigate failures. Of 1,348 attempts that passed mitigation, 370 failed diagnosis. The published tables identify the count for each problem group but leave its distribution across faults unresolved. We combine those counts with the number of joint passes per fault to derive sharp bounds. Among 13 new faults, two hotel application problems account for 39 of the 63 attempts that passed both checks. At most eight of the 72 mitigation passes with a failed diagnosis can fall on those two problems. The share among passing mitigations is therefore 0–17.0% on the pair and 72.7–75.0% on the remaining eleven. We selected the pair after inspecting the results. A separate audit of later trajectories shows why the order of submissions cannot establish when an agent changed the system or revised its explanation.

## Two hotel faults

One changes application images. The other changes database images. Both use the same injection method and the same type of mitigation check. Together they account for 39 of 63 passes on both stages among SREGym’s 13 new faults.

Two image faults**39 of 48**

Other eleven faults**24 of 264**

Fraction of attempts passing both checks. Each problem had three attempts in eight configurations. [Original figures](https://arxiv.org/pdf/2605.07161v4#page=24) · [All 78 pairs](https://github.com/tirtilaklak/sre-incident-diagnosis/blob/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/bounds/results/all_pairs.csv)

**Why at most eight other passes fit on the pair**

There are nine places left after 39 joint passes in 48 attempts. Two of those places belong to clean Stratus with Kimi. That configuration has just one mitigation-only outcome on the entire group. So at most eight of the group’s 72 mitigation-only outcomes can fit on the pair. At least 64 must have occurred on the other eleven problems.

The pair was selected after inspecting the published results. [Read the proof and limitations.](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/bounds/)

## How much would the grades have to change?

Suppose a second reviewer could change the diagnosis grades while keeping the mitigation grades fixed. It would take at least 27 changes among the 135 passing mitigations to close the gap between the two groups. That tells us how much the comparison depends on the labels. It cannot tell us how many grades were wrong.

[Check the calculation and read the source](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/manuscript)

## Which files reproduce the result?

Page 10 cites [27db2a0 for the original bounds](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/27db2a068aac2396a0875d8192720ce07300222a). The sensitivity program first appeared in c838fc8. The paper remains at version 1.0. Use [software v0.3.0 (06e3b0d)](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0) to check the results today.

[Software history and corrections](https://github.com/tirtilaklak/sre-incident-diagnosis/blob/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/VERSIONS.md)

## Which came first?

A [separate submission](https://github.com/SREGym/SREGym/issues/1298) records 255 attempts on 85 problems. Five passed mitigation after failing diagnosis. In two of those five the agent tried to change a workload before its first visible submission. Both concerned the same fault. The records do not establish whether either action succeeded.

[Inspect the timing](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/later/) · [Test the companion prototype](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/benchmark/)

## Should the rollout continue?

Checkout has recovered. The next twenty orders might bring the load to sixty requests a second, or to a hundred. The limit is eighty. Would you pay for an exact replay?

Launch records show the same order IDs repeated under both explanations. The IDs alone cannot distinguish queued work from new client retries. Check a reliable origin field, or isolate a fresh group and count attempts before deduplication.

[Make your decision in the simulation](https://sciencetostartup.com/research/sre-incident-diagnosis/demo/) · [The next twenty customers](https://musaeminozdem.com/writing/the-next-twenty-customers)

## Help test the explanation

Can you name one field available before the replay that would distinguish a one-time backlog from repeated client retries? Include when it becomes visible and how it would change your call. Please use synthetic examples.

[Share a counterexample on GitHub](https://github.com/tirtilaklak/sre-incident-diagnosis/issues/new)
