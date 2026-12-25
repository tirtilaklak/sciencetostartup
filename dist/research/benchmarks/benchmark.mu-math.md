---
title: "µ-MATH"
description: "µ-MATH is a solution-judgment meta-evaluation dataset of 1,084 labeled samples drawn from 271 U-MATH problems, rather than another spelling of U-MATH’s…"
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark.mu-math/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark.mu-math/"
last-updated: "2026-11-12"
---

# µ-MATH

Approved evidence



benchmark.mu-math

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Included after actual author, source-verifier and adversarial source-content reviews of exact approved bindings. Full-source depth means the recorded complete available documentation/relevant methods; actual partial and unread source scopes, version conflicts and unknown construction, rights, payload or operational details remain qualified. No experiment, settled upstream rights, creator attribution beyond explicit evidence, or new frozen-core admission is implied.

**Review depth**

full source

**Disposition**

included

## Approved findings

Approved evidence · As of 12 Nov 2026

[µ-MATH](https://sciencetostartup.com/research/benchmarks/benchmark.mu-math/) · dataset size: µ-MATH is a solution-judgment meta-evaluation dataset of 1,084 labeled samples drawn from 271 U-MATH problems, rather than another spelling of U-MATH’s 1,100 problem-solving tasks.

Permanent record ID: [candidate.normal12.mu-math.distinct-units.v3](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.normal12.mu-math.distinct-units.v3)

- The retained family IDs remain distinct despite inconsistent umath/mumath link spellings inside the cards.
- These are documented release units; no payload recount was performed.

Source records

- [mu-math-supplement-card](https://sciencetostartup.com/research/data/sources/d/#source-normal12.source.mu-math-supplement-card.lf38-58) Locator: Creator primary source https://huggingface.co/datasets/toloka/mu-math/resolve/c3d791bc7be33bf73a1ae5d8c3084a820cb580c4/README.md; exact revision c3d791bc7be33bf73a1ae5d8c3084a820cb580c4; raw response SHA256 98ad3e0aa46f4fa2ddffa76dfbf582b5c69c2c25d6ae24ecbac7865ee1e2ca28; complete retained UTF-8/visible-text representation; one-based literal LF38-58 inclusive (terminal empty line counted if present). The full declared span is supporting context; the short literal excerpt is an anchor only.

  > \*\*μ-MATH\*\* (\*\*M\*\*eta
- [U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs](https://sciencetostartup.com/research/data/sources/f/#source-normal12.source.u-math-paper-v4.p005.lf75-90) Locator: Creator primary source https://arxiv.org/pdf/2412.03205v4; exact revision 2412.03205v4; raw response SHA256 713e0833c7646a528d927289a8fe502fffdd815c889802b724425bb72cec18e8; physical PDF page 5, separately extracted with pdftotext -layout -enc UTF-8; one-based literal LF75-90 inclusive (terminal empty line counted if present). The full declared span is supporting context; the short literal excerpt is an anchor only.

  > end, we
- [U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs](https://sciencetostartup.com/research/data/sources/a/#source-normal12.source.u-math-paper-v4.p004.lf17-47) Locator: Creator primary source https://arxiv.org/pdf/2412.03205v4; exact revision 2412.03205v4; raw response SHA256 713e0833c7646a528d927289a8fe502fffdd815c889802b724425bb72cec18e8; physical PDF page 4, separately extracted with pdftotext -layout -enc UTF-8; one-based literal LF17-47 inclusive (terminal empty line counted if present). The full declared span is supporting context; the short literal excerpt is an anchor only.

  > 3.2     Dataset

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  b93189e0-4ad8-40d9-8ea7-d832180980f5
- Author: pass · 12 Nov 2026
  normal-twelve-retained-family-gaps-author-2026-11-12.seven-successor-author-v3
- Source verifier: pass · 12 Nov 2026
  0ab49d46-4a3b-41d4-bc88-39cd7cb3a089

Approved evidence · As of 12 Nov 2026

[µ-MATH](https://sciencetostartup.com/research/benchmarks/benchmark.mu-math/) · labeled: For µ-MATH construction, the v4 paper describes four model-generated solutions per selected text-only problem, formal answer-equivalence checks through Gradarius-API, and in-house expert labeling of solutions receiving negative API responses.

Permanent record ID: [candidate.normal12.mu-math.labeling.v2](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal12.mu-math.labeling.v2)

- A negative API response is not itself treated as a wrong solution because extraction and expression conversion can fail.
- The paper names Llama-3.1 8B among the four generators; the pinned creator card names Llama-3.1 70B. That source discrepancy is unresolved and neither size is silently substituted.

Source records

- [U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs](https://sciencetostartup.com/research/data/sources/f/#source-normal12.source.u-math-paper-v4.p004.lf48-69) Locator: Creator primary source https://arxiv.org/pdf/2412.03205v4; exact revision 2412.03205v4; raw response SHA256 713e0833c7646a528d927289a8fe502fffdd815c889802b724425bb72cec18e8; physical PDF page 4, separately extracted with pdftotext -layout -enc UTF-8; one-based literal LF48-69 inclusive (terminal empty line counted if present). The full declared span is supporting context; the short literal excerpt is an anchor only.

  > et al.,
- [U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs](https://sciencetostartup.com/research/data/sources/b/#source-normal12.source.u-math-paper-v4.p005.lf1-86) Locator: Creator primary source https://arxiv.org/pdf/2412.03205v4; exact revision 2412.03205v4; raw response SHA256 713e0833c7646a528d927289a8fe502fffdd815c889802b724425bb72cec18e8; physical PDF page 5, separately extracted with pdftotext -layout -enc UTF-8; one-based literal LF1-86 inclusive (terminal empty line counted if present). The full declared span is supporting context; the short literal excerpt is an anchor only.

  > Model                                   Source
- [mu-math-supplement-card](https://sciencetostartup.com/research/data/sources/4/#source-normal12.source.mu-math-supplement-card.lf51-55) Locator: Creator primary source https://huggingface.co/datasets/toloka/mu-math/resolve/c3d791bc7be33bf73a1ae5d8c3084a820cb580c4/README.md; exact revision c3d791bc7be33bf73a1ae5d8c3084a820cb580c4; raw response SHA256 98ad3e0aa46f4fa2ddffa76dfbf582b5c69c2c25d6ae24ecbac7865ee1e2ca28; complete retained UTF-8/visible-text representation; one-based literal LF51-55 inclusive (terminal empty line counted if present). The full declared span is supporting context; the short literal excerpt is an anchor only.

  > \* \*\*Dataset

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  b93189e0-4ad8-40d9-8ea7-d832180980f5
- Author: pass · 12 Nov 2026
  normal-twelve-retained-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  0ab49d46-4a3b-41d4-bc88-39cd7cb3a089

Approved evidence · As of 12 Nov 2026

[µ-MATH](https://sciencetostartup.com/research/benchmarks/benchmark.mu-math/) · access terms: The pinned µ-MATH creator card places its machine-generated model_output field under the underlying models’ license terms and places the other fields under MIT.

Permanent record ID: [candidate.normal12.mu-math.license-scope.v2](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal12.mu-math.license-scope.v2)

- The YAML MIT label is not treated as an unconditional license for every column; underlying model terms were not separately audited.

Source records

- [mu-math-supplement-card](https://sciencetostartup.com/research/data/sources/5/#source-normal12.source.mu-math-supplement-card.lf112-114) Locator: Creator primary source https://huggingface.co/datasets/toloka/mu-math/resolve/c3d791bc7be33bf73a1ae5d8c3084a820cb580c4/README.md; exact revision c3d791bc7be33bf73a1ae5d8c3084a820cb580c4; raw response SHA256 98ad3e0aa46f4fa2ddffa76dfbf582b5c69c2c25d6ae24ecbac7865ee1e2ca28; complete retained UTF-8/visible-text representation; one-based literal LF112-114 inclusive (terminal empty line counted if present). The full declared span is supporting context; the short literal excerpt is an anchor only.

  > ### Licensing

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  b93189e0-4ad8-40d9-8ea7-d832180980f5
- Author: pass · 12 Nov 2026
  normal-twelve-retained-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  0ab49d46-4a3b-41d4-bc88-39cd7cb3a089

Approved evidence · As of 12 Nov 2026

[µ-MATH](https://sciencetostartup.com/research/benchmarks/benchmark.mu-math/) · evaluates: µ-MATH evaluates a judge given a problem statement, reference answer and candidate solution as a binary correctness classifier, with macro-averaged F1 as its primary metric and positive/negative predictive values and true-positive/true-negative rates as secondary metrics.

Permanent record ID: [candidate.normal12.mu-math.metrics.v2](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal12.mu-math.metrics.v2)

- These are method definitions, not performance rankings or new experimental measurements.

Source records

- [U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs](https://sciencetostartup.com/research/data/sources/e/#source-normal12.source.u-math-paper-v4.p005.lf87-106) Locator: Creator primary source https://arxiv.org/pdf/2412.03205v4; exact revision 2412.03205v4; raw response SHA256 713e0833c7646a528d927289a8fe502fffdd815c889802b724425bb72cec18e8; physical PDF page 5, separately extracted with pdftotext -layout -enc UTF-8; one-based literal LF87-106 inclusive (terminal empty line counted if present). The full declared span is supporting context; the short literal excerpt is an anchor only.

  > A tested
- [mu-math-supplement-card](https://sciencetostartup.com/research/data/sources/6/#source-normal12.source.mu-math-supplement-card.lf56-58) Locator: Creator primary source https://huggingface.co/datasets/toloka/mu-math/resolve/c3d791bc7be33bf73a1ae5d8c3084a820cb580c4/README.md; exact revision c3d791bc7be33bf73a1ae5d8c3084a820cb580c4; raw response SHA256 98ad3e0aa46f4fa2ddffa76dfbf582b5c69c2c25d6ae24ecbac7865ee1e2ca28; complete retained UTF-8/visible-text representation; one-based literal LF56-58 inclusive (terminal empty line counted if present). The full declared span is supporting context; the short literal excerpt is an anchor only.

  > \* \*\*Focus\*\*:

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  b93189e0-4ad8-40d9-8ea7-d832180980f5
- Author: pass · 12 Nov 2026
  normal-twelve-retained-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  0ab49d46-4a3b-41d4-bc88-39cd7cb3a089

Approved evidence · As of 12 Nov 2026

[µ-MATH](https://sciencetostartup.com/research/benchmarks/benchmark.mu-math/) · filtered: The µ-MATH paper describes selecting 271 U-MATH problems using expert estimates of evaluation difficulty and explicitly states that the resulting set is not intended to reflect the overall U-MATH distribution.

Permanent record ID: [candidate.normal12.mu-math.sampling-limit.v3](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal12.mu-math.sampling-limit.v3)

- The meta-evaluation sample is text-only and selected for judging difficulty; it does not establish judge quality for U-MATH visual problems or all university mathematics.

Source records

- [U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs](https://sciencetostartup.com/research/data/sources/4/#source-normal12.source.u-math-paper-v4.p005.lf70-86) Locator: Creator primary source https://arxiv.org/pdf/2412.03205v4; exact revision 2412.03205v4; raw response SHA256 713e0833c7646a528d927289a8fe502fffdd815c889802b724425bb72cec18e8; physical PDF page 5, separately extracted with pdftotext -layout -enc UTF-8; one-based literal LF70-86 inclusive (terminal empty line counted if present). The full declared span is supporting context; the short literal excerpt is an anchor only.

  > four-rollout Pass@1
- [U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs](https://sciencetostartup.com/research/data/sources/f/#source-normal12.source.u-math-paper-v4.p004.lf48-69) Locator: Creator primary source https://arxiv.org/pdf/2412.03205v4; exact revision 2412.03205v4; raw response SHA256 713e0833c7646a528d927289a8fe502fffdd815c889802b724425bb72cec18e8; physical PDF page 4, separately extracted with pdftotext -layout -enc UTF-8; one-based literal LF48-69 inclusive (terminal empty line counted if present). The full declared span is supporting context; the short literal excerpt is an anchor only.

  > et al.,

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  b93189e0-4ad8-40d9-8ea7-d832180980f5
- Author: pass · 12 Nov 2026
  normal-twelve-retained-family-gaps-author-2026-11-12.seven-successor-author-v3
- Source verifier: pass · 12 Nov 2026
  0ab49d46-4a3b-41d4-bc88-39cd7cb3a089

## Connected evidence

- [mu-math-supplement-card](https://sciencetostartup.com/research/data/sources/5/#source-normal12.source.mu-math-supplement-card.lf112-114)
- [mu-math-supplement-card](https://sciencetostartup.com/research/data/sources/d/#source-normal12.source.mu-math-supplement-card.lf38-58)
- [mu-math-supplement-card](https://sciencetostartup.com/research/data/sources/4/#source-normal12.source.mu-math-supplement-card.lf51-55)
- [mu-math-supplement-card](https://sciencetostartup.com/research/data/sources/6/#source-normal12.source.mu-math-supplement-card.lf56-58)
- [U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs](https://sciencetostartup.com/research/data/sources/a/#source-normal12.source.u-math-paper-v4.p004.lf17-47)
- [U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs](https://sciencetostartup.com/research/data/sources/f/#source-normal12.source.u-math-paper-v4.p004.lf48-69)
- [U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs](https://sciencetostartup.com/research/data/sources/b/#source-normal12.source.u-math-paper-v4.p005.lf1-86)
- [U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs](https://sciencetostartup.com/research/data/sources/4/#source-normal12.source.u-math-paper-v4.p005.lf70-86)
- [U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs](https://sciencetostartup.com/research/data/sources/f/#source-normal12.source.u-math-paper-v4.p005.lf75-90)
- [U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs](https://sciencetostartup.com/research/data/sources/e/#source-normal12.source.u-math-paper-v4.p005.lf87-106)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark.mu-math&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark.mu-math%2F&title=%C2%B5-MATH#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark.mu-math%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark.mu-math%2F%20%C2%B7%20%C2%B5-MATH) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
