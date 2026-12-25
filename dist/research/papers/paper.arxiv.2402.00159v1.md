---
title: "Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research (2402.00159v1)"
description: "Dolma (2402.00159v1): The paper introduces Dolma as approximately 3T tokens across 5B documents from seven public data sources, alongside an open-source…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2402.00159v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2402.00159v1/"
last-updated: "2026-11-10"
---

# Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research (2402.00159v1)

Approved evidence



paper.arxiv.2402.00159v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Pinned paper methods, results, limitations and assertion-relevant appendix passages received separate AI source-content review. The disclosed page ledgers retain partial and unread material; full_source means substantive source review beyond metadata, not exhaustive reading, proof certification, reproduction or an audit of underlying records. Dataset and supplier identities are not promoted from paper mentions.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2402.00159v1](https://arxiv.org/abs/2402.00159v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research (2402.00159v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2402.00159v1/) · paper method: The paper introduces Dolma as approximately 3T tokens across 5B documents from seven public data sources, alongside an open-source curation toolkit; its design primarily targets English text.

Permanent record ID: [cohort3.claim.dolma.corpus-toolkit](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort3.claim.dolma.corpus-toolkit)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research](https://sciencetostartup.com/research/data/sources/c/#source-cohort3.source.dolma.corpus-toolkit) Locator: Physical PDF p3 contributions and design scope; excerpt at physical p3, pdftotext-layout line 7 (1-based).

  > 7 different data sources

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research (2402.00159v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2402.00159v1/) · paper method: Dolma’s general deduplication is within each source subset rather than across sources; its web pipeline uses URL, exact-document and exact-paragraph Bloom-filter stages, while code starts from The Stack’s prior near-deduplicated version.

Permanent record ID: [cohort3.claim.dolma.dedup-boundary](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort3.claim.dolma.dedup-boundary)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research](https://sciencetostartup.com/research/data/sources/6/#source-cohort3.source.dolma.dedup-boundary) Locator: Physical PDF pp5-6 general pipeline; pp9-10 web dedup; p13 code dedup; excerpt at physical p6, pdftotext-layout line 9 (1-based).

  > but not across sources

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research (2402.00159v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2402.00159v1/) · paper method: The paper’s Olmo-1b comparison is trained on roughly 3T tokens from preliminary Dolma v1.5; the table explicitly notes unequal training-token budgets for some comparator models and unknown StableLM2 data composition.

Permanent record ID: [cohort3.claim.dolma.evaluation-version](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort3.claim.dolma.evaluation-version)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research](https://sciencetostartup.com/research/data/sources/5/#source-cohort3.source.dolma.evaluation-version) Locator: Physical PDF pp18-19, section4.3 and Table6; p45 AppendixD.4; excerpt at physical p19, pdftotext-layout line 16 (1-based).

  > preliminary version of Dolma

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research (2402.00159v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2402.00159v1/) · paper method: The web pipeline uses regular-expression PII detection for email addresses, IP addresses and phone numbers; its 1B-model ablation reports no discernible performance difference from the studied masking/removal strategies.

Permanent record ID: [cohort3.claim.dolma.pii-experiment](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort3.claim.dolma.pii-experiment)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.
- This is a model-performance observation, not a privacy guarantee or a full PII-recall measurement. The prose and Figure 4 differ on the boundary count, so no exact boundary count is proposed here.

Source records

- [Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research](https://sciencetostartup.com/research/data/sources/1/#source-cohort3.source.dolma.pii-experiment) Locator: Physical PDF pp8-10, section3.1.3 and Figure4; excerpt at physical p9, pdftotext-layout line 61 (1-based).

  > no discernible effect

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research (2402.00159v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2402.00159v1/) · paper method: The release discussion acknowledges residual incorrect, toxic, hateful, personal and copyrighted content in web-derived corpora despite mitigation, and says the project’s decisions may be revisited.

Permanent record ID: [cohort3.claim.dolma.residual-risk](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort3.claim.dolma.residual-risk)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research](https://sciencetostartup.com/research/data/sources/6/#source-cohort3.source.dolma.residual-risk) Locator: Physical PDF p20, section5 Releasing Dolma; excerpt at physical p20, pdftotext-layout line 7 (1-based).

  > will contain factually

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research (2402.00159v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2402.00159v1/) version of [Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research](https://sciencetostartup.com/research/papers/paper.arxiv.2402.00159/).

Permanent record ID: [identity.claim.paper.arxiv.2402.00159](https://sciencetostartup.com/research/data/assertions/c/#assertion-identity.claim.paper.arxiv.2402.00159)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research](https://sciencetostartup.com/research/data/sources/0/#source-identity.source.paper.arxiv.2402.00159) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 2\], \[4, 4\], \[6, 8\], \[14, 14\]\]; excerpt anchor p1 line 14. Raw PDF SHA-256 d4aa2060184ca64aa2ad81596b94c11ac555ff2420f2fc9f743d0e0ada4f3dbb.

  > arXiv:2402.00159v1 \[cs.CL\] 31 Jan 2024

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research](https://sciencetostartup.com/research/data/sources/c/#source-cohort3.source.dolma.corpus-toolkit)
- [Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research](https://sciencetostartup.com/research/data/sources/6/#source-cohort3.source.dolma.dedup-boundary)
- [Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research](https://sciencetostartup.com/research/data/sources/5/#source-cohort3.source.dolma.evaluation-version)
- [Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research](https://sciencetostartup.com/research/data/sources/1/#source-cohort3.source.dolma.pii-experiment)
- [Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research](https://sciencetostartup.com/research/data/sources/6/#source-cohort3.source.dolma.residual-risk)
- [Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research](https://sciencetostartup.com/research/data/sources/0/#source-identity.source.paper.arxiv.2402.00159)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2402.00159v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2402.00159v1%2F&title=Dolma%3A%20an%20Open%20Corpus%20of%20Three%20Trillion%20Tokens%20for%20Language%20Model%20Pretraining%20Research%20%282402.00159v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2402.00159v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2402.00159v1%2F%20%C2%B7%20Dolma%3A%20an%20Open%20Corpus%20of%20Three%20Trillion%20Tokens%20for%20Language%20Model%20Pretraining%20Research%20%282402.00159v1%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

general_language

**Modality**

text, code

**Workflow**

pretraining_data_curation, data_filtering, deduplication, benchmark_evaluation
