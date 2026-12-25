---
title: "Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation (2609.26926v1)"
description: "Experts Rise Where LLMs Disagree (2609.26926v1): The workflow computes normalized vote entropy from six LLM predictions and a vote-weighted mean…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2609.26926v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2609.26926v1/"
last-updated: "2026-11-10"
---

# Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation (2609.26926v1)

Approved evidence



paper.arxiv.2609.26926v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Scoped methods, data-collection or experiment claims were read from the exact pinned preprint version by separate author, source-verifier and adversarial AI invocations. The full cited contexts, including conditions and model/table identities, are bound to approved observations; actual partial/full/unread scopes are retained in review records. This is not a complete-paper, latest-version, corpus, proof, labor, supplier-performance or experiment-reproduction audit. Work and version remain distinct and contribute at most one reviewed paper work.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2609.26926v1](https://arxiv.org/abs/2609.26926v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation (2609.26926v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2609.26926v1/) · paper method: The workflow computes normalized vote entropy from six LLM predictions and a vote-weighted mean per label to prioritize expert attention over 6,595 unlabeled tutoring utterances; label disagreement is explicitly not a measure that any prediction or label is incorrect.

Permanent record ID: [cohort9.claim.expertsrise.disagreement-targeting](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort9.claim.expertsrise.disagreement-targeting)

Source records

- [Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation](https://sciencetostartup.com/research/data/sources/a/#source-cohort9.source.expertsrise.disagreement-targeting) Locator: Exact pinned primary 2609.26926v1; 3.2 and 4.2.3; physical p6 pdftotext-layout lines 4–30; physical p14 pdftotext-layout lines 4–9 (1-based). Literal anchor p6 line 5. PDF SHA-256 b227f50171f022ebae29b77f68753a690130c045b7d04bffc2e6cb999c628da1; text SHA-256 aacec9c4116618a8759a2b0ff1d048557dacb8bccfa36781dcff114d5d21c16d.

  > normalized vote entropy

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

Approved evidence · As of 10 Nov 2026

[Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation (2609.26926v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2609.26926v1/) · paper method: Each of two experts supplies rationales for 60 selected utterances, yielding 120 rationalized annotations used by GPT 5.6 Sol to revise 24 codebook entries; reported mean Rationale Labeling time is 169.0 minutes per expert, and workflow target-label assignments differ.

Permanent record ID: [cohort9.claim.expertsrise.expert-effort](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort9.claim.expertsrise.expert-effort)

Source records

- [Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation](https://sciencetostartup.com/research/data/sources/6/#source-cohort9.source.expertsrise.expert-effort) Locator: Exact pinned primary 2609.26926v1; 4.2.2–4.3.2; physical p13 pdftotext-layout lines 13–40; physical p14 pdftotext-layout lines 37–43 (1-based). Literal anchor p14 line 41. PDF SHA-256 b227f50171f022ebae29b77f68753a690130c045b7d04bffc2e6cb999c628da1; text SHA-256 aacec9c4116618a8759a2b0ff1d048557dacb8bccfa36781dcff114d5d21c16d.

  > 120 annotations

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

Approved evidence · As of 10 Nov 2026

[Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation (2609.26926v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2609.26926v1/) · paper method: On the same 4,032 held-out expert-consensus utterances, Rationale Labeling yields 64.9% accuracy and 0.658 weighted F1 versus the final expert-only codebook’s 57.8% and 0.583, averaging eight alternative aggregation methods over one temperature-zero run per codebook from each of six models.

Permanent record ID: [cohort9.claim.expertsrise.heldout-result](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort9.claim.expertsrise.heldout-result)

- Aggregators reuse the same predictions and are not independent trials; 6.1% multi-label references are reduced to the first recorded label. This is agreement with a chosen reference label, not measured universal semantic correctness.

Source records

- [Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation](https://sciencetostartup.com/research/data/sources/f/#source-cohort9.source.expertsrise.heldout-result) Locator: Exact pinned primary 2609.26926v1; 4.2.4 and 5.1; physical p14 pdftotext-layout lines 10–29; physical p15 pdftotext-layout lines 4–32 (1-based). Literal anchor p15 line 13. PDF SHA-256 b227f50171f022ebae29b77f68753a690130c045b7d04bffc2e6cb999c628da1; text SHA-256 aacec9c4116618a8759a2b0ff1d048557dacb8bccfa36781dcff114d5d21c16d.

  > 0.649

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

Approved evidence · As of 10 Nov 2026

[Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation (2609.26926v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2609.26926v1/) · paper method: The study covers one longitudinal annotation project with two experts, largely fixed labels, unequal workflow exposure/effort and possible carryover; transcript errors were neither corrected nor systematically measured, so it does not isolate the causal effect of input format alone.

Permanent record ID: [cohort9.claim.expertsrise.scope-limit](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort9.claim.expertsrise.scope-limit)

Source records

- [Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation](https://sciencetostartup.com/research/data/sources/4/#source-cohort9.source.expertsrise.scope-limit) Locator: Exact pinned primary 2609.26926v1; 7 Limitations and 4.2.4; physical p20 pdftotext-layout lines 31–45; physical p14 pdftotext-layout lines 25–29 (1-based). Literal anchor p20 line 34. PDF SHA-256 b227f50171f022ebae29b77f68753a690130c045b7d04bffc2e6cb999c628da1; text SHA-256 aacec9c4116618a8759a2b0ff1d048557dacb8bccfa36781dcff114d5d21c16d.

  > two experts

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

## Connected evidence

- [Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation](https://sciencetostartup.com/research/data/sources/a/#source-cohort9.source.expertsrise.disagreement-targeting)
- [Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation](https://sciencetostartup.com/research/data/sources/6/#source-cohort9.source.expertsrise.expert-effort)
- [Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation](https://sciencetostartup.com/research/data/sources/f/#source-cohort9.source.expertsrise.heldout-result)
- [Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation](https://sciencetostartup.com/research/data/sources/4/#source-cohort9.source.expertsrise.scope-limit)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2609.26926v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2609.26926v1%2F&title=Experts%20Rise%20Where%20LLMs%20Disagree%3A%20Using%20Cross-Model%20Disagreement%20to%20Target%20Expert%20Effort%20in%20LLM%20Codebook%20Revision%20for%20Large-Scale%20Annotation%20%282609.26926v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2609.26926v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2609.26926v1%2F%20%C2%B7%20Experts%20Rise%20Where%20LLMs%20Disagree%3A%20Using%20Cross-Model%20Disagreement%20to%20Target%20Expert%20Effort%20in%20LLM%20Codebook%20Revision%20for%20Large-Scale%20Annotation%20%282609.26926v1%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

expert_adjudication

**Modality**

text

**Origin**

public_primary_source

**Workflow**

annotation, quality_assurance, research_evaluation
