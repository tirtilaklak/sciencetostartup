---
title: "The AI Productivity Index (APEX)"
description: "The AI Productivity Index (APEX): APEX-v1.0 grades each rubric criterion with three judges: o3 with thinking Low, Gemini 2.5 Pro with thinking Off…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2509.25721/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2509.25721/"
last-updated: "2026-11-12"
---

# The AI Productivity Index (APEX)

Approved evidence



paper.arxiv.2509.25721

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

The original APEX-v1.0 primary paper and the independently pinned creator APEX-v1-extended card describe one explicitly versioned APEX task/evaluation lineage. Three separate AI source-content review invocations bind each approved assertion at its exact scientific digest. Original hidden/public partitions, model/response/grader conditions, later extended protocol, source denominators and incompatible-looking use/license statements stay qualified. This is the retained finite-inventory APEX-1 target, newly admitted to this graph; it is distinct from the already recorded APEX-Agents and APEX Accounting families. No replicated results, current supplier performance assessment, source-document rights clearance, family duplication or finalized core eligibility is asserted.

**Review depth**

full source

**Disposition**

included

**arxiv**

[2509.25721](https://arxiv.org/abs/2509.25721)

## Approved findings

Approved evidence · As of 12 Nov 2026

[The AI Productivity Index (APEX)](https://sciencetostartup.com/research/papers/paper.arxiv.2509.25721/) · paper method: APEX-v1.0 grades each rubric criterion with three judges: o3 with thinking Low, Gemini 2.5 Pro with thinking Off, and Sonnet 4 with thinking Off. It uses a two-of-three or unanimous majority for each binary criterion grade.

Permanent record ID: [candidate.next8.apex.paper.criterion-majority-judge.v3](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.apex.paper.criterion-majority-judge.v3)

- A response score is the percentage of rubric criteria passed.
- Appendix B sets temperature 0.01 for Gemini 2.5 Pro and Sonnet 4, leaves o3 temperature unset, and prompts for a binary result plus a concise explanation grounded in the response and criterion.

Source records

- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.apex.three-judge-method.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF278-333, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF page6/Figure5 actually viewed.

  > for each response is the percentage of criteria in the rubric that it passes. For
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.apex.source-parsing-and-judge-prompt.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF1010-1065, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF page18 actually viewed; AppendixB prompt order reconstructed from columns, including binary JSONresult and shortreason.

  > Frank F. Xu, Yufan Song, Boxuan Li, Yuxuan Tang, Kri- 2. Determine if the response

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  1d1d4e57-a065-464d-84ea-271cca464138
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary05_actual_20261112T033422383202Z_d947e1df

Approved evidence · As of 12 Nov 2026

[The AI Productivity Index (APEX)](https://sciencetostartup.com/research/papers/paper.arxiv.2509.25721/) · documents: The APEX-v1.0 paper compares its model scores with publicly reported HLE, MMLU Pro, MMMU Val and GPQA scores and reports a mean cross-benchmark correlation of 0.79.

Permanent record ID: [candidate.next8.apex.paper.cross-benchmark-comparability.v3](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.apex.paper.cross-benchmark-comparability.v3)

- Only 12 of 23 models have HLE scores, 12 have MMLU Pro scores, 13 have MMMU Val scores and 22 have GPQA scores; the authors state that missing scores limit robustness.
- This is the paper authors' comparison of available reported benchmark scores, not a new execution of those benchmarks.

Source records

- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/7/#source-next8.source.apex.cross-benchmark-comparison.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF523-545, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > 5.6 How does APEX-v1.0 compare with other benchmarks? 6.2 Management consulting The primary benefit of

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  1d1d4e57-a065-464d-84ea-271cca464138
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary05_actual_20261112T033422383202Z_d947e1df

Approved evidence · As of 12 Nov 2026

[The AI Productivity Index (APEX)](https://sciencetostartup.com/research/papers/paper.arxiv.2509.25721/) · paper method: The captured APEX-v1.0 paper parses evidence PDFs and CSVs with Reducto and appends the parsed material to each task prompt, using one parsing strategy across models and avoiding the closed models' native file-handling APIs.

Permanent record ID: [candidate.next8.apex.paper.document-input-and-access.v3](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.apex.paper.document-input-and-access.v3)

- The authors argue that models must receive the complete evidence documents for a fair APEX-v1.0 comparison; this is an in-context evaluation, not an evaluated document-retrieval workflow.
- The experiment accessed 13 closed-source models through their APIs and ten open-source models through providers; those model-access channels are distinct from the expert-authored benchmark data.

Source records

- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.apex.source-parsing-and-judge-prompt.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF1010-1065, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF page18 actually viewed; AppendixB prompt order reconstructed from columns, including binary JSONresult and shortreason.

  > Frank F. Xu, Yufan Song, Boxuan Li, Yuxuan Tang, Kri- 2. Determine if the response
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/0/#source-next8.source.apex.measurement-and-negative-criteria.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF571-611, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > whether regulations are lawful. There was also lit- 7 Limitations tle coverage of specialty areas,
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/3/#source-next8.source.apex.models-and-three-runs.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF196-274, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF pages4-5/Table2 actually viewed; all relevant two-column sentences complete in declared span.

  > sufficiently challenging. Experts start as contribu- 3 Experimental setup tors and, only if they perform

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  1d1d4e57-a065-464d-84ea-271cca464138
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary05_actual_20261112T033422383202Z_d947e1df

Approved evidence · As of 12 Nov 2026

[The AI Productivity Index (APEX)](https://sciencetostartup.com/research/papers/paper.arxiv.2509.25721/) · documents: The APEX-v1.0 paper explicitly cautions that rubric scores need not track real-world value linearly: a response scoring 60% might be effectively useless when value is stage-gated.

Permanent record ID: [candidate.next8.apex.paper.economic-value-interpretation.v3](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.apex.paper.economic-value-interpretation.v3)

- The authors describe value as dependent on product and use context and leave cost and latency assessment to future work.
- The hidden heldout design reduces contamination risk but cannot fully eliminate it, especially after public disclosure of the benchmark design.

Source records

- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/6/#source-next8.source.apex.economic-value-and-contamination.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF614-662, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > Matching real-world value. The scores that mod- els achieve on APEX-v1.0 are not necessarily cor-

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  1d1d4e57-a065-464d-84ea-271cca464138
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary05_actual_20261112T033422383202Z_d947e1df

Approved evidence · As of 12 Nov 2026

[The AI Productivity Index (APEX)](https://sciencetostartup.com/research/papers/paper.arxiv.2509.25721/) · documents: The APEX-v1.0 judge panel agrees with expert Pass/Fail labels on 89% of 5,818 criterion ratings collected for responses from one model, Gemini 2.5 Pro with thinking On.

Permanent record ID: [candidate.next8.apex.paper.human-judge-validation-scope.v3](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.apex.paper.human-judge-validation-scope.v3)

- Those expert ratings were not validated by reviewers; the authors explicitly flag their greater risk of annotation error.
- The paper reports judge-human agreement by domain ranging from 84.3% in law to 94.5% in management consulting; the 89% panel result remains scoped to the sampled model responses and expert labels.

Source records

- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.apex.judge-human-validation.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF355-378, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > Agreement between judges and humans. For difficulty and the different knowledge and reason- the responses

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  1d1d4e57-a065-464d-84ea-271cca464138
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary05_actual_20261112T033422383202Z_d947e1df

Approved evidence · As of 12 Nov 2026

[The AI Productivity Index (APEX)](https://sciencetostartup.com/research/papers/paper.arxiv.2509.25721/) · documents: In APEX-v1.0, repeating each judge three times on responses from one arbitrarily selected model, Grok 4, yields reported internal agreement of 99.5% for o3 Low, 99.4% for Gemini 2.5 Pro Off and 99.6% for Sonnet 4 Off.

Permanent record ID: [candidate.next8.apex.paper.judge-repeatability-scope.v3](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.apex.paper.judge-repeatability-scope.v3)

- This repeatability check uses the one selected model; it is not a measured error rate against expert truth.
- Across the broader criterion-grading collection of over 400,000 data points, the three judges agree unanimously in 81.16% of cases, with majority voting used for the remainder.

Source records

- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.apex.three-judge-method.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF278-333, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF page6/Figure5 actually viewed.

  > for each response is the percentage of criteria in the rubric that it passes. For

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  1d1d4e57-a065-464d-84ea-271cca464138
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary05_actual_20261112T033422383202Z_d947e1df

Approved evidence · As of 12 Nov 2026

[The AI Productivity Index (APEX)](https://sciencetostartup.com/research/papers/paper.arxiv.2509.25721/) · evaluates: In the captured APEX-v1.0 experiment, GPT 5 with thinking High has the highest reported mean score, 64.2%, followed by Grok 4 at 61.3% and Gemini 2.5 Flash with thinking On at 60.4%.

Permanent record ID: [candidate.next8.apex.paper.original-model-results.v3](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.apex.paper.original-model-results.v3)

- These are reported results on the original 200-case heldout suite using median-of-three responses and the three-model criterion-majority judging protocol.
- The mean score is the percentage of rubric criteria passed, not a percentage of tasks fully solved or of economic value delivered.

Source records

- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.apex.original-results.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF207-238, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF page5/Table2 and page1/Figure1 actually viewed.

  > Table 2: Performance and rankings of models on APEX-v1.0 across four metrics: mean score (%),
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.apex.case-counts.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF90-113, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF pages2-3/Table1 actually viewed.

  > 2 Dataset overview performers. In total, 76 experts, with a mean expe- APEX-v1.0 comprises n
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/3/#source-next8.source.apex.models-and-three-runs.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF196-274, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF pages4-5/Table2 actually viewed; all relevant two-column sentences complete in declared span.

  > sufficiently challenging. Experts start as contribu- 3 Experimental setup tors and, only if they perform
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.apex.three-judge-method.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF278-333, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF page6/Figure5 actually viewed.

  > for each response is the percentage of criteria in the rubric that it passes. For
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/6/#source-next8.source.apex.economic-value-and-contamination.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF614-662, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > Matching real-world value. The scores that mod- els achieve on APEX-v1.0 are not necessarily cor-

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  1d1d4e57-a065-464d-84ea-271cca464138
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary05_actual_20261112T033422383202Z_d947e1df

Approved evidence · As of 12 Nov 2026

[The AI Productivity Index (APEX)](https://sciencetostartup.com/research/papers/paper.arxiv.2509.25721/) · documents: APEX-v1.0 rubrics lack negative criteria that penalize incorrect or irrelevant statements, so passing many positive criteria does not guarantee that a response contains fewer errors.

Permanent record ID: [candidate.next8.apex.paper.rubric-error-and-retrieval-limits.v3](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.apex.paper.rubric-error-and-retrieval-limits.v3)

- The authors also identify measurement error from rubric construction, annotator calibration, run variability and LM judging, especially on complex technical criteria.
- The setup supplies needed sources in context; the authors expect live work involving information search and tools to be harder.

Source records

- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/0/#source-next8.source.apex.measurement-and-negative-criteria.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF571-611, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > whether regulations are lawful. There was also lit- 7 Limitations tle coverage of specialty areas,

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  1d1d4e57-a065-464d-84ea-271cca464138
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary05_actual_20261112T033422383202Z_d947e1df

Approved evidence · As of 12 Nov 2026

[The AI Productivity Index (APEX)](https://sciencetostartup.com/research/papers/paper.arxiv.2509.25721/) · documents: The APEX-v1.0 observational comparison reports mean scores of 55.8% for models offering thinking tokens versus 40.4% for the others, with 16 of 23 models in the thinking group.

Permanent record ID: [candidate.next8.apex.paper.thinking-comparison-limit.v3](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.apex.paper.thinking-comparison-limit.v3)

- Thinking models are more often closed source and newer, and the authors identify these as confounders; they do not establish a causal improvement from enabling thinking.
- The paper says a reliable thinking-effect comparison would require on/off or high/low ablations and also declines reliable parameter-scaling claims because model details differ or are undisclosed.

Source records

- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/d/#source-next8.source.apex.thinking-comparison.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF473-495, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > about compute, the number of parameters, and 5.4 Do thinking models perform better on model

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  1d1d4e57-a065-464d-84ea-271cca464138
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary05_actual_20261112T033422383202Z_d947e1df

Approved evidence · As of 12 Nov 2026

[The AI Productivity Index (APEX)](https://sciencetostartup.com/research/papers/paper.arxiv.2509.25721/) · paper method: APEX-v1.0 collects three responses from every model for each prompt and uses the median of their three scored responses for the leaderboard and analysis.

Permanent record ID: [candidate.next8.apex.paper.three-run-median.v3](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.apex.paper.three-run-median.v3)

- Across models, the mean within-prompt score range across the three runs is reported as 11.9 percentage points; the authors reject reporting the best run because it could favor more variable models.
- The reported experiment covers 23 models, and the paper dates response collection to the start of August 2025; its scores are historical results under that setup.

Source records

- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/3/#source-next8.source.apex.models-and-three-runs.v1) Locator: Pinned arxiv:2509.25721v1; complete 1-based Python str.splitlines LF196-274, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF pages4-5/Table2 actually viewed; all relevant two-column sentences complete in declared span.

  > sufficiently challenging. Experts start as contribu- 3 Experimental setup tors and, only if they perform

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  1d1d4e57-a065-464d-84ea-271cca464138
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary05_actual_20261112T033422383202Z_d947e1df

## Connected evidence

- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.apex.case-counts.v1)
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/7/#source-next8.source.apex.cross-benchmark-comparison.v1)
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/6/#source-next8.source.apex.economic-value-and-contamination.v1)
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.apex.judge-human-validation.v1)
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/0/#source-next8.source.apex.measurement-and-negative-criteria.v1)
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/3/#source-next8.source.apex.models-and-three-runs.v1)
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.apex.original-results.v1)
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.apex.source-parsing-and-judge-prompt.v1)
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/d/#source-next8.source.apex.thinking-comparison.v1)
- [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.apex.three-judge-method.v1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2509.25721&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2509.25721%2F&title=The%20AI%20Productivity%20Index%20%28APEX%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2509.25721%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2509.25721%2F%20%C2%B7%20The%20AI%20Productivity%20Index%20%28APEX%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
