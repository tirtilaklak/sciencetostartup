---
title: "CrowdAgent: Multi-Agent Managed Multi-Source Annotation System (ACL-Anthology-2025.emnlp-demos.72-captured-copy)"
description: "CrowdAgent (ACL-Anthology-2025.emnlp-demos.72-captured-copy): Table 1 reports CrowdAgent above the listed baselines on six multimodal classification…"
canonical: "https://sciencetostartup.com/research/papers/paper.acl.2025.emnlp-demos.72.anthology-capture-20261110/"
url: "https://sciencetostartup.com/research/papers/paper.acl.2025.emnlp-demos.72.anthology-capture-20261110/"
last-updated: "2026-11-10"
---

# CrowdAgent: Multi-Agent Managed Multi-Source Annotation System (ACL-Anthology-2025.emnlp-demos.72-captured-copy)

Approved evidence



paper.acl.2025.emnlp-demos.72.anthology-capture-20261110

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Scoped methods, data-collection or experiment claims were read from the exact pinned preprint version by separate author, source-verifier and adversarial AI invocations. The full cited contexts, including conditions and model/table identities, are bound to approved observations; actual partial/full/unread scopes are retained in review records. This is not a complete-paper, latest-version, corpus, proof, labor, supplier-performance or experiment-reproduction audit. Work and version remain distinct and contribute at most one reviewed paper work.

**Review depth**

full source

**Disposition**

included

**acl_copy**

ACL-Anthology-2025.emnlp-demos.72-captured-copy

## Approved findings

Approved evidence · As of 10 Nov 2026

[CrowdAgent: Multi-Agent Managed Multi-Source Annotation System (ACL-Anthology-2025.emnlp-demos.72-captured-copy)](https://sciencetostartup.com/research/papers/paper.acl.2025.emnlp-demos.72.anthology-capture-20261110/) · paper method: Table 1 reports CrowdAgent above the listed baselines on six multimodal classification tasks at fixed human annotation proportions: 5% for MM-IMDb and COV-CTR and 15% for CrisisMMD’s three subtasks and V-SNLI. This compares annotation accuracy under those ratios rather than holding total system cost or all computation equal.

Permanent record ID: [cohort9.claim.crowdagent.fixed-human-ratios](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort9.claim.crowdagent.fixed-human-ratios)

- Main-table result only; appendix training/model/budget details are not fully examined here, so no exact-cost, universal efficiency or supplier-performance claim is made.

Source records

- [CrowdAgent: Multi-Agent Managed Multi-Source Annotation System](https://sciencetostartup.com/research/data/sources/7/#source-cohort9.source.crowdagent.fixed-human-ratios) Locator: Exact pinned primary ACL-Anthology-2025.emnlp-demos.72-captured-copy; 3 Main Results Table 1; physical p5 pdftotext-layout lines 1–10; physical p6 pdftotext-layout lines 25–40; physical p6 pdftotext-layout lines 43–62 (1-based). Literal anchor p5 line 10. PDF SHA-256 db55042820e04c3c7ffd5d0b62aaffde024486f1811f9b0508f08a791218500e; text SHA-256 e56670c9f0eb7a649552ea216c3f18aea38a6cf22b23ddfc0f9a8e1efcc28ccb.

  > fixed human annotation proportion

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

Approved evidence · As of 10 Nov 2026

[CrowdAgent: Multi-Agent Managed Multi-Source Annotation System (ACL-Anthology-2025.emnlp-demos.72-captured-copy)](https://sciencetostartup.com/research/papers/paper.acl.2025.emnlp-demos.72.anthology-capture-20261110/) · paper method: CrowdAgent mixes a labeled golden set into the annotation dataset for the QA agent’s aggregation/profiling; the source says golden labels are not exposed to annotators or used as in-context examples. Default Bayesian aggregation estimates confusion matrices from that set and marks confidence-threshold convergence.

Permanent record ID: [cohort9.claim.crowdagent.hidden-gold](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort9.claim.crowdagent.hidden-gold)

Source records

- [CrowdAgent: Multi-Agent Managed Multi-Source Annotation System](https://sciencetostartup.com/research/data/sources/a/#source-cohort9.source.crowdagent.hidden-gold) Locator: Exact pinned primary ACL-Anthology-2025.emnlp-demos.72-captured-copy; 2 System Notations; physical p2 pdftotext-layout lines 9–26; physical p3 pdftotext-layout lines 47–64 (1-based). Literal anchor p2 line 25. PDF SHA-256 db55042820e04c3c7ffd5d0b62aaffde024486f1811f9b0508f08a791218500e; text SHA-256 e56670c9f0eb7a649552ea216c3f18aea38a6cf22b23ddfc0f9a8e1efcc28ccb.

  > never exposed

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

Approved evidence · As of 10 Nov 2026

[CrowdAgent: Multi-Agent Managed Multi-Source Annotation System (ACL-Anthology-2025.emnlp-demos.72-captured-copy)](https://sciencetostartup.com/research/papers/paper.acl.2025.emnlp-demos.72.anthology-capture-20261110/) · paper method: The described iterative workflow uses cheap model labels, small-model denoising and then routes low-confidence, diverse cases to humans using Core-Set selection; it stops on budget, round or confidence conditions and flags difficult residual cases for final human verification.

Permanent record ID: [cohort9.claim.crowdagent.human-routing](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort9.claim.crowdagent.human-routing)

Source records

- [CrowdAgent: Multi-Agent Managed Multi-Source Annotation System](https://sciencetostartup.com/research/data/sources/f/#source-cohort9.source.crowdagent.human-routing) Locator: Exact pinned primary ACL-Anthology-2025.emnlp-demos.72-captured-copy; 2.4 Scheduling Agent; physical p5 pdftotext-layout lines 18–44; physical p5 pdftotext-layout lines 46–55; physical p5 pdftotext-layout lines 13–17 (1-based). Literal anchor p5 line 22. PDF SHA-256 db55042820e04c3c7ffd5d0b62aaffde024486f1811f9b0508f08a791218500e; text SHA-256 e56670c9f0eb7a649552ea216c3f18aea38a6cf22b23ddfc0f9a8e1efcc28ccb.

  > Core-Set

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5ed416a2-f213-4f1f-a547-b498d4b78211
- Author: pass · 10 Nov 2026
  3e1f5b66-4514-4d8b-83e6-30ab769a26ad
- Source verifier: pass · 10 Nov 2026
  6324e218-7345-4ae3-8ad6-a9b55dd8305d

Approved evidence · As of 10 Nov 2026

[CrowdAgent: Multi-Agent Managed Multi-Source Annotation System (ACL-Anthology-2025.emnlp-demos.72-captured-copy)](https://sciencetostartup.com/research/papers/paper.acl.2025.emnlp-demos.72.anthology-capture-20261110/) · paper method: The limitations acknowledge residual errors requiring targeted human verification and dependence on underlying model capability; a confidence-converged output is not thereby established as an error-free dataset.

Permanent record ID: [cohort9.claim.crowdagent.residual-errors](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort9.claim.crowdagent.residual-errors)

Source records

- [CrowdAgent: Multi-Agent Managed Multi-Source Annotation System](https://sciencetostartup.com/research/data/sources/9/#source-cohort9.source.crowdagent.residual-errors) Locator: Exact pinned primary ACL-Anthology-2025.emnlp-demos.72-captured-copy; Limitations; physical p7 pdftotext-layout lines 10–32 (1-based). Literal anchor p7 line 14. PDF SHA-256 db55042820e04c3c7ffd5d0b62aaffde024486f1811f9b0508f08a791218500e; text SHA-256 e56670c9f0eb7a649552ea216c3f18aea38a6cf22b23ddfc0f9a8e1efcc28ccb.

  > residual errors

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

## Connected evidence

- [CrowdAgent: Multi-Agent Managed Multi-Source Annotation System](https://sciencetostartup.com/research/data/sources/7/#source-cohort9.source.crowdagent.fixed-human-ratios)
- [CrowdAgent: Multi-Agent Managed Multi-Source Annotation System](https://sciencetostartup.com/research/data/sources/a/#source-cohort9.source.crowdagent.hidden-gold)
- [CrowdAgent: Multi-Agent Managed Multi-Source Annotation System](https://sciencetostartup.com/research/data/sources/f/#source-cohort9.source.crowdagent.human-routing)
- [CrowdAgent: Multi-Agent Managed Multi-Source Annotation System](https://sciencetostartup.com/research/data/sources/9/#source-cohort9.source.crowdagent.residual-errors)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.acl.2025.emnlp-demos.72.anthology-capture-20261110&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.acl.2025.emnlp-demos.72.anthology-capture-20261110%2F&title=CrowdAgent%3A%20Multi-Agent%20Managed%20Multi-Source%20Annotation%20System%20%28ACL-Anthology-2025.emnlp-demos.72-captured-copy%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.acl.2025.emnlp-demos.72.anthology-capture-20261110%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.acl.2025.emnlp-demos.72.anthology-capture-20261110%2F%20%C2%B7%20CrowdAgent%3A%20Multi-Agent%20Managed%20Multi-Source%20Annotation%20System%20%28ACL-Anthology-2025.emnlp-demos.72-captured-copy%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

multimodal_annotation

**Modality**

image, text

**Origin**

public_primary_source

**Workflow**

annotation, quality_assurance, research_evaluation
