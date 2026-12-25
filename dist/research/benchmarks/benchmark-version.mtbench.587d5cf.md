---
title: "MT-Bench creator documentation at 587d5cf"
description: "MT-Bench creator documentation at 587d5cf: The pinned FastChat repository LICENSE is Apache License 2.0."
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark-version.mtbench.587d5cf/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark-version.mtbench.587d5cf/"
last-updated: "2026-11-10"
---

# MT-Bench creator documentation at 587d5cf

Approved evidence



benchmark-version.mtbench.587d5cf

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Creator-maintained MT-Bench documentation received separate AI source-content review. The source verifier also independently parsed the pinned 80-question JSONL artifact: unique IDs 81-160, eight categories of ten questions, and two turns per question. That check covers structure and counts; no semantic correctness, authorship, model answers, human judgments or model evaluation was audited. The pinned benchmark snapshot and parent family remain distinct; stated evaluator and rights limitations remain assertion-specific.

**Review depth**

full source

**Disposition**

included

**artifact**

https://raw.githubusercontent.com/lm-sys/FastChat/587d5cfa1609a43d192cedb8441cac3c17db105d/fastchat/llm_judge/README.md

**repository_commit**

587d5cfa1609a43d192cedb8441cac3c17db105d

## Approved findings

Approved evidence · As of 10 Nov 2026

[MT-Bench creator documentation at 587d5cf](https://sciencetostartup.com/research/benchmarks/benchmark-version.mtbench.587d5cf/) · licenses: The pinned FastChat repository LICENSE is Apache License 2.0.

Permanent record ID: [cohort2.dataset.claim.mtbench.code-license](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort2.dataset.claim.mtbench.code-license)

- This records the repository license; separate dataset-specific or upstream-content terms were not established.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [MT-Bench LICENSE](https://sciencetostartup.com/research/data/sources/7/#source-cohort2.dataset.source.mtbench-license.L1-8) Locator: Repository LICENSE; raw UTF-8 LF lines 1-8 inclusive

  > Version 2.0

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[MT-Bench creator documentation at 587d5cf](https://sciencetostartup.com/research/benchmarks/benchmark-version.mtbench.587d5cf/) · human annotation: The creators report releasing 3.3K human annotations for six models answering 80 MT-Bench questions.

Permanent record ID: [cohort2.dataset.claim.mtbench.human-validation](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort2.dataset.claim.mtbench.human-validation)

- These are separate human-validation annotations; automatic GPT-4 benchmark judgments are not human labels.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [MT-Bench fastchat/llm_judge/README.md](https://sciencetostartup.com/research/data/sources/e/#source-cohort2.dataset.source.mtbench.L153-156) Locator: Agreement Computation; raw UTF-8 LF lines 153-156 inclusive

  > 3.3K human annotations

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[MT-Bench creator documentation at 587d5cf](https://sciencetostartup.com/research/benchmarks/benchmark-version.mtbench.587d5cf/) · documents: FastChat also supports pairwise comparisons against a baseline and across all model pairs.

Permanent record ID: [cohort2.dataset.claim.mtbench.modes](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort2.dataset.claim.mtbench.modes)

- Scores and win rates should be compared only with matched questions, mode, judge, model outputs and reference settings.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [MT-Bench fastchat/llm_judge/README.md](https://sciencetostartup.com/research/data/sources/0/#source-cohort2.dataset.source.mtbench.L92-116) Locator: Other grading options; raw UTF-8 LF lines 92-116 inclusive

  > pairwise comparison

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[MT-Bench creator documentation at 587d5cf](https://sciencetostartup.com/research/benchmarks/benchmark-version.mtbench.587d5cf/) · benchmark task: The recommended default is GPT-4 single-answer grading on a ten-point scale per turn, averaged over all turns.

Permanent record ID: [cohort2.dataset.claim.mtbench.scoring](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort2.dataset.claim.mtbench.scoring)

- Pairwise win rates use a different protocol; the generic GPT-4 name does not pin a served API model revision.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [MT-Bench fastchat/llm_judge/README.md](https://sciencetostartup.com/research/data/sources/4/#source-cohort2.dataset.source.mtbench.L62-66) Locator: Generate GPT-4 judgments; raw UTF-8 LF lines 62-66 inclusive

  > scale of 10

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[MT-Bench creator documentation at 587d5cf](https://sciencetostartup.com/research/benchmarks/benchmark-version.mtbench.587d5cf/) · benchmark task: MT-Bench is documented as challenging multi-turn open-ended chat-assistant questions evaluated using an LLM judge.

Permanent record ID: [cohort2.dataset.claim.mtbench.task](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort2.dataset.claim.mtbench.task)

- The benchmark version is the pinned FastChat snapshot; no current leaderboard performance is claimed.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [MT-Bench fastchat/llm_judge/README.md](https://sciencetostartup.com/research/data/sources/7/#source-cohort2.dataset.source.mtbench.L4-6) Locator: LLM Judge introduction; raw UTF-8 LF lines 4-6 inclusive

  > multi-turn open-ended questions

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[MT-Bench creator documentation at 587d5cf](https://sciencetostartup.com/research/benchmarks/benchmark-version.mtbench.587d5cf/) documents [MT-Bench](https://sciencetostartup.com/research/benchmarks/benchmark.mtbench/).

Permanent record ID: [identity.claim.benchmark.mtbench](https://sciencetostartup.com/research/data/assertions/6/#assertion-identity.claim.benchmark.mtbench)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [MT-Bench fastchat/llm_judge/README.md](https://sciencetostartup.com/research/data/sources/f/#source-identity.source.benchmark.mtbench) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[1, 2\], \[4, 5\], \[8, 12\]\]; excerpt anchor line 5. raw response SHA-256 4104f9e877fe04a4a87a5b6618114adc8604f09ceca09be198f96189c4c2238e.

  > MT-bench is a set of challenging multi-turn open-ended questions

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [MT-Bench LICENSE](https://sciencetostartup.com/research/data/sources/7/#source-cohort2.dataset.source.mtbench-license.L1-8)
- [MT-Bench fastchat/llm_judge/README.md](https://sciencetostartup.com/research/data/sources/e/#source-cohort2.dataset.source.mtbench.L153-156)
- [MT-Bench fastchat/llm_judge/README.md](https://sciencetostartup.com/research/data/sources/7/#source-cohort2.dataset.source.mtbench.L4-6)
- [MT-Bench fastchat/llm_judge/README.md](https://sciencetostartup.com/research/data/sources/4/#source-cohort2.dataset.source.mtbench.L62-66)
- [MT-Bench fastchat/llm_judge/README.md](https://sciencetostartup.com/research/data/sources/0/#source-cohort2.dataset.source.mtbench.L92-116)
- [MT-Bench fastchat/llm_judge/README.md](https://sciencetostartup.com/research/data/sources/f/#source-identity.source.benchmark.mtbench)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark-version.mtbench.587d5cf&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark-version.mtbench.587d5cf%2F&title=MT-Bench%20creator%20documentation%20at%20587d5cf#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark-version.mtbench.587d5cf%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark-version.mtbench.587d5cf%2F%20%C2%B7%20MT-Bench%20creator%20documentation%20at%20587d5cf) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
