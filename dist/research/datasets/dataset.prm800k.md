---
title: "PRM800K"
description: "PRM800K: The paper describes the full unfiltered PRM800K release as 1,085,590 step-level labels over 101,599 solutions; the filtered training data…"
canonical: "https://sciencetostartup.com/research/datasets/dataset.prm800k/"
url: "https://sciencetostartup.com/research/datasets/dataset.prm800k/"
last-updated: "2026-11-10"
---

# PRM800K

Approved evidence



dataset.prm800k

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Creator-maintained family/release documentation received separate AI source-content review of construction, label origin, format, evaluation conditions and stated access/license limitations. This is documentation review, not download or independent recount of corpus rows. The pinned release and parent family remain distinct; rights conflicts and version-specific unknowns are preserved in approved assertions.

**Review depth**

full source

**Disposition**

included

## Approved findings

Approved evidence · As of 10 Nov 2026

[PRM800K as described in arXiv 2305.20050v1](https://sciencetostartup.com/research/datasets/dataset-release.prm800k.arxiv2305.20050v1/) · dataset size: The paper describes the full unfiltered PRM800K release as 1,085,590 step-level labels over 101,599 solutions; the filtered training data contains about 800,000 labels over 75,000 solutions.

Permanent record ID: [cohort2.claim.process.raw-filtered-size](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort2.claim.process.raw-filtered-size)

- These are paper-described raw versus filtered populations, not an independently counted downloaded release.
- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific paper report; no experiment or dataset record inspection was reproduced by this author.

Source records

- [Let's Verify Step by Step](https://sciencetostartup.com/research/data/sources/f/#source-cohort2.source.process.raw-filtered-size) Locator: Physical PDF p17; B PRM800K; excerpt at physical p17, pdftotext-layout line 2 (1-based).

  > 1,085,590 step-level labels

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  252814bd-ad13-49ab-92d2-a5ce7eb7a170
- Author: pass · 9 Nov 2026
  sts-paper-cohort2-author-revision002-faa01c3b-48ab-4404-b988-087d7efec0ad
- Source verifier: pass · 9 Nov 2026
  sts-paper-cohort2-source-verifier-revision002-7980168c-29ea-4faa-a251-93374ad75153

Approved evidence · As of 10 Nov 2026

[PRM800K as described in arXiv 2305.20050v1](https://sciencetostartup.com/research/datasets/dataset-release.prm800k.arxiv2305.20050v1/) · human annotation: Human labelers provide positive, negative or neutral judgments on steps in model-generated MATH solutions.

Permanent record ID: [cohort2.claim.process.step-labels](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort2.claim.process.step-labels)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific paper report; no experiment or dataset record inspection was reproduced by this author.

Source records

- [Let's Verify Step by Step](https://sciencetostartup.com/research/data/sources/2/#source-cohort2.source.process.step-labels) Locator: Physical PDF p4; 2.4 Data Collection; excerpt at physical p4, pdftotext-layout line 20 (1-based).

  > positive, negative,

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  252814bd-ad13-49ab-92d2-a5ce7eb7a170
- Author: pass · 9 Nov 2026
  sts-paper-cohort2-author-revision002-faa01c3b-48ab-4404-b988-087d7efec0ad
- Source verifier: pass · 9 Nov 2026
  sts-paper-cohort2-source-verifier-revision002-7980168c-29ea-4faa-a251-93374ad75153

Approved evidence · As of 10 Nov 2026

[PRM800K creator documentation at 7ecc794](https://sciencetostartup.com/research/datasets/dataset-release.prm800k.7ecc794/) · evaluates on: The repository documents a nonstandard MATH split adding 4,500 original test problems to training and evaluating on the remaining 500 held-out problems.

Permanent record ID: [cohort2.dataset.claim.prm800k.evaluation-split](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort2.dataset.claim.prm800k.evaluation-split)

- Results under this split must not be presented as evaluation on the full original MATH test set.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [PRM800K README.md](https://sciencetostartup.com/research/data/sources/e/#source-cohort2.dataset.source.prm800k.L197-203) Locator: MATH Splits; raw UTF-8 LF lines 197-203 inclusive

  > nonstandard MATH train/test split

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[PRM800K creator documentation at 7ecc794](https://sciencetostartup.com/research/datasets/dataset-release.prm800k.7ecc794/) · dataset size: PRM800K is documented as 800,000 step-level correctness labels on model-generated solutions to MATH problems.

Permanent record ID: [cohort2.dataset.claim.prm800k.labels](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort2.dataset.claim.prm800k.labels)

- The count is labels rather than distinct questions or complete solutions, and it is creator-reported.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [PRM800K README.md](https://sciencetostartup.com/research/data/sources/7/#source-cohort2.dataset.source.prm800k.L1-7) Locator: Introduction; raw UTF-8 LF lines 1-7 inclusive

  > 800,000 step-level correctness labels

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[PRM800K creator documentation at 7ecc794](https://sciencetostartup.com/research/datasets/dataset-release.prm800k.7ecc794/) · human annotation: The README describes human step ratings of -1, 0 or +1 and permits a human-written replacement step in phase 1 when all completions were rated -1.

Permanent record ID: [cohort2.dataset.claim.prm800k.rating-schema](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort2.dataset.claim.prm800k.rating-schema)

- Human corrections in phase 1 are distinct from original model-generated trajectories; phase 2 human_completion is null.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [PRM800K README.md](https://sciencetostartup.com/research/data/sources/a/#source-cohort2.dataset.source.prm800k.L80-106) Locator: Annotated label schema; raw UTF-8 LF lines 80-106 inclusive

  > human data

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[PRM800K creator documentation at 7ecc794](https://sciencetostartup.com/research/datasets/dataset-release.prm800k.7ecc794/) · licenses: The pinned PRM800K repository contains an MIT license.

Permanent record ID: [cohort2.dataset.claim.prm800k.repository-license](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort2.dataset.claim.prm800k.repository-license)

- Repository licensing is recorded separately from unresolved upstream MATH content rights; corpus bytes were not retrieved.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [PRM800K LICENSE](https://sciencetostartup.com/research/data/sources/9/#source-cohort2.dataset.source.prm800k-license.L1-21) Locator: Repository LICENSE; raw UTF-8 LF lines 1-21 inclusive

  > MIT License

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[PRM800K creator documentation at 7ecc794](https://sciencetostartup.com/research/datasets/dataset-release.prm800k.7ecc794/) · documents: The documented annotation schema reserves common gold-labeled solutions for quality control and 30 initial screening questions for base task performance.

Permanent record ID: [cohort2.dataset.claim.prm800k.screening](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort2.dataset.claim.prm800k.screening)

- Schema documentation establishes the described QC design, not measured annotator reliability.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [PRM800K README.md](https://sciencetostartup.com/research/data/sources/3/#source-cohort2.dataset.source.prm800k.L29-41) Locator: Generation and screening schema; raw UTF-8 LF lines 29-41 inclusive

  > quality control

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[PRM800K creator documentation at 7ecc794](https://sciencetostartup.com/research/datasets/dataset-release.prm800k.7ecc794/) documents [PRM800K](https://sciencetostartup.com/research/datasets/dataset.prm800k/).

Permanent record ID: [identity.claim.dataset.prm800k](https://sciencetostartup.com/research/data/assertions/0/#assertion-identity.claim.dataset.prm800k)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [PRM800K README.md](https://sciencetostartup.com/research/data/sources/1/#source-identity.source.dataset.prm800k) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[1, 1\], \[3, 3\], \[5, 5\], \[7, 7\]\]; excerpt anchor line 1. raw response SHA-256 a721d8d35cd77c128352acb3378dd32c223a41b5d0f6ca2e8b85fb4bfe88b5fe.

  > # PRM800K: A Process Supervision Dataset

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [PRM800K README.md](https://sciencetostartup.com/research/data/sources/1/#source-identity.source.dataset.prm800k)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=dataset.prm800k&edition=research-2026-11-12.1&record=%2Fresearch%2Fdatasets%2Fdataset.prm800k%2F&title=PRM800K#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20dataset.prm800k%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fdatasets%2Fdataset.prm800k%2F%20%C2%B7%20PRM800K) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Modality**

text

**Workflow**

dataset_creation
