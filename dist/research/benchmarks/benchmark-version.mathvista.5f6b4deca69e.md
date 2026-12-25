---
title: "MathVista documentation snapshot lupantech/MathVista @ 5f6b4deca69e"
description: "This version: The official MathVista pipeline generates responses, extracts short answers using an LLM such as GPT-4, then calculates scores."
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark-version.mathvista.5f6b4deca69e/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark-version.mathvista.5f6b4deca69e/"
last-updated: "2026-11-10"
---

# MathVista documentation snapshot lupantech/MathVista @ 5f6b4deca69e

Approved evidence



benchmark-version.mathvista.5f6b4deca69e

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Creator-maintained documentation received separate bounded AI source-content reviews of construction, human/model roles, formats, licensing/access statements and limitations. Exact source revisions remain bound to every observation. Per-role full/partial/unread scopes differ and are recorded separately. This is no corpus download/recount, verification of every data file, model evaluation or assurance that another release shares these properties.

**Review depth**

full source

**Disposition**

included

**documentation_primary_sha256**

sha256:f55ef5c9f27869c73cb180d93cb9ea5681eca056b9312970a8620e27329ddc19

**documentation_revision**

5f6b4deca69ecd1b8a1a4f338cee085e50524e4b

**repository**

lupantech/MathVista

## Approved findings

Approved evidence · As of 10 Nov 2026

[MathVista documentation snapshot lupantech/MathVista @ 5f6b4deca69e](https://sciencetostartup.com/research/benchmarks/benchmark-version.mathvista.5f6b4deca69e/) · benchmark task: The official MathVista pipeline generates responses, extracts short answers using an LLM such as GPT-4, then calculates scores.

Permanent record ID: [cohort4.dataset.claim.mathvista.answer-extraction](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort4.dataset.claim.mathvista.answer-extraction)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. This is model-based answer parsing, distinct from a human correctness judge; extractor accuracy claims were not imported.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [MathVista — README.md](https://sciencetostartup.com/research/data/sources/7/#source-cohort4.dataset.source.mathvista.answer-extraction) Locator: raw UTF-8 text; lines 429-495 inclusive; README.md

  > \*\*(Step 2) Answer Extraction\*\*

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[MathVista documentation snapshot lupantech/MathVista @ 5f6b4deca69e](https://sciencetostartup.com/research/benchmarks/benchmark-version.mathvista.5f6b4deca69e/) · dataset size: MathVista reports 6,141 examples from 28 existing multimodal datasets plus newly created IQTest, FunctionQA and PaperQA.

Permanent record ID: [cohort4.dataset.claim.mathvista.composite-count](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort4.dataset.claim.mathvista.composite-count)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Creator composite/count statement, not a recount; component overlap is retained.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [MathVista — README.md](https://sciencetostartup.com/research/data/sources/d/#source-cohort4.dataset.source.mathvista.composite-count) Locator: raw UTF-8 text; lines 90-90 inclusive; README.md

  > 28 existing multimodal datasets

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[MathVista documentation snapshot lupantech/MathVista @ 5f6b4deca69e](https://sciencetostartup.com/research/benchmarks/benchmark-version.mathvista.5f6b4deca69e/) · documents: MathVista warns the third-party EvalScope workflow can differ in prompts, extraction and normalization and lacks a same-prediction parity report.

Permanent record ID: [cohort4.dataset.claim.mathvista.parity-limit](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort4.dataset.claim.mathvista.parity-limit)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Third-party scores cannot be assumed identical to the official evaluator.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [MathVista — README.md](https://sciencetostartup.com/research/data/sources/1/#source-cohort4.dataset.source.mathvista.parity-limit) Locator: raw UTF-8 text; lines 390-391 inclusive; README.md

  > no same-prediction score-parity report

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[MathVista documentation snapshot lupantech/MathVista @ 5f6b4deca69e](https://sciencetostartup.com/research/benchmarks/benchmark-version.mathvista.5f6b4deca69e/) · benchmark task: The pinned MathVista scorer normalizes extracted answers by answer type, compares to references, and computes correct/total accuracy.

Permanent record ID: [cohort4.dataset.claim.mathvista.scoring](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort4.dataset.claim.mathvista.scoring)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Finite reference matching, not universal reasoning correctness; no evaluator was run.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [MathVista — evaluation/calculate_score.py](https://sciencetostartup.com/research/data/sources/d/#source-cohort4.dataset.source.mathvista.scoring) Locator: raw UTF-8 text; lines 215-258 inclusive; evaluation/calculate_score.py

  > accuracy = correct / total

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[MathVista documentation snapshot lupantech/MathVista @ 5f6b4deca69e](https://sciencetostartup.com/research/benchmarks/benchmark-version.mathvista.5f6b4deca69e/) · licenses: MathVista declares CC BY-SA 4.0 for new contributions while original authors retain image/question copyright; it permits commercial test use and prohibits training use.

Permanent record ID: [cohort4.dataset.claim.mathvista.terms](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort4.dataset.claim.mathvista.terms)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Preserve original-content ownership, attribution/share-alike and the additional test-only condition together.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [MathVista — README.md](https://sciencetostartup.com/research/data/sources/6/#source-cohort4.dataset.source.mathvista.terms) Locator: raw UTF-8 text; lines 718-728 inclusive; README.md

  > using it as a training set is prohibited.

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[MathVista documentation snapshot lupantech/MathVista @ 5f6b4deca69e](https://sciencetostartup.com/research/benchmarks/benchmark-version.mathvista.5f6b4deca69e/) documents [MathVista](https://sciencetostartup.com/research/benchmarks/benchmark.mathvista/).

Permanent record ID: [identity.claim.benchmark.mathvista](https://sciencetostartup.com/research/data/assertions/0/#assertion-identity.claim.benchmark.mathvista)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [MathVista — README.md](https://sciencetostartup.com/research/data/sources/5/#source-identity.source.benchmark.mathvista) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[1, 1\], \[3, 5\], \[27, 31\]\]; excerpt anchor line 1. raw response SHA-256 f55ef5c9f27869c73cb180d93cb9ea5681eca056b9312970a8620e27329ddc19.

  > # MathVista: Evaluating Math Reasoning in Visual Contexts

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [MathVista — README.md](https://sciencetostartup.com/research/data/sources/7/#source-cohort4.dataset.source.mathvista.answer-extraction)
- [MathVista — README.md](https://sciencetostartup.com/research/data/sources/d/#source-cohort4.dataset.source.mathvista.composite-count)
- [MathVista — README.md](https://sciencetostartup.com/research/data/sources/1/#source-cohort4.dataset.source.mathvista.parity-limit)
- [MathVista — evaluation/calculate_score.py](https://sciencetostartup.com/research/data/sources/d/#source-cohort4.dataset.source.mathvista.scoring)
- [MathVista — README.md](https://sciencetostartup.com/research/data/sources/6/#source-cohort4.dataset.source.mathvista.terms)
- [MathVista — README.md](https://sciencetostartup.com/research/data/sources/5/#source-identity.source.benchmark.mathvista)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark-version.mathvista.5f6b4deca69e&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark-version.mathvista.5f6b4deca69e%2F&title=MathVista%20documentation%20snapshot%20lupantech%2FMathVista%20%40%205f6b4deca69e#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark-version.mathvista.5f6b4deca69e%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark-version.mathvista.5f6b4deca69e%2F%20%C2%B7%20MathVista%20documentation%20snapshot%20lupantech%2FMathVista%20%40%205f6b4deca69e) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
