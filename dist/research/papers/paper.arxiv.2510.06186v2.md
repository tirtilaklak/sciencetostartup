---
title: "RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback (2510.06186v2)"
description: "RECODE-H (2510.06186v2): The seven-model study fixes generation temperature 0 and top-p 1, allows at most ten feedback rounds and three agent actions…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2510.06186v2/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2510.06186v2/"
last-updated: "2026-11-10"
---

# RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback (2510.06186v2)

Approved evidence



paper.arxiv.2510.06186v2

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Scoped methods, data-collection or experiment claims were read from the exact pinned preprint version by separate author, source-verifier and adversarial AI invocations. The full cited contexts, including conditions and model/table identities, are bound to approved observations; actual partial/full/unread scopes are retained in review records. This is not a complete-paper, latest-version, corpus, proof, labor, supplier-performance or experiment-reproduction audit. Work and version remain distinct and contribute at most one reviewed paper work.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2510.06186v2](https://arxiv.org/abs/2510.06186v2)

## Approved findings

Approved evidence · As of 10 Nov 2026

[RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback (2510.06186v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2510.06186v2/) · paper method: The seven-model study fixes generation temperature 0 and top-p 1, allows at most ten feedback rounds and three agent actions per turn, and reports richer-feedback gains in correctness and task-solve metrics; the highest level includes answer-code snippets, so gains are conditional on that extra information.

Permanent record ID: [cohort9.claim.recodeh.bounded-evaluation](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort9.claim.recodeh.bounded-evaluation)

- Temperature zero is the reported decoding setting, not a guarantee of deterministic remote API behavior.

Source records

- [RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback](https://sciencetostartup.com/research/data/sources/c/#source-cohort9.source.recodeh.bounded-evaluation) Locator: Exact pinned primary 2510.06186v2; 5 Experimental Setup and 5.1 Main Result; physical p6 pdftotext-layout lines 60–70; physical p7 pdftotext-layout lines 6–30; physical p5 pdftotext-layout lines 16–24 (1-based). Literal anchor p6 line 67. PDF SHA-256 26b048307df93645e02a2eb852b1cb0ea1687c0f8ccd7ec66935fe649f903efb; text SHA-256 252964aa8435cfcfc5be33e3c1544e5bb2af42450f89f1c352385f54966d8321.

  > up to 10 rounds

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5ed416a2-f213-4f1f-a547-b498d4b78211
- Author: pass · 10 Nov 2026
  3e1f5b66-4514-4d8b-83e6-30ab769a26ad
- Source verifier: pass · 10 Nov 2026
  6324e218-7345-4ae3-8ad6-a9b55dd8305d

Approved evidence · As of 10 Nov 2026

[RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback (2510.06186v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2510.06186v2/) · paper method: RECODE-H construction uses 26 PhD-level researchers with relevant top-conference publications to review Gemini-2.5-Pro drafts of code comments, instructions and tests; included open-source research implementations must execute successfully and require less than 24 GB GPU memory.

Permanent record ID: [cohort9.claim.recodeh.expert-construction](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort9.claim.recodeh.expert-construction)

Source records

- [RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback](https://sciencetostartup.com/research/data/sources/4/#source-cohort9.source.recodeh.expert-construction) Locator: Exact pinned primary 2510.06186v2; 3.1 Benchmark Construction; physical p3 pdftotext-layout lines 44–59; physical p4 pdftotext-layout lines 61–89 (1-based). Literal anchor p3 line 45. PDF SHA-256 26b048307df93645e02a2eb852b1cb0ea1687c0f8ccd7ec66935fe649f903efb; text SHA-256 252964aa8435cfcfc5be33e3c1544e5bb2af42450f89f1c352385f54966d8321.

  > 26 annotators

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

Approved evidence · As of 10 Nov 2026

[RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback (2510.06186v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2510.06186v2/) · paper method: MRR is defined by the first turn producing test-correct code and Recall@n by tasks solved within n turns; CodeBLEU and CodeBERTScore compare against canonical implementations. The conclusion leaves actual human-in-the-loop feedback and broader research stages for future work.

Permanent record ID: [cohort9.claim.recodeh.metric-scope](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort9.claim.recodeh.metric-scope)

Source records

- [RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback](https://sciencetostartup.com/research/data/sources/1/#source-cohort9.source.recodeh.metric-scope) Locator: Exact pinned primary 2510.06186v2; 3.2 Evaluation Metrics; physical p5 pdftotext-layout lines 34–40; physical p9 pdftotext-layout lines 51–60; physical p10 pdftotext-layout lines 6–8 (1-based). Literal anchor p5 line 36. PDF SHA-256 26b048307df93645e02a2eb852b1cb0ea1687c0f8ccd7ec66935fe649f903efb; text SHA-256 252964aa8435cfcfc5be33e3c1544e5bb2af42450f89f1c352385f54966d8321.

  > first turn

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

Approved evidence · As of 10 Nov 2026

[RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback (2510.06186v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2510.06186v2/) · paper method: The five feedback levels range from execution logs through diagnosis and repair guidance to explicitly supplying the correct code snippet. GPT-o4-mini simulates an expert using execution results, canonical code and annotated comments; the evaluation feedback is model-generated rather than a live human trial.

Permanent record ID: [cohort9.claim.recodeh.simulated-feedback](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort9.claim.recodeh.simulated-feedback)

Source records

- [RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback](https://sciencetostartup.com/research/data/sources/b/#source-cohort9.source.recodeh.simulated-feedback) Locator: Exact pinned primary 2510.06186v2; 3.2 Feedback Hierarchy; physical p5 pdftotext-layout lines 6–33 (1-based). Literal anchor p5 line 26. PDF SHA-256 26b048307df93645e02a2eb852b1cb0ea1687c0f8ccd7ec66935fe649f903efb; text SHA-256 252964aa8435cfcfc5be33e3c1544e5bb2af42450f89f1c352385f54966d8321.

  > GPT-o4-mini

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

## Connected evidence

- [RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback](https://sciencetostartup.com/research/data/sources/c/#source-cohort9.source.recodeh.bounded-evaluation)
- [RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback](https://sciencetostartup.com/research/data/sources/4/#source-cohort9.source.recodeh.expert-construction)
- [RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback](https://sciencetostartup.com/research/data/sources/1/#source-cohort9.source.recodeh.metric-scope)
- [RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback](https://sciencetostartup.com/research/data/sources/b/#source-cohort9.source.recodeh.simulated-feedback)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2510.06186v2&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2510.06186v2%2F&title=RECODE-H%3A%20A%20Benchmark%20for%20Research%20Code%20Development%20with%20Interactive%20Human%20Feedback%20%282510.06186v2%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2510.06186v2%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2510.06186v2%2F%20%C2%B7%20RECODE-H%3A%20A%20Benchmark%20for%20Research%20Code%20Development%20with%20Interactive%20Human%20Feedback%20%282510.06186v2%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

agent_feedback

**Modality**

text

**Origin**

public_primary_source

**Workflow**

annotation, quality_assurance, research_evaluation
