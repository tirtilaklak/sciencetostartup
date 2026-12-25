---
title: "DataComp: In search of the next generation of multimodal datasets (2304.14108v1)"
description: "DataComp (2304.14108v1): DataComp’s filtering track fixes the candidate pool and training compute by total samples seen while allowing the filtered…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2304.14108v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2304.14108v1/"
last-updated: "2026-11-10"
---

# DataComp: In search of the next generation of multimodal datasets (2304.14108v1)

Approved evidence



paper.arxiv.2304.14108v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Pinned paper methods, results, limitations and assertion-relevant appendix passages received separate AI source-content review. The disclosed page ledgers retain partial and unread material; full_source means substantive source review beyond metadata, not exhaustive reading, proof certification, reproduction or an audit of underlying records. Dataset and supplier identities are not promoted from paper mentions.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2304.14108v1](https://arxiv.org/abs/2304.14108v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[DataComp: In search of the next generation of multimodal datasets (2304.14108v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2304.14108v1/) · paper method: DataComp’s filtering track fixes the candidate pool and training compute by total samples seen while allowing the filtered dataset size to vary; it also offers a separate bring-your-own-data track and four compute scales.

Permanent record ID: [cohort3.claim.datacomp.controlled-design](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort3.claim.datacomp.controlled-design)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [DataComp: In search of the next generation of multimodal datasets](https://sciencetostartup.com/research/data/sources/8/#source-cohort3.source.datacomp.controlled-design) Locator: Physical PDF pp6-7, section3.1 and Table2; excerpt at physical p6, pdftotext-layout line 38 (1-based).

  > total number of samples seen

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[DataComp: In search of the next generation of multimodal datasets (2304.14108v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2304.14108v1/) · paper method: The paper warns that ImageNet performance is not representative of every task and reports demographic biases in face classification; some tested BYOD sources can increase misclassification risk.

Permanent record ID: [cohort3.claim.datacomp.evaluation-limits](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort3.claim.datacomp.evaluation-limits)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [DataComp: In search of the next generation of multimodal datasets](https://sciencetostartup.com/research/data/sources/3/#source-cohort3.source.datacomp.evaluation-limits) Locator: Physical PDF pp15-16, section5.3 and section6; excerpt at physical p16, pdftotext-layout line 10 (1-based).

  > demographic biases

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[DataComp: In search of the next generation of multimodal datasets (2304.14108v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2304.14108v1/) · paper method: At xlarge scale, the image-based/CLIP-score intersection baseline named DataComp-1B contains 1.4B samples and reports 79.2% zero-shot ImageNet accuracy after 12.8B samples seen, versus 72.3% for no filtering under the table’s matched scale.

Permanent record ID: [cohort3.claim.datacomp.filtered-baseline](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort3.claim.datacomp.filtered-baseline)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [DataComp: In search of the next generation of multimodal datasets](https://sciencetostartup.com/research/data/sources/3/#source-cohort3.source.datacomp.filtered-baseline) Locator: Physical PDF pp10-12, section3.5 and Table3; excerpt at physical p12, pdftotext-layout line 44 (1-based).

  > 1.4B samples

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[DataComp: In search of the next generation of multimodal datasets (2304.14108v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2304.14108v1/) · paper method: CommonPool generation starts from Common Crawl image URLs with nonempty alt-text, uses unsafe-content filtering and evaluation-image near-duplicate removal to construct the 12.8B xlarge pool, and provides face bounding-box metadata for default blurring during participant image download.

Permanent record ID: [cohort3.claim.datacomp.pool-processing](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort3.claim.datacomp.pool-processing)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.
- These are described preprocessing steps, not a verified guarantee of absence of unsafe content or personal information.

Source records

- [DataComp: In search of the next generation of multimodal datasets](https://sciencetostartup.com/research/data/sources/e/#source-cohort3.source.datacomp.pool-processing) Locator: Physical PDF pp8-9, section3.2 CommonPool generation; pp39-40 AppendixG Face blurring; pp41-42 AppendixH creation pipeline; excerpt at physical p42, pdftotext-layout line 25 (1-based).

  > automatically blurs faces

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  27fbf66d-7f18-4f3c-a55d-d58fbd1b1e8b
- Author: pass · 10 Nov 2026
  sts-paper-cohort3-author-revision002-d3f17902-fef5-4ae1-868d-2ce40664b7b1
- Source verifier: pass · 10 Nov 2026
  654263b7-423e-445b-991b-15b36d946619

Approved evidence · As of 10 Nov 2026

[DataComp: In search of the next generation of multimodal datasets (2304.14108v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2304.14108v1/) version of [DataComp: In search of the next generation of multimodal datasets](https://sciencetostartup.com/research/papers/paper.arxiv.2304.14108/).

Permanent record ID: [identity.claim.paper.arxiv.2304.14108](https://sciencetostartup.com/research/data/assertions/d/#assertion-identity.claim.paper.arxiv.2304.14108)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [DataComp: In search of the next generation of multimodal datasets](https://sciencetostartup.com/research/data/sources/4/#source-identity.source.paper.arxiv.2304.14108) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 2\], \[4, 6\], \[11, 11\]\]; excerpt anchor p1 line 11. Raw PDF SHA-256 b001791ad499b7aed924de73226bfdcb366bf1c407ff1aa912f8cf78f08363ee.

  > arXiv:2304.14108v1 \[cs.CV\] 27 Apr 2023

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [DataComp: In search of the next generation of multimodal datasets](https://sciencetostartup.com/research/data/sources/8/#source-cohort3.source.datacomp.controlled-design)
- [DataComp: In search of the next generation of multimodal datasets](https://sciencetostartup.com/research/data/sources/3/#source-cohort3.source.datacomp.evaluation-limits)
- [DataComp: In search of the next generation of multimodal datasets](https://sciencetostartup.com/research/data/sources/3/#source-cohort3.source.datacomp.filtered-baseline)
- [DataComp: In search of the next generation of multimodal datasets](https://sciencetostartup.com/research/data/sources/e/#source-cohort3.source.datacomp.pool-processing)
- [DataComp: In search of the next generation of multimodal datasets](https://sciencetostartup.com/research/data/sources/4/#source-identity.source.paper.arxiv.2304.14108)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2304.14108v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2304.14108v1%2F&title=DataComp%3A%20In%20search%20of%20the%20next%20generation%20of%20multimodal%20datasets%20%282304.14108v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2304.14108v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2304.14108v1%2F%20%C2%B7%20DataComp%3A%20In%20search%20of%20the%20next%20generation%20of%20multimodal%20datasets%20%282304.14108v1%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

general_language

**Modality**

image, text

**Workflow**

multimodal_curation, data_filtering, benchmark_evaluation
