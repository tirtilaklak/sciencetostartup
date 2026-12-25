---
title: "UltraInteract creator documentation at 3692843"
description: "UltraInteract creator documentation at 3692843: The pairwise card declares an MIT license."
canonical: "https://sciencetostartup.com/research/datasets/dataset-release.ultrainteract.3692843/"
url: "https://sciencetostartup.com/research/datasets/dataset-release.ultrainteract.3692843/"
last-updated: "2026-11-10"
---

# UltraInteract creator documentation at 3692843

Approved evidence



dataset-release.ultrainteract.3692843

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Creator-maintained family/release documentation received separate AI source-content review of construction, label origin, format, evaluation conditions and stated access/license limitations. This is documentation review, not download or independent recount of corpus rows. The pinned release and parent family remain distinct; rights conflicts and version-specific unknowns are preserved in approved assertions.

**Review depth**

full source

**Disposition**

included

**artifact**

https://huggingface.co/datasets/openbmb/UltraInteract_pair/raw/3692843c72c3a297c7914cdf76c0ffce5e38a234/README.md

**repository_commit**

3692843c72c3a297c7914cdf76c0ffce5e38a234

## Approved findings

Approved evidence · As of 10 Nov 2026

[UltraInteract creator documentation at 3692843](https://sciencetostartup.com/research/datasets/dataset-release.ultrainteract.3692843/) · licenses: The pairwise card declares an MIT license.

Permanent record ID: [cohort2.dataset.claim.ultrainteract.license](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort2.dataset.claim.ultrainteract.license)

- The declaration is scoped to this distribution; linked source-dataset licenses were not exhaustively reviewed.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [UltraInteract README.md](https://sciencetostartup.com/research/data/sources/5/#source-cohort2.dataset.source.ultrainteract.L1-10) Locator: YAML license declaration; raw UTF-8 LF lines 1-10 inclusive

  > license: mit

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[UltraInteract creator documentation at 3692843](https://sciencetostartup.com/research/datasets/dataset-release.ultrainteract.3692843/) · documents: The pinned pairwise distribution declares 219,522 training examples with trajectory, chosen, rejected, id and parent_id fields.

Permanent record ID: [cohort2.dataset.claim.ultrainteract.pair-schema](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort2.dataset.claim.ultrainteract.pair-schema)

- This is card metadata, not a parquet row count; parent_id groups actions from the same instruction.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [UltraInteract README.md](https://sciencetostartup.com/research/data/sources/e/#source-cohort2.dataset.source.ultrainteract.L11-36) Locator: dataset_info features and splits; raw UTF-8 LF lines 11-36 inclusive

  > 219522
- [UltraInteract README.md](https://sciencetostartup.com/research/data/sources/c/#source-cohort2.dataset.source.ultrainteract.L72-75) Locator: Dataset Format (Preference Learning), parent_id comment; raw UTF-8 LF lines 72-75 inclusive

  > same parent_id have the same instruction

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  /root/dataset_cohort2_adversarial:d9ecfeaa-44f1-474a-8331-a881e36c17e0
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:revision002:b2b4c74f-5bf7-4fa4-b2e8-97a8deb67235
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:31cd6b93-7303-4876-abf0-921f9a6442e5

Approved evidence · As of 10 Nov 2026

[UltraInteract creator documentation at 3692843](https://sciencetostartup.com/research/datasets/dataset-release.ultrainteract.3692843/) · dataset size: The card reports approximately 86K instructions, 286K correct answers and 219K preference pairs.

Permanent record ID: [cohort2.dataset.claim.ultrainteract.reported-size](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort2.dataset.claim.ultrainteract.reported-size)

- Rounded card counts describe different units and are not independent family counts.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [UltraInteract README.md](https://sciencetostartup.com/research/data/sources/2/#source-cohort2.dataset.source.ultrainteract.L62-64) Locator: Stats; raw UTF-8 LF lines 62-64 inclusive

  > 86k instructions

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[UltraInteract creator documentation at 3692843](https://sciencetostartup.com/research/datasets/dataset-release.ultrainteract.3692843/) · uses training: Correct actions and correct-ending trajectories are described as SFT material; paired correct and incorrect nodes or trajectories support preference learning.

Permanent record ID: [cohort2.dataset.claim.ultrainteract.training-forms](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort2.dataset.claim.ultrainteract.training-forms)

- These are documented intended data uses, not a claim that every downstream model used both manifestations.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [UltraInteract README.md](https://sciencetostartup.com/research/data/sources/4/#source-cohort2.dataset.source.ultrainteract.L54-55) Locator: Structure; raw UTF-8 LF lines 54-55 inclusive

  > Paired

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[UltraInteract creator documentation at 3692843](https://sciencetostartup.com/research/datasets/dataset-release.ultrainteract.3692843/) · documents: UltraInteract is documented as reasoning preference trees combining reasoning chains, environment interaction trajectories, critique and pairwise data.

Permanent record ID: [cohort2.dataset.claim.ultrainteract.tree](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort2.dataset.claim.ultrainteract.tree)

- Actor generation, environment observations and critique are distinct stages; none establishes human-authored preference labels.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [UltraInteract README.md](https://sciencetostartup.com/research/data/sources/5/#source-cohort2.dataset.source.ultrainteract.L44-59) Locator: Introduction and Structure; raw UTF-8 LF lines 44-59 inclusive

  > preference tree

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[UltraInteract creator documentation at 3692843](https://sciencetostartup.com/research/datasets/dataset-release.ultrainteract.3692843/) documents [UltraInteract](https://sciencetostartup.com/research/datasets/dataset.ultrainteract/).

Permanent record ID: [identity.claim.dataset.ultrainteract](https://sciencetostartup.com/research/data/assertions/0/#assertion-identity.claim.dataset.ultrainteract)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [UltraInteract README.md](https://sciencetostartup.com/research/data/sources/b/#source-identity.source.dataset.ultrainteract) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[40, 40\], \[42, 44\], \[54, 56\], \[58, 58\]\]; excerpt anchor line 55. raw response SHA-256 016a683bb4e42f14a8a96963ed541d6be23710a6e9c7c5c0f0bd4bcf7038ee91.

  > UltraInteract collects a preference tree for each instruction

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [UltraInteract README.md](https://sciencetostartup.com/research/data/sources/5/#source-cohort2.dataset.source.ultrainteract.L1-10)
- [UltraInteract README.md](https://sciencetostartup.com/research/data/sources/e/#source-cohort2.dataset.source.ultrainteract.L11-36)
- [UltraInteract README.md](https://sciencetostartup.com/research/data/sources/5/#source-cohort2.dataset.source.ultrainteract.L44-59)
- [UltraInteract README.md](https://sciencetostartup.com/research/data/sources/4/#source-cohort2.dataset.source.ultrainteract.L54-55)
- [UltraInteract README.md](https://sciencetostartup.com/research/data/sources/2/#source-cohort2.dataset.source.ultrainteract.L62-64)
- [UltraInteract README.md](https://sciencetostartup.com/research/data/sources/c/#source-cohort2.dataset.source.ultrainteract.L72-75)
- [UltraInteract README.md](https://sciencetostartup.com/research/data/sources/b/#source-identity.source.dataset.ultrainteract)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=dataset-release.ultrainteract.3692843&edition=research-2026-11-12.1&record=%2Fresearch%2Fdatasets%2Fdataset-release.ultrainteract.3692843%2F&title=UltraInteract%20creator%20documentation%20at%203692843#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20dataset-release.ultrainteract.3692843%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fdatasets%2Fdataset-release.ultrainteract.3692843%2F%20%C2%B7%20UltraInteract%20creator%20documentation%20at%203692843) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
