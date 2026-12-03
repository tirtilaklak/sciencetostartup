---
title: "HumanEval documentation snapshot openai/human-eval @ b9453e8f1865"
description: "Approved evidence. Evidence, source metadata, review status, and limitations."
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark-version.humaneval.b9453e8f1865/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark-version.humaneval.b9453e8f1865/"
last-updated: "2026-11-11"
---

# HumanEval documentation snapshot openai/human-eval @ b9453e8f1865

Approved evidence



benchmark-version.humaneval.b9453e8f1865

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Creator-maintained documentation received separate bounded AI source-content reviews of construction, human/model roles, formats, licensing/access statements and limitations. Exact source revisions remain bound to every observation. Per-role full/partial/unread scopes differ and are recorded separately. This is no corpus download/recount, verification of every data file, model evaluation or assurance that another release shares these properties.

**Review depth**

full source

**Disposition**

included

**documentation_primary_sha256**

sha256:a6a3741a64527ae20026b7880e37af5de88e8ae4dcfed81eb19620c674b6e272

**documentation_revision**

b9453e8f1865df0a0057a1383767caa400acfbcf

**repository**

openai/human-eval

## Approved findings

Approved evidence · As of 10 Nov 2026

[HumanEval documentation snapshot openai/human-eval @ b9453e8f1865](https://sciencetostartup.com/research/benchmarks/benchmark-version.humaneval.b9453e8f1865/) · licenses: The pinned HumanEval repository contains an MIT license.

Permanent record ID: [cohort4.dataset.claim.humaneval.license](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort4.dataset.claim.humaneval.license)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Repository/license scope only; no conclusion about rights in generated completions.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [HumanEval — LICENSE](https://sciencetostartup.com/research/data/sources/e/#source-cohort4.dataset.source.humaneval.license) Locator: raw UTF-8 text; lines 1-10 inclusive; LICENSE

  > MIT License

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[HumanEval documentation snapshot openai/human-eval @ b9453e8f1865](https://sciencetostartup.com/research/benchmarks/benchmark-version.humaneval.b9453e8f1865/) · documents: HumanEval predictions are JSONL records with task_id and completion-only text excluding the prompt.

Permanent record ID: [cohort4.dataset.claim.humaneval.prediction-format](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort4.dataset.claim.humaneval.prediction-format)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Documented input schema, not a corpus parse.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [HumanEval — README.md](https://sciencetostartup.com/research/data/sources/1/#source-cohort4.dataset.source.humaneval.prediction-format) Locator: raw UTF-8 text; lines 38-38 inclusive; README.md

  > Completion only without the prompt

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[HumanEval documentation snapshot openai/human-eval @ b9453e8f1865](https://sciencetostartup.com/research/benchmarks/benchmark-version.humaneval.b9453e8f1865/) · benchmark task: The pinned HumanEval evaluation function defaults to k=\[1,10,100\], four workers and a three-second correctness timeout.

Permanent record ID: [cohort4.dataset.claim.humaneval.runtime](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort4.dataset.claim.humaneval.runtime)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Sampling, resource conditions and test-version identity affect comparability.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [HumanEval — human_eval/evaluation.py](https://sciencetostartup.com/research/data/sources/d/#source-cohort4.dataset.source.humaneval.runtime) Locator: raw UTF-8 text; lines 39-44 inclusive; human_eval/evaluation.py

  > timeout: float = 3.0

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[HumanEval documentation snapshot openai/human-eval @ b9453e8f1865](https://sciencetostartup.com/research/benchmarks/benchmark-version.humaneval.b9453e8f1865/) · benchmark task: The OpenAI repository identifies HumanEval as a hand-written evaluation set with a harness for problem solving.

Permanent record ID: [cohort4.dataset.claim.humaneval.task-origin](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort4.dataset.claim.humaneval.task-origin)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Title-level authorship statement; detailed authoring/QA procedures are not established.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [HumanEval — README.md](https://sciencetostartup.com/research/data/sources/c/#source-cohort4.dataset.source.humaneval.task-origin) Locator: raw UTF-8 text; lines 1-9 inclusive; README.md

  > HumanEval: Hand-Written Evaluation Set

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[HumanEval documentation snapshot openai/human-eval @ b9453e8f1865](https://sciencetostartup.com/research/benchmarks/benchmark-version.humaneval.b9453e8f1865/) documents [HumanEval](https://sciencetostartup.com/research/benchmarks/benchmark.humaneval/).

Permanent record ID: [identity.claim.benchmark.humaneval](https://sciencetostartup.com/research/data/assertions/0/#assertion-identity.claim.benchmark.humaneval)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [HumanEval — README.md](https://sciencetostartup.com/research/data/sources/4/#source-identity.source.benchmark.humaneval) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[1, 1\], \[3, 5\], \[11, 11\], \[13, 15\]\]; excerpt anchor line 1. raw response SHA-256 a6a3741a64527ae20026b7880e37af5de88e8ae4dcfed81eb19620c674b6e272.

  > # HumanEval: Hand-Written Evaluation Set

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

Approved evidence · As of 10 Nov 2026

[HumanEval documentation snapshot openai/human-eval @ b9453e8f1865](https://sciencetostartup.com/research/benchmarks/benchmark-version.humaneval.b9453e8f1865/) · benchmark task: HumanEval computes per-problem pass@k estimates from generated-sample counts and correct counts, then averages only when each problem has at least k samples.

Permanent record ID: [repair20261111.claim.current-reference028](https://sciencetostartup.com/research/data/assertions/f/#assertion-repair20261111.claim.current-reference028)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. This is source inspection; no model inference or metric reproduction was performed.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [HumanEval — human_eval/evaluation.py](https://sciencetostartup.com/research/data/sources/a/#source-repair20261111.source.current-reference028.1) Locator: raw_utf8_lf LF lines13-36 inclusive; manifestation SHA-256 e926d5e9b8f1ec040096cd5952e8cf79f8dc0b7fb80ba6667ce604ffea0397bc; raw_utf8_lf LF lines78-90 inclusive; manifestation SHA-256 e926d5e9b8f1ec040096cd5952e8cf79f8dc0b7fb80ba6667ce604ffea0397bc. Coordinates use exact LF splitting, no trimming; raw response SHA-256 e926d5e9b8f1ec040096cd5952e8cf79f8dc0b7fb80ba6667ce604ffea0397bc. Extraction recipe and complete support spans pinned in citation-repairs-finish-2026-11-11 manifestation sidecar.

  > if (total \>= k).all()

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  /root/citation_repairs_blind_adversarial:blind-adversarial-2026-11-11-v1
- Author: pass · 11 Nov 2026
  /root/citation_repairs_finish_owner
- Source verifier: pass · 11 Nov 2026
  /root/citation_repairs_blind_verifier:citation-repairs-blind-verifier-2026-11-11

## Connected evidence

- [HumanEval — LICENSE](https://sciencetostartup.com/research/data/sources/e/#source-cohort4.dataset.source.humaneval.license)
- [HumanEval — README.md](https://sciencetostartup.com/research/data/sources/1/#source-cohort4.dataset.source.humaneval.prediction-format)
- [HumanEval — human_eval/evaluation.py](https://sciencetostartup.com/research/data/sources/d/#source-cohort4.dataset.source.humaneval.runtime)
- [HumanEval — README.md](https://sciencetostartup.com/research/data/sources/c/#source-cohort4.dataset.source.humaneval.task-origin)
- [HumanEval — README.md](https://sciencetostartup.com/research/data/sources/4/#source-identity.source.benchmark.humaneval)
- [HumanEval — human_eval/evaluation.py](https://sciencetostartup.com/research/data/sources/a/#source-repair20261111.source.current-reference028.1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark-version.humaneval.b9453e8f1865&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark-version.humaneval.b9453e8f1865%2F&title=HumanEval%20documentation%20snapshot%20openai%2Fhuman-eval%20%40%20b9453e8f1865#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark-version.humaneval.b9453e8f1865%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark-version.humaneval.b9453e8f1865%2F%20%C2%B7%20HumanEval%20documentation%20snapshot%20openai%2Fhuman-eval%20%40%20b9453e8f1865) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
