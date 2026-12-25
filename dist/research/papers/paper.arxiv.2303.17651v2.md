---
title: "Self-Refine: Iterative Refinement with Self-Feedback (2303.17651v2)"
description: "Self-Refine (2303.17651v2): The reported blind human A/B evaluation is conducted by the paper authors; Table 6 describes 150 examples for each evaluated…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2303.17651v2/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2303.17651v2/"
last-updated: "2026-11-10"
---

# Self-Refine: Iterative Refinement with Self-Feedback (2303.17651v2)

Approved evidence



paper.arxiv.2303.17651v2

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Pinned paper methods, results, limitations and assertion-relevant appendix passages received separate AI source-content review. The disclosed page ledgers retain partial and unread material; full_source means substantive source review beyond metadata, not exhaustive reading, proof certification, reproduction or an audit of underlying records. Dataset and supplier identities are not promoted from paper mentions.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2303.17651v2](https://arxiv.org/abs/2303.17651v2)

## Approved findings

Approved evidence · As of 10 Nov 2026

[Self-Refine: Iterative Refinement with Self-Feedback (2303.17651v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2303.17651v2/) · paper method: The reported blind human A/B evaluation is conducted by the paper authors; Table 6 describes150 examples for each evaluated dataset.

Permanent record ID: [cohort3.claim.selfrefine.human-judges](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort3.claim.selfrefine.human-judges)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [Self-Refine: Iterative Refinement with Self-Feedback](https://sciencetostartup.com/research/data/sources/7/#source-cohort3.source.selfrefine.human-judges) Locator: Physical PDF p16, AppendixC; excerpt at physical p16, pdftotext-layout line 2 (1-based).

  > conducted by the authors

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[Self-Refine: Iterative Refinement with Self-Feedback (2303.17651v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2303.17651v2/) · paper method: The paper limits its main experiments to English and proprietary base models, requires sufficient few-shot/instruction-following ability, and reports that erroneous feedback dominates the analyzed failed refinements.

Permanent record ID: [cohort3.claim.selfrefine.limitations](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort3.claim.selfrefine.limitations)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [Self-Refine: Iterative Refinement with Self-Feedback](https://sciencetostartup.com/research/data/sources/2/#source-cohort3.source.selfrefine.limitations) Locator: Physical PDF pp8-9, qualitative analysis and section6; excerpt at physical p9, pdftotext-layout line 42 (1-based).

  > datasets in English

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[Self-Refine: Iterative Refinement with Self-Feedback (2303.17651v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2303.17651v2/) · paper method: In Table 1, GPT-4 code-optimization performance rises from 27.3% to 36.0%, while math solve rate changes from 92.9% to 93.1%; the paper uses task-specific, human-preference and GPT-4-preference metrics rather than one common accuracy measure.

Permanent record ID: [cohort3.claim.selfrefine.metric-results](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort3.claim.selfrefine.metric-results)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.
- These values are reported under this paper’s task setups and are not a general hallucination or correctness improvement.

Source records

- [Self-Refine: Iterative Refinement with Self-Feedback](https://sciencetostartup.com/research/data/sources/a/#source-cohort3.source.selfrefine.metric-results) Locator: Physical PDF pp4-6, Table1 and section3.2-3.3; excerpt at physical p5, pdftotext-layout line 7 (1-based).

  > Math Reasoning

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[Self-Refine: Iterative Refinement with Self-Feedback (2303.17651v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2303.17651v2/) · paper method: Self-Refine uses the same language model for initial generation, natural-language feedback and refinement, appending prior feedback/output history without additional model training.

Permanent record ID: [cohort3.claim.selfrefine.single-model-loop](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort3.claim.selfrefine.single-model-loop)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [Self-Refine: Iterative Refinement with Self-Feedback](https://sciencetostartup.com/research/data/sources/1/#source-cohort3.source.selfrefine.single-model-loop) Locator: Physical PDF pp2-4, section2 and Algorithm1; excerpt at physical p4, pdftotext-layout line 20 (1-based).

  > history of previous feedback

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[Self-Refine: Iterative Refinement with Self-Feedback (2303.17651v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2303.17651v2/) version of [Self-Refine: Iterative Refinement with Self-Feedback](https://sciencetostartup.com/research/papers/paper.arxiv.2303.17651/).

Permanent record ID: [identity.claim.paper.arxiv.2303.17651](https://sciencetostartup.com/research/data/assertions/b/#assertion-identity.claim.paper.arxiv.2303.17651)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [Self-Refine: Iterative Refinement with Self-Feedback](https://sciencetostartup.com/research/data/sources/7/#source-identity.source.paper.arxiv.2303.17651) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 2\], \[5, 7\], \[12, 12\]\]; excerpt anchor p1 line 12. Raw PDF SHA-256 81e44592314d80218ad108d3490cd0b84ba5962fefd5c84819987afd77a57087.

  > arXiv:2303.17651v2 \[cs.CL\] 25 May 2023

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [Self-Refine: Iterative Refinement with Self-Feedback](https://sciencetostartup.com/research/data/sources/7/#source-cohort3.source.selfrefine.human-judges)
- [Self-Refine: Iterative Refinement with Self-Feedback](https://sciencetostartup.com/research/data/sources/2/#source-cohort3.source.selfrefine.limitations)
- [Self-Refine: Iterative Refinement with Self-Feedback](https://sciencetostartup.com/research/data/sources/a/#source-cohort3.source.selfrefine.metric-results)
- [Self-Refine: Iterative Refinement with Self-Feedback](https://sciencetostartup.com/research/data/sources/1/#source-cohort3.source.selfrefine.single-model-loop)
- [Self-Refine: Iterative Refinement with Self-Feedback](https://sciencetostartup.com/research/data/sources/7/#source-identity.source.paper.arxiv.2303.17651)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2303.17651v2&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2303.17651v2%2F&title=Self-Refine%3A%20Iterative%20Refinement%20with%20Self-Feedback%20%282303.17651v2%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2303.17651v2%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2303.17651v2%2F%20%C2%B7%20Self-Refine%3A%20Iterative%20Refinement%20with%20Self-Feedback%20%282303.17651v2%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

general_language

**Modality**

text, code

**Workflow**

inference_time_refinement, automatic_evaluation, human_evaluation
