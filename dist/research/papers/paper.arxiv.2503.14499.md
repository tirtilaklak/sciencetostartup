---
title: "Measuring AI Ability to Complete Long Software Tasks"
description: "Measuring AI Ability to Complete Long Software Tasks: The paper reports approximately eight attempts per agent/task pair and uses general agent scaffolds…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2503.14499/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2503.14499/"
last-updated: "2026-11-12"
---

# Measuring AI Ability to Complete Long Software Tasks

Approved evidence



paper.arxiv.2503.14499

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Complete pinned v4 primary manuscript read separately by three AI invocations; all approved claims bind exact actual author, source-verifier and adversarial source-content review digests. Composite HCAST/RE-Bench/SWAA input scopes, human-time versus agent duration, logistic weighting/uncertainty, historical trend and forecast/scaffold limits remain qualified. The original overbroad human-time-calibration hypothesis remains a candidate with its genuine original source-verifier REVISE and actual author/adversarial records; its separately reviewed corrected successor scopes the geometric mean rule to HCAST and preserves RE-Bench fixed eight-hour treatment. No original negative is overwritten, no fresh performance or reproduction claimed, and core eligibility remains unfrozen.

**Review depth**

full source

**Disposition**

included

**arxiv**

[2503.14499](https://arxiv.org/abs/2503.14499)

## Approved findings

Approved evidence · As of 12 Nov 2026

[Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14499/) · documents: The paper reports approximately eight attempts per agent/task pair and uses general agent scaffolds without task-specific prompting, except that SWAA uses a simple prompting scaffold.

Permanent record ID: [candidate.next8.metr.paper.agent-execution-conditions.v1](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.metr.paper.agent-execution-conditions.v1)

- The run count is approximate because some runs failed from internal infrastructure issues.
- Most listed models use modular-public; o1 uses triframe and o1-preview uses duet.
- GPT-2 receives imputed zero scores on HCAST and RE-Bench because its context length is incompatible with the scaffold.

Source records

- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/f/#source-next8.source.metr.paper.runs.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF223–262, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > 2.3 Results We measure 12 frontier (and 4 near-frontier) models released between 2019 and 2025;
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/1/#source-next8.source.metr.paper.scaffold.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF1194–1233, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > C.3 How models were run All models were run using agent scaffolds using the Anthropic
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.metr.paper.scaffold-table.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF1139–1153, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > Model Agent Claude 3.5 Sonnet (Old) modular-public Claude 3.5 Sonnet (New) modular-public Claude 3 Opus

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  4f48fc0b-8166-4c9a-b7c9-055b19efe080
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary04_actual_20261112T030910537707Z_809ba303

Approved evidence · As of 12 Nov 2026

[Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14499/) · documents: The authors state that task-completion horizons depend on the task distribution and on the human reference population’s skill and context.

Permanent record ID: [candidate.next8.metr.paper.domain-and-context-limits.v1](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.metr.paper.domain-and-context-limits.v1)

- The studied suites are automatically scored, usually static and low-context, and omit interaction with other autonomous agents.
- The paper expects measured horizons to differ across domains rather than describing one domain-independent capability.

Source records

- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.metr.paper.extreme-horizons.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF1514–1545, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > E.3 Interpreting time horizon Although time horizon is an intuitive measure of AI agent capability,
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/a/#source-next8.source.metr.paper.task-realism.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF896–930, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > B.2 Limitations of the task suite The tasks we use to benchmark AI capabilities are

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  4f48fc0b-8166-4c9a-b7c9-055b19efe080
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary04_actual_20261112T030910537707Z_809ba303

Approved evidence · As of 12 Nov 2026

[Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14499/) · documents: The paper extrapolates historical trends toward a one-month horizon defined as approximately 167 human working hours, while treating that result as conditional on continued trends and transfer to real-world software work.

Permanent record ID: [candidate.next8.metr.paper.extrapolation-scope.v2](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.metr.paper.extrapolation-scope.v2)

- Its resampling sensitivity plot excludes future trend changes and external-validity concerns, which the authors identify as the majority of forecast uncertainty.

Source records

- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.metr.paper.forecast-definition.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF398–418, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > 5 Extrapolation Extrapolating towards one-month-horizon AI To forecast when AI systems may be capable of
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.metr.paper.forecast-uncertainty.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF426–457, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > Figure 6: A sensitivity analysis of the extrapolated date at which frontier AI systems will
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.metr.paper.forecast-summary.v1) Locator: Pinned arxiv2503.14499v4 primary manuscript; complete 1-based Python str.splitlines LF471–493 inclusive. Summary explicitly conditions extrapolation on continued trend and real-world generalization and states167humanhours. Complete actual source read/critical visuals are pinned in frozen source observations.

  > 6 Discussion Summary In this paper, we proposed an intuitive, quantitative metric for AI capabilities:

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  4f48fc0b-8166-4c9a-b7c9-055b19efe080
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary04_actual_20261112T030910537707Z_809ba303

Approved evidence · As of 12 Nov 2026

[Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14499/) · evaluates: The reported 80%-success horizons are four to six times shorter than the 50%-success horizons, while the fitted doubling times are similar at 204 and 207 days respectively.

Permanent record ID: [candidate.next8.metr.paper.higher-reliability-horizons.v1](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.metr.paper.higher-reliability-horizons.v1)

- The paper cautions that measuring very high success levels such as 95% requires much larger, low-noise task datasets.

Source records

- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/1/#source-next8.source.metr.paper.higher-reliability.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF318–326, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > 3.2.1 Time horizons at 50% success rate vs 80% success rate To check whether our
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.metr.paper.extreme-horizons.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF1514–1545, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > E.3 Interpreting time horizon Although time horizon is an intuitive measure of AI agent capability,

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  4f48fc0b-8166-4c9a-b7c9-055b19efe080
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary04_actual_20261112T030910537707Z_809ba303

Approved evidence · As of 12 Nov 2026

[Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14499/) · evaluates: For the reported 2019–2025 model series, the paper estimates a 207-day doubling time with a 95% bootstrapped interval of 166–240 days, using 10,000 resamples over task groups, tasks and runs.

Permanent record ID: [candidate.next8.metr.paper.historical-trend-and-bootstrap.v1](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.metr.paper.historical-trend-and-bootstrap.v1)

- Uncertainty in individual model horizons is correlated because resampling easier or harder tasks affects multiple models together.
- For unavailable original GPT-3 and GPT-3.5 variants, the analysis assigns the earlier release dates to available substitute models described in the paper.

Source records

- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/e/#source-next8.source.metr.paper.trend-bootstrap.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF275–302, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > 3.2 Time horizon vs. release date In Figure 1, we plot the time horizons of

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  4f48fc0b-8166-4c9a-b7c9-055b19efe080
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary04_actual_20261112T030910537707Z_809ba303

Approved evidence · As of 12 Nov 2026

[Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14499/) · paper method: For HCAST, task durations are calculated using the geometric mean time of successful human baseline attempts, with manual estimates for tasks lacking successful baselines; RE-Bench instead receives a fixed eight-hour duration rating.

Permanent record ID: [candidate.next8.metr.paper.human-time-calibration.v2](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.paper.human-time-calibration.v2)

- The paper cautions that conditioning on success and incentives to give up early can bias task-time ratings, particularly for longer tasks.
- HCAST and RE-Bench use external contractors, whereas SWAA uses internal employees and a custom short-task timing interface.

Source records

- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.metr.paper.human-duration.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF935–958, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > C.1 Human baselines C.1.1 HCAST tasks We use existing baselines collected as part of HCAST.
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/6/#source-next8.source.metr.paper.human-selection.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF969–1011, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > C.1.3 SWAA baselines Unlike HCAST and RE-Bench, which were baselined by external contractors, SWAA is

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  02ae1caa-2ca5-4d46-af23-b4e73e9eec12
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:metr-human-time-scope-correction:2026-11-12T03:18:39.719880Z
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary04_scope_v2_3a90ca3960724daba9c1292e9485d889

Approved evidence · As of 12 Nov 2026

[Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14499/) · paper method: A separate internal-repository study uses five original issues and has maintainers grade submitted solutions manually, rather than requiring every issue to have an automatic checker.

Permanent record ID: [candidate.next8.metr.paper.internal-repository-validation.v1](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.paper.internal-repository-validation.v1)

- One issue is split into two work items, and a reported human comparison uses a slight task variant.
- The authors distinguish high-context repository maintainers from lower-context contract baseliners when interpreting human-time comparisons.

Source records

- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.metr.paper.internal-pr.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF1032–1064, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > C.2 Internal PR tasks Summary We ran GPT-4o, Claude 3.5 Sonnet (New), and o1 on
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.metr.paper.internal-pr-tables.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF1105–1133, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > Task ID GPT-4o Claude 3.5 Sonnet o1 Issue 1 0.35 (5) 0.45 (5) 0.875 (6)

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  4f48fc0b-8166-4c9a-b7c9-055b19efe080
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary04_actual_20261112T030910537707Z_809ba303

Approved evidence · As of 12 Nov 2026

[Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14499/) · human annotation: The authors label HCAST and RE-Bench tasks for the presence of 16 defined messiness factors and sum those labels into a score from zero to 16.

Permanent record ID: [candidate.next8.metr.paper.messiness-label-provenance.v1](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.paper.messiness-label-provenance.v1)

- The labels were collected from two internal contractors and one researcher.
- The source reports a mean of 3.2 factors and no task above eight, and warns that factors were selected partly because they were expected to be difficult for the models.

Source records

- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.metr.paper.messiness.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF1635–1660, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > F.2 Messiness factors Real-world intellectual labor often involves messy details that benchmarks usually don’t include,
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.metr.paper.messiness-limit.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF1892–1906, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > H.6 Messiness factors Messiness factor labels were collected from 2 internal contractors and one researcher.

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  4f48fc0b-8166-4c9a-b7c9-055b19efe080
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary04_actual_20261112T030910537707Z_809ba303

Approved evidence · As of 12 Nov 2026

[Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14499/) · access terms: The paper says supplementary material will provide code and data for some core figures, while the full codebase is infeasible to publicize and anonymize; code for additional figures may be provided on reviewer request.

Permanent record ID: [candidate.next8.metr.paper.research-code-sharing.v1](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.paper.research-code-sharing.v1)

Source records

- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.metr.paper.code-sharing.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF2086–2089, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > I Code Code and data to reproduce some of the core figures in this paper

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  4f48fc0b-8166-4c9a-b7c9-055b19efe080
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary04_actual_20261112T030910537707Z_809ba303

Approved evidence · As of 12 Nov 2026

[Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14499/) · paper method: The analysis binarizes task scores using task-specific human-performance thresholds: HCAST uses its target score and RE-Bench uses the average score of human runs lasting seven to nine hours.

Permanent record ID: [candidate.next8.metr.paper.success-thresholds.v1](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.metr.paper.success-thresholds.v1)

- RE-Bench tasks receive a fixed eight-hour time rating in this analysis.

Source records

- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.metr.paper.binary-score.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF241–273, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > 3.1 Computing time horizon To convert agent run data to task completion time horizon, we

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  4f48fc0b-8166-4c9a-b7c9-055b19efe080
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary04_actual_20261112T030910537707Z_809ba303

Approved evidence · As of 12 Nov 2026

[Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14499/) · documents: Section 2.1 describes a composite evaluation suite containing 97 selected HCAST tasks, seven RE-Bench environments and 66 Software Atomic Actions tasks.

Permanent record ID: [candidate.next8.metr.paper.task-composition.v1](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.metr.paper.task-composition.v1)

- The baselining section instead uses 169 as its task denominator; the component counts and that denominator are retained as differing source descriptions.

Source records

- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/3/#source-next8.source.metr.paper.task-mix.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF176–195, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > 2 Measuring AI agent performance on realistic tasks 2.1 Task suite / dataset Our tasks
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/7/#source-next8.source.metr.paper.baseline-overview.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF197–207, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > 2.2 Baselining In order to ground AI agent performance, we also measure the performance of

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  4f48fc0b-8166-4c9a-b7c9-055b19efe080
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary04_actual_20261112T030910537707Z_809ba303

Approved evidence · As of 12 Nov 2026

[Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14499/) · paper method: The method fits an agent-specific logistic model against log human task duration; the fitted horizon is the duration with predicted 50% success, and each task receives weight equal to the inverse square root of its task-group size.

Permanent record ID: [candidate.next8.metr.paper.time-horizon-model.v1](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.paper.time-horizon-model.v1)

- Human difficulty is supplied from baseline durations rather than learned jointly from agent responses, and the fitted slope varies by agent.

Source records

- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.metr.paper.logistic-fit.v1) Locator: Pinned primary manuscript arxiv2503.14499v4; complete 1-based Python str.splitlines LF1260–1287, inclusive. Entire span supports the statement and qualifications; excerpt is a short anchor. Critical original PDF figures/tables and equation actually viewed at recorded physical pages in source-first receipt.

  > simultaneously; in contrast, we define the question difficulty as the logarithm of human baseline time,

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  4f48fc0b-8166-4c9a-b7c9-055b19efe080
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary04_actual_20261112T030910537707Z_809ba303

## Connected evidence

- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/7/#source-next8.source.metr.paper.baseline-overview.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.metr.paper.binary-score.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.metr.paper.code-sharing.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.metr.paper.extreme-horizons.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.metr.paper.forecast-definition.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.metr.paper.forecast-summary.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.metr.paper.forecast-uncertainty.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/1/#source-next8.source.metr.paper.higher-reliability.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.metr.paper.human-duration.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/6/#source-next8.source.metr.paper.human-selection.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.metr.paper.internal-pr-tables.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.metr.paper.internal-pr.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.metr.paper.logistic-fit.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.metr.paper.messiness-limit.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.metr.paper.messiness.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/f/#source-next8.source.metr.paper.runs.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.metr.paper.scaffold-table.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/1/#source-next8.source.metr.paper.scaffold.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/3/#source-next8.source.metr.paper.task-mix.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/a/#source-next8.source.metr.paper.task-realism.v1)
- [Measuring AI Ability to Complete Long Software Tasks (arXiv v4)](https://sciencetostartup.com/research/data/sources/e/#source-next8.source.metr.paper.trend-bootstrap.v1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2503.14499&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2503.14499%2F&title=Measuring%20AI%20Ability%20to%20Complete%20Long%20Software%20Tasks#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2503.14499%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2503.14499%2F%20%C2%B7%20Measuring%20AI%20Ability%20to%20Complete%20Long%20Software%20Tasks) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
