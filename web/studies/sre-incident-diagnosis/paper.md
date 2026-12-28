# What a Mitigation Pass Tells Us About Diagnosis

Musa Emin Ozdem · Sharp bounds from the published SREGym results · 27 December 2026

https://orcid.org/0009-0002-9130-9101

Working paper. This summary covers a secondary analysis of published results. See page 10 for AI use. Published on [Zenodo](https://doi.org/10.5281/zenodo.25697234), version 1.0. This working paper has not been peer reviewed. [Full paper](https://sciencetostartup.com/research/sre-incident-diagnosis/paper.pdf) · [Source and label sensitivity check](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/manuscript)

### Abstract

SREGym evaluates how well site reliability engineering agents diagnose and mitigate failures. Of 1,348 attempts that passed mitigation, 370 failed diagnosis. The published tables identify the count for each problem group but leave its distribution across faults unresolved. We combine those counts with the number of joint passes per fault to derive sharp bounds. Among 13 new faults, two hotel application problems account for 39 of the 63 attempts that passed both checks. At most eight of the 72 mitigation passes with a failed diagnosis can fall on those two problems. The share among passing mitigations is therefore 0–17.0% on the pair and 72.7–75.0% on the remaining eleven. We selected the pair after inspecting the results. A separate audit of later trajectories shows why the order of submissions cannot establish when an agent changed the system or revised its explanation.

### Where the 63 joint passes came from

Figure 1. Both checks passed on 39/48 attempts for the two hotel image faults and 24/264 attempts for the other eleven faults. The denominators include four agent and model combinations, two noise settings and three repetitions per problem. Source [1], Table 4 and Figures 7–8.

### Which question should an incident lead ask?

A passing grade describes what a particular check observed. An engineer deciding whether to resume a rollout needs a forecast under greater exposure. The distinction matters even when the reported mitigation and the initial diagnosis both pass.

Secondary analysis of public benchmark results. No new model trials or production interventions. The research files include executable bounds and two ways to read the published figures.

## What the public results determine

Clark and colleagues report three attempts per problem for each configuration [1]. Let D count passing diagnoses, M passing mitigations and J attempts passing both. The quantity of interest is R = M − J. It counts successful mitigation grades paired with an initial diagnosis that failed the rubric.

### From percentages to counts

For a rate printed as p percent and a denominator n, retain each integer k for which 100k/n rounds to p at one decimal place. Require J ≤ min(D, M) and D + M − J ≤ n. Under equal weighting and complete attempts, each of 32 published rows has a single solution. All 24 group-by-configuration joint totals match the figure cells.

| Group | Faults | Attempts | D | M | J | M − J | Share |
|---|---|---|---|---|---|---|---|
| Ported | 34 | 816 | 505 | 536 | 393 | 143 | 26.7% |
| Similar | 43 | 1,032 | 636 | 677 | 522 | 155 | 22.9% |
| New | 13 | 312 | 90 | 135 | 63 | 72 | 53.3% |
| All groups | 90 | 2,160 | 1,231 | 1,348 | 978 | 370 | 27.4% |

Table 1. Share = (M − J) / M. Figures pool eight configurations. Repeated attempts on the same problems are dependent. With only D and M, at least max(0, M − D) outcomes must fall in this cell. Summing the floor separately across all 24 strata gives 152.

### From counts to sharp bounds

A fault with j joint passes has 3 − j attempts left. In a given configuration and group, call the number of remaining attempts inside a subset A and the number outside B. If x of the R mitigation-only outcomes occurred inside, then

max(0, R − B) ≤ x ≤ min(R, A).

To reach the lower bound, place the R outcomes outside first. To reach the upper bound, place them inside first. The other slots always fit the D − J diagnosis-only outcomes because D + M − J ≤ n. All remaining attempts pass neither check. Adding endpoints across the disjoint strata preserves attainability.

These intervals describe missing allocation information in a fixed table. They are not confidence intervals for future attempts. A share is undefined when its denominator is zero.

## Two hotel faults account for 39 passes

One fault changes the images of eight application services. The other changes six database deployments. Both call the same image injector and use the same named mitigation check in release 1.0 [2]. The two faults were selected after inspecting the data. They are the highest-scoring pair among the 78 possible pairs in New. The runner-up accounts for 27 joint passes.

### How many mitigation passes lacked a passing diagnosis?

| Agent | Condition | Pair J | Pair M − J | Other J | Other M − J |
|---|---|---|---|---|---|
| Claude Code | clean | 6 | 0 | 5 | 18 |
| Claude Code | noisy | 5 | 0–1 | 14 | 10–11 |
| Stratus S | clean | 5 | 0–1 | 2 | 15–16 |
| Stratus S | noisy | 3 | 0–3 | 1 | 5–8 |
| Codex | clean | 6 | 0 | 0 | 10 |
| Codex | noisy | 5 | 0–1 | 2 | 3–4 |
| Stratus K | clean | 4 | 0–1 | 0 | 0–1 |
| Stratus K | noisy | 5 | 0–1 | 0 | 3–4 |
| Combined | both | 39 | 0–8 | 24 | 64–72 |

Table 2. S and K denote Stratus with Sonnet 4.6 and Kimi K2.5. Claude Code used Sonnet 4.6 and Codex used GPT-5.4. For clean Stratus K the eleven may have zero mitigation passes. If there is one, the initial diagnosis failed.

### Why the upper bound is eight

The two faults have 48 attempts. After 39 joint passes, nine slots remain. Clean Stratus K has two of those slots but only one mitigation-only outcome in the entire New group. That removes one possible placement. At most eight of the 72 outcomes fit on the pair. The other eleven must therefore contain at least 64.

On the eleven, 64/(64 + 24) = 72.7% and 72/(72 + 24) = 75.0%. On the pair the largest share is 8/(8 + 39) = 17.0%. Clean Codex gives an exact case. All six attempts on the two faults passed both stages. All ten other mitigation passes in New followed a failed diagnosis.

## A second look at the comparison

The direction changes when the problem mix changes. Among all 90 problems the share of mitigation passes with a failed diagnosis rises with injected noise. Among the 13 new problems it falls. This difference remains after setting the two image faults aside.

| Problems | Clean | With noise | Clean share | Noisy share |
|---|---|---|---|---|
| All 90 | 167 / 697 | 203 / 651 | 24.0% | 31.2% |
| Ported | 59 / 273 | 84 / 263 | 21.6% | 31.9% |
| Similar | 63 / 351 | 92 / 326 | 17.9% | 28.2% |
| New | 45 / 73 | 27 / 62 | 61.6% | 43.5% |
| Other eleven | 43–45 / 50–52 | 21–27 / 38–44 | 86.0–86.5% | 55.3–61.4% |

Table 3. Numerators count mitigation-only outcomes and denominators count passing mitigations. Endpoints move together. The last row is nested within New. Clean means without added noise.

### A contrary case

Claude Code accounts for 14 of the 17 noisy joint passes on the eleven. Its corresponding mitigation-only share is 41.7% to 44.0%. For clean Codex it is exactly 100%. The pooled rate is a poor forecast for a particular configuration. Dropping either noise condition or any one agent and model combination still leaves the same two problems first by joint count.

### What a passing check measured

In the historical image check, the grader compares each target’s first container image to the injected reference [2]. It does not evaluate a customer transaction. The [4 October retirement](https://github.com/SREGym/SREGym/pull/999) and [18 October change to the image check](https://github.com/SREGym/SREGym/pull/1107) were separate. The later snapshot contains both [3]. The exact checkout used on every historical run is unknown.

A diagnosis is a separate written submission. One expert scored the 100-report judge sample [1]. Agreement with that expert was 0.95 for the principal judge and 0.85 and 0.88 for two others. Those numbers do not identify subgroup error rates. The reported pass labels remain fixed throughout this analysis.

One published conditional rate differs from the reconstruction. In Table 5, clean Claude Code has 0.836 for mitigation given diagnosis. Table 3 implies 164/196, or 0.837 rounded. The discrepancy is unresolved. The subset bounds use Table 4 and the figures.

## What if some diagnosis grades were wrong?

Let X be the number of mitigation-only attempts on the two images. Hold the mitigation labels and group membership fixed. The pair’s share is X/(39+X), compared with (72−X)/(96−X) elsewhere. A diagnosis change on the pair has more effect because its denominator is smaller. To bring the first share up to the second, the minimum changes for X from 0 through 8 are respectively 30, 29, 29, 29, 28, 28, 27, 27 and 27. This is a sensitivity calculation. It does not estimate the number of grading errors.

## A decision after recovery

In a hypothetical checkout, background demand is 40 requests per second against a limit of 80. Twenty more orders can add 20 requests if a backlog has cleared or 60 if the client sends two retries per order. Launch records show the same order IDs repeated under both explanations. The IDs alone cannot distinguish queued work from new client retries. Check a reliable origin field, or isolate a fresh group and count attempts before deduplication. Hold if the forecast exceeds capacity or if one order creates more than one purchase. A real rollout also needs room for variation in demand.

## What to preserve on the next run

A separate public submission provides a check on timing [4]. Its 85 problems, agent and task variants differ from the original study. Each of its 255 result rows joins to a trajectory. Of 240 rows with both grades present, 228 pass both, seven pass diagnosis alone and five pass mitigation alone. Fifteen lack a mitigation grade. Three of those also lack a diagnosis grade.

### Submission order can hide earlier work

Two of the five mitigation-only trajectories contain attempted workload changes before the first visible diagnosis submission. Both are repetitions of the same retry-storm problem. Two others launch temporary diagnostic pods. Attempts in a tool log cannot establish successful changes. The five mitigation submissions supply no substantive second account. These traces cannot explain the original 370 cases.

[Inspect the timing evidence](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/later/). To [test the companion prototype](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/benchmark/), keep the first report and the complete action history. Record the first and last mutations, the optional revised account, the verified state and a forecast before increasing exposure. The last mutation must precede the revised account, if provided, and the forecast. If the action history is incomplete, mark it unverified and withhold both the revised-account and forecast scores.

The prediction matters because restored service may depend on limited demand. In the Google Home incident, reports subsided after quota increases and later returned as rollout expanded [5].

### Limits and reproducibility

The estimates describe published results. The subgroup was selected after observation. No allocation reveals hidden reasoning, proves a fault remained or prices a production decision. The accompanying controlled exercise assigns explicit costs to a check. Its expected losses are synthetic. The proposed agent comparison remains unrun.

AI disclosure. ChatGPT and Claude reviewed the initial proposal. Codex and parallel AI reviewers extracted data, developed the bounds, inspected code and traces, wrote tests and prepared this draft. Musa Emin Ozdem reviewed the paper, analysis and supporting materials before publication on Zenodo. The two extraction paths share the same original evidence.

### Sources and replication

[1 Clark et al. SREGym, v4. Tables 2–5, 12 and Figures 7–8.](https://arxiv.org/pdf/2605.07161v4)

[2 SREGym 1.0. Historical image mitigation check, lines 13–34.](https://github.com/SREGym/SREGym/blob/8e993d4020eb611d13e1e1f254bb837714792316/sregym/conductor/oracles/incorrect_image_mitigation.py#L13-L34)

[3 SREGym. Later image mitigation check, revision de01eed.](https://github.com/SREGym/SREGym/blob/de01eed56e5d1bd5dcc65445f971f1ba9c8e0c97/sregym/conductor/oracles/incorrect_image_mitigation.py)

[4 MeldHQ. Public 85-problem submission and trajectories, issue 1298.](https://github.com/SREGym/SREGym/issues/1298)

[5 Google. The Site Reliability Workbook, Incident Response.](https://sre.google/workbook/incident-response/)

[Replication files and tests for software v0.3.0](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0)

### Version and replication

ScienceToStartup published this working paper by Musa Emin Ozdem. [Zenodo archives version 1.0](https://doi.org/10.5281/zenodo.25697234). Page 10 cites [27db2a0 for the original bounds](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/27db2a068aac2396a0875d8192720ce07300222a). The sensitivity program first appeared in c838fc8. The paper remains at version 1.0. The current tools are [software v0.3.0 (06e3b0d)](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0). [Check the software history](https://github.com/tirtilaklak/sre-incident-diagnosis/blob/06e3b0d9ce57fed551535dd7cdca1867de5f24d0/VERSIONS.md).

Can you distinguish the two causes before the replay? [Send a counterexample](https://github.com/tirtilaklak/sre-incident-diagnosis/issues/new) with the field, when it becomes available and how it changes your decision. Use synthetic or redacted evidence.
