---
title: "Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (2103.14749v4)"
description: "This version: The paper cautions that even unanimous five-worker corrections can be wrong. Its corrected-accuracy experiments remove unknown-label cases…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2103.14749v4/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2103.14749v4/"
last-updated: "2026-11-10"
---

# Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (2103.14749v4)

Approved evidence



paper.arxiv.2103.14749v4

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Scoped methods, data-collection or experiment claims were read from the exact pinned preprint version by separate author, source-verifier and adversarial AI invocations. The full cited contexts, including conditions and model/table identities, are bound to approved observations; actual partial/full/unread scopes are retained in review records. This is not a complete-paper, latest-version, corpus, proof, labor, supplier-performance or experiment-reproduction audit. Work and version remain distinct and contribute at most one reviewed paper work.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2103.14749v4](https://arxiv.org/abs/2103.14749v4)

## Approved findings

Approved evidence · As of 10 Nov 2026

[Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (2103.14749v4)](https://sciencetostartup.com/research/papers/paper.arxiv.2103.14749v4/) · paper method: The paper cautions that even unanimous five-worker corrections can be wrong. Its corrected-accuracy experiments remove unknown-label cases and correct only the consensus alternative-label set, so their noise-prevalence denominator differs from the initial fraction of validated label issues.

Permanent record ID: [cohort9.claim.labelerrors.correction-limit](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.labelerrors.correction-limit)

Source records

- [Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks](https://sciencetostartup.com/research/data/sources/0/#source-cohort9.source.labelerrors.correction-limit) Locator: Exact pinned primary 2103.14749v4; 4.1 and 5 Definitions; physical p5 pdftotext-layout lines 47–54; physical p6 pdftotext-layout lines 1–5; physical p6 pdftotext-layout lines 18–40 (1-based). Literal anchor p6 line 1. PDF SHA-256 605c6a72f3a970dbbdd02622079c32d687862455a1152da9f2075e35fad2bf1d; text SHA-256 53f9a9d11a517a2bcdbf4020997c4efd4f446303eaca070c5dfa688dbb350f35.

  > not 100% perfect

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

Approved evidence · As of 10 Nov 2026

[Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (2103.14749v4)](https://sciencetostartup.com/research/papers/paper.arxiv.2103.14749v4/) · paper method: Each screened example was independently shown to five MTurk workers choosing given label, predicted label, both or neither; an example counted as an error when fewer than three accepted the given label. Only random samples were checked for QuickDraw and Amazon Reviews; other flagged sets were fully checked.

Permanent record ID: [cohort9.claim.labelerrors.five-reviewers](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort9.claim.labelerrors.five-reviewers)

Source records

- [Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks](https://sciencetostartup.com/research/data/sources/a/#source-cohort9.source.labelerrors.five-reviewers) Locator: Exact pinned primary 2103.14749v4; 4 Validating label errors; physical p5 pdftotext-layout lines 18–33 (1-based). Literal anchor p5 line 26. PDF SHA-256 605c6a72f3a970dbbdd02622079c32d687862455a1152da9f2075e35fad2bf1d; text SHA-256 53f9a9d11a517a2bcdbf4020997c4efd4f446303eaca070c5dfa688dbb350f35.

  > five workers

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

Approved evidence · As of 10 Nov 2026

[Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (2103.14749v4)](https://sciencetostartup.com/research/papers/paper.arxiv.2103.14749v4/) · paper method: For the 50,000-image ILSVRC 2012 validation set used in place of unavailable ImageNet test labels, Table 1 reports 5,440 screened and checked examples, of which 2,916 met the five-worker validation rule, corresponding to 5.83% of that validation set; validated errors include ambiguity categories and are not all correctable single-label mistakes.

Permanent record ID: [cohort9.claim.labelerrors.imagenet-validation](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort9.claim.labelerrors.imagenet-validation)

Source records

- [Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks](https://sciencetostartup.com/research/data/sources/5/#source-cohort9.source.labelerrors.imagenet-validation) Locator: Exact pinned primary 2103.14749v4; 3 Table 1 and 4 Table 2; physical p4 pdftotext-layout lines 44–64; physical p5 pdftotext-layout lines 1–14; physical p5 pdftotext-layout lines 26–33 (1-based). Literal anchor p4 line 55. PDF SHA-256 605c6a72f3a970dbbdd02622079c32d687862455a1152da9f2075e35fad2bf1d; text SHA-256 53f9a9d11a517a2bcdbf4020997c4efd4f446303eaca070c5dfa688dbb350f35.

  > 2,916

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

Approved evidence · As of 10 Nov 2026

[Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (2103.14749v4)](https://sciencetostartup.com/research/papers/paper.arxiv.2103.14749v4/) · paper method: The study uses confident learning with out-of-sample class probabilities and observed labels to screen likely benchmark errors before human review; its noise model assumes class-conditional noise, and for datasets without test splits the procedure uses cross-validation over the whole dataset.

Permanent record ID: [cohort9.claim.labelerrors.screening](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort9.claim.labelerrors.screening)

Source records

- [Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks](https://sciencetostartup.com/research/data/sources/6/#source-cohort9.source.labelerrors.screening) Locator: Exact pinned primary 2103.14749v4; 3 Identifying label errors; physical p4 pdftotext-layout lines 7–42 (1-based). Literal anchor p4 line 32. PDF SHA-256 605c6a72f3a970dbbdd02622079c32d687862455a1152da9f2075e35fad2bf1d; text SHA-256 53f9a9d11a517a2bcdbf4020997c4efd4f446303eaca070c5dfa688dbb350f35.

  > out-of-sample predicted probabilities

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

## Connected evidence

- [Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks](https://sciencetostartup.com/research/data/sources/0/#source-cohort9.source.labelerrors.correction-limit)
- [Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks](https://sciencetostartup.com/research/data/sources/a/#source-cohort9.source.labelerrors.five-reviewers)
- [Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks](https://sciencetostartup.com/research/data/sources/5/#source-cohort9.source.labelerrors.imagenet-validation)
- [Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks](https://sciencetostartup.com/research/data/sources/6/#source-cohort9.source.labelerrors.screening)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2103.14749v4&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2103.14749v4%2F&title=Pervasive%20Label%20Errors%20in%20Test%20Sets%20Destabilize%20Machine%20Learning%20Benchmarks%20%282103.14749v4%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2103.14749v4%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2103.14749v4%2F%20%C2%B7%20Pervasive%20Label%20Errors%20in%20Test%20Sets%20Destabilize%20Machine%20Learning%20Benchmarks%20%282103.14749v4%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

data_quality

**Modality**

image, text

**Origin**

public_primary_source

**Workflow**

annotation, quality_assurance, research_evaluation
