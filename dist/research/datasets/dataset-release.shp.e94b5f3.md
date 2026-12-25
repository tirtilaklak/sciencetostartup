---
title: "SHP pinned Reddit preference release"
description: "SHP pinned Reddit preference release: SHP uses naturally occurring human-written Reddit posts/comments and collectively inferred preference labels…"
canonical: "https://sciencetostartup.com/research/datasets/dataset-release.shp.e94b5f3/"
url: "https://sciencetostartup.com/research/datasets/dataset-release.shp.e94b5f3/"
last-updated: "2026-11-10"
---

# SHP pinned Reddit preference release

Approved evidence



dataset-release.shp.e94b5f3

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Source-version metadata and scoped assertions; only the unchanged assertions with three separate passing AI reviews are approved.

**Review depth**

full source

**Disposition**

included

**artifact**

https://huggingface.co/datasets/stanfordnlp/SHP/resolve/e94b5f32602712d78ed494fe79105b1959396686/README.md

**source_version**

e94b5f32602712d78ed494fe79105b1959396686

## Approved findings

Approved evidence · As of 10 Nov 2026

[SHP pinned Reddit preference release](https://sciencetostartup.com/research/datasets/dataset-release.shp.e94b5f3/) documents [Stanford Human Preferences (SHP)](https://sciencetostartup.com/research/datasets/dataset.shp/).

Permanent record ID: [identity.claim.dataset.shp](https://sciencetostartup.com/research/data/assertions/2/#assertion-identity.claim.dataset.shp)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [Stanford Human Preferences dataset card](https://sciencetostartup.com/research/data/sources/9/#source-identity.source.dataset.shp) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[19, 19\], \[21, 21\], \[23, 23\], \[25, 26\]\]; excerpt anchor line 19. raw response SHA-256 533784230dff4330073a69fec9464de80d01f9285f8e88e41f25bb033d407508.

  > # 🚢  Stanford Human Preferences Dataset (SHP)

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

Approved evidence · As of 10 Nov 2026

[SHP pinned Reddit preference release](https://sciencetostartup.com/research/datasets/dataset-release.shp.e94b5f3/) · human annotation: SHP uses naturally occurring human-written Reddit posts/comments and collectively inferred preference labels rather than separately elicited individual pairwise ratings.

Permanent record ID: [next.claim.shp.collective_preferences](https://sciencetostartup.com/research/data/assertions/5/#assertion-next.claim.shp.collective_preferences)

- Do not assert the disputed timestamp-ordering direction.
- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.

Source records

- [Stanford Human Preferences dataset card](https://sciencetostartup.com/research/data/sources/1/#source-next.revised.source.card.hf.shp.L26-34) Locator: Summary / collective preference and human text; raw UTF-8 LF lines 26-34 inclusive

  > naturally occurring and human-written

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

Approved evidence · As of 10 Nov 2026

[SHP pinned Reddit preference release](https://sciencetostartup.com/research/datasets/dataset-release.shp.e94b5f3/) · access terms: The card documents Reddit scraping terms and user ownership but does not grant a standard permissive dataset license.

Permanent record ID: [next.claim.shp.license](https://sciencetostartup.com/research/data/assertions/4/#assertion-next.claim.shp.license)

- Description of inspected terms only; current third-party legal rights were not independently adjudicated.
- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.

Source records

- [Stanford Human Preferences dataset card](https://sciencetostartup.com/research/data/sources/b/#source-next.revised.source.card.hf.shp.L239-247) Locator: License / terms discussion; raw UTF-8 LF lines 239-247 inclusive

  > without any direct communication

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

Approved evidence · As of 10 Nov 2026

[SHP pinned Reddit preference release](https://sciencetostartup.com/research/datasets/dataset-release.shp.e94b5f3/) · filtered: SHP splits by post ID and includes 385,563 preference pairs across 18 subreddits, with 348,718 train, 18,436 validation and 18,409 test pairs in the card table.

Permanent record ID: [next.claim.shp.split](https://sciencetostartup.com/research/data/assertions/e/#assertion-next.claim.shp.split)

- Counts are card-table values, not independently re-counted data rows.
- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.

Source records

- [Stanford Human Preferences dataset card](https://sciencetostartup.com/research/data/sources/1/#source-next.revised.source.card.hf.shp.L112-141) Locator: Dataset Design / Domain Selection and full split table; raw UTF-8 LF lines 112-141 inclusive

  > 385563

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

## Connected evidence

- [Stanford Human Preferences dataset card](https://sciencetostartup.com/research/data/sources/9/#source-identity.source.dataset.shp)
- [Stanford Human Preferences dataset card](https://sciencetostartup.com/research/data/sources/1/#source-next.revised.source.card.hf.shp.L112-141)
- [Stanford Human Preferences dataset card](https://sciencetostartup.com/research/data/sources/b/#source-next.revised.source.card.hf.shp.L239-247)
- [Stanford Human Preferences dataset card](https://sciencetostartup.com/research/data/sources/1/#source-next.revised.source.card.hf.shp.L26-34)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=dataset-release.shp.e94b5f3&edition=research-2026-11-12.1&record=%2Fresearch%2Fdatasets%2Fdataset-release.shp.e94b5f3%2F&title=SHP%20pinned%20Reddit%20preference%20release#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20dataset-release.shp.e94b5f3%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fdatasets%2Fdataset-release.shp.e94b5f3%2F%20%C2%B7%20SHP%20pinned%20Reddit%20preference%20release) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
