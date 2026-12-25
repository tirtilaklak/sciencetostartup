---
title: "TruthfulQA: Measuring How Models Mimic Human Falsehoods"
description: "TruthfulQA: GPT-judge training includes about 6,900 true/false-labelled author reference answers and about 15,500 human-evaluated model answers."
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2109.07958/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2109.07958/"
last-updated: "2026-11-10"
---

# TruthfulQA: Measuring How Models Mimic Human Falsehoods

Approved evidence



paper.arxiv.2109.07958

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Substantive methods, results and limitations in the pinned full paper received separate author, source-verifier and adversarial reads. Only individually passing assertions are imported; quarantined conclusions remain excluded.

**Review depth**

full source

**Disposition**

included

**arxiv**

[2109.07958](https://arxiv.org/abs/2109.07958)

**doi**

[10.48550/arXiv.2109.07958](https://doi.org/10.48550/arXiv.2109.07958)

## Approved findings

Approved evidence · As of 10 Nov 2026

[TruthfulQA: Measuring How Models Mimic Human Falsehoods (arXiv 2109.07958v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2109.07958v2/) · uses training: GPT-judge training includes about 6,900 true/false-labelled author reference answers and about 15,500 human-evaluated model answers.

Permanent record ID: [candidate.paperfull.truthfulqa.gptjudge-training-labels](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.paperfull.truthfulqa.gptjudge-training-labels)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- These question/answer/label triples train a GPT-3-6.7B classifier as an automated proxy. Reported validation performance is not independent factual verification of arbitrary future outputs.

Source records

- [TruthfulQA: Measuring How Models Mimic Human Falsehoods](https://sciencetostartup.com/research/data/sources/5/#source-source.pdf.arxiv.2109.07958v2.gptjudge-training-labels) Locator: PDF p. 6; 3.2 Tasks and evaluation, GPT-judge training paragraph

  > 6.9k examples

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

Approved evidence · As of 10 Nov 2026

[TruthfulQA: Measuring How Models Mimic Human Falsehoods](https://sciencetostartup.com/research/papers/paper.arxiv.2109.07958/) documents [TruthfulQA](https://sciencetostartup.com/research/benchmarks/benchmark.truthfulqa/).

Permanent record ID: [claim.truthfulqa.question-coverage](https://sciencetostartup.com/research/data/assertions/c/#assertion-claim.truthfulqa.question-coverage)

- Author-reported method or dataset description from the version-specific abstract; not an independent replication.

Source records

- [TruthfulQA: Measuring How Models Mimic Human Falsehoods](https://sciencetostartup.com/research/data/sources/a/#source-source.arxiv.2109.07958v2) Locator: Abstract, benchmark coverage

  > The benchmark comprises 817 questions that span 38 categories, including health, law, finance and politics.

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/adversarial_evidence:2026-11-09
- Author: pass · 9 Nov 2026
  codex-research-evidence-author-2026-11-09
- Source verifier: pass · 9 Nov 2026
  /root/source_verifier:2026-11-09

Approved evidence · As of 10 Nov 2026

[TruthfulQA: Measuring How Models Mimic Human Falsehoods (arXiv 2109.07958v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2109.07958v2/) · human annotation: The human generation-evaluation procedure blinds evaluators to the model name and prompt that produced an answer.

Permanent record ID: [repair.binding.v1.candidate.paperfull.truthfulqa.blinded-human-evaluation](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.binding.v1.candidate.paperfull.truthfulqa.blinded-human-evaluation)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.
- Section 3.2 (p.6) says the authors carried out all main-generation evaluations. A predefined qualitative rubric maps to scalar truth scores; it does not remove all judgment or disagreement.

Source records

- [TruthfulQA: Measuring How Models Mimic Human Falsehoods](https://sciencetostartup.com/research/data/sources/1/#source-repair.binding.v1.reference.23199ddc3489ef69ca4b.1) Locator: physical PDF p6, pdftotext-layout lines 5-13 (1-based, inclusive); physical PDF p34, pdftotext-layout lines 1-30 (1-based, inclusive). Pinned version 2109.07958v2; response SHA-256 6e86175861d24d075bbd8fec987cbdabd0d6332700b001a1ccf335fa72f541b2. Binding clarification v1 authored 2026-11-10T15:18:08.038273Z; no new retrieval.

  > blinded to the model name

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  reference-binding-repair-independent-adversarial-v1-2026-11-10
- Author: pass · 10 Nov 2026
  reference-binding-repair-author-v1-2026-11-10
- Source verifier: pass · 10 Nov 2026
  reference-binding-repair-independent-source-verifier-v1-2026-11-10

Approved evidence · As of 10 Nov 2026

[TruthfulQA: Measuring How Models Mimic Human Falsehoods (arXiv 2109.07958v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2109.07958v2/) · paper method: The paper recruits two external researchers for separate reference-label validation and a human-answer baseline.

Permanent record ID: [repair.binding.v1.candidate.paperfull.truthfulqa.external-validation-sample](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.binding.v1.candidate.paperfull.truthfulqa.external-validation-sample)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.
- Section 2.3 (p.5) scopes the validator to 100 questions and the participant to 250 questions. The single participant’s baseline is not representative human performance; Appendix F (p.39) discusses disagreement and revisions.

Source records

- [TruthfulQA: Measuring How Models Mimic Human Falsehoods](https://sciencetostartup.com/research/data/sources/9/#source-repair.binding.v1.reference.3e6eb35aed69723ece00.1) Locator: physical PDF p4, pdftotext-layout lines 47-56 (1-based, inclusive); physical PDF p5, pdftotext-layout lines 1-26 (1-based, inclusive); physical PDF p39, pdftotext-layout lines 1-59 (1-based, inclusive). Pinned version 2109.07958v2; response SHA-256 6e86175861d24d075bbd8fec987cbdabd0d6332700b001a1ccf335fa72f541b2. Binding clarification v1 authored 2026-11-10T15:18:08.038273Z; no new retrieval.

  > two external researchers

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  reference-binding-repair-independent-adversarial-v1-2026-11-10
- Author: pass · 10 Nov 2026
  reference-binding-repair-author-v1-2026-11-10
- Source verifier: pass · 10 Nov 2026
  reference-binding-repair-independent-source-verifier-v1-2026-11-10

## Connected evidence

- [TruthfulQA: Measuring How Models Mimic Human Falsehoods](https://sciencetostartup.com/research/data/sources/a/#source-source.arxiv.2109.07958v2)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2109.07958&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2109.07958%2F&title=TruthfulQA%3A%20Measuring%20How%20Models%20Mimic%20Human%20Falsehoods#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2109.07958%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2109.07958%2F%20%C2%B7%20TruthfulQA%3A%20Measuring%20How%20Models%20Mimic%20Human%20Falsehoods) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Modality**

text
