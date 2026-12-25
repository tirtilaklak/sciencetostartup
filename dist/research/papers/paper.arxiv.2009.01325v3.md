---
title: "Learning to summarize from human feedback (2009.01325v3)"
description: "Learning to summarize from human feedback (2009.01325v3): The authors report about 320 GPU-days for 6.7B RL fine-tuning and thousands of labeler hours…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2009.01325v3/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2009.01325v3/"
last-updated: "2026-11-10"
---

# Learning to summarize from human feedback (2009.01325v3)

Approved evidence



paper.arxiv.2009.01325v3

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Pinned paper methods, results, limitations and assertion-relevant appendix passages received separate AI source-content review. The disclosed page ledgers retain partial and unread material; full_source means substantive source review beyond metadata, not exhaustive reading, proof certification, reproduction or an audit of underlying records. Dataset and supplier identities are not promoted from paper mentions.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2009.01325v3](https://arxiv.org/abs/2009.01325v3)

## Approved findings

Approved evidence · As of 10 Nov 2026

[Learning to summarize from human feedback (2009.01325v3)](https://sciencetostartup.com/research/papers/paper.arxiv.2009.01325v3/) · paper method: The authors report about 320 GPU-days for 6.7B RL fine-tuning and thousands of labeler hours, and state that they did not collect an equivalent amount of high-quality supervised human demonstrations as a baseline.

Permanent record ID: [cohort3.claim.summarize.cost-limit](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort3.claim.summarize.cost-limit)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [Learning to summarize from human feedback](https://sciencetostartup.com/research/data/sources/c/#source-cohort3.source.summarize.cost-limit) Locator: Physical PDF p9, section5 Limitations; excerpt at physical p9, pdftotext-layout line 18 (1-based).

  > 320 GPU-days

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[Learning to summarize from human feedback (2009.01325v3)](https://sciencetostartup.com/research/papers/paper.arxiv.2009.01325v3/) · paper method: After controlling for summary length, the paper reports that its 6.7B human-feedback model summaries remain preferred to the TL;DR reference summaries about 65% of the time.

Permanent record ID: [cohort3.claim.summarize.length-controlled-result](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort3.claim.summarize.length-controlled-result)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.
- The outcome is this experiment’s human preference against dataset reference summaries, not objective universal summary accuracy.

Source records

- [Learning to summarize from human feedback](https://sciencetostartup.com/research/data/sources/5/#source-cohort3.source.summarize.length-controlled-result) Locator: Physical PDF p6, section4.1; excerpt at physical p6, pdftotext-layout line 43 (1-based).

  > controlling for length

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[Learning to summarize from human feedback (2009.01325v3)](https://sciencetostartup.com/research/papers/paper.arxiv.2009.01325v3/) · paper method: An experiment using an earlier reward-model version finds that more PPO optimization initially improves human preferences but eventually worsens them even as the reward-model prediction rises.

Permanent record ID: [cohort3.claim.summarize.overoptimization](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort3.claim.summarize.overoptimization)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [Learning to summarize from human feedback](https://sciencetostartup.com/research/data/sources/5/#source-cohort3.source.summarize.overoptimization) Locator: Physical PDF pp7-8, section4.3 and Figure5; excerpt at physical p8, pdftotext-layout line 21 (1-based).

  > eventually overfits

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[Learning to summarize from human feedback (2009.01325v3)](https://sciencetostartup.com/research/papers/paper.arxiv.2009.01325v3/) · paper method: The paper fine-tunes a TL;DR summarization baseline, collects human comparisons of candidate summaries, trains a scalar reward model from those comparisons and optimizes a policy with PPO plus a KL penalty.

Permanent record ID: [cohort3.claim.summarize.pipeline](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort3.claim.summarize.pipeline)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [Learning to summarize from human feedback](https://sciencetostartup.com/research/data/sources/b/#source-cohort3.source.summarize.pipeline) Locator: Physical PDF pp3-6, sections3.1-3.4; excerpt at physical p3, pdftotext-layout line 53 (1-based).

  > PPO algorithm

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[Learning to summarize from human feedback (2009.01325v3)](https://sciencetostartup.com/research/papers/paper.arxiv.2009.01325v3/) · paper method: The study explicitly states that its summary-comparison labelers are hired from Upwork and the labeling services Scale and Lionbridge, with paid onboarding and researcher calibration.

Permanent record ID: [cohort3.claim.summarize.worker-recruitment](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort3.claim.summarize.worker-recruitment)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.
- This is recruitment/process evidence for the described study; no broader supplier contribution or corporate-successor attribution is inferred.

Source records

- [Learning to summarize from human feedback](https://sciencetostartup.com/research/data/sources/5/#source-cohort3.source.summarize.worker-recruitment) Locator: Physical PDF p5 footnote7; p19 AppendixC.1; excerpt at physical p19, pdftotext-layout line 11 (1-based).

  > Scale and Lionbridge

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[Learning to summarize from human feedback (2009.01325v3)](https://sciencetostartup.com/research/papers/paper.arxiv.2009.01325v3/) version of [Learning to summarize from human feedback](https://sciencetostartup.com/research/papers/paper.arxiv.2009.01325/).

Permanent record ID: [identity.claim.paper.arxiv.2009.01325](https://sciencetostartup.com/research/data/assertions/0/#assertion-identity.claim.paper.arxiv.2009.01325)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [Learning to summarize from human feedback](https://sciencetostartup.com/research/data/sources/3/#source-identity.source.paper.arxiv.2009.01325) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 1\], \[4, 4\], \[6, 6\], \[10, 12\], \[16, 16\], \[18, 18\]\]; excerpt anchor p1 line 11. Raw PDF SHA-256 6bb15be37338385cae1d910bcb46bb2cc99e599918a0625c9c1d0a57f90e5224.

  > arXiv:2009.01325v3 \[cs.CL\] 15 Feb 2022

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [Learning to summarize from human feedback](https://sciencetostartup.com/research/data/sources/c/#source-cohort3.source.summarize.cost-limit)
- [Learning to summarize from human feedback](https://sciencetostartup.com/research/data/sources/5/#source-cohort3.source.summarize.length-controlled-result)
- [Learning to summarize from human feedback](https://sciencetostartup.com/research/data/sources/5/#source-cohort3.source.summarize.overoptimization)
- [Learning to summarize from human feedback](https://sciencetostartup.com/research/data/sources/b/#source-cohort3.source.summarize.pipeline)
- [Learning to summarize from human feedback](https://sciencetostartup.com/research/data/sources/5/#source-cohort3.source.summarize.worker-recruitment)
- [Learning to summarize from human feedback](https://sciencetostartup.com/research/data/sources/3/#source-identity.source.paper.arxiv.2009.01325)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2009.01325v3&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2009.01325v3%2F&title=Learning%20to%20summarize%20from%20human%20feedback%20%282009.01325v3%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2009.01325v3%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2009.01325v3%2F%20%C2%B7%20Learning%20to%20summarize%20from%20human%20feedback%20%282009.01325v3%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

general_language

**Modality**

text

**Workflow**

human_feedback, reward_modeling, rlhf, annotation_operations
