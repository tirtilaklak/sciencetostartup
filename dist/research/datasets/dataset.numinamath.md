---
title: "NuminaMath"
description: "NuminaMath-CoT collects problems and reference solutions from exam PDFs and mathematics forums before OCR, translation and CoT processing."
canonical: "https://sciencetostartup.com/research/datasets/dataset.numinamath/"
url: "https://sciencetostartup.com/research/datasets/dataset.numinamath/"
last-updated: "2026-11-10"
---

# NuminaMath

Approved evidence



dataset.numinamath

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Creator-maintained documentation received separate bounded AI source-content reviews of construction, human/model roles, formats, licensing/access statements and limitations. Exact source revisions remain bound to every observation. Per-role full/partial/unread scopes differ and are recorded separately. This is no corpus download/recount, verification of every data file, model evaluation or assurance that another release shares these properties.

**Review depth**

full source

**Disposition**

included

**huggingface**

AI-MO/NuminaMath-CoT

## Approved findings

Approved evidence · As of 10 Nov 2026

[NuminaMath](https://sciencetostartup.com/research/datasets/dataset.numinamath/) · derived from: NuminaMath-CoT collects problems and reference solutions from exam PDFs and mathematics forums before OCR, translation and CoT processing.

Permanent record ID: [candidate.cohort3.dataset.numinamath.01](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.cohort3.dataset.numinamath.01)

- First-party creator-document statement, not an independent corpus audit.
- Reviewed scope: Full pinned CoT card; partial textual read of pinned 16-page creator report (pages1-8 and12). Remaining experiment pages, references and visuals are not claimed fully reviewed.

Source records

- [NuminaMath creator README.md](https://sciencetostartup.com/research/data/sources/1/#source-cohort3.dataset-source.numinamath.01) Locator: README.md; lines 54-56; revision 9d8d210c9f6a36c8f3cd84045668c9b7800ef517

  > online exam paper PDFs

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort3-adversarial-c91b8e0d-757c-44cf-aebd-0aecc732dc13
- Author: pass · 10 Nov 2026
  dataset-cohort3-author-5dffe0d2-b0c1-4ed5-b2ac-4b15c3cd1787
- Source verifier: pass · 10 Nov 2026
  dataset-cohort3-source-verifier-20b858d4-362e-4a0f-bd3a-b84bf80452d2

Approved evidence · As of 10 Nov 2026

[NuminaMath](https://sciencetostartup.com/research/datasets/dataset.numinamath/) · generated: NuminaMath uses GPT-4o to translate and realign extracted solutions into CoT format with final-answer formatting.

Permanent record ID: [candidate.cohort3.dataset.numinamath.02](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.cohort3.dataset.numinamath.02)

- First-party creator-document statement, not an independent corpus audit.
- Reviewed scope: Full pinned CoT card; partial textual read of pinned 16-page creator report (pages1-8 and12). Remaining experiment pages, references and visuals are not claimed fully reviewed.
- Creator report PDF page7; textual extraction only; this is transformation, not proof all original problems were model-generated.

Source records

- [NuminaMath creator report/numina_dataset.pdf](https://sciencetostartup.com/research/data/sources/1/#source-cohort3.dataset-source.numinamath.02) Locator: report/numina_dataset.pdf; pypdf extracted text lines 303-307; revision 712e1abbcbcf870dccf4c6a3e7837e2967bd7d7f

  > We use GPT-4o

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort3-adversarial-c91b8e0d-757c-44cf-aebd-0aecc732dc13
- Author: pass · 10 Nov 2026
  dataset-cohort3-author-5dffe0d2-b0c1-4ed5-b2ac-4b15c3cd1787
- Source verifier: pass · 10 Nov 2026
  dataset-cohort3-source-verifier-20b858d4-362e-4a0f-bd3a-b84bf80452d2

Approved evidence · As of 10 Nov 2026

[NuminaMath](https://sciencetostartup.com/research/datasets/dataset.numinamath/) · human annotation: Some NuminaMath World Olympiad PDFs were manually segmented before OCR.

Permanent record ID: [candidate.cohort3.dataset.numinamath.03](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.cohort3.dataset.numinamath.03)

- First-party creator-document statement, not an independent corpus audit.
- Reviewed scope: Full pinned CoT card; partial textual read of pinned 16-page creator report (pages1-8 and12). Remaining experiment pages, references and visuals are not claimed fully reviewed.
- Manual segmentation is distinct from expert mathematical correctness verification.

Source records

- [NuminaMath creator report/numina_dataset.pdf](https://sciencetostartup.com/research/data/sources/9/#source-cohort3.dataset-source.numinamath.03) Locator: report/numina_dataset.pdf; pypdf extracted text lines 299-302; revision 712e1abbcbcf870dccf4c6a3e7837e2967bd7d7f

  > segmented manually at the PDF level

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort3-adversarial-c91b8e0d-757c-44cf-aebd-0aecc732dc13
- Author: pass · 10 Nov 2026
  dataset-cohort3-author-5dffe0d2-b0c1-4ed5-b2ac-4b15c3cd1787
- Source verifier: pass · 10 Nov 2026
  dataset-cohort3-source-verifier-20b858d4-362e-4a0f-bd3a-b84bf80452d2

Approved evidence · As of 10 Nov 2026

[NuminaMath](https://sciencetostartup.com/research/datasets/dataset.numinamath/) · filtered: NuminaMath reports exact-match and embedding decontamination with exceptions for MATH training and synthetic data.

Permanent record ID: [candidate.cohort3.dataset.numinamath.04](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.cohort3.dataset.numinamath.04)

- First-party creator-document statement, not an independent corpus audit.
- Reviewed scope: Full pinned CoT card; partial textual read of pinned 16-page creator report (pages1-8 and12). Remaining experiment pages, references and visuals are not claimed fully reviewed.
- Creator report page8; exceptions prevent interpreting this as a universal contamination guarantee.

Source records

- [NuminaMath creator report/numina_dataset.pdf](https://sciencetostartup.com/research/data/sources/b/#source-cohort3.dataset-source.numinamath.04) Locator: report/numina_dataset.pdf; pypdf extracted text lines 322-347; revision 712e1abbcbcf870dccf4c6a3e7837e2967bd7d7f

  > except for MATH train and the synthetic datasets

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort3-adversarial-c91b8e0d-757c-44cf-aebd-0aecc732dc13
- Author: pass · 10 Nov 2026
  dataset-cohort3-author-5dffe0d2-b0c1-4ed5-b2ac-4b15c3cd1787
- Source verifier: pass · 10 Nov 2026
  dataset-cohort3-source-verifier-20b858d4-362e-4a0f-bd3a-b84bf80452d2

Approved evidence · As of 10 Nov 2026

[NuminaMath](https://sciencetostartup.com/research/datasets/dataset.numinamath/) · licenses: The NuminaMath-CoT card declares Apache License 2.0.

Permanent record ID: [candidate.cohort3.dataset.numinamath.06](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.cohort3.dataset.numinamath.06)

- First-party creator-document statement, not an independent corpus audit.
- Reviewed scope: Full pinned CoT card; partial textual read of pinned 16-page creator report (pages1-8 and12). Remaining experiment pages, references and visuals are not claimed fully reviewed.
- Card declaration; component exam/forum rights and other conditions were not separately audited.

Source records

- [NuminaMath creator README.md](https://sciencetostartup.com/research/data/sources/f/#source-cohort3.dataset-source.numinamath.06) Locator: README.md; lines 74-76; revision 9d8d210c9f6a36c8f3cd84045668c9b7800ef517

  > Apache License, Version 2.0

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort3-adversarial-c91b8e0d-757c-44cf-aebd-0aecc732dc13
- Author: pass · 10 Nov 2026
  dataset-cohort3-author-5dffe0d2-b0c1-4ed5-b2ac-4b15c3cd1787
- Source verifier: pass · 10 Nov 2026
  dataset-cohort3-source-verifier-20b858d4-362e-4a0f-bd3a-b84bf80452d2

Approved evidence · As of 10 Nov 2026

[NuminaMath](https://sciencetostartup.com/research/datasets/dataset.numinamath/) · access terms: NuminaMath acknowledges challenges validating synthetic problem correctness and incomplete CoT detail on hard problems.

Permanent record ID: [repair.binding.ten.v1.candidate.cohort3.dataset.numinamath.05](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.binding.ten.v1.candidate.cohort3.dataset.numinamath.05)

- First-party creator-document statement, not an independent corpus audit.
- Reviewed scope: Full pinned CoT card; partial textual read of pinned 16-page creator report (pages1-8 and12). Remaining experiment pages, references and visuals are not claimed fully reviewed.
- Report page12, limitations; no independent correctness audit performed.

Source records

- [NuminaMath creator report/numina_dataset.pdf](https://sciencetostartup.com/research/data/sources/9/#source-repair.binding.ten.v1.source.02.1) Locator: Synthetic Data Validation and Improving CoT Solutions for Complex Problems bullets; pypdf 6.10.0 marked global text lines 524-531 (1-based inclusive), physical PDF p12. UTF-8 text artifact site/output/research-next/reference-binding-repair-ten-author/source-first/numinamath.pypdf-global.txt; extracted-text SHA-256 1eafde410e61dd6e20921dad861c42fb81a36e2edd02629678f9bef0bb4c6e4e; 727 lines and 16 physical PDF pages. Exact Python recipe (import pypdf and pathlib.Path; INPUT.pdf is the downloaded pinned PDF filename): reader = pypdf.PdfReader('INPUT.pdf'); pieces = \[f'=== PDF PAGE {i} ===\\n' + (page.extract_text() or '') for i, page in enumerate(reader.pages, 1)\]; text = '\\n'.join(pieces) + '\\n'; Path('TEXT.txt').write_bytes(text.encode('utf-8')); line coordinates use text.splitlines(). Page markers, the inter-page newline join, and the final newline are included in the text hash. Pinned source version 712e1abbcbcf870dccf4c6a3e7837e2967bd7d7f; URL https://raw.githubusercontent.com/project-numina/aimo-progress-prize/712e1abbcbcf870dccf4c6a3e7837e2967bd7d7f/report/numina_dataset.pdf; response SHA-256 613b93a38d0fdc24bc2bf4866a9b78a1eaab3855956d273253b461982054c4f6. Binding clarification authored 2026-11-10T15:35:41.846248Z; existing capture, no new network retrieval.

  > the current CoT solutions may lack sufﬁcient detail.

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  reference-binding-repair-ten-adversarial-v1-2026-11-10
- Author: pass · 10 Nov 2026
  reference-binding-repair-ten-author-v1-2026-11-10
- Source verifier: pass · 10 Nov 2026
  reference-binding-repair-ten-source-verifier-v1-2026-11-10

## Connected evidence

- [NuminaMath creator README.md](https://sciencetostartup.com/research/data/sources/1/#source-cohort3.dataset-source.numinamath.01)
- [NuminaMath creator report/numina_dataset.pdf](https://sciencetostartup.com/research/data/sources/1/#source-cohort3.dataset-source.numinamath.02)
- [NuminaMath creator report/numina_dataset.pdf](https://sciencetostartup.com/research/data/sources/9/#source-cohort3.dataset-source.numinamath.03)
- [NuminaMath creator report/numina_dataset.pdf](https://sciencetostartup.com/research/data/sources/b/#source-cohort3.dataset-source.numinamath.04)
- [NuminaMath creator README.md](https://sciencetostartup.com/research/data/sources/f/#source-cohort3.dataset-source.numinamath.06)
- [NuminaMath creator report/numina_dataset.pdf](https://sciencetostartup.com/research/data/sources/9/#source-repair.binding.ten.v1.source.02.1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=dataset.numinamath&edition=research-2026-11-12.1&record=%2Fresearch%2Fdatasets%2Fdataset.numinamath%2F&title=NuminaMath#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20dataset.numinamath%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fdatasets%2Fdataset.numinamath%2F%20%C2%B7%20NuminaMath) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Data purpose**

training, internal validation

**Domain**

competition mathematics, school mathematics

**Expertise**

expert validation proposed, not comprehensive completed verification

**Labels**

CoT solutions, source identifiers

**Modality**

text, mathematical notation, code in TIR variant

**Origin**

online exams, math forums, existing datasets, GPT synthetic problems and solutions

**Oversight**

some manual PDF segmentation, automated decontamination, answer-based TIR filtering

**Workflow**

web/PDF collection, OCR, translation, CoT realignment, synthetic augmentation
