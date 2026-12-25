---
title: "FineWeb-Edu as described in 2406.17557v2"
description: "FineWeb-Edu as described in 2406.17557v2: The FineWeb-Edu classifier is trained on 410,000 model-scored pages, with 50,000 held out for validation…"
canonical: "https://sciencetostartup.com/research/datasets/dataset.fineweb-edu.paper-2406.17557v2/"
url: "https://sciencetostartup.com/research/datasets/dataset.fineweb-edu.paper-2406.17557v2/"
last-updated: "2026-11-10"
---

# FineWeb-Edu as described in 2406.17557v2

Approved evidence



dataset.fineweb-edu.paper-2406.17557v2

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Educationally filtered subset of FineWeb, described in the pinned creator paper 2406.17557v2, physical page 8. Retained as a distinct readable representation/study release within the FineWeb family; it does not add a separate dataset family to launch coverage. Existing assertion scope and stable IDs are unchanged.

**Review depth**

full source

**Disposition**

included

**paper_version**

2406.17557v2

## Approved findings

Approved evidence · As of 10 Nov 2026

[FineWeb-Edu as described in 2406.17557v2](https://sciencetostartup.com/research/datasets/dataset.fineweb-edu.paper-2406.17557v2/) · paper method: The FineWeb-Edu classifier is trained on 410,000 model-scored pages, with 50,000 held out for validation against the synthetic scores.

Permanent record ID: [candidate.paperfull.fineweb.synthetic-classifier-groundtruth](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.paperfull.fineweb.synthetic-classifier-groundtruth)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- A linear regressor uses frozen Snowflake-arctic-embed-m representations; score threshold 3 is selected. The reported F1 validates agreement with Llama annotations, not agreement with independent human educators.

Source records

- [The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://sciencetostartup.com/research/data/sources/b/#source-source.pdf.arxiv.2406.17557v2.synthetic-classifier-groundtruth) Locator: PDF p. 8; 4 FineWeb-Edu, third paragraph

  > 410,000

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

Approved evidence · As of 10 Nov 2026

[FineWeb-Edu as described in 2406.17557v2](https://sciencetostartup.com/research/datasets/dataset.fineweb-edu.paper-2406.17557v2/) · paper method: Llama-3-70B-Instruct assigns educational-quality scores from zero to five to 460,000 sampled webpages used to develop FineWeb-Edu filtering.

Permanent record ID: [candidate.paperfull.fineweb.synthetic-educational-labels](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.paperfull.fineweb.synthetic-educational-labels)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- These are synthetic model annotations. The educational rubric emphasizes primary/grade-school content; no human labelling vendor is established by this step.

Source records

- [The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://sciencetostartup.com/research/data/sources/2/#source-source.pdf.arxiv.2406.17557v2.synthetic-educational-labels) Locator: PDF p. 8; 4 FineWeb-Edu, second paragraph

  > Llama-3-70B-Instruct

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

## Connected evidence

- [The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://sciencetostartup.com/research/data/sources/b/#source-source.pdf.arxiv.2406.17557v2.synthetic-classifier-groundtruth)
- [The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://sciencetostartup.com/research/data/sources/2/#source-source.pdf.arxiv.2406.17557v2.synthetic-educational-labels)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=dataset.fineweb-edu.paper-2406.17557v2&edition=research-2026-11-12.1&record=%2Fresearch%2Fdatasets%2Fdataset.fineweb-edu.paper-2406.17557v2%2F&title=FineWeb-Edu%20as%20described%20in%202406.17557v2#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20dataset.fineweb-edu.paper-2406.17557v2%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fdatasets%2Fdataset.fineweb-edu.paper-2406.17557v2%2F%20%C2%B7%20FineWeb-Edu%20as%20described%20in%202406.17557v2) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Labels**

synthetic_educational_quality

**Modality**

text

**Origin**

web, model, mixed

**Workflow**

pretraining, educational_filtering
