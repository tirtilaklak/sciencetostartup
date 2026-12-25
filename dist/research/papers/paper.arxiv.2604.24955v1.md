---
title: "BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks (2604.24955v1)"
description: "BenchGuard (2604.24955v1): The intended workflow surfaces findings with evidence for expert adjudication rather than autonomously deciding benchmark truth."
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2604.24955v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2604.24955v1/"
last-updated: "2026-11-10"
---

# BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks (2604.24955v1)

Approved evidence



paper.arxiv.2604.24955v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Scoped methods, data-collection or experiment claims were read from the exact pinned preprint version by separate author, source-verifier and adversarial AI invocations. The full cited contexts, including conditions and model/table identities, are bound to approved observations; actual partial/full/unread scopes are retained in review records. This is not a complete-paper, latest-version, corpus, proof, labor, supplier-performance or experiment-reproduction audit. Work and version remain distinct and contribute at most one reviewed paper work.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2604.24955v1](https://arxiv.org/abs/2604.24955v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks (2604.24955v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2604.24955v1/) · paper method: The intended workflow surfaces findings with evidence for expert adjudication rather than autonomously deciding benchmark truth.

Permanent record ID: [cohort6.claim.benchguard.adjudication](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort6.claim.benchguard.adjudication)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific reported method or result; no experiment, proof, raw-corpus record or labor audit was independently reproduced.

Source records

- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/b/#source-cohort6.source.benchguard.adjudication) Locator: Physical PDF p4 section3.1 lines51-57; anchor physical p4, pdftotext-layout line 56 (1-based). Full pinned PDF response SHA-256 72ea4e0ebe96f5d9f9f24693e1bb16876f559aa2ba2801f8506e4a68de5fd424.

  > expert adjudication

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort6-sol-ultra-adversarial-1edd6815-1e92-44fa-be61-a51db6b6f4ee
- Author: pass · 10 Nov 2026
  sts-paper-cohort6-author-02b89360-25bc-4942-abb9-58768c4c60cf
- Source verifier: pass · 10 Nov 2026
  paper-cohort6-source-verifier-9d8856df-8e24-4ccb-a0bb-12ad3a1fc695

Approved evidence · As of 10 Nov 2026

[BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks (2604.24955v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2604.24955v1/) · paper method: The five-model union exactly aligns with 20 of 24 atomic BIXBench issues, reported as 83.3%.

Permanent record ID: [cohort6.claim.benchguard.bix-result](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort6.claim.benchguard.bix-result)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific reported method or result; no experiment, proof, raw-corpus record or labor audit was independently reproduced.
- The 24 issues come from 17 expert-revised tasks within Verified-50; this is neither 83.3% of all tasks nor all possible defects.
- Exact alignment is classified by the paper's LLM alignment judge for each finding/gold-issue pair against atomic gold issues derived from expert revisions. The reported 83.3% is judge-mediated ensemble recall, rather than an independently reproduced or directly human-scored exact-alignment rate.

Source records

- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/2/#source-cohort6.source.benchguard.bix-result) Locator: Physical PDF p18 AppendixH ensemble analysis lines21-33; anchor physical p18, pdftotext-layout line 29 (1-based). Full pinned PDF response SHA-256 72ea4e0ebe96f5d9f9f24693e1bb16876f559aa2ba2801f8506e4a68de5fd424.

  > 20/24
- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/2/#source-cohort6.source.benchguard.bix-result.revision003.alignment-metric) Locator: Physical PDF p6 section4 Evaluation Metrics lines47-57; p6 Benchmarks lines24-33; anchor physical p6, pdftotext-layout line 49 (1-based). Full pinned PDF response SHA-256 72ea4e0ebe96f5d9f9f24693e1bb16876f559aa2ba2801f8506e4a68de5fd424.

  > LLM alignment judge
- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/1/#source-cohort6.source.benchguard.bix-result.revision003.alignment-judge) Locator: Physical PDF p21 AppendixJ Alignment Judge Prompt lines6-42; anchor physical p21, pdftotext-layout line 10 (1-based). Full pinned PDF response SHA-256 72ea4e0ebe96f5d9f9f24693e1bb16876f559aa2ba2801f8506e4a68de5fd424.

  > once per (gold issue, finding) pair

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  bd29f694-c972-4285-bb1a-1ee12f3f7f1a
- Author: pass · 10 Nov 2026
  sts-paper-cohort6-author-revision003-db24333c-2bb3-455c-92e4-84a04120f81d
- Source verifier: pass · 10 Nov 2026
  6cb823fa-f733-4152-9391-1976315d5c5f

Approved evidence · As of 10 Nov 2026

[BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks (2604.24955v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2604.24955v1/) · paper method: BenchGuard cross-verifies task instructions, reference programs, evaluation scripts and environment configurations.

Permanent record ID: [cohort6.claim.benchguard.four-artifact-input](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort6.claim.benchguard.four-artifact-input)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific reported method or result; no experiment, proof, raw-corpus record or labor audit was independently reproduced.

Source records

- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/7/#source-cohort6.source.benchguard.four-artifact-input) Locator: Physical PDF p4 section3.1 lines39-57; anchor physical p4, pdftotext-layout line 41 (1-based). Full pinned PDF response SHA-256 72ea4e0ebe96f5d9f9f24693e1bb16876f559aa2ba2801f8506e4a68de5fd424.

  > four constituent artifacts

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort6-sol-ultra-adversarial-1edd6815-1e92-44fa-be61-a51db6b6f4ee
- Author: pass · 10 Nov 2026
  sts-paper-cohort6-author-02b89360-25bc-4942-abb9-58768c4c60cf
- Source verifier: pass · 10 Nov 2026
  paper-cohort6-source-verifier-9d8856df-8e24-4ccb-a0bb-12ad3a1fc695

Approved evidence · As of 10 Nov 2026

[BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks (2604.24955v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2604.24955v1/) · paper method: The authors identify hallucinated audit findings as a reason to retain expert review.

Permanent record ID: [cohort6.claim.benchguard.hallucination-limit](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort6.claim.benchguard.hallucination-limit)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific reported method or result; no experiment, proof, raw-corpus record or labor audit was independently reproduced.

Source records

- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/e/#source-cohort6.source.benchguard.hallucination-limit) Locator: Physical PDF p9 section6 lines21-33; anchor physical p9, pdftotext-layout line 30 (1-based). Full pinned PDF response SHA-256 72ea4e0ebe96f5d9f9f24693e1bb16876f559aa2ba2801f8506e4a68de5fd424.

  > findings can be hallucinated

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort6-sol-ultra-adversarial-1edd6815-1e92-44fa-be61-a51db6b6f4ee
- Author: pass · 10 Nov 2026
  sts-paper-cohort6-author-02b89360-25bc-4942-abb9-58768c4c60cf
- Source verifier: pass · 10 Nov 2026
  paper-cohort6-source-verifier-9d8856df-8e24-4ccb-a0bb-12ad3a1fc695

Approved evidence · As of 10 Nov 2026

[BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks (2604.24955v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2604.24955v1/) · paper method: ScienceAgentBench precision is conditioned on findings inside tasks with confirmed defects.

Permanent record ID: [cohort6.claim.benchguard.precision-scope](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort6.claim.benchguard.precision-scope)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific reported method or result; no experiment, proof, raw-corpus record or labor audit was independently reproduced.

Source records

- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/0/#source-cohort6.source.benchguard.precision-scope) Locator: Physical PDF p7 Table2 caption lines6-9; anchor physical p7, pdftotext-layout line 7 (1-based). Full pinned PDF response SHA-256 72ea4e0ebe96f5d9f9f24693e1bb16876f559aa2ba2801f8506e4a68de5fd424.

  > flagged-task precision

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort6-sol-ultra-adversarial-1edd6815-1e92-44fa-be61-a51db6b6f4ee
- Author: pass · 10 Nov 2026
  sts-paper-cohort6-author-02b89360-25bc-4942-abb9-58768c4c60cf
- Source verifier: pass · 10 Nov 2026
  paper-cohort6-source-verifier-9d8856df-8e24-4ccb-a0bb-12ad3a1fc695

Approved evidence · As of 10 Nov 2026

[BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks (2604.24955v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2604.24955v1/) version of [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/papers/paper.arxiv.2604.24955/).

Permanent record ID: [identity.claim.paper.arxiv.2604.24955](https://sciencetostartup.com/research/data/assertions/1/#assertion-identity.claim.paper.arxiv.2604.24955)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/9/#source-identity.source.paper.arxiv.2604.24955) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 1\], \[6, 7\], \[19, 19\]\]; excerpt anchor p1 line 19. Raw PDF SHA-256 72ea4e0ebe96f5d9f9f24693e1bb16876f559aa2ba2801f8506e4a68de5fd424.

  > arXiv:2604.24955v1 \[cs.CL\] 27 Apr 2026

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/b/#source-cohort6.source.benchguard.adjudication)
- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/2/#source-cohort6.source.benchguard.bix-result)
- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/1/#source-cohort6.source.benchguard.bix-result.revision003.alignment-judge)
- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/2/#source-cohort6.source.benchguard.bix-result.revision003.alignment-metric)
- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/7/#source-cohort6.source.benchguard.four-artifact-input)
- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/e/#source-cohort6.source.benchguard.hallucination-limit)
- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/0/#source-cohort6.source.benchguard.precision-scope)
- [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks](https://sciencetostartup.com/research/data/sources/9/#source-identity.source.paper.arxiv.2604.24955)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2604.24955v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2604.24955v1%2F&title=BenchGuard%3A%20Who%20Guards%20the%20Benchmarks%3F%20Automated%20Auditing%20of%20LLM%20Agent%20Benchmarks%20%282604.24955v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2604.24955v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2604.24955v1%2F%20%C2%B7%20BenchGuard%3A%20Who%20Guards%20the%20Benchmarks%3F%20Automated%20Auditing%20of%20LLM%20Agent%20Benchmarks%20%282604.24955v1%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

agent_evaluation

**Modality**

text

**Origin**

public_source_research

**Workflow**

evaluation, data_curation, agent_workflows
