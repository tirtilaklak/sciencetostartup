---
title: "WebGPT Comparisons documentation snapshot openai/webgpt_comparisons @ f30e1bd2f0a5"
description: "This version: WebGPT quotes fields store model-found browsing extracts and source-page titles, while answers are composed using those quotes."
canonical: "https://sciencetostartup.com/research/datasets/dataset-release.webgpt-comparisons.f30e1bd2f0a5/"
url: "https://sciencetostartup.com/research/datasets/dataset-release.webgpt-comparisons.f30e1bd2f0a5/"
last-updated: "2026-11-10"
---

# WebGPT Comparisons documentation snapshot openai/webgpt_comparisons @ f30e1bd2f0a5

Approved evidence



dataset-release.webgpt-comparisons.f30e1bd2f0a5

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Creator-maintained documentation received separate bounded AI source-content reviews of construction, human/model roles, formats, licensing/access statements and limitations. Exact source revisions remain bound to every observation. Per-role full/partial/unread scopes differ and are recorded separately. This is no corpus download/recount, verification of every data file, model evaluation or assurance that another release shares these properties.

**Review depth**

full source

**Disposition**

included

**documentation_primary_sha256**

sha256:50ea5bd9737deb4ea6275b7ec9b6080233d4cf10fe1a46fe89c473aa2aca1502

**documentation_revision**

f30e1bd2f0a51535b493de36d3686cfcfff47abe

**repository**

openai/webgpt_comparisons

## Approved findings

Approved evidence · As of 10 Nov 2026

[WebGPT Comparisons documentation snapshot openai/webgpt_comparisons @ f30e1bd2f0a5](https://sciencetostartup.com/research/datasets/dataset-release.webgpt-comparisons.f30e1bd2f0a5/) · documents: WebGPT quotes fields store model-found browsing extracts and source-page titles, while answers are composed using those quotes.

Permanent record ID: [cohort4.dataset.claim.webgpt-comparisons.evidence-origin](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort4.dataset.claim.webgpt-comparisons.evidence-origin)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Website excerpts retain upstream rights; quoted evidence is not proof of answer correctness.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [WebGPT Comparisons — README.md](https://sciencetostartup.com/research/data/sources/e/#source-cohort4.dataset.source.webgpt-comparisons.evidence-origin) Locator: raw UTF-8 text; lines 18-19 inclusive; README.md

  > extracts that the model found while browsing

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[WebGPT Comparisons documentation snapshot openai/webgpt_comparisons @ f30e1bd2f0a5](https://sciencetostartup.com/research/datasets/dataset-release.webgpt-comparisons.f30e1bd2f0a5/) · human annotation: WebGPT examples pair model answers to a question with human preference scores.

Permanent record ID: [cohort4.dataset.claim.webgpt-comparisons.human-labels](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort4.dataset.claim.webgpt-comparisons.human-labels)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Preference supervision is distinct from authorship of answer text.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [WebGPT Comparisons — README.md](https://sciencetostartup.com/research/data/sources/7/#source-cohort4.dataset.source.webgpt-comparisons.human-labels) Locator: raw UTF-8 text; lines 13-14 inclusive; README.md

  > Each answer has a preference score from humans

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[WebGPT Comparisons documentation snapshot openai/webgpt_comparisons @ f30e1bd2f0a5](https://sciencetostartup.com/research/datasets/dataset-release.webgpt-comparisons.f30e1bd2f0a5/) · labeled: WebGPT score_0 ranges from -1 to 1, sums to zero with score_1, uses zero as a soft 50% label and other scores by sign as hard labels.

Permanent record ID: [cohort4.dataset.claim.webgpt-comparisons.label-convention](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort4.dataset.claim.webgpt-comparisons.label-convention)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Tie handling and sign conversion affect reward-model training.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [WebGPT Comparisons — README.md](https://sciencetostartup.com/research/data/sources/7/#source-cohort4.dataset.source.webgpt-comparisons.label-convention) Locator: raw UTF-8 text; lines 21-21 inclusive; README.md

  > soft 50% labels

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[WebGPT Comparisons documentation snapshot openai/webgpt_comparisons @ f30e1bd2f0a5](https://sciencetostartup.com/research/datasets/dataset-release.webgpt-comparisons.f30e1bd2f0a5/) · dataset size: The WebGPT card describes all comparisons marked suitable for reward modeling by project end, totaling 19,578 comparisons.

Permanent record ID: [cohort4.dataset.claim.webgpt-comparisons.selection-count](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort4.dataset.claim.webgpt-comparisons.selection-count)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Creator documentation count, not a corpus recount.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [WebGPT Comparisons — README.md](https://sciencetostartup.com/research/data/sources/2/#source-cohort4.dataset.source.webgpt-comparisons.selection-count) Locator: raw UTF-8 text; lines 10-11 inclusive; README.md

  > 19,578 comparisons

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[WebGPT Comparisons documentation snapshot openai/webgpt_comparisons @ f30e1bd2f0a5](https://sciencetostartup.com/research/datasets/dataset-release.webgpt-comparisons.f30e1bd2f0a5/) · documents: WebGPT token fields use GPT-2 tokenization of a truncated question-plus-quotes prefix and final answer completion for reward modeling.

Permanent record ID: [cohort4.dataset.claim.webgpt-comparisons.token-format](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort4.dataset.claim.webgpt-comparisons.token-format)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. The card notes completions may be model or human; the pair-level human-label statement does not classify every completion origin.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [WebGPT Comparisons — README.md](https://sciencetostartup.com/research/data/sources/b/#source-cohort4.dataset.source.webgpt-comparisons.token-format) Locator: raw UTF-8 text; lines 20-20 inclusive; README.md

  > Both are tokenized using the GPT-2 tokenizer.

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[WebGPT Comparisons documentation snapshot openai/webgpt_comparisons @ f30e1bd2f0a5](https://sciencetostartup.com/research/datasets/dataset-release.webgpt-comparisons.f30e1bd2f0a5/) documents [WebGPT Comparisons](https://sciencetostartup.com/research/datasets/dataset.webgpt-comparisons/).

Permanent record ID: [identity.claim.dataset.webgpt-comparisons](https://sciencetostartup.com/research/data/assertions/6/#assertion-identity.claim.dataset.webgpt-comparisons)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [WebGPT Comparisons — README.md](https://sciencetostartup.com/research/data/sources/c/#source-identity.source.dataset.webgpt-comparisons) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[4, 5\], \[8, 9\]\]; excerpt anchor line 4. raw response SHA-256 50ea5bd9737deb4ea6275b7ec9b6080233d4cf10fe1a46fe89c473aa2aca1502.

  > # Dataset Card for WebGPT Comparisons

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [WebGPT Comparisons — README.md](https://sciencetostartup.com/research/data/sources/e/#source-cohort4.dataset.source.webgpt-comparisons.evidence-origin)
- [WebGPT Comparisons — README.md](https://sciencetostartup.com/research/data/sources/7/#source-cohort4.dataset.source.webgpt-comparisons.human-labels)
- [WebGPT Comparisons — README.md](https://sciencetostartup.com/research/data/sources/7/#source-cohort4.dataset.source.webgpt-comparisons.label-convention)
- [WebGPT Comparisons — README.md](https://sciencetostartup.com/research/data/sources/2/#source-cohort4.dataset.source.webgpt-comparisons.selection-count)
- [WebGPT Comparisons — README.md](https://sciencetostartup.com/research/data/sources/b/#source-cohort4.dataset.source.webgpt-comparisons.token-format)
- [WebGPT Comparisons — README.md](https://sciencetostartup.com/research/data/sources/c/#source-identity.source.dataset.webgpt-comparisons)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=dataset-release.webgpt-comparisons.f30e1bd2f0a5&edition=research-2026-11-12.1&record=%2Fresearch%2Fdatasets%2Fdataset-release.webgpt-comparisons.f30e1bd2f0a5%2F&title=WebGPT%20Comparisons%20documentation%20snapshot%20openai%2Fwebgpt_comparisons%20%40%20f30e1bd2f0a5#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20dataset-release.webgpt-comparisons.f30e1bd2f0a5%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fdatasets%2Fdataset-release.webgpt-comparisons.f30e1bd2f0a5%2F%20%C2%B7%20WebGPT%20Comparisons%20documentation%20snapshot%20openai%2Fwebgpt_comparisons%20%40%20f30e1bd2f0a5) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
