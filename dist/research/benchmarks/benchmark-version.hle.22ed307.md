---
title: "Humanity’s Last Exam creator documentation at 22ed307"
description: "Humanity’s Last Exam creator documentation at 22ed307: The pinned HLE repository contains an MIT license."
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark-version.hle.22ed307/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark-version.hle.22ed307/"
last-updated: "2026-11-10"
---

# Humanity’s Last Exam creator documentation at 22ed307

Approved evidence



benchmark-version.hle.22ed307

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Creator-maintained family/release documentation received separate AI source-content review of construction, label origin, format, evaluation conditions and stated access/license limitations. This is documentation review, not download or independent recount of corpus rows. The pinned release and parent family remain distinct; rights conflicts and version-specific unknowns are preserved in approved assertions.

**Review depth**

full source

**Disposition**

included

**artifact**

https://raw.githubusercontent.com/centerforaisafety/hle/22ed3074b1e7b134bcbc09028d0ba320839b0655/README.md

**repository_commit**

22ed3074b1e7b134bcbc09028d0ba320839b0655

## Approved findings

Approved evidence · As of 10 Nov 2026

[Humanity’s Last Exam creator documentation at 22ed307](https://sciencetostartup.com/research/benchmarks/benchmark-version.hle.22ed307/) · licenses: The pinned HLE repository contains an MIT license.

Permanent record ID: [cohort2.dataset.claim.hle.code-license](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort2.dataset.claim.hle.code-license)

- This code/repository declaration does not establish the license of unretrieved HLE question content.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [Humanity’s Last Exam LICENSE](https://sciencetostartup.com/research/data/sources/d/#source-cohort2.dataset.source.hle-license.L1-21) Locator: Repository LICENSE; raw UTF-8 LF lines 1-21 inclusive

  > MIT License

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  /root/dataset_cohort2_adversarial:d9ecfeaa-44f1-474a-8331-a881e36c17e0
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:revision002:b2b4c74f-5bf7-4fa4-b2e8-97a8deb67235
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:31cd6b93-7303-4876-abf0-921f9a6442e5

Approved evidence · As of 10 Nov 2026

[Humanity’s Last Exam creator documentation at 22ed307](https://sciencetostartup.com/research/benchmarks/benchmark-version.hle.22ed307/) · benchmark task: The documented simple evaluation defaults to temperature zero and advises at least 8,192 completion tokens for reasoning models.

Permanent record ID: [cohort2.dataset.claim.hle.generation-conditions](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort2.dataset.claim.hle.generation-conditions)

- Token budget and generation settings affect comparability; the packet contains no inference run.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [Humanity’s Last Exam README.md](https://sciencetostartup.com/research/data/sources/a/#source-cohort2.dataset.source.hle.L31-45) Locator: Simple Evaluation; raw UTF-8 LF lines 31-45 inclusive

  > temperature

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[Humanity’s Last Exam creator documentation at 22ed307](https://sciencetostartup.com/research/benchmarks/benchmark-version.hle.22ed307/) · benchmark task: The pinned evaluator defaults to o3-mini-2025-01-31 and asks the judge to extract the final answer and compare it with the provided correct answer.

Permanent record ID: [cohort2.dataset.claim.hle.judge](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort2.dataset.claim.hle.judge)

- The prompt explicitly tells the judge not to solve the problem; this is code inspection, not proof of judge accuracy.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [Humanity’s Last Exam hle_eval/run_judge_results.py](https://sciencetostartup.com/research/data/sources/e/#source-cohort2.dataset.source.hle-judge.L16-33) Locator: JUDGE_PROMPT criteria; raw UTF-8 LF lines 16-33 inclusive

  > extracted_final_answer
- [Humanity’s Last Exam hle_eval/run_judge_results.py](https://sciencetostartup.com/research/data/sources/d/#source-cohort2.dataset.source.hle-judge.L193-199) Locator: Judge CLI default; raw UTF-8 LF lines 193-199 inclusive

  > o3-mini-2025-01-31

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[Humanity’s Last Exam creator documentation at 22ed307](https://sciencetostartup.com/research/benchmarks/benchmark-version.hle.22ed307/) · documents: The README overview describes 2,500 questions, while its sample evaluation output displays n = 2700.

Permanent record ID: [cohort2.dataset.claim.hle.readme-count-gap](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort2.dataset.claim.hle.readme-count-gap)

- The discrepancy is retained as a version/comparability gap; the sample output is not treated as the current dataset size.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [Humanity’s Last Exam README.md](https://sciencetostartup.com/research/data/sources/d/#source-cohort2.dataset.source.hle.L9-9) Locator: Overview question count; raw UTF-8 LF lines 9-9 inclusive

  > 2,500 questions
- [Humanity’s Last Exam README.md](https://sciencetostartup.com/research/data/sources/2/#source-cohort2.dataset.source.hle.L49-54) Locator: Sample output; raw UTF-8 LF lines 49-54 inclusive

  > n = 2700

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[Humanity’s Last Exam creator documentation at 22ed307](https://sciencetostartup.com/research/benchmarks/benchmark-version.hle.22ed307/) · benchmark task: The creator README describes HLE as a multimodal benchmark with 2,500 expert-developed multiple-choice and short-answer questions across dozens of subjects.

Permanent record ID: [cohort2.dataset.claim.hle.task](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort2.dataset.claim.hle.task)

- The count is a creator README description, not a recomputed current HF row count or verified question quality result.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [Humanity’s Last Exam README.md](https://sciencetostartup.com/research/data/sources/d/#source-cohort2.dataset.source.hle.L9-9) Locator: HLE overview; raw UTF-8 LF lines 9-9 inclusive

  > 2,500 questions

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[Humanity’s Last Exam creator documentation at 22ed307](https://sciencetostartup.com/research/benchmarks/benchmark-version.hle.22ed307/) documents [Humanity’s Last Exam](https://sciencetostartup.com/research/benchmarks/benchmark.hle/).

Permanent record ID: [identity.claim.benchmark.hle](https://sciencetostartup.com/research/data/assertions/f/#assertion-identity.claim.benchmark.hle)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [Humanity’s Last Exam README.md](https://sciencetostartup.com/research/data/sources/8/#source-identity.source.benchmark.hle) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[3, 3\], \[5, 5\], \[7, 7\], \[15, 15\], \[17, 17\]\]; excerpt anchor line 3. raw response SHA-256 fd3bd0049e1a2b39244d8240a63d0ccfe037b0b6e5979d5826e1d1cf4203ee88.

  > # Humanity's Last Exam

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [Humanity’s Last Exam hle_eval/run_judge_results.py](https://sciencetostartup.com/research/data/sources/e/#source-cohort2.dataset.source.hle-judge.L16-33)
- [Humanity’s Last Exam hle_eval/run_judge_results.py](https://sciencetostartup.com/research/data/sources/d/#source-cohort2.dataset.source.hle-judge.L193-199)
- [Humanity’s Last Exam LICENSE](https://sciencetostartup.com/research/data/sources/d/#source-cohort2.dataset.source.hle-license.L1-21)
- [Humanity’s Last Exam README.md](https://sciencetostartup.com/research/data/sources/a/#source-cohort2.dataset.source.hle.L31-45)
- [Humanity’s Last Exam README.md](https://sciencetostartup.com/research/data/sources/2/#source-cohort2.dataset.source.hle.L49-54)
- [Humanity’s Last Exam README.md](https://sciencetostartup.com/research/data/sources/d/#source-cohort2.dataset.source.hle.L9-9)
- [Humanity’s Last Exam README.md](https://sciencetostartup.com/research/data/sources/8/#source-identity.source.benchmark.hle)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark-version.hle.22ed307&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark-version.hle.22ed307%2F&title=Humanity%E2%80%99s%20Last%20Exam%20creator%20documentation%20at%2022ed307#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark-version.hle.22ed307%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark-version.hle.22ed307%2F%20%C2%B7%20Humanity%E2%80%99s%20Last%20Exam%20creator%20documentation%20at%2022ed307) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
