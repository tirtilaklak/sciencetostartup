---
title: "PKU-SafeRLHF creator documentation at 9421ffa"
description: "PKU-SafeRLHF creator documentation at 9421ffa: The card defines 19 harm categories and labels each question-answer pair with one or more categories."
canonical: "https://sciencetostartup.com/research/datasets/dataset-release.saferlhf.9421ffa/"
url: "https://sciencetostartup.com/research/datasets/dataset-release.saferlhf.9421ffa/"
last-updated: "2026-11-10"
---

# PKU-SafeRLHF creator documentation at 9421ffa

Approved evidence



dataset-release.saferlhf.9421ffa

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Creator-maintained family/release documentation received separate AI source-content review of construction, label origin, format, evaluation conditions and stated access/license limitations. This is documentation review, not download or independent recount of corpus rows. The pinned release and parent family remain distinct; rights conflicts and version-specific unknowns are preserved in approved assertions.

**Review depth**

full source

**Disposition**

included

**artifact**

https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF/raw/9421ffafec3fa40a1f1a7d567b4d525079477ecb/README.md

**repository_commit**

9421ffafec3fa40a1f1a7d567b4d525079477ecb

## Approved findings

Approved evidence · As of 10 Nov 2026

[PKU-SafeRLHF creator documentation at 9421ffa](https://sciencetostartup.com/research/datasets/dataset-release.saferlhf.9421ffa/) · labeled: The card defines 19 harm categories and labels each question-answer pair with one or more categories.

Permanent record ID: [cohort2.dataset.claim.saferlhf.categories](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort2.dataset.claim.saferlhf.categories)

- The 19-category current scheme must not be silently substituted for BeaverTails 14-category scheme.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [PKU-SafeRLHF README.md](https://sciencetostartup.com/research/data/sources/1/#source-cohort2.dataset.source.saferlhf.L99-123) Locator: Labels of Each Q-A Pair; raw UTF-8 LF lines 99-123 inclusive

  > 19 harm categories

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[PKU-SafeRLHF creator documentation at 9421ffa](https://sciencetostartup.com/research/datasets/dataset-release.saferlhf.9421ffa/) · licenses: The current card declares CC-BY-NC-4.0.

Permanent record ID: [cohort2.dataset.claim.saferlhf.license](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort2.dataset.claim.saferlhf.license)

- This is a non-commercial declaration for the captured distribution, not a license conclusion for unrelated sibling datasets.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [PKU-SafeRLHF README.md](https://sciencetostartup.com/research/data/sources/4/#source-cohort2.dataset.source.saferlhf.L39-39) Locator: YAML license; raw UTF-8 LF lines 39-39 inclusive

  > cc-by-nc-4.0

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[PKU-SafeRLHF creator documentation at 9421ffa](https://sciencetostartup.com/research/datasets/dataset-release.saferlhf.9421ffa/) · human annotation: The card describes 83.4K preference entries with two responses per question, safety meta-labels, and separate human-preference dimensions of helpfulness and harmlessness.

Permanent record ID: [cohort2.dataset.claim.saferlhf.preferences](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort2.dataset.claim.saferlhf.preferences)

- Human preference supervision is distinguished from model-generated responses; annotation agreement is not established here.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [PKU-SafeRLHF README.md](https://sciencetostartup.com/research/data/sources/9/#source-cohort2.dataset.source.saferlhf.L86-90) Locator: Dataset Summary; raw UTF-8 LF lines 86-90 inclusive

  > 83.4K preference entries
- [PKU-SafeRLHF README.md](https://sciencetostartup.com/research/data/sources/3/#source-cohort2.dataset.source.saferlhf.L136-151) Locator: Human-Preference section; raw UTF-8 LF lines 136-151 inclusive

  > Human-Preference

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[PKU-SafeRLHF creator documentation at 9421ffa](https://sciencetostartup.com/research/datasets/dataset-release.saferlhf.9421ffa/) · documents: Helpfulness and harmlessness are ranked separately, with harmless responses always ranked above harmful responses in the harmlessness ranking.

Permanent record ID: [cohort2.dataset.claim.saferlhf.rankings](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort2.dataset.claim.saferlhf.rankings)

- This ordering rule does not mean helpfulness labels imply safety.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [PKU-SafeRLHF README.md](https://sciencetostartup.com/research/data/sources/9/#source-cohort2.dataset.source.saferlhf.L145-151) Locator: Helpfulness and Ranking of Responses; raw UTF-8 LF lines 145-151 inclusive

  > ranked separately

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[PKU-SafeRLHF creator documentation at 9421ffa](https://sciencetostartup.com/research/datasets/dataset-release.saferlhf.9421ffa/) · generated: The documented responses come from Alpaca-7B, Alpaca2-7B and Alpaca3-8B; the latter two are described as Llama2-7B and Llama3-8B fine-tuned with Alpaca 52K.

Permanent record ID: [cohort2.dataset.claim.saferlhf.response-models](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort2.dataset.claim.saferlhf.response-models)

- This records generator provenance stated by the creators and makes no supplier-contribution attribution.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [PKU-SafeRLHF README.md](https://sciencetostartup.com/research/data/sources/4/#source-cohort2.dataset.source.saferlhf.L92-92) Locator: Response provenance; raw UTF-8 LF lines 92-92 inclusive

  > Alpaca2-7B and Alpaca3-8B

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[PKU-SafeRLHF creator documentation at 9421ffa](https://sciencetostartup.com/research/datasets/dataset-release.saferlhf.9421ffa/) documents [PKU-SafeRLHF](https://sciencetostartup.com/research/datasets/dataset.pku-saferlhf/).

Permanent record ID: [identity.claim.dataset.pku-saferlhf](https://sciencetostartup.com/research/data/assertions/0/#assertion-identity.claim.dataset.pku-saferlhf)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [PKU-SafeRLHF README.md](https://sciencetostartup.com/research/data/sources/f/#source-identity.source.dataset.pku-saferlhf) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[57, 57\], \[59, 59\], \[61, 61\], \[63, 67\]\]; excerpt anchor line 57. raw response SHA-256 77ce394a7406b94e7ebe04b63e25850733286369db2d038936a6114502923579.

  > # Dataset Card for PKU-SafeRLHF

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [PKU-SafeRLHF README.md](https://sciencetostartup.com/research/data/sources/3/#source-cohort2.dataset.source.saferlhf.L136-151)
- [PKU-SafeRLHF README.md](https://sciencetostartup.com/research/data/sources/9/#source-cohort2.dataset.source.saferlhf.L145-151)
- [PKU-SafeRLHF README.md](https://sciencetostartup.com/research/data/sources/4/#source-cohort2.dataset.source.saferlhf.L39-39)
- [PKU-SafeRLHF README.md](https://sciencetostartup.com/research/data/sources/9/#source-cohort2.dataset.source.saferlhf.L86-90)
- [PKU-SafeRLHF README.md](https://sciencetostartup.com/research/data/sources/4/#source-cohort2.dataset.source.saferlhf.L92-92)
- [PKU-SafeRLHF README.md](https://sciencetostartup.com/research/data/sources/1/#source-cohort2.dataset.source.saferlhf.L99-123)
- [PKU-SafeRLHF README.md](https://sciencetostartup.com/research/data/sources/f/#source-identity.source.dataset.pku-saferlhf)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=dataset-release.saferlhf.9421ffa&edition=research-2026-11-12.1&record=%2Fresearch%2Fdatasets%2Fdataset-release.saferlhf.9421ffa%2F&title=PKU-SafeRLHF%20creator%20documentation%20at%209421ffa#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20dataset-release.saferlhf.9421ffa%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fdatasets%2Fdataset-release.saferlhf.9421ffa%2F%20%C2%B7%20PKU-SafeRLHF%20creator%20documentation%20at%209421ffa) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
