---
title: "APEX-SWE"
description: "APEX-SWE: The leaderboard’s binary test success differs from LM-judged engineering-quality rubrics, which are excluded from leaderboard scoring…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2601.08806/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2601.08806/"
last-updated: "2026-11-10"
---

# APEX-SWE

Approved evidence



paper.arxiv.2601.08806

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Substantive bounded primary methods/results/limitations source review is documented at 2601.08806v3. Integration/observability task methods and rubric distinctions establish benchmark-construction scope. The sandbox results do not become deployed engineering reliability. Original author/source-verifier/adversarial receipts bind every exact approved fact; unread pages, unreplicated experiments and source conflicts remain recorded in the pinned dossier. This admission is for one logical paper work only.

**Review depth**

full source

**Disposition**

included

**arxiv**

[2601.08806](https://arxiv.org/abs/2601.08806)

## Approved findings

Approved evidence · As of 10 Nov 2026

The leaderboard’s binary test success differs from LM-judged engineering-quality rubrics, which are excluded from leaderboard scoring; the paper reports models that score well on rubrics while still failing task tests.

**Scope and reported basis**

**Exact primary version**

2601.08806v3

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2601.08806v3

**Paper work id**

paper.arxiv.2601.08806

Permanent record ID: [mandatory2.claim.arxiv.2601.08806.limitation](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory2.claim.arxiv.2601.08806.limitation)

- Applies to the pinned primary version 2601.08806v3 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [APEX-SWE — limitation context](https://sciencetostartup.com/research/data/sources/a/#source-mandatory2.source.arxiv.2601.08806.limitation.f0188398c7c8) Locator: Sections5-5.1 and Conclusion, correctness versus rubric quality; physical PDF pages 9,10; anchor physical page 9 LF line 11 (1-based, LF byte 0x0A only, blank lines count). Reading-text recipe: pdftotext -f N -l N -enc UTF-8 PINNED.pdf PAGE.read.txt; pdftotext version 26.10.0; anchor text SHA-256 a410106be51942871e62a9a0dc5cbf3093ce34e27e018df3a913dac3a2610838. Raw PDF SHA-256 f0188398c7c89d38d1c4ec6b5d05f585155b919978f782fc95a4e52b9b6733cb. No form-feed splitting.

  > APEX–SWE evaluates engineering quality through rubrics.

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-cohort2-adversarial-2026-11-10-root-mandatory_family_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-cohort2-author-2026-11-10-root-mandatory_paper_cohort2_author
- Source verifier: pass · 10 Nov 2026
  mandatory_paper_cohort2_source_verifier-20261110

Approved evidence · As of 10 Nov 2026

[APEX-SWE](https://sciencetostartup.com/research/papers/paper.arxiv.2601.08806/) uses a persistent ReAct harness with a one-hour timeout; Integration is graded by service-facing pytest tests, Observability by fail-to-pass/pass-to-pass checks, and Pass@1 averages three independent runs.

**Scope and reported basis**

**Exact primary version**

2601.08806v3

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2601.08806v3

**Paper work id**

paper.arxiv.2601.08806

Permanent record ID: [mandatory2.claim.arxiv.2601.08806.method](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory2.claim.arxiv.2601.08806.method)

- Applies to the pinned primary version 2601.08806v3 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [APEX-SWE — method context](https://sciencetostartup.com/research/data/sources/d/#source-mandatory2.source.arxiv.2601.08806.method.f0188398c7c8) Locator: Section2, Experimental Setup and Evals; physical PDF page 3; anchor physical page 3 LF line 6 (1-based, LF byte 0x0A only, blank lines count). Reading-text recipe: pdftotext -f N -l N -enc UTF-8 PINNED.pdf PAGE.read.txt; pdftotext version 26.10.0; anchor text SHA-256 f1083494be3ea0274b6a714ade66d894ba156c181ec85c426d02cac9e7936705. Raw PDF SHA-256 f0188398c7c89d38d1c4ec6b5d05f585155b919978f782fc95a4e52b9b6733cb. No form-feed splitting.

  > model configurations. 3 APEX–SWE Integration 3.1

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-cohort2-adversarial-2026-11-10-root-mandatory_family_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-cohort2-author-2026-11-10-root-mandatory_paper_cohort2_author
- Source verifier: pass · 10 Nov 2026
  mandatory_paper_cohort2_source_verifier-20261110

Approved evidence · As of 10 Nov 2026

[APEX-SWE](https://sciencetostartup.com/research/papers/paper.arxiv.2601.08806/) has 100 Integration and 100 Observability held-out tasks authored by engineers with at leastthree years of experience; Integration includes prompt alignment, test validation and a gold solution, while Observability adapts complex real GitHub issue–PR pairs.

**Scope and reported basis**

**Exact primary version**

2601.08806v3

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2601.08806v3

**Paper work id**

paper.arxiv.2601.08806

Permanent record ID: [mandatory2.claim.arxiv.2601.08806.provenance](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2601.08806.provenance)

- Applies to the pinned primary version 2601.08806v3 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [APEX-SWE — provenance context](https://sciencetostartup.com/research/data/sources/6/#source-mandatory2.source.arxiv.2601.08806.provenance.f0188398c7c8) Locator: Sections3.1 and4.1, task production; physical PDF pages 2,3,6; anchor physical page 2 LF line 22 (1-based, LF byte 0x0A only, blank lines count). Reading-text recipe: pdftotext -f N -l N -enc UTF-8 PINNED.pdf PAGE.read.txt; pdftotext version 26.10.0; anchor text SHA-256 e9c2da8e14313b060ad0d0a493bba70374702c637b22f5a8a860a85817cec69f. Raw PDF SHA-256 f0188398c7c89d38d1c4ec6b5d05f585155b919978f782fc95a4e52b9b6733cb. No form-feed splitting.

  > state. APEX–SWE Integration (n = 100)

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-cohort2-adversarial-2026-11-10-root-mandatory_family_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-cohort2-author-2026-11-10-root-mandatory_paper_cohort2_author
- Source verifier: pass · 10 Nov 2026
  mandatory_paper_cohort2_source_verifier-20261110

Approved evidence · As of 10 Nov 2026

Claude Opus 4.6 with High thinking scores 49.3% Pass@1 on Integration in Table 1 and 31.7% on Observability in Table 3; each task type contains 100 tasks and the percentages average three runs.

**Scope and reported basis**

**Exact primary version**

2601.08806v3

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2601.08806v3

**Paper work id**

paper.arxiv.2601.08806

Permanent record ID: [mandatory2.claim.arxiv.2601.08806.result](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory2.claim.arxiv.2601.08806.result)

- Applies to the pinned primary version 2601.08806v3 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [APEX-SWE — result context](https://sciencetostartup.com/research/data/sources/5/#source-mandatory2.source.arxiv.2601.08806.result.f0188398c7c8) Locator: Tables1 and3, Claude Opus4.6 High rows; physical PDF pages 4,7; anchor physical page 4 LF line 11 (1-based, LF byte 0x0A only, blank lines count). Reading-text recipe: pdftotext -f N -l N -enc UTF-8 PINNED.pdf PAGE.read.txt; pdftotext version 26.10.0; anchor text SHA-256 2305ebd462327d43bcd54b595da5716ceb0d5688d1aa8a245aba53e264c4bb73. Raw PDF SHA-256 f0188398c7c89d38d1c4ec6b5d05f585155b919978f782fc95a4e52b9b6733cb. No form-feed splitting.

  > by Claude Opus 4.6 at 49.3%,

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-cohort2-adversarial-2026-11-10-root-mandatory_family_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-cohort2-author-2026-11-10-root-mandatory_paper_cohort2_author
- Source verifier: pass · 10 Nov 2026
  mandatory_paper_cohort2_source_verifier-20261110

## Connected evidence

- [APEX-SWE — limitation context](https://sciencetostartup.com/research/data/sources/a/#source-mandatory2.source.arxiv.2601.08806.limitation.f0188398c7c8)
- [APEX-SWE — method context](https://sciencetostartup.com/research/data/sources/d/#source-mandatory2.source.arxiv.2601.08806.method.f0188398c7c8)
- [APEX-SWE — provenance context](https://sciencetostartup.com/research/data/sources/6/#source-mandatory2.source.arxiv.2601.08806.provenance.f0188398c7c8)
- [APEX-SWE — result context](https://sciencetostartup.com/research/data/sources/5/#source-mandatory2.source.arxiv.2601.08806.result.f0188398c7c8)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2601.08806&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2601.08806%2F&title=APEX-SWE#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2601.08806%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2601.08806%2F%20%C2%B7%20APEX-SWE) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
