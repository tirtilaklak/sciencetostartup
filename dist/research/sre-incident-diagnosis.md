---
title: "What a Mitigation Pass Tells Us About Diagnosis"
description: "How two hotel faults account for 39 of 63 joint passes in SREGym’s New group. Reproduce the bounds and decide when to resume a rollout."
canonical: "https://sciencetostartup.com/research/sre-incident-diagnosis/"
url: "https://sciencetostartup.com/research/sre-incident-diagnosis/"
last-updated: "2026-12-27"
---

# What a Mitigation Pass Tells Us About Diagnosis

SRE and incident diagnosis



[Musa Emin Ozdem](https://musaeminozdem.com/) · [ORCID](https://orcid.org/0009-0002-9130-9101) · 27 December 2026 · Working draft

[Read the draft (PDF)](https://sciencetostartup.com/research/sre-incident-diagnosis/paper.pdf)[Reproduce it](https://github.com/tirtilaklak/sre-incident-diagnosis)[Dataset](https://huggingface.co/datasets/muse26/sregym-mitigation-bounds)[Try the rollout decision](https://sciencetostartup.com/research/sre-incident-diagnosis/demo/)

 AI-assisted secondary analysis. Author review is pending. No peer review or new agent trials.

## Abstract

An SRE agent can pass a mitigation check after its initial diagnosis fails. How often does that result depend on which faults we test? This analysis combines the published SREGym tables and two heatmaps to bound the distribution of those outcomes. Among 13 new faults, two hotel application problems account for 39 of 63 attempts that passed both stages. Across the other eleven, 64 to 72 mitigation passes followed a failed initial diagnosis. That gives a share of 72.7% to 75.0%, compared with 0% to 17.0% on the pair. Both endpoints can occur under the published counts. The split is exploratory. The data do not reveal whether agents revised their explanations or whether the service would tolerate more traffic.

## Two hotel faults

One changes application images. The other changes database images. Both use the same injection method and the same type of mitigation check. Together they account for 39 of 63 passes on both stages among SREGym’s 13 new faults.

Two image faults**39 of 48**

Other eleven faults**24 of 264**

Fraction of attempts passing both checks. Each problem had three attempts in eight configurations. [Original figures](https://arxiv.org/pdf/2605.07161v4#page=24) · [All 78 pairs](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/27db2a068aac2396a0875d8192720ce07300222a/bounds/results/all_pairs.csv)

**Why at most eight other passes fit on the pair**

There are nine places left after 39 joint passes in 48 attempts. Two of those places belong to clean Stratus with Kimi. That configuration has just one mitigation-only outcome on the entire group. So at most eight of the group’s 72 mitigation-only outcomes can fit on the pair. At least 64 must have occurred on the other eleven problems.

The pair was selected after inspecting the published results. [Read the proof and limitations.](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/27db2a068aac2396a0875d8192720ce07300222a/bounds/)

## Which came first?

A [separate submission](https://github.com/SREGym/SREGym/issues/1298) records 255 attempts on 85 problems. Five passed mitigation after failing diagnosis. In two of those five the agent tried to change a workload before its first visible submission. Both concerned the same fault. The records do not establish whether either action succeeded.

[Inspect the timing](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/27db2a068aac2396a0875d8192720ce07300222a/later/) · [Test the companion record](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/27db2a068aac2396a0875d8192720ce07300222a/benchmark/)

## Should the rollout continue?

Checkout has recovered. The next twenty orders might bring the load to sixty requests a second, or to a hundred. The limit is eighty. Would you wait one minute for an exact replay? What if it took five?

[Make your decision in the simulation](https://sciencetostartup.com/research/sre-incident-diagnosis/demo/)

## Help test the explanation

Can you name one field available before the replay that would distinguish a one-time backlog from repeated client retries? Include when it becomes visible and how it would change your call. Please use synthetic examples.

[Share a counterexample on GitHub](https://github.com/tirtilaklak/sre-incident-diagnosis/issues)
