---
title: "Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision"
description: "Shoring Up the Foundations: The label model assumes conditionally independent weak sources for simplicity, and source extension can lose accuracy…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2203.13270/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2203.13270/"
last-updated: "2026-11-10"
---

# Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision

Approved evidence



paper.arxiv.2203.13270

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Substantive bounded primary methods/results/limitations source review is documented at 2203.13270v2. Local weak-source extension and smoothness/accuracy assumptions establish weak-supervision workflow. The proof and unread algorithm appendices are not promoted as independently verified. Original author/source-verifier/adversarial receipts bind every exact approved fact; unread pages, unreplicated experiments and source conflicts remain recorded in the pinned dossier. This admission is for one logical paper work only.

**Review depth**

full source

**Disposition**

included

**arxiv**

[2203.13270](https://arxiv.org/abs/2203.13270)

## Approved findings

Approved evidence · As of 10 Nov 2026

The label model assumes conditionally independent weak sources for simplicity, and source extension can lose accuracy when radius is too large or embeddings lack smoothness; embedding-smoothness guarantees therefore do not apply without their stated assumptions.

**Scope and reported basis**

**Exact primary version**

2203.13270v2

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2203.13270v2

**Paper work id**

paper.arxiv.2203.13270

Permanent record ID: [mandatory1.claim.arxiv.2203.13270.limitation](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory1.claim.arxiv.2203.13270.limitation)

- Applies to the pinned primary version 2203.13270v2 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision — limitation context](https://sciencetostartup.com/research/data/sources/7/#source-mandatory1.source.arxiv.2203.13270.limitation.35755d29f1a7) Locator: Physical PDF pages 3,7; limitation context; excerpt on physical page 7 derived reading-text line 17

  > too large due to improper ri or lack of smoothness, the true label is more likely to change value, and hence accuracy

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

Approved evidence · As of 10 Nov 2026

Liger combines weak-source votes with fixed foundation-model embeddings to estimate local source accuracies and extend votes to nearby abstaining points; threshold radii and local smoothness control the extension tradeoff.

**Scope and reported basis**

**Exact primary version**

2203.13270v2

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2203.13270v2

**Paper work id**

paper.arxiv.2203.13270

Permanent record ID: [mandatory1.claim.arxiv.2203.13270.method](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory1.claim.arxiv.2203.13270.method)

- Applies to the pinned primary version 2203.13270v2 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision — method context](https://sciencetostartup.com/research/data/sources/a/#source-mandatory1.source.arxiv.2203.13270.method.35755d29f1a7) Locator: Physical PDF pages 3,7,8; method context; excerpt on physical page 3 derived reading-text line 28

  > low probability of changing values. We can then model accuracies specific to such local regions and can extend source votes to points

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

Approved evidence · As of 10 Nov 2026

Evaluation used Spam, Weather, Spouse and three video tasks (Commercial, Tennis, Basketball), with unlabeled train data, smaller hand-labeled development sets and held-out tests; GPT-3 Ada supplied text embeddings and CLIP supplied video-frame embeddings.

**Scope and reported basis**

**Exact primary version**

2203.13270v2

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2203.13270v2

**Paper work id**

paper.arxiv.2203.13270

Permanent record ID: [mandatory1.claim.arxiv.2203.13270.provenance](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory1.claim.arxiv.2203.13270.provenance)

- Applies to the pinned primary version 2203.13270v2 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision — provenance context](https://sciencetostartup.com/research/data/sources/2/#source-mandatory1.source.arxiv.2203.13270.provenance.35755d29f1a7) Locator: Physical PDF page 8; provenance context; excerpt on physical page 8 derived reading-text line 79

  > we use pre-trained GPT-3 \[8\] embeddings from OpenAI’s Ada model. For Spam and Weather, we simply embed the text directly. For Spouse,

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

Approved evidence · As of 10 Nov 2026

Across the six tasks, the authors report that Liger improved coverage by 33.2 percentage points on average versus the vanilla weak-supervision label model; hand-labeled development data were used for hyperparameter tuning.

**Scope and reported basis**

**Exact primary version**

2203.13270v2

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2203.13270v2

**Paper work id**

paper.arxiv.2203.13270

Permanent record ID: [mandatory1.claim.arxiv.2203.13270.result](https://sciencetostartup.com/research/data/assertions/9/#assertion-mandatory1.claim.arxiv.2203.13270.result)

- Applies to the pinned primary version 2203.13270v2 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision — result context](https://sciencetostartup.com/research/data/sources/2/#source-mandatory1.source.arxiv.2203.13270.result.35755d29f1a7) Locator: Physical PDF page 8; result context; excerpt on physical page 8 derived reading-text line 97

  > better coverage (33.2 points on average). L IGER also outperforms both of the baseline approaches for fusing foundation models with weak supervision,

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

## Connected evidence

- [Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision — limitation context](https://sciencetostartup.com/research/data/sources/7/#source-mandatory1.source.arxiv.2203.13270.limitation.35755d29f1a7)
- [Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision — method context](https://sciencetostartup.com/research/data/sources/a/#source-mandatory1.source.arxiv.2203.13270.method.35755d29f1a7)
- [Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision — provenance context](https://sciencetostartup.com/research/data/sources/2/#source-mandatory1.source.arxiv.2203.13270.provenance.35755d29f1a7)
- [Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision — result context](https://sciencetostartup.com/research/data/sources/2/#source-mandatory1.source.arxiv.2203.13270.result.35755d29f1a7)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2203.13270&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2203.13270%2F&title=Shoring%20Up%20the%20Foundations%3A%20Fusing%20Model%20Embeddings%20and%20Weak%20Supervision#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2203.13270%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2203.13270%2F%20%C2%B7%20Shoring%20Up%20the%20Foundations%3A%20Fusing%20Model%20Embeddings%20and%20Weak%20Supervision) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
