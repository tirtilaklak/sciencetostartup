---
title: "advancedif"
description: "advancedif: The AdvancedIF v2 benchmark evaluation uses o3-mini to check rubric criteria and labels a response correct only if all criteria pass…"
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark.advancedif/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark.advancedif/"
last-updated: "2026-11-12"
---

# advancedif

Approved evidence



benchmark.advancedif

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Included after actual author, separate source-verifier and adversarial AI source-content reviews of exact approved bindings. Scope means the complete relevant available source documentation/methods actually recorded, with explicit bounded/unread pages, version differences and unknown rights, payload, construction or operations retained. No experiment, settled upstream rights, or human peer review is implied.

**Review depth**

full source

**Disposition**

included

## Approved findings

Approved evidence · As of 12 Nov 2026

[advancedif](https://sciencetostartup.com/research/benchmarks/benchmark.advancedif/) · evaluates: The AdvancedIF v2 benchmark evaluation uses o3-mini to check rubric criteria and labels a response correct only if all criteria pass; it reports category percentages and their average.

Permanent record ID: [candidate.third11.advancedif.evaluation.v2](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.third11.advancedif.evaluation.v2)

- RIFL’s rubric-generator training is a separate process. Mercor’s later implementation uses a different judge and repeat configuration, so that protocol must not be substituted for the paper’s evaluator.

Source records

- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/7/#source-third11.source.advancedif-paper-v2.p006.lf22-28) Locator: Public primary source https://arxiv.org/pdf/2511.10507v2; exact revision 2511.10507v2; raw response SHA256 7dfb8637b357aa801b42c00067d9cd442cf3702e01c523583c0a0b0e95bc93da; physical PDF page 6, separately extracted with pdftotext -layout UTF8; one-based literal LF22-28 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > 3.2   Benchmarking
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/5/#source-third11.source.advancedif-paper-v2.p010.lf11-13) Locator: Public primary source https://arxiv.org/pdf/2511.10507v2; exact revision 2511.10507v2; raw response SHA256 7dfb8637b357aa801b42c00067d9cd442cf3702e01c523583c0a0b0e95bc93da; physical PDF page 10, separately extracted with pdftotext -layout UTF8; one-based literal LF11-13 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > report the
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/4/#source-third11.source.advancedif-paper-v2.p016.lf17-49) Locator: Public primary source https://arxiv.org/pdf/2511.10507v2; exact revision 2511.10507v2; raw response SHA256 7dfb8637b357aa801b42c00067d9cd442cf3702e01c523583c0a0b0e95bc93da; physical PDF page 16, separately extracted with pdftotext -layout UTF8; one-based literal LF17-49 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > B      Rubric
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/6/#source-third11.source.advancedif-paper-v2.p017.lf1-6) Locator: Public primary source https://arxiv.org/pdf/2511.10507v2; exact revision 2511.10507v2; raw response SHA256 7dfb8637b357aa801b42c00067d9cd442cf3702e01c523583c0a0b0e95bc93da; physical PDF page 17, separately extracted with pdftotext -layout UTF8; one-based literal LF1-6 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > "question_2": "answer
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/2/#source-third11.source.advancedif-paper-v2.p007.lf24-28) Locator: Public primary source https://arxiv.org/pdf/2511.10507v2; exact revision 2511.10507v2; raw response SHA256 7dfb8637b357aa801b42c00067d9cd442cf3702e01c523583c0a0b0e95bc93da; physical PDF page 7, separately extracted with pdftotext -layout UTF8; one-based literal LF24-28 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > 4.2   Rubric
- [mercor-methodology](https://sciencetostartup.com/research/data/sources/c/#source-third11.source.mercor-methodology.lf849-876) Locator: Public primary source https://www.mercor.com/apex/methodology/; exact revision body-sha256:fddaa02bee9bb213c886bc27d6e0077b48baeba2e292818fdcc10a1b3dfb9f0c; raw response SHA256 fddaa02bee9bb213c886bc27d6e0077b48baeba2e292818fdcc10a1b3dfb9f0c; complete retained UTF8/visible-text representation; one-based literal LF849-876 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > AdvancedIF

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  f98b7fce-949c-4c4e-af44-6db1a04781b0
- Author: pass · 12 Nov 2026
  normal-third-eleven-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  9f8e8208-022a-404a-80f1-c2babff02f43

Approved evidence · As of 12 Nov 2026

[advancedif](https://sciencetostartup.com/research/benchmarks/benchmark.advancedif/) · human annotation: The AdvancedIF v2 paper describes manually written prompts focused on instruction following; for multi-turn examples annotators first converse with a supplied model, and the collection retains final-turn prompts that trigger an instruction-following failure.

Permanent record ID: [candidate.third11.advancedif.prompt-collection.v2](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.third11.advancedif.prompt-collection.v2)

- This is adversarial difficulty selection against a provided model, not a random sample of ordinary user instructions.

Source records

- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/4/#source-third11.source.advancedif-paper-v2.p005.lf45-55) Locator: Public primary source https://arxiv.org/pdf/2511.10507v2; exact revision 2511.10507v2; raw response SHA256 7dfb8637b357aa801b42c00067d9cd442cf3702e01c523583c0a0b0e95bc93da; physical PDF page 5, separately extracted with pdftotext -layout UTF8; one-based literal LF45-55 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > 3.1     Benchmark

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  f98b7fce-949c-4c4e-af44-6db1a04781b0
- Author: pass · 12 Nov 2026
  normal-third-eleven-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  9f8e8208-022a-404a-80f1-c2babff02f43

Approved evidence · As of 12 Nov 2026

[advancedif](https://sciencetostartup.com/research/benchmarks/benchmark.advancedif/) · human annotation: AdvancedIF pairs each prompt with up to twenty final-turn criteria written by the same annotator, and the paper describes subsequent rounds of human review.

Permanent record ID: [candidate.third11.advancedif.rubrics.v2](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.third11.advancedif.rubrics.v2)

- The benchmark’s human-written evaluation rubrics are distinct from the synthetic rubrics used by the paper’s separate RIFL training pipeline.

Source records

- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/0/#source-third11.source.advancedif-paper-v2.p005.lf56-58) Locator: Public primary source https://arxiv.org/pdf/2511.10507v2; exact revision 2511.10507v2; raw response SHA256 7dfb8637b357aa801b42c00067d9cd442cf3702e01c523583c0a0b0e95bc93da; physical PDF page 5, separately extracted with pdftotext -layout UTF8; one-based literal LF56-58 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > Rubrics Collection.
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/2/#source-third11.source.advancedif-paper-v2.p006.lf18-20) Locator: Public primary source https://arxiv.org/pdf/2511.10507v2; exact revision 2511.10507v2; raw response SHA256 7dfb8637b357aa801b42c00067d9cd442cf3702e01c523583c0a0b0e95bc93da; physical PDF page 6, separately extracted with pdftotext -layout UTF8; one-based literal LF18-20 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > the user’s
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/0/#source-third11.source.advancedif-paper-v2.p002.lf50-56) Locator: Public primary source https://arxiv.org/pdf/2511.10507v2; exact revision 2511.10507v2; raw response SHA256 7dfb8637b357aa801b42c00067d9cd442cf3702e01c523583c0a0b0e95bc93da; physical PDF page 2, separately extracted with pdftotext -layout UTF8; one-based literal LF50-56 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > • Expert-written
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/2/#source-third11.source.advancedif-paper-v2.p009.lf38-42) Locator: Public primary source https://arxiv.org/pdf/2511.10507v2; exact revision 2511.10507v2; raw response SHA256 7dfb8637b357aa801b42c00067d9cd442cf3702e01c523583c0a0b0e95bc93da; physical PDF page 9, separately extracted with pdftotext -layout UTF8; one-based literal LF38-42 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > 5.1     Training

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  f98b7fce-949c-4c4e-af44-6db1a04781b0
- Author: pass · 12 Nov 2026
  normal-third-eleven-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  9f8e8208-022a-404a-80f1-c2babff02f43

Approved evidence · As of 12 Nov 2026

[advancedif](https://sciencetostartup.com/research/benchmarks/benchmark.advancedif/) · dataset size: AdvancedIF’s v2 paper enumerates 402 explicit/complex instruction dialogs, 736 multi-turn carried-context dialogs and 507 system-prompt-steerability dialogs, totaling 1,645; rubrics for multi-turn dialogs are collected only at the final turn.

Permanent record ID: [candidate.third11.advancedif.units.v2](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.third11.advancedif.units.v2)

- The paper’s dialog/prompt units and final-turn rubric target should be preserved; the three categories are not independent benchmark families.

Source records

- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/f/#source-third11.source.advancedif-paper-v2.p005.lf1-7) Locator: Public primary source https://arxiv.org/pdf/2511.10507v2; exact revision 2511.10507v2; raw response SHA256 7dfb8637b357aa801b42c00067d9cd442cf3702e01c523583c0a0b0e95bc93da; physical PDF page 5, separately extracted with pdftotext -layout UTF8; one-based literal LF1-7 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > Table 1
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/6/#source-third11.source.advancedif-paper-v2.p005.lf24-26) Locator: Public primary source https://arxiv.org/pdf/2511.10507v2; exact revision 2511.10507v2; raw response SHA256 7dfb8637b357aa801b42c00067d9cd442cf3702e01c523583c0a0b0e95bc93da; physical PDF page 5, separately extracted with pdftotext -layout UTF8; one-based literal LF24-26 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > MultiChallenge (Deshpande

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  f98b7fce-949c-4c4e-af44-6db1a04781b0
- Author: pass · 12 Nov 2026
  normal-third-eleven-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  9f8e8208-022a-404a-80f1-c2babff02f43

## Connected evidence

- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/0/#source-third11.source.advancedif-paper-v2.p002.lf50-56)
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/f/#source-third11.source.advancedif-paper-v2.p005.lf1-7)
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/6/#source-third11.source.advancedif-paper-v2.p005.lf24-26)
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/4/#source-third11.source.advancedif-paper-v2.p005.lf45-55)
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/0/#source-third11.source.advancedif-paper-v2.p005.lf56-58)
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/2/#source-third11.source.advancedif-paper-v2.p006.lf18-20)
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/7/#source-third11.source.advancedif-paper-v2.p006.lf22-28)
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/2/#source-third11.source.advancedif-paper-v2.p007.lf24-28)
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/2/#source-third11.source.advancedif-paper-v2.p009.lf38-42)
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/5/#source-third11.source.advancedif-paper-v2.p010.lf11-13)
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/4/#source-third11.source.advancedif-paper-v2.p016.lf17-49)
- [advancedif-paper-v2](https://sciencetostartup.com/research/data/sources/6/#source-third11.source.advancedif-paper-v2.p017.lf1-6)
- [mercor-methodology](https://sciencetostartup.com/research/data/sources/c/#source-third11.source.mercor-methodology.lf849-876)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark.advancedif&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark.advancedif%2F&title=advancedif#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark.advancedif%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark.advancedif%2F%20%C2%B7%20advancedif) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
