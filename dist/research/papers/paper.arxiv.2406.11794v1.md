---
title: "DataComp-LM: In search of the next generation of training sets for language models (2406.11794v1)"
description: "DataComp-LM (2406.11794v1): The human-quality study samples 499 rule-filtered/deduplicated documents and obtains three labels per document from 16…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2406.11794v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2406.11794v1/"
last-updated: "2026-11-10"
---

# DataComp-LM: In search of the next generation of training sets for language models (2406.11794v1)

Approved evidence



paper.arxiv.2406.11794v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Pinned paper methods, results, limitations and assertion-relevant appendix passages received separate AI source-content review. The disclosed page ledgers retain partial and unread material; full_source means substantive source review beyond metadata, not exhaustive reading, proof certification, reproduction or an audit of underlying records. Dataset and supplier identities are not promoted from paper mentions.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2406.11794v1](https://arxiv.org/abs/2406.11794v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[DataComp-LM: In search of the next generation of training sets for language models (2406.11794v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2406.11794v1/) · paper method: The human-quality study samples 499 rule-filtered/deduplicated documents and obtains three labels per document from 16 English-speaking AI graduate students/professors; 281 documents have unanimous labels.

Permanent record ID: [cohort3.claim.dclm.human-rubric-scope](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort3.claim.dclm.human-rubric-scope)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.
- AppendixM.1 supplies the training-utility rubric, and footnote6 says annotation was voluntary and unpaid. This sample does not establish that all human annotation is ineffective.

Source records

- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/2/#source-cohort3.source.dclm.human-rubric-scope) Locator: Physical PDF pp66-69, AppendixM; excerpt at physical p68, pdftotext-layout line 37 (1-based).

  > 499 random documents

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[DataComp-LM: In search of the next generation of training sets for language models (2406.11794v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2406.11794v1/) · paper method: DCLM’s first evaluation suite omits fairness, multilinguality and safety; compute limits prevent joint exploration of all curation dimensions, sufficient random-seed variation and testing beyond 7B models.

Permanent record ID: [cohort3.claim.dclm.limits](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort3.claim.dclm.limits)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/2/#source-cohort3.source.dclm.limits) Locator: Physical PDF pp11-12, section6; excerpt at physical p12, pdftotext-layout line 35 (1-based).

  > fairness, multilinguality, and safety

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[DataComp-LM: In search of the next generation of training sets for language models (2406.11794v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2406.11794v1/) · paper method: The DCLM-Baseline quality filter uses fastText trained with OpenHermes 2.5 plus high-scoring ELI5 positives and RefinedWeb-sampled negatives, retaining the top 10% by classifier score.

Permanent record ID: [cohort3.claim.dclm.quality-filter](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort3.claim.dclm.quality-filter)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/f/#source-cohort3.source.dclm.quality-filter) Locator: Physical PDF pp8-9, section4.4 and Tables4-5; excerpt at physical p9, pdftotext-layout line 42 (1-based).

  > top 10% of documents

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[DataComp-LM: In search of the next generation of training sets for language models (2406.11794v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2406.11794v1/) · paper method: DCLM provides an unfiltered Common-Crawl-derived pool of 240T GPT-NeoX tokens and five fixed-recipe compute scales; evaluation separates 53-task extended performance, 22-task core performance and five-shot MMLU.

Permanent record ID: [cohort3.claim.dclm.testbed-pool](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort3.claim.dclm.testbed-pool)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/3/#source-cohort3.source.dclm.testbed-pool) Locator: Physical PDF pp3-6, sections3.1-3.5; excerpt at physical p5, pdftotext-layout line 12 (1-based).

  > 240T GPT-NeoX

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[DataComp-LM: In search of the next generation of training sets for language models (2406.11794v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2406.11794v1/) version of [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/papers/paper.arxiv.2406.11794/).

Permanent record ID: [identity.claim.paper.arxiv.2406.11794](https://sciencetostartup.com/research/data/assertions/3/#assertion-identity.claim.paper.arxiv.2406.11794)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/1/#source-identity.source.paper.arxiv.2406.11794) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 2\], \[4, 8\], \[13, 13\]\]; excerpt anchor p1 line 13. Raw PDF SHA-256 f19ea7fda1bf30fd9fe877ef6996c2dbc7f84538d813903b66a7bb7ff8f38bc0.

  > arXiv:2406.11794v1 \[cs.LG\] 17 Jun 2024

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

Approved evidence · As of 10 Nov 2026

[DataComp-LM: In search of the next generation of training sets for language models (2406.11794v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2406.11794v1/) · paper method: For the reported 2.6T-token 7B model, the authors augment DCLM-Baseline with StarCoder and ProofPile2, use a math-enriched annealing phase and extend context; Table 9 reports 63.7% MMLU.

Permanent record ID: [repair.binding.ten.v1.cohort3.claim.dclm.final-model-mixture](https://sciencetostartup.com/research/data/assertions/a/#assertion-repair.binding.ten.v1.cohort3.claim.dclm.final-model-mixture)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.
- The result is not attributable to raw Common Crawl or the baseline filter alone. The paper’s headline64% is rounded.

Source records

- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/3/#source-repair.binding.ten.v1.source.09.1) Locator: Section 5 mixture, math-enriched annealing and context extension; physical PDF p11, per-page pdftotext-layout lines 16-27 (1-based, inclusive). Extract using Poppler pdftotext 26.10.0: pdftotext -f 11 -l 11 -layout INPUT.pdf PAGE.txt; UTF-8 PAGE.txt line numbers are Python str.splitlines() indices plus 1, including blank lines. Page extraction artifact site/output/research-next/reference-binding-repair-ten-author/source-first/dclm.physical-p011.layout.txt; page-text SHA-256 37c916907d0fa3291ac31fff1954e46f021bb595a627229be7967b54f3ac6b35. Page is the PDF physical page from the PDF page tree; do not count whole-document form-feed glyphs as physical page boundaries. Pinned source version 2406.11794v1; URL https://arxiv.org/pdf/2406.11794v1; response SHA-256 f19ea7fda1bf30fd9fe877ef6996c2dbc7f84538d813903b66a7bb7ff8f38bc0. Binding clarification authored 2026-11-10T15:35:41.846248Z; existing capture, no new network retrieval.

  > with the StarCoder \[88\] and ProofPile2 \[13\] data to arrive at a 4.1T token dataset. We
- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/9/#source-repair.binding.ten.v1.source.09.2) Locator: Table 9 complete caption, column headers and final-model rows; exact 63.7 MMLU at 7B/2.6T; physical PDF p12, per-page pdftotext-layout lines 1-25 (1-based, inclusive). Extract using Poppler pdftotext 26.10.0: pdftotext -f 12 -l 12 -layout INPUT.pdf PAGE.txt; UTF-8 PAGE.txt line numbers are Python str.splitlines() indices plus 1, including blank lines. Page extraction artifact site/output/research-next/reference-binding-repair-ten-author/source-first/dclm.physical-p012.layout.txt; page-text SHA-256 72cba359abca40c3790a2b9557d6ab213966d24b40b8cb5c5681783f7fa7fd3e. Page is the PDF physical page from the PDF page tree; do not count whole-document form-feed glyphs as physical page boundaries. Pinned source version 2406.11794v1; URL https://arxiv.org/pdf/2406.11794v1; response SHA-256 f19ea7fda1bf30fd9fe877ef6996c2dbc7f84538d813903b66a7bb7ff8f38bc0. Binding clarification authored 2026-11-10T15:35:41.846248Z; existing capture, no new network retrieval.

  > DCLM- BASELINE           7B       2.6T         ✓       57.1      63.7        45.4
- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/3/#source-repair.binding.ten.v1.source.09.3) Locator: Abstract; paper headline 64% explicitly stated, paired with Table 9's unrounded 63.7; physical PDF p1, per-page pdftotext-layout lines 38-43 (1-based, inclusive). Extract using Poppler pdftotext 26.10.0: pdftotext -f 1 -l 1 -layout INPUT.pdf PAGE.txt; UTF-8 PAGE.txt line numbers are Python str.splitlines() indices plus 1, including blank lines. Page extraction artifact site/output/research-next/reference-binding-repair-ten-author/source-first/dclm.physical-p001.layout.txt; page-text SHA-256 bd8536c0f670159ecb6c5639a825b9fb807c1a209e4e7a9d5ffd5e48ac56ad52. Page is the PDF physical page from the PDF page tree; do not count whole-document form-feed glyphs as physical page boundaries. Pinned source version 2406.11794v1; URL https://arxiv.org/pdf/2406.11794v1; response SHA-256 f19ea7fda1bf30fd9fe877ef6996c2dbc7f84538d813903b66a7bb7ff8f38bc0. Binding clarification authored 2026-11-10T15:35:41.846248Z; existing capture, no new network retrieval.

  > to 64% 5-shot accuracy on MMLU with 2.6T training tokens.

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  reference-binding-repair-ten-adversarial-v1-2026-11-10
- Author: pass · 10 Nov 2026
  reference-binding-repair-ten-author-v1-2026-11-10
- Source verifier: pass · 10 Nov 2026
  reference-binding-repair-ten-source-verifier-v1-2026-11-10

## Connected evidence

- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/2/#source-cohort3.source.dclm.human-rubric-scope)
- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/2/#source-cohort3.source.dclm.limits)
- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/f/#source-cohort3.source.dclm.quality-filter)
- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/3/#source-cohort3.source.dclm.testbed-pool)
- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/1/#source-identity.source.paper.arxiv.2406.11794)
- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/3/#source-repair.binding.ten.v1.source.09.1)
- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/9/#source-repair.binding.ten.v1.source.09.2)
- [DataComp-LM: In search of the next generation of training sets for language models](https://sciencetostartup.com/research/data/sources/3/#source-repair.binding.ten.v1.source.09.3)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2406.11794v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2406.11794v1%2F&title=DataComp-LM%3A%20In%20search%20of%20the%20next%20generation%20of%20training%20sets%20for%20language%20models%20%282406.11794v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2406.11794v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2406.11794v1%2F%20%C2%B7%20DataComp-LM%3A%20In%20search%20of%20the%20next%20generation%20of%20training%20sets%20for%20language%20models%20%282406.11794v1%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

general_language

**Modality**

text

**Workflow**

pretraining_data_curation, model_based_filtering, benchmark_evaluation
