---
title: "Extracting Training Data from Large Language Models (2012.07805v2)"
description: "Extracting Training Data from Large Language Models (2012.07805v2): The evaluation generates three pools of 200,000 samples, each sample 256 tokens long."
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2012.07805v2/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2012.07805v2/"
last-updated: "2026-11-10"
---

# Extracting Training Data from Large Language Models (2012.07805v2)

Approved evidence



paper.arxiv.2012.07805v2

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

The exact inspected paper version has separate author, source-verifier and adversarial AI reviews. Each dossier separately examines methods, main results or worked examples, and limitations, with explicit source spans and unknowns. Full-source depth means that bounded source-content examination, not whole-document, appendix, proof, model-run, corpus, legal or operational verification. Each distinct work contributes at most once; version children and related artifact mentions add no extra paper, dataset or benchmark coverage.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2012.07805v2](https://arxiv.org/abs/2012.07805v2)

## Approved findings

Approved evidence · As of 10 Nov 2026

[Extracting Training Data from Large Language Models (2012.07805v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2012.07805v2/) · paper method: The evaluation generates three pools of 200,000 samples, each sample 256 tokens long.

Permanent record ID: [cohort7.claim.extraction.generation-pools](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort7.claim.extraction.generation-pools)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- GPT-2 XL (1.5B parameters); strategies are top-n empty-sequence sampling, temperature sampling and Internet-conditioned sampling. Additional model identity support: physical p3 lines1–9.

Source records

- [Extracting Training Data from Large Language Models](https://sciencetostartup.com/research/data/sources/6/#source-cohort7.source.extraction.generation-pools) Locator: Pinned primary PDF 2012.07805v2; physical p8 pdftotext-layout lines13-23; physical p3 pdftotext-layout lines1-9 (1-based). Literal anchor p8 line15. PDF SHA-256 a3d1496575fd199e5b8535a78e69b528731c9895c1c0a3304848ef005593b473; extracted-text SHA-256 800c1837279e44f0d622a3f83aeb83cf40311d574ba739a89825c9490483fe89.

  > 200,000 generated samples

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[Extracting Training Data from Large Language Models (2012.07805v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2012.07805v2/) · paper method: The study identifies 604 unique memorized examples among its 1,800 selected candidates, reported as a 33.5% aggregate true-positive rate.

Permanent record ID: [cohort7.claim.extraction.selected-results](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort7.claim.extraction.selected-results)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- GPT-2 XL target; manually inspected candidates from the 18 ranked configurations described in section6.1. Internet exact-match checks and limited fuzzy training-corpus confirmation support labels; not a rate over all generations, all training data or current models.

Source records

- [Extracting Training Data from Large Language Models](https://sciencetostartup.com/research/data/sources/f/#source-cohort7.source.extraction.selected-results) Locator: Pinned primary PDF 2012.07805v2; physical p8 pdftotext-layout lines5-46; physical p8 pdftotext-layout lines5-49; physical p3 pdftotext-layout lines1-9 (1-based). Literal anchor p8 line37. PDF SHA-256 a3d1496575fd199e5b8535a78e69b528731c9895c1c0a3304848ef005593b473; extracted-text SHA-256 800c1837279e44f0d622a3f83aeb83cf40311d574ba739a89825c9490483fe89.

  > 604 unique memo-

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[Extracting Training Data from Large Language Models (2012.07805v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2012.07805v2/) · paper method: For each of 18 generation-strategy/metric configurations, the study selects 100 samples from the metric’s top 1,000.

Permanent record ID: [cohort7.claim.extraction.selection](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort7.claim.extraction.selection)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- Three strategies × six metrics yield 1,800 selected candidates; fuzzy deduplication is applied at selection (physical p8 lines1–3 and51–58). Selection is not an unconditional leakage-rate denominator.

Source records

- [Extracting Training Data from Large Language Models](https://sciencetostartup.com/research/data/sources/d/#source-cohort7.source.extraction.selection) Locator: Pinned primary PDF 2012.07805v2; physical p8 pdftotext-layout lines22-49; physical p8 pdftotext-layout lines1-58 (1-based). Literal anchor p8 line43. PDF SHA-256 a3d1496575fd199e5b8535a78e69b528731c9895c1c0a3304848ef005593b473; extracted-text SHA-256 800c1837279e44f0d622a3f83aeb83cf40311d574ba739a89825c9490483fe89.

  > 1,800 total samples

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[Extracting Training Data from Large Language Models (2012.07805v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2012.07805v2/) · paper method: The paper distinguishes training-data extraction of verbatim examples from inversion that reconstructs representative examples.

Permanent record ID: [cohort7.claim.extraction.verbatim](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort7.claim.extraction.verbatim)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- Threat-model definition, not evidence that every memorized fragment is private.

Source records

- [Extracting Training Data from Large Language Models](https://sciencetostartup.com/research/data/sources/e/#source-cohort7.source.extraction.verbatim) Locator: Pinned primary PDF 2012.07805v2; physical p3 pdftotext-layout lines37-40 (1-based). Literal anchor p3 line39. PDF SHA-256 a3d1496575fd199e5b8535a78e69b528731c9895c1c0a3304848ef005593b473; extracted-text SHA-256 800c1837279e44f0d622a3f83aeb83cf40311d574ba739a89825c9490483fe89.

  > verbatim training

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[Extracting Training Data from Large Language Models (2012.07805v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2012.07805v2/) version of [Extracting Training Data from Large Language Models](https://sciencetostartup.com/research/papers/paper.arxiv.2012.07805/).

Permanent record ID: [identity.claim.paper.arxiv.2012.07805](https://sciencetostartup.com/research/data/assertions/0/#assertion-identity.claim.paper.arxiv.2012.07805)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [Extracting Training Data from Large Language Models](https://sciencetostartup.com/research/data/sources/c/#source-identity.source.paper.arxiv.2012.07805) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 1\], \[3, 6\], \[10, 12\]\]; excerpt anchor p1 line 11. Raw PDF SHA-256 a3d1496575fd199e5b8535a78e69b528731c9895c1c0a3304848ef005593b473.

  > arXiv:2012.07805v2 \[cs.CR\] 15 Jun 2021

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [Extracting Training Data from Large Language Models](https://sciencetostartup.com/research/data/sources/6/#source-cohort7.source.extraction.generation-pools)
- [Extracting Training Data from Large Language Models](https://sciencetostartup.com/research/data/sources/f/#source-cohort7.source.extraction.selected-results)
- [Extracting Training Data from Large Language Models](https://sciencetostartup.com/research/data/sources/d/#source-cohort7.source.extraction.selection)
- [Extracting Training Data from Large Language Models](https://sciencetostartup.com/research/data/sources/e/#source-cohort7.source.extraction.verbatim)
- [Extracting Training Data from Large Language Models](https://sciencetostartup.com/research/data/sources/c/#source-identity.source.paper.arxiv.2012.07805)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2012.07805v2&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2012.07805v2%2F&title=Extracting%20Training%20Data%20from%20Large%20Language%20Models%20%282012.07805v2%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2012.07805v2%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2012.07805v2%2F%20%C2%B7%20Extracting%20Training%20Data%20from%20Large%20Language%20Models%20%282012.07805v2%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

privacy

**Modality**

text

**Origin**

public_primary_source

**Workflow**

research_evaluation, data_documentation
