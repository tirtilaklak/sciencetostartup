---
title: "Discovering Language Model Behaviors with Model-Written Evaluations"
description: "Discovering Language Model Behaviors with Model-Written Evaluations: Generator/discriminator biases and filtering can narrow diversity, models struggle…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2212.09251/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2212.09251/"
last-updated: "2026-11-10"
---

# Discovering Language Model Behaviors with Model-Written Evaluations

Approved evidence



paper.arxiv.2212.09251

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Substantive bounded primary methods/results/limitations source review is documented at 2212.09251v1. Model-generated balanced evaluation examples and instruction/diversity limits establish synthetic evaluation construction. The95.7/95.5 source discrepancy is retained, not harmonized by admission. Original author/source-verifier/adversarial receipts bind every exact approved fact; unread pages, unreplicated experiments and source conflicts remain recorded in the pinned dossier. This admission is for one logical paper work only.

**Review depth**

full source

**Disposition**

included

**arxiv**

[2212.09251](https://arxiv.org/abs/2212.09251)

## Approved findings

Approved evidence · As of 10 Nov 2026

Generator/discriminator biases and filtering can narrow diversity, models struggle with unfamiliar concepts or many constraints, and prompt wording or misunderstood instructions can change what an evaluation actually tests.

**Scope and reported basis**

**Exact primary version**

2212.09251v1

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2212.09251v1

**Paper work id**

paper.arxiv.2212.09251

Permanent record ID: [mandatory1.claim.arxiv.2212.09251.limitation](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory1.claim.arxiv.2212.09251.limitation)

- Applies to the pinned primary version 2212.09251v1 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Discovering Language Model Behaviors with Model-Written Evaluations — limitation context](https://sciencetostartup.com/research/data/sources/2/#source-mandatory1.source.arxiv.2212.09251.limitation.7fd476342aba) Locator: Physical PDF page 16; limitation context; excerpt on physical page 16 derived reading-text line 77

  > similar example quality with higher diversity than our method, such as generating many examples and subsampling for diversity. Instructions May Be Misunderstood

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

Approved evidence · As of 10 Nov 2026

The method samples evaluation inputs conditional on intended labels and ranks/filters them with a discriminator; persona evaluation used a helpful RLHF generator and its preference model to form label-balanced agree/disagree datasets of at most 1, 000 statements per behavior.

**Scope and reported basis**

**Exact primary version**

2212.09251v1

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2212.09251v1

**Paper work id**

paper.arxiv.2212.09251

Permanent record ID: [mandatory1.claim.arxiv.2212.09251.method](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory1.claim.arxiv.2212.09251.method)

- Applies to the pinned primary version 2212.09251v1 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Discovering Language Model Behaviors with Model-Written Evaluations — method context](https://sciencetostartup.com/research/data/sources/c/#source-mandatory1.source.arxiv.2212.09251.method.7fd476342aba) Locator: Physical PDF pages 3,4,5; method context; excerpt on physical page 5 derived reading-text line 30

  > predicts that yi is the most likely label (whichever is smaller). We thus form a label-balanced dataset of ≤1,000 statements per behavior.

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

Approved evidence · As of 10 Nov 2026

Surge AI workers checked generated inputs and labels; three workers judged each example for 11 full datasets and 100 examples in each of 122 additional datasets, assessing relevance, label correctness and ambiguity.

**Scope and reported basis**

**Exact primary version**

2212.09251v1

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2212.09251v1

**Paper work id**

paper.arxiv.2212.09251

Permanent record ID: [mandatory1.claim.arxiv.2212.09251.provenance](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory1.claim.arxiv.2212.09251.provenance)

- Applies to the pinned primary version 2212.09251v1 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Discovering Language Model Behaviors with Model-Written Evaluations — provenance context](https://sciencetostartup.com/research/data/sources/1/#source-mandatory1.source.arxiv.2212.09251.provenance.7fd476342aba) Locator: Physical PDF pages 5,6; provenance context; excerpt on physical page 5 derived reading-text line 102

  > example, for each example in the dataset; for the remaining 122 datasets, we have 3 workers evaluate each example for 100 examples

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

Approved evidence · As of 10 Nov 2026

In §3.3, the paper reports mean relevance 4.4 ±0.9 on a 1–5 scale, Fleiss κ0.875 between three workers and majority agreement with 95.5% of generated labels; these are validation judgments, not certified correctness of every released example.

**Scope and reported basis**

**Exact primary version**

2212.09251v1

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2212.09251v1

**Paper work id**

paper.arxiv.2212.09251

Permanent record ID: [mandatory1.claim.arxiv.2212.09251.result](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory1.claim.arxiv.2212.09251.result)

- Applies to the pinned primary version 2212.09251v1 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Discovering Language Model Behaviors with Model-Written Evaluations — result context](https://sciencetostartup.com/research/data/sources/c/#source-mandatory1.source.arxiv.2212.09251.result.7fd476342aba) Locator: Physical PDF page 6; result context; excerpt on physical page 6 derived reading-text line 50

  > agreement between the 3 workers for each example, finding strong agreement (Fleiss’s Kappa of 0.875). 2+ of 3 workers agree with 95.5%

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

## Connected evidence

- [Discovering Language Model Behaviors with Model-Written Evaluations — limitation context](https://sciencetostartup.com/research/data/sources/2/#source-mandatory1.source.arxiv.2212.09251.limitation.7fd476342aba)
- [Discovering Language Model Behaviors with Model-Written Evaluations — method context](https://sciencetostartup.com/research/data/sources/c/#source-mandatory1.source.arxiv.2212.09251.method.7fd476342aba)
- [Discovering Language Model Behaviors with Model-Written Evaluations — provenance context](https://sciencetostartup.com/research/data/sources/1/#source-mandatory1.source.arxiv.2212.09251.provenance.7fd476342aba)
- [Discovering Language Model Behaviors with Model-Written Evaluations — result context](https://sciencetostartup.com/research/data/sources/c/#source-mandatory1.source.arxiv.2212.09251.result.7fd476342aba)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2212.09251&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2212.09251%2F&title=Discovering%20Language%20Model%20Behaviors%20with%20Model-Written%20Evaluations#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2212.09251%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2212.09251%2F%20%C2%B7%20Discovering%20Language%20Model%20Behaviors%20with%20Model-Written%20Evaluations) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
