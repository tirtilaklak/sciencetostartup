---
title: "Program Synthesis with Large Language Models (2108.07732v1)"
description: "Program Synthesis with Large Language Models (2108.07732v1): The authors manually inspected, edited and pruned MBPP into a 426-question edited subset…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2108.07732v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2108.07732v1/"
last-updated: "2026-11-10"
---

# Program Synthesis with Large Language Models (2108.07732v1)

Approved evidence



paper.arxiv.2108.07732v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Pinned paper methods, results, limitations and assertion-relevant appendix passages received separate AI source-content review. Per-role page scopes remain explicitly partial; this is neither exhaustive reading nor benchmark execution, experiment reproduction, raw-data audit or human peer review. Benchmark-family and supplier records are not automatically promoted from this paper review.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2108.07732v1](https://arxiv.org/abs/2108.07732v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[Program Synthesis with Large Language Models (2108.07732v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2108.07732v1/) · paper method: The authors manually inspected, edited and pruned MBPP into a 426-question edited subset; their original-versus-edited evaluation compares 100 overlapping questions.

Permanent record ID: [cohort4.claim.mbpp.edited-subset](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort4.claim.mbpp.edited-subset)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported method; no experiment, dataset-record audit or formal proof was independently reproduced.
- The edited subset and original dataset are separate manifestations within one benchmark family.

Source records

- [Program Synthesis with Large Language Models](https://sciencetostartup.com/research/data/sources/8/#source-cohort4.source.mbpp.edited-subset) Locator: Physical PDF p4 lines29-43, section2.1; anchor physical p4, pdftotext-layout line 33 (1-based); full paper response SHA-256 820a8de4a9fe8aef947a40d5da13db0d660baf3658b4a9cebf6d30ac5ba351ab.

  > 426

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort4-adversarial-177ef311-0374-46bd-8da9-c6ef17b3372e
- Author: pass · 10 Nov 2026
  sts-paper-cohort4-author-5a6391c9-a579-4445-a4ed-fb32b8910b59
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort4-source-verifier-d2555973-4b40-4739-b28a-58c028146708

Approved evidence · As of 10 Nov 2026

[Program Synthesis with Large Language Models (2108.07732v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2108.07732v1/) · paper method: MBPP was constructed by an internal pool of crowdworkers with basic Python knowledge who supplied a problem statement, a self-contained reference function and three semantic test cases per problem; the original collection has 974 problems.

Permanent record ID: [cohort4.claim.mbpp.human-construction](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort4.claim.mbpp.human-construction)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported method; no experiment, dataset-record audit or formal proof was independently reproduced.

Source records

- [Program Synthesis with Large Language Models](https://sciencetostartup.com/research/data/sources/9/#source-cohort4.source.mbpp.human-construction) Locator: Physical PDF p4 lines12-28, section2.1; anchor physical p4, pdftotext-layout line 13 (1-based); full paper response SHA-256 820a8de4a9fe8aef947a40d5da13db0d660baf3658b4a9cebf6d30ac5ba351ab.

  > 974 short Python

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort4-adversarial-177ef311-0374-46bd-8da9-c6ef17b3372e
- Author: pass · 10 Nov 2026
  sts-paper-cohort4-author-5a6391c9-a579-4445-a4ed-fb32b8910b59
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort4-source-verifier-d2555973-4b40-4739-b28a-58c028146708

Approved evidence · As of 10 Nov 2026

[Program Synthesis with Large Language Models (2108.07732v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2108.07732v1/) · paper method: The authors’ whitespace-normalized line-overlap analysis found 32 of 974 MBPP reference programs with more than half their eligible lines matched in a pretraining document.

Permanent record ID: [cohort4.claim.mbpp.overlap-check](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort4.claim.mbpp.overlap-check)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported method; no experiment, dataset-record audit or formal proof was independently reproduced.
- The check excludes non-English and conversational pretraining documents and lines appearing more than twice in MBPP; it is not proof of contamination absence.

Source records

- [Program Synthesis with Large Language Models](https://sciencetostartup.com/research/data/sources/e/#source-cohort4.source.mbpp.overlap-check) Locator: Physical PDF p10 lines43-59, section4.8; anchor physical p10, pdftotext-layout line 57 (1-based); full paper response SHA-256 820a8de4a9fe8aef947a40d5da13db0d660baf3658b4a9cebf6d30ac5ba351ab.

  > 32 of 974

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort4-adversarial-177ef311-0374-46bd-8da9-c6ef17b3372e
- Author: pass · 10 Nov 2026
  sts-paper-cohort4-author-5a6391c9-a579-4445-a4ed-fb32b8910b59
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort4-source-verifier-d2555973-4b40-4739-b28a-58c028146708

Approved evidence · As of 10 Nov 2026

[Program Synthesis with Large Language Models (2108.07732v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2108.07732v1/) · paper method: The paper documents a generated MBPP program that hard-codes a tested input and passes the supplied assertions without implementing the intended function.

Permanent record ID: [cohort4.claim.mbpp.test-overfit](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort4.claim.mbpp.test-overfit)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported method; no experiment, dataset-record audit or formal proof was independently reproduced.

Source records

- [Program Synthesis with Large Language Models](https://sciencetostartup.com/research/data/sources/c/#source-cohort4.source.mbpp.test-overfit) Locator: Physical PDF p9 lines13-23 and40-42, section4.5; anchor physical p9, pdftotext-layout line 18 (1-based); full paper response SHA-256 820a8de4a9fe8aef947a40d5da13db0d660baf3658b4a9cebf6d30ac5ba351ab.

  > passes the test cases trivially

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort4-adversarial-177ef311-0374-46bd-8da9-c6ef17b3372e
- Author: pass · 10 Nov 2026
  sts-paper-cohort4-author-5a6391c9-a579-4445-a4ed-fb32b8910b59
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort4-source-verifier-d2555973-4b40-4739-b28a-58c028146708

Approved evidence · As of 10 Nov 2026

[Program Synthesis with Large Language Models (2108.07732v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2108.07732v1/) version of [Program Synthesis with Large Language Models](https://sciencetostartup.com/research/papers/paper.arxiv.2108.07732/).

Permanent record ID: [identity.claim.paper.arxiv.2108.07732](https://sciencetostartup.com/research/data/assertions/0/#assertion-identity.claim.paper.arxiv.2108.07732)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [Program Synthesis with Large Language Models](https://sciencetostartup.com/research/data/sources/6/#source-identity.source.paper.arxiv.2108.07732) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 2\], \[4, 4\], \[6, 6\], \[9, 9\], \[13, 15\]\]; excerpt anchor p1 line 14. Raw PDF SHA-256 820a8de4a9fe8aef947a40d5da13db0d660baf3658b4a9cebf6d30ac5ba351ab.

  > arXiv:2108.07732v1 \[cs.PL\] 16 Aug 2021

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [Program Synthesis with Large Language Models](https://sciencetostartup.com/research/data/sources/8/#source-cohort4.source.mbpp.edited-subset)
- [Program Synthesis with Large Language Models](https://sciencetostartup.com/research/data/sources/9/#source-cohort4.source.mbpp.human-construction)
- [Program Synthesis with Large Language Models](https://sciencetostartup.com/research/data/sources/e/#source-cohort4.source.mbpp.overlap-check)
- [Program Synthesis with Large Language Models](https://sciencetostartup.com/research/data/sources/c/#source-cohort4.source.mbpp.test-overfit)
- [Program Synthesis with Large Language Models](https://sciencetostartup.com/research/data/sources/6/#source-identity.source.paper.arxiv.2108.07732)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2108.07732v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2108.07732v1%2F&title=Program%20Synthesis%20with%20Large%20Language%20Models%20%282108.07732v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2108.07732v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2108.07732v1%2F%20%C2%B7%20Program%20Synthesis%20with%20Large%20Language%20Models%20%282108.07732v1%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

code_generation

**Modality**

text, code

**Workflow**

benchmark_evaluation
