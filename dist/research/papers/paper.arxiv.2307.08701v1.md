---
title: "AlpaGasus: Training A Better Alpaca with Fewer Data (2307.08701v1)"
description: "AlpaGasus (2307.08701v1): The study evaluates on Koala, Vicuna, WizardLM and Self-Instruct prompts with an API LLM judge such as GPT-4, comparing both…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2307.08701v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2307.08701v1/"
last-updated: "2026-11-10"
---

# AlpaGasus: Training A Better Alpaca with Fewer Data (2307.08701v1)

Approved evidence



paper.arxiv.2307.08701v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Pinned paper methods, results, limitations and assertion-relevant appendix passages received separate AI source-content review. The disclosed page ledgers retain partial and unread material; full_source means substantive source review beyond metadata, not exhaustive reading, proof certification, reproduction or an audit of underlying records. Dataset and supplier identities are not promoted from paper mentions.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2307.08701v1](https://arxiv.org/abs/2307.08701v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[AlpaGasus: Training A Better Alpaca with Fewer Data (2307.08701v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2307.08701v1/) · paper method: The study evaluates on Koala, Vicuna, WizardLM and Self-Instruct prompts with an API LLM judge such as GPT-4, comparing both response orders to mitigate position bias.

Permanent record ID: [cohort3.claim.alpagasus.evaluation-design](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort3.claim.alpagasus.evaluation-design)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.
- This evaluation is automatic preference scoring, not human preference ground truth.

Source records

- [AlpaGasus: Training A Better Alpaca with Fewer Data](https://sciencetostartup.com/research/data/sources/8/#source-cohort3.source.alpagasus.evaluation-design) Locator: Physical PDF pp4-5, sections3.1-3.3; p14 AppendixA; excerpt at physical p5, pdftotext-layout line 22 (1-based).

  > both orders

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[AlpaGasus: Training A Better Alpaca with Fewer Data (2307.08701v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2307.08701v1/) · paper method: The initial study is limited to 7B/13B models and the Alpaca instruction dataset, and explicitly states that it performs no human evaluation.

Permanent record ID: [cohort3.claim.alpagasus.limits](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort3.claim.alpagasus.limits)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.
- Larger models, other instruction datasets and human-versus-LLM rating comparisons are future work in this version.

Source records

- [AlpaGasus: Training A Better Alpaca with Fewer Data](https://sciencetostartup.com/research/data/sources/a/#source-cohort3.source.alpagasus.limits) Locator: Physical PDF p10, section9 Limitations; excerpt at physical p10, pdftotext-layout line 24 (1-based).

  > Human Evaluations

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[AlpaGasus: Training A Better Alpaca with Fewer Data (2307.08701v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2307.08701v1/) · paper method: The initial AlpaGasus study grades Alpaca instruction-input-response triplets with ChatGPT for accuracy and retains scores at least 4.5, selecting 9,229 of 52,002 samples.

Permanent record ID: [cohort3.claim.alpagasus.selection](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort3.claim.alpagasus.selection)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [AlpaGasus: Training A Better Alpaca with Fewer Data](https://sciencetostartup.com/research/data/sources/7/#source-cohort3.source.alpagasus.selection) Locator: Physical PDF pp3-4, sections2.2-2.3; excerpt at physical p4, pdftotext-layout line 22 (1-based).

  > 9,229 samples

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[AlpaGasus: Training A Better Alpaca with Fewer Data (2307.08701v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2307.08701v1/) · paper method: The 7B WizardLM-test analysis reports better-or-equal performance on 22 of 29 skills, but flags weaker coding categories and a keyword-defined coding-data removal rate of 88.16%, versus 82.25% overall.

Permanent record ID: [cohort3.claim.alpagasus.skill-balance](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort3.claim.alpagasus.skill-balance)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [AlpaGasus: Training A Better Alpaca with Fewer Data](https://sciencetostartup.com/research/data/sources/b/#source-cohort3.source.alpagasus.skill-balance) Locator: Physical PDF p7, section5.2; p14 AppendixB; excerpt at physical p7, pdftotext-layout line 70 (1-based).

  > 88.16%

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[AlpaGasus: Training A Better Alpaca with Fewer Data (2307.08701v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2307.08701v1/) version of [AlpaGasus: Training A Better Alpaca with Fewer Data](https://sciencetostartup.com/research/papers/paper.arxiv.2307.08701/).

Permanent record ID: [identity.claim.paper.arxiv.2307.08701](https://sciencetostartup.com/research/data/assertions/f/#assertion-identity.claim.paper.arxiv.2307.08701)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [AlpaGasus: Training A Better Alpaca with Fewer Data](https://sciencetostartup.com/research/data/sources/e/#source-identity.source.paper.arxiv.2307.08701) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 1\], \[6, 8\], \[19, 19\]\]; excerpt anchor p1 line 19. Raw PDF SHA-256 8ce75ae2f13ee4d18d3789f99627137d7c4f2f458c52989a44c079c5dc126157.

  > arXiv:2307.08701v1 \[cs.CL\] 17 Jul 2023

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [AlpaGasus: Training A Better Alpaca with Fewer Data](https://sciencetostartup.com/research/data/sources/8/#source-cohort3.source.alpagasus.evaluation-design)
- [AlpaGasus: Training A Better Alpaca with Fewer Data](https://sciencetostartup.com/research/data/sources/a/#source-cohort3.source.alpagasus.limits)
- [AlpaGasus: Training A Better Alpaca with Fewer Data](https://sciencetostartup.com/research/data/sources/7/#source-cohort3.source.alpagasus.selection)
- [AlpaGasus: Training A Better Alpaca with Fewer Data](https://sciencetostartup.com/research/data/sources/b/#source-cohort3.source.alpagasus.skill-balance)
- [AlpaGasus: Training A Better Alpaca with Fewer Data](https://sciencetostartup.com/research/data/sources/e/#source-identity.source.paper.arxiv.2307.08701)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2307.08701v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2307.08701v1%2F&title=AlpaGasus%3A%20Training%20A%20Better%20Alpaca%20with%20Fewer%20Data%20%282307.08701v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2307.08701v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2307.08701v1%2F%20%C2%B7%20AlpaGasus%3A%20Training%20A%20Better%20Alpaca%20with%20Fewer%20Data%20%282307.08701v1%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

general_language

**Modality**

text

**Workflow**

instruction_finetuning, synthetic_data_filtering, automatic_evaluation
