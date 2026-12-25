---
title: "DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks"
description: "DeepSWE contains 113 tasks across 91 active public repositories in TypeScript, Go, Python, JavaScript and Rust; its repository-selection rules require…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/"
last-updated: "2026-11-12"
---

# DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks

Approved evidence



paper.arxiv.2607.07946

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Complete primary manuscript and pinned creator README/LICENSE were independently read by three separate AI invocations, and all 16 paper-scoped claims bind actual author, source-verifier and adversarial source-content review records at their exact scientific digests. Software engineer task/environment/test authorship and peer quality controls, original 113-task/91-repository fixed-harness study, scored-run/exclusion/error denominators, uncertainty and fallible second-opinion judge remain qualified. Structural engineering horizon is not a human-time estimate. Original PIE and later README Pier/v1.1 describe separate inspected versions, not assumed equivalent results. No additional family, current provider ranking, task/container/code execution, upstream rights clearance or frozen-core eligibility is inferred.

**Review depth**

full source

**Disposition**

included

**arxiv**

[2607.07946](https://arxiv.org/abs/2607.07946)

## Approved findings

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · benchmark task: DeepSWE contains 113 tasks across 91 active public repositories in TypeScript, Go, Python, JavaScript and Rust; its repository-selection rules require at least 500 GitHub stars and a permissive open-source license.

Permanent record ID: [candidate.next8.deepswe.paper.corpus-and-repository-selection.v2](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.corpus-and-repository-selection.v2)

- Each task pins an immutable base commit, and the median repository contributes one task.
- The corpus targets substantial repository-scale implementation, with smaller single-file edits and bug-localization work under-represented.

Source records

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.deepswe.corpus-scope.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF234-256, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > 3 The DeepSWE benchmark 3.1 Long-horizon work, realistic and short prompts DeepSWE prompts are aligned
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.deepswe.repository-selection.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF424-432, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > 4 Benchmark construction 4.1 Repository selection Repositories must be public, actively maintained, hold at least
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/f/#source-next8.source.deepswe.usage-scope.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF120-126, inclusive. Scope paragraph supports underrepresented work and limits on coding-product/model-quality interpretation; excerpt is a short literal anchor.

  > Scope. DeepSWE measures a specific capability: given a short task description, can an agent working

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · documents: For eight models with publicly reported SWE-Bench Pro results, the DeepSWE paper reports a 69.8-percentage-point pass-rate range on DeepSWE versus 29.7 points on SWE-Bench Pro.

Permanent record ID: [candidate.next8.deepswe.paper.cross-benchmark-spread-limit.v1](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.deepswe.paper.cross-benchmark-spread-limit.v1)

- The authors say wider spread aids resolution but does not validate capability ranking against an external quality signal, which they do not measure.

Source records

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/2/#source-next8.source.deepswe.cross-benchmark-spread.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF682-748, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF pages13-14/Figure7 actually viewed.

  > 6.1 Wider separation between frontier agents Figure 7 compares each model’s DeepSWE pass rate against

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · paper method: DeepSWE evaluates 16 model-and-reasoning-effort configurations under mini-swe-agent with a shared prompt and single bash tool, pinned to commit adfe20233d456104c38c3129161b54f0fd39f2c7.

Permanent record ID: [candidate.next8.deepswe.paper.fixed-model-and-harness-conditions.v1](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.fixed-model-and-harness-conditions.v1)

- The paper dates collection to May 2026 and allows 9,000 seconds per rollout without a step or cost cap; submission, context exhaustion or timeout ends a run.
- Reasoning-effort settings mix explicitly selected values and provider defaults without a sweep, which the authors identify as a comparability caveat.

Source records

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/8/#source-next8.source.deepswe.fixed-harness-and-configuration.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF493-538, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF page10 actually viewed, including exact mini-swe-agent commit footnote.

  > 5.1 Evaluated configurations We evaluate 16 frontier agent configurations on the full 113-task DeepSWE corpus.

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · documents: DeepSWE uses binary functional rewards without partial credit and does not score code readability, idiomatic style, maintainability, performance or documentation.

Permanent record ID: [candidate.next8.deepswe.paper.functional-binary-scope.v1](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.functional-binary-scope.v1)

- A nearly complete patch and one that never compiles can both fail; equal pass results do not establish equal code quality or readiness for a maintainer to merge.
- The paper also excludes non-coding uses such as explanation, code review and interactive developer collaboration, with genuinely ambiguous requests largely outside its construction.

Source records

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.deepswe.functional-and-use-limits.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF1043-1089, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > 8 Limitations DeepSWE is designed to measure a specific quantity under specific conditions, and the

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · paper method: Every DeepSWE task includes a prompt, executable functional verifier and reference solution; verifiers exercise public APIs and observable outputs rather than requiring the reference implementation's internal structure.

Permanent record ID: [candidate.next8.deepswe.paper.functional-verifier-and-regression.v1](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.deepswe.paper.functional-verifier-and-regression.v1)

- Each verifier runs three times during authoring, and inconsistent outcomes trigger revision for flakiness.
- Grading also runs selected existing and newly added regression tests, so a patch that implements the requested feature but breaks covered unrelated functionality fails.

Source records

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.deepswe.verifier-construction.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF434-449, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > 4.2 Task construction Every task ships three artifacts: the prompt the agent reads, an executable

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · adjudicated: DeepSWE accepts tasks only after LLM-assisted analysis and independent human review of the prompt, verifier, reference solution and diagnostic agent runs.

Permanent record ID: [candidate.next8.deepswe.paper.human-review-and-production-roles.v1](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.human-review-and-production-roles.v1)

- Reviewers check prompt-verifier alignment, acceptance of reasonable alternative implementations, task/prompt realism and environment cleanliness, returning deficient tasks for revision.
- The acknowledgements credit software engineers with ideating tasks, building environments, writing and verifying tests, and reviewing one another's work; the reference solution is used for review, not grading.

Source records

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/6/#source-next8.source.deepswe.human-quality-control.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF451-481, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > 4.3 Quality assurance A task is included only after both LLM-assisted analysis and independent human
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/a/#source-next8.source.deepswe.engineer-production-roles.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF1157-1170, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > Acknowledgements Special thanks to the software engineers who authored every task in the benchmark end-to-end:

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · paper method: The pinned DeepSWE README says that since v1.1, grading uses a separate verifier environment and requires Pier newer than 0.3.0: agent commits are collected as a patch and applied in a pristine grading container.

Permanent record ID: [candidate.next8.deepswe.paper.later-v11-isolated-grading.v1](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.deepswe.paper.later-v11-isolated-grading.v1)

- The documented Harbor-format task bundle separates metadata, instructions, environment, verifier tests and a reference solution withheld from the agent; the reference patch is for offline review rather than grading.
- The README describes Pier as a Harbor-compatible fork with agent network allowlists and says leaderboard runs use mini-swe-agent on Modal; these are creator documentation statements at the captured commit.

Source records

- [datacurve-ai/deep-swe README.md](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.deepswe.readme-task-and-v11-grader.v1) Locator: Pinned git:0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea; complete 1-based Python str.splitlines LF5-30, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > ## Task format DeepSWE tasks use the \[Harbor\](https://www.harborframework.com/docs/tasks) task format: \`\`\`text task.toml Metadata (repo, base
- [datacurve-ai/deep-swe README.md](https://sciencetostartup.com/research/data/sources/0/#source-next8.source.deepswe.readme-pier-and-runtime.v1) Locator: Pinned git:0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea; complete 1-based Python str.splitlines LF33-73, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > ## Quickstart Use \[Pier\](https://github.com/datacurve-ai/pier) to run the benchmark: \`\`\`bash git clone https://github.com/datacurve-ai/deep-swe uv tool install

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · documents: DeepSWE's harness pilot compares mini-swe-agent with each model's native harness on the same ten SWE-Bench Pro tasks, for Claude Opus 4.7, GPT-5.5 and Gemini 3.1 Pro.

Permanent record ID: [candidate.next8.deepswe.paper.native-harness-pilot-scope.v2](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.deepswe.paper.native-harness-pilot-scope.v2)

- Reported mini/native pass rates are 50% versus 40%, 40% versus 40%, and 40% versus 20%, respectively; the authors state that differences are within sampling noise.
- The pilot is a directional check on harness parity, not a ranking of production harnesses, and it uses SWE-Bench Pro tasks rather than the DeepSWE corpus.

Source records

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.deepswe.harness-pilot.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF523-580, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF pages10-11/Figure6 actually viewed.

  > This raises a fair question: does mini-swe-agent’s model-agnostic interface systematically handicap any one model family
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/1/#source-next8.source.deepswe.structural-horizon-and-release.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF1107-1129, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > Scope of the harness pilot. The native-harness comparison (§5.2) is a small pilot of n

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · paper method: DeepSWE reference solutions are authored from scratch rather than copied or adapted from public patches, and the paper says the tasks are never merged upstream; task containers contain a shallow clone at the base commit.

Permanent record ID: [candidate.next8.deepswe.paper.original-task-and-contamination-scope.v1](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.deepswe.paper.original-task-and-contamination-scope.v1)

- Some tasks are motivated by unresolved GitHub issues, while their fixes are newly authored.
- The authors limit the decontamination claim to evaluation time and acknowledge that released prompts, verifiers and trajectories could enter future training data.

Source records

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/f/#source-next8.source.deepswe.novelty-and-container.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF337-352, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > 3.3 Novel tasks test problem-solving, not recall Every DeepSWE task is original: the reference solution
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/1/#source-next8.source.deepswe.structural-horizon-and-release.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF1107-1129, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > Scope of the harness pilot. The native-harness comparison (§5.2) is a small pilot of n

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · access terms: The DeepSWE paper announces release of the benchmark, executable verifiers and trajectory records while withholding the exact LLM-reviewer prompt; the captured repository contains an Apache 2.0 LICENSE.

Permanent record ID: [candidate.next8.deepswe.paper.release-and-captured-license-scope.v1](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.next8.deepswe.paper.release-and-captured-license-scope.v1)

- The captured license requires redistribution with a license copy, notices for changed files and retention of applicable attribution notices.
- The paper separately requires permissive licenses for selected upstream repositories; this selection rule is distinct from the captured benchmark repository's license file.

Source records

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.deepswe.release-and-withheld-instrument.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF1143-1155, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > 10 Conclusion DeepSWE measures frontier coding agents on original, long-horizon engineering tasks that are authored
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/a/#source-next8.source.deepswe.judge-limitations.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF1091-1105, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > Scope of the verifier audit. The verifier false-positive and false-negative rates we report (§3.4) come
- [datacurve-ai/deep-swe LICENSE](https://sciencetostartup.com/research/data/sources/7/#source-next8.source.deepswe.repository-license-label.v1) Locator: Pinned git:0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea; complete 1-based Python str.splitlines LF1-5, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > Apache License Version 2.0, January 2004 http://www.apache.org/licenses/ TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION
- [datacurve-ai/deep-swe LICENSE](https://sciencetostartup.com/research/data/sources/3/#source-next8.source.deepswe.license-redistribution.v1) Locator: Pinned git:0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea; complete 1-based Python str.splitlines LF89-128, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > 4. Redistribution. You may reproduce and distribute copies of the Work or Derivative Works thereof
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.deepswe.repository-selection.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF424-432, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > 4 Benchmark construction 4.1 Repository selection Repositories must be public, actively maintained, hold at least

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · evaluates: In the paper's DeepSWE experiment, GPT-5.5 at xhigh reasoning effort has the highest reported pass@1, 70.0%, with a run-to-run 95% interval of 67.2-72.9%.

Permanent record ID: [candidate.next8.deepswe.paper.reported-headline-result-scope.v2](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.deepswe.paper.reported-headline-result-scope.v2)

- The result uses the fixed mini-swe-agent setup, the 113-task corpus and the stated infrastructure-exclusion and timeout rules, rather than a native coding-product evaluation.
- The paper cautions that its single-harness scores do not rank overall model quality or production coding products, and its intervals omit task-selection uncertainty.

Source records

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/e/#source-next8.source.deepswe.headline-results.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF66-106, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF page2/Figure1 actually viewed; solid pass@1 and faded pass@4 bars distinguished.

  > gpt-5.5 \[xhigh\] 70.0% (88%) gpt-5.4 \[xhigh\] 55.5% (77%) claude-opus-4.7 \[max\] 54.2% (86%) claude-sonnet-4.6 \[high\] 31.6%
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/7/#source-next8.source.deepswe.uncertainty.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF630-654, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF page12 standard-error equation actually viewed.

  > 5.5 Uncertainty quantification Running every task about four times is the same as running the
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/8/#source-next8.source.deepswe.fixed-harness-and-configuration.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF493-538, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF page10 actually viewed, including exact mini-swe-agent commit footnote.

  > 5.1 Evaluated configurations We evaluate 16 frontier agent configurations on the full 113-task DeepSWE corpus.
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.deepswe.metric-definitions.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF582-622, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF pages11-12 pass@1 and pass@4 equations actually viewed.

  > 5.3 Metrics We report two task-success metrics, both following the pass@k lineage of Chen et
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/0/#source-next8.source.deepswe.failure-and-exclusion-rule.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF659-673, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > 5.6 Exclusions and failure scoring We distinguish failures that reflect model capability from artifacts of
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/f/#source-next8.source.deepswe.usage-scope.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF120-126, inclusive. Scope paragraph supports underrepresented work and limits on coding-product/model-quality interpretation; excerpt is a short literal anchor.

  > Scope. DeepSWE measures a specific capability: given a short task description, can an agent working

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · paper method: DeepSWE reports 95% intervals as pass@1 plus or minus 1.96 times the standard deviation of the roughly four benchmark-run scores divided by the square root of the number of runs.

Permanent record ID: [candidate.next8.deepswe.paper.run-to-run-uncertainty.v1](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.deepswe.paper.run-to-run-uncertainty.v1)

- These intervals measure rerun noise on the same 113 tasks and omit uncertainty from the choice of tasks; the authors also warn that about four runs can give deceptively narrow intervals.
- For GPT-5.5, the paper compares the run-to-run interval of 67.2-72.9% with a wider pooled Wilson interval of 65.6-74.1%, illustrating differing uncertainty conventions.

Source records

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/7/#source-next8.source.deepswe.uncertainty.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF630-654, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF page12 standard-error equation actually viewed.

  > 5.5 Uncertainty quantification Running every task about four times is the same as running the

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · paper method: The DeepSWE experiment reports 7,174 scored runs across 16 configurations, with 428-452 scored runs per configuration after starting from approximately four attempts per task.

Permanent record ID: [candidate.next8.deepswe.paper.sampling-and-failure-denominators.v1](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.deepswe.paper.sampling-and-failure-denominators.v1)

- Model-provider, verifier/grading and transient-network errors are excluded from numerator and denominator and are not resampled.
- Context-window exhaustion and agent wall-clock timeout instead count as failures under the stated protocol.

Source records

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.deepswe.sampling-counts.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF624-628, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > 5.4 Sampling We draw approximately four rollouts per task per configuration, yielding on the order
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/0/#source-next8.source.deepswe.failure-and-exclusion-rule.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF659-673, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > 5.6 Exclusions and failure scoring We distinguish failures that reflect model capability from artifacts of

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · documents: DeepSWE's Figure 2 reports mean prompts of 2,158 characters and reference solutions with 668 lines added and 7.4 files edited.

Permanent record ID: [candidate.next8.deepswe.paper.structural-long-horizon.v1](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.structural-long-horizon.v1)

- The paper defines long-horizon structurally through solution size, file spread and required codebase exploration, and explicitly makes no estimate of human wall-clock completion time.
- The reference-solution measurements describe the benchmark's authored solutions, not a minimum code size every valid agent solution must reproduce.

Source records

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/d/#source-next8.source.deepswe.corpus-figures.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF262-332, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF page6/Figures2-4 actually viewed.

  > Mean prompt length (characters) SWE-Bench Verified 1,700 SWE-Bench Pro 4,614 DeepSWE 2,158 0 1000 2000
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/1/#source-next8.source.deepswe.structural-horizon-and-release.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF1107-1129, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > Scope of the harness pilot. The native-harness comparison (§5.2) is a small pilot of n
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.deepswe.verifier-construction.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF434-449, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > 4.2 Task construction Every task ships three artifacts: the prompt the agent reads, an executable

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · paper method: DeepSWE defines pass@1 as the equally weighted average of each task's scored-rollout pass fraction, while pass@4 is the fraction of 113 tasks with at least one success among up to four attempts.

Permanent record ID: [candidate.next8.deepswe.paper.task-macroaverage-and-four-attempts.v1](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.deepswe.paper.task-macroaverage-and-four-attempts.v1)

- The macro-average gives each task equal weight even when exclusions leave different numbers of scored attempts.
- For tasks with fewer than four remaining scored runs, the at-least-one-success indicator can understate a full four-attempt pass@4 budget.

Source records

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.deepswe.metric-definitions.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF582-622, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF pages11-12 pass@1 and pass@4 equations actually viewed.

  > 5.3 Metrics We report two task-success metrics, both following the pass@k lineage of Chen et

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

Approved evidence · As of 12 Nov 2026

[DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/papers/paper.arxiv.2607.07946/) · documents: In the published DeepSWE comparison, a GPT-5.5 judge disagrees with executable verifier decisions on 10 of 735 DeepSWE runs, 1.4%, versus 256 of 789 SWE-Bench Pro runs, 32.4%.

Permanent record ID: [candidate.next8.deepswe.paper.verifier-disagreement-and-judge-limit.v1](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.deepswe.paper.verifier-disagreement-and-judge-limit.v1)

- The sample uses 30 randomly selected tasks per benchmark, nine of the 16 evaluated configurations and three attempts per task; the xhigh judge reads the trajectory, reference solution, task and verifier output.
- Rates are over all reviewed runs, not conditioned on verifier passes or failures; the DeepSWE total comprises two judge-assessed false positives and eight false negatives.
- The authors call this disagreement rather than ground-truth verifier error, flag possible GPT-5.5 self-preference, and withhold the exact judge prompt; executable verifiers remain the leaderboard graders.

Source records

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.deepswe.judge-disagreement.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF388-422, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF page8/Figure5 actually viewed; rates use all audited rollouts.

  > • False positives: the verifier passed but the judge concludes the patch does not actually
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.deepswe.judge-protocol.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF364-382, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor. Physical PDF page7 actually viewed.

  > To quantify this, we drew 30 tasks at random from each of DeepSWE and SWE-Bench
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/a/#source-next8.source.deepswe.judge-limitations.v1) Locator: Pinned arxiv:2607.07946v1; complete 1-based Python str.splitlines LF1091-1105, inclusive. Full declared span supports main and qualification fields; excerpt is a short literal anchor.

  > Scope of the verifier audit. The verifier false-positive and false-negative rates we report (§3.4) come

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  3826754b-24c9-4744-ae7c-3a356c62ef15
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  source-verifier.next8.primary07.sixteen.20261112T035828030964Z

## Connected evidence

- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/d/#source-next8.source.deepswe.corpus-figures.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.deepswe.corpus-scope.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/2/#source-next8.source.deepswe.cross-benchmark-spread.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/a/#source-next8.source.deepswe.engineer-production-roles.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/0/#source-next8.source.deepswe.failure-and-exclusion-rule.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/8/#source-next8.source.deepswe.fixed-harness-and-configuration.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.deepswe.functional-and-use-limits.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.deepswe.harness-pilot.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/e/#source-next8.source.deepswe.headline-results.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/6/#source-next8.source.deepswe.human-quality-control.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.deepswe.judge-disagreement.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/a/#source-next8.source.deepswe.judge-limitations.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.deepswe.judge-protocol.v1)
- [datacurve-ai/deep-swe LICENSE](https://sciencetostartup.com/research/data/sources/3/#source-next8.source.deepswe.license-redistribution.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.deepswe.metric-definitions.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/f/#source-next8.source.deepswe.novelty-and-container.v1)
- [datacurve-ai/deep-swe README.md](https://sciencetostartup.com/research/data/sources/0/#source-next8.source.deepswe.readme-pier-and-runtime.v1)
- [datacurve-ai/deep-swe README.md](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.deepswe.readme-task-and-v11-grader.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.deepswe.release-and-withheld-instrument.v1)
- [datacurve-ai/deep-swe LICENSE](https://sciencetostartup.com/research/data/sources/7/#source-next8.source.deepswe.repository-license-label.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.deepswe.repository-selection.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.deepswe.sampling-counts.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/1/#source-next8.source.deepswe.structural-horizon-and-release.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/7/#source-next8.source.deepswe.uncertainty.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/f/#source-next8.source.deepswe.usage-scope.v1)
- [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.deepswe.verifier-construction.v1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2607.07946&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2607.07946%2F&title=DeepSWE%3A%20Measuring%20Frontier%20Coding%20Agents%20on%20Original%2C%20Long-Horizon%20Engineering%20Tasks#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2607.07946%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2607.07946%2F%20%C2%B7%20DeepSWE%3A%20Measuring%20Frontier%20Coding%20Agents%20on%20Original%2C%20Long-Horizon%20Engineering%20Tasks) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
