---
title: "Evaluating Large Language Models Trained on Code (2107.03374v1)"
description: "Evaluating Large Language Models Trained on Code (2107.03374v1): The paper finds overlapping BLEU-score distributions for unit-test-correct and incorrect…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2107.03374v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2107.03374v1/"
last-updated: "2026-11-10"
---

# Evaluating Large Language Models Trained on Code (2107.03374v1)

Approved evidence



paper.arxiv.2107.03374v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Pinned paper methods, results, limitations and assertion-relevant appendix passages received separate AI source-content review. Per-role page scopes remain explicitly partial; this is neither exhaustive reading nor benchmark execution, experiment reproduction, raw-data audit or human peer review. Benchmark-family and supplier records are not automatically promoted from this paper review.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2107.03374v1](https://arxiv.org/abs/2107.03374v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[Evaluating Large Language Models Trained on Code (2107.03374v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2107.03374v1/) · paper method: The paper finds overlapping BLEU-score distributions for unit-test-correct and incorrect HumanEval completions and cautions that higher BLEU need not imply better functional correctness.

Permanent record ID: [cohort4.claim.humaneval.functional-judge](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort4.claim.humaneval.functional-judge)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported method; no experiment, dataset-record audit or formal proof was independently reproduced.

Source records

- [Evaluating Large Language Models Trained on Code](https://sciencetostartup.com/research/data/sources/3/#source-cohort4.source.humaneval.functional-judge) Locator: Physical PDF p6 lines9-26, Figure8 and section3.3; anchor physical p6, pdftotext-layout line 22 (1-based); full paper response SHA-256 7085950bcce34fee8ee1821ed1ac0c2672e13708ec866810f997c0bf467d5009.

  > significant overlap

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort4-adversarial-177ef311-0374-46bd-8da9-c6ef17b3372e
- Author: pass · 10 Nov 2026
  sts-paper-cohort4-author-5a6391c9-a579-4445-a4ed-fb32b8910b59
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort4-source-verifier-d2555973-4b40-4739-b28a-58c028146708

Approved evidence · As of 10 Nov 2026

[Evaluating Large Language Models Trained on Code (2107.03374v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2107.03374v1/) · paper method: The study generates 200 samples per HumanEval task and estimates pass@k for k at most 100 using the count of samples that pass the unit tests.

Permanent record ID: [cohort4.claim.humaneval.sampling-estimator](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort4.claim.humaneval.sampling-estimator)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported method; no experiment, dataset-record audit or formal proof was independently reproduced.
- The estimator and its proof were read descriptively; no proof verification or experiment reproduction is claimed.

Source records

- [Evaluating Large Language Models Trained on Code](https://sciencetostartup.com/research/data/sources/1/#source-cohort4.source.humaneval.sampling-estimator) Locator: Physical PDF p3 lines10-33, section2.1 and Figure3; anchor physical p3, pdftotext-layout line 15 (1-based); full paper response SHA-256 7085950bcce34fee8ee1821ed1ac0c2672e13708ec866810f997c0bf467d5009.

  > use n = 200

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort4-adversarial-177ef311-0374-46bd-8da9-c6ef17b3372e
- Author: pass · 10 Nov 2026
  sts-paper-cohort4-author-5a6391c9-a579-4445-a4ed-fb32b8910b59
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort4-source-verifier-d2555973-4b40-4739-b28a-58c028146708

Approved evidence · As of 10 Nov 2026

[Evaluating Large Language Models Trained on Code (2107.03374v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2107.03374v1/) · paper method: The authors report that the studied code model struggles with increasingly long, higher-level or system-level specifications, limiting interpretation of success on the short HumanEval tasks.

Permanent record ID: [cohort4.claim.humaneval.scope-limit](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort4.claim.humaneval.scope-limit)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported method; no experiment, dataset-record audit or formal proof was independently reproduced.

Source records

- [Evaluating Large Language Models Trained on Code](https://sciencetostartup.com/research/data/sources/d/#source-cohort4.source.humaneval.scope-limit) Locator: Physical PDF p10 lines23-59, section6; anchor physical p10, pdftotext-layout line 49 (1-based); full paper response SHA-256 7085950bcce34fee8ee1821ed1ac0c2672e13708ec866810f997c0bf467d5009.

  > system-level

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort4-adversarial-177ef311-0374-46bd-8da9-c6ef17b3372e
- Author: pass · 10 Nov 2026
  sts-paper-cohort4-author-5a6391c9-a579-4445-a4ed-fb32b8910b59
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort4-source-verifier-d2555973-4b40-4739-b28a-58c028146708

Approved evidence · As of 10 Nov 2026

[Evaluating Large Language Models Trained on Code (2107.03374v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2107.03374v1/) · paper method: HumanEval contains 164 hand-written Python programming problems, each with a function signature, docstring, body and unit tests; the paper reports a mean of 7.7 tests per problem.

Permanent record ID: [cohort4.claim.humaneval.task-construction](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort4.claim.humaneval.task-construction)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported method; no experiment, dataset-record audit or formal proof was independently reproduced.
- Hand-written construction is not a guarantee that equivalent problems are absent from pretraining.

Source records

- [Evaluating Large Language Models Trained on Code](https://sciencetostartup.com/research/data/sources/5/#source-cohort4.source.humaneval.task-construction) Locator: Physical PDF p4 lines5-24, section2.2; anchor physical p4, pdftotext-layout line 5 (1-based); full paper response SHA-256 7085950bcce34fee8ee1821ed1ac0c2672e13708ec866810f997c0bf467d5009.

  > 164 hand-

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort4-adversarial-177ef311-0374-46bd-8da9-c6ef17b3372e
- Author: pass · 10 Nov 2026
  sts-paper-cohort4-author-5a6391c9-a579-4445-a4ed-fb32b8910b59
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort4-source-verifier-d2555973-4b40-4739-b28a-58c028146708

Approved evidence · As of 10 Nov 2026

[Evaluating Large Language Models Trained on Code (2107.03374v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2107.03374v1/) version of [Evaluating Large Language Models Trained on Code](https://sciencetostartup.com/research/papers/paper.arxiv.2107.03374/).

Permanent record ID: [identity.claim.paper.arxiv.2107.03374](https://sciencetostartup.com/research/data/assertions/9/#assertion-identity.claim.paper.arxiv.2107.03374)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [Evaluating Large Language Models Trained on Code](https://sciencetostartup.com/research/data/sources/3/#source-identity.source.paper.arxiv.2107.03374) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 1\], \[4, 9\], \[14, 16\]\]; excerpt anchor p1 line 15. Raw PDF SHA-256 7085950bcce34fee8ee1821ed1ac0c2672e13708ec866810f997c0bf467d5009.

  > arXiv:2107.03374v1 \[cs.LG\] 7 Jul 2021

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [Evaluating Large Language Models Trained on Code](https://sciencetostartup.com/research/data/sources/3/#source-cohort4.source.humaneval.functional-judge)
- [Evaluating Large Language Models Trained on Code](https://sciencetostartup.com/research/data/sources/1/#source-cohort4.source.humaneval.sampling-estimator)
- [Evaluating Large Language Models Trained on Code](https://sciencetostartup.com/research/data/sources/d/#source-cohort4.source.humaneval.scope-limit)
- [Evaluating Large Language Models Trained on Code](https://sciencetostartup.com/research/data/sources/5/#source-cohort4.source.humaneval.task-construction)
- [Evaluating Large Language Models Trained on Code](https://sciencetostartup.com/research/data/sources/3/#source-identity.source.paper.arxiv.2107.03374)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2107.03374v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2107.03374v1%2F&title=Evaluating%20Large%20Language%20Models%20Trained%20on%20Code%20%282107.03374v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2107.03374v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2107.03374v1%2F%20%C2%B7%20Evaluating%20Large%20Language%20Models%20Trained%20on%20Code%20%282107.03374v1%29) · GitHub requires sign-in.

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
