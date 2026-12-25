---
title: "UltraFeedback pinned release"
description: "UltraFeedback pinned release: The repository documents a December 2023 correction of faulty overall-score values using fine-grained-score thresholds…"
canonical: "https://sciencetostartup.com/research/datasets/dataset-release.ultrafeedback.40b4365/"
url: "https://sciencetostartup.com/research/datasets/dataset-release.ultrafeedback.40b4365/"
last-updated: "2026-11-10"
---

# UltraFeedback pinned release

Approved evidence



dataset-release.ultrafeedback.40b4365

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Source-version metadata and scoped assertions; only the unchanged assertions with three separate passing AI reviews are approved.

**Review depth**

full source

**Disposition**

included

**artifact**

https://huggingface.co/datasets/openbmb/UltraFeedback/resolve/40b436560ca83a8dba36114c22ab3c66e43f6d5e/README.md

**source_version**

40b436560ca83a8dba36114c22ab3c66e43f6d5e

## Approved findings

Approved evidence · As of 10 Nov 2026

[UltraFeedback pinned release](https://sciencetostartup.com/research/datasets/dataset-release.ultrafeedback.40b4365/) documents [UltraFeedback](https://sciencetostartup.com/research/datasets/dataset.ultrafeedback/).

Permanent record ID: [identity.claim.dataset.ultrafeedback](https://sciencetostartup.com/research/data/assertions/3/#assertion-identity.claim.dataset.ultrafeedback)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [UltraFeedback dataset card](https://sciencetostartup.com/research/data/sources/b/#source-identity.source.dataset.ultrafeedback) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[10, 13\], \[19, 19\], \[21, 23\]\]; excerpt anchor line 21. raw response SHA-256 70a22b5659215ab738b9dfd0dc6bd40d3bb040bf846b4e34955358f30625a4f7.

  > UltraFeedback consists of 64k prompts

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

Approved evidence · As of 10 Nov 2026

[UltraFeedback pinned release](https://sciencetostartup.com/research/datasets/dataset-release.ultrafeedback.40b4365/) · filtered: The repository documents a December 2023 correction of faulty overall-score values using fine-grained-score thresholds and re-annotation for remaining cases.

Permanent record ID: [next.claim.ultrafeedback.correction](https://sciencetostartup.com/research/data/assertions/4/#assertion-next.claim.ultrafeedback.correction)

- README-level evidence only; named implementation path returned 404 at this commit.
- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.

Source records

- [UltraFeedback creator repository README](https://sciencetostartup.com/research/data/sources/2/#source-next.revised.source.readme.gh.ultrafeedback.L19-29) Locator: Dated News and Update / overall-score correction; raw UTF-8 LF lines 19-29 inclusive

  > faulty completions

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

Approved evidence · As of 10 Nov 2026

[UltraFeedback pinned release](https://sciencetostartup.com/research/datasets/dataset-release.ultrafeedback.40b4365/) · labeled: GPT-4 annotates completions for instruction-following, truthfulness, honesty and helpfulness, providing numerical and textual feedback.

Permanent record ID: [next.claim.ultrafeedback.model_feedback](https://sciencetostartup.com/research/data/assertions/5/#assertion-next.claim.ultrafeedback.model_feedback)

- Model-generated labels; not human annotation by a workforce provider.
- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.

Source records

- [UltraFeedback dataset card](https://sciencetostartup.com/research/data/sources/3/#source-next.revised.source.card.hf.ultrafeedback.L17-23) Locator: Introduction and Features / feedback type; raw UTF-8 LF lines 17-23 inclusive

  > GPT-4 to annotate

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

Approved evidence · As of 10 Nov 2026

[UltraFeedback pinned release](https://sciencetostartup.com/research/datasets/dataset-release.ultrafeedback.40b4365/) · derived from: The creator samples instructions from UltraChat, ShareGPT, Evol-Instruct, TruthfulQA, FalseQA and FLAN, then samples four models from a 17-model pool per instruction.

Permanent record ID: [next.claim.ultrafeedback.sources](https://sciencetostartup.com/research/data/assertions/e/#assertion-next.claim.ultrafeedback.sources)

- No transitive supplier attribution is inferred from upstream datasets.
- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.

Source records

- [UltraFeedback dataset card](https://sciencetostartup.com/research/data/sources/1/#source-next.revised.source.card.hf.ultrafeedback.L29-61) Locator: Instruction, Model, and Principle Sampling; raw UTF-8 LF lines 29-61 inclusive

  > pool of 17 models

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

## Connected evidence

- [UltraFeedback dataset card](https://sciencetostartup.com/research/data/sources/b/#source-identity.source.dataset.ultrafeedback)
- [UltraFeedback dataset card](https://sciencetostartup.com/research/data/sources/3/#source-next.revised.source.card.hf.ultrafeedback.L17-23)
- [UltraFeedback dataset card](https://sciencetostartup.com/research/data/sources/1/#source-next.revised.source.card.hf.ultrafeedback.L29-61)
- [UltraFeedback creator repository README](https://sciencetostartup.com/research/data/sources/2/#source-next.revised.source.readme.gh.ultrafeedback.L19-29)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=dataset-release.ultrafeedback.40b4365&edition=research-2026-11-12.1&record=%2Fresearch%2Fdatasets%2Fdataset-release.ultrafeedback.40b4365%2F&title=UltraFeedback%20pinned%20release#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20dataset-release.ultrafeedback.40b4365%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fdatasets%2Fdataset-release.ultrafeedback.40b4365%2F%20%C2%B7%20UltraFeedback%20pinned%20release) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
