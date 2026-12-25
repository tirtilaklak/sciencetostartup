---
title: "SimPO: Simple Preference Optimization with a Reference-Free Reward (2405.14734v1)"
description: "SimPO (2405.14734v1): For Instruct setups, five responses per UltraFeedback prompt are generated from the starting model and PairRM selects…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2405.14734v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2405.14734v1/"
last-updated: "2026-11-10"
---

# SimPO: Simple Preference Optimization with a Reference-Free Reward (2405.14734v1)

Approved evidence



paper.arxiv.2405.14734v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Scoped methods, data-collection or experiment claims were read from the exact pinned preprint version by separate author, source-verifier and adversarial AI invocations. The full cited contexts, including conditions and model/table identities, are bound to approved observations; actual partial/full/unread scopes are retained in review records. This is not a complete-paper, latest-version, corpus, proof, labor, supplier-performance or experiment-reproduction audit. Work and version remain distinct and contribute at most one reviewed paper work.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2405.14734v1](https://arxiv.org/abs/2405.14734v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[SimPO: Simple Preference Optimization with a Reference-Free Reward (2405.14734v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2405.14734v1/) · paper method: For Instruct setups, five responses per UltraFeedback prompt are generated from the starting model and PairRM selects the highest/lowest-scoring pair.

Permanent record ID: [cohort5.claim.simpo.instruct-data](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort5.claim.simpo.instruct-data)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific reported method or result; no experiment, proof, raw-corpus record or labor audit was independently reproduced.

Source records

- [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://sciencetostartup.com/research/data/sources/5/#source-cohort5.source.simpo.instruct-data) Locator: Physical PDF p4 experimental setup lines26-36; anchor physical p4, pdftotext-layout line 33 (1-based). Full pinned PDF response SHA-256 e295b0f606808863154050298829c782647c38dbc2d559fd63bb8fe5c21da0d8.

  > 5 responses

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort5-adversarial-088ed3ad-f0df-4764-b314-9f35d2e44160
- Author: pass · 10 Nov 2026
  sts-paper-cohort5-author-808ce157-1516-4c7f-bbc5-c584d6ddabab
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort5-source-verifier-5e3420d0-750c-4411-a2d1-9ba083db5ae1

Approved evidence · As of 10 Nov 2026

[SimPO: Simple Preference Optimization with a Reference-Free Reward (2405.14734v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2405.14734v1/) · paper method: SimPO introduces a positive target reward margin in the Bradley-Terry preference objective.

Permanent record ID: [cohort5.claim.simpo.margin](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort5.claim.simpo.margin)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific reported method or result; no experiment, proof, raw-corpus record or labor audit was independently reproduced.

Source records

- [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://sciencetostartup.com/research/data/sources/d/#source-cohort5.source.simpo.margin) Locator: Physical PDF p3 section2.3 lines51-56; p4 equation6; anchor physical p3, pdftotext-layout line 53 (1-based). Full pinned PDF response SHA-256 e295b0f606808863154050298829c782647c38dbc2d559fd63bb8fe5c21da0d8.

  > target reward margin

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort5-adversarial-088ed3ad-f0df-4764-b314-9f35d2e44160
- Author: pass · 10 Nov 2026
  sts-paper-cohort5-author-808ce157-1516-4c7f-bbc5-c584d6ddabab
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort5-source-verifier-5e3420d0-750c-4411-a2d1-9ba083db5ae1

Approved evidence · As of 10 Nov 2026

[SimPO: Simple Preference Optimization with a Reference-Free Reward (2405.14734v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2405.14734v1/) · paper method: For Llama 3-8B-Instruct, Table 4 reports AlpacaEval 2 length-controlled win rate 44.7% for SimPO versus 40.3% for DPO.

Permanent record ID: [cohort5.claim.simpo.result](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort5.claim.simpo.result)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific reported method or result; no experiment, proof, raw-corpus record or labor audit was independently reproduced.
- 805 questions and the benchmark’s automatic evaluation protocol;44.7 is length-controlled, not raw win rate (40.5).

Source records

- [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://sciencetostartup.com/research/data/sources/2/#source-cohort5.source.simpo.result) Locator: Physical PDF p6 lines1-28 (Table4 model/metric headers,Llama3-Instruct8B,DPO40.3LC,SimPO44.7LC and40.5raw) AND physical PDF p4 lines46-54 (805-question benchmark and LC/raw terminology) AND physical PDF p5 lines1-12 (Table2 GPT4-Turbo baseline/judge and automatic pairwise evaluation); anchor physical p6, pdftotext-layout line 28 (1-based). The excerpt is a navigation anchor; the complete wording and qualifications rely on every listed contextual span, including headers, metric definitions, comparators and protocol where stated. Physical PDF pages, not printed section-page numbers. Full pinned PDF response SHA-256 e295b0f606808863154050298829c782647c38dbc2d559fd63bb8fe5c21da0d8.

  > 44.7

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort5-adversarial-revision003-blind-6d270426-8147-417a-85a7-314a181cc40f
- Author: pass · 10 Nov 2026
  sts-paper-cohort5-author-revision003-df29b5a1-aa3e-44a8-910b-405d9ce2a777
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort5-source-verifier-revision003-462ad072-0194-4135-9e1f-8345ce6f21f1

Approved evidence · As of 10 Nov 2026

[SimPO: Simple Preference Optimization with a Reference-Free Reward (2405.14734v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2405.14734v1/) · paper method: SimPO uses length-normalized policy log-likelihood as an implicit reward and removes the reference-policy term.

Permanent record ID: [cohort5.claim.simpo.reward](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort5.claim.simpo.reward)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific reported method or result; no experiment, proof, raw-corpus record or labor audit was independently reproduced.

Source records

- [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://sciencetostartup.com/research/data/sources/a/#source-cohort5.source.simpo.reward) Locator: Physical PDF p3 section2.2 lines17-49; anchor physical p3, pdftotext-layout line 24 (1-based). Full pinned PDF response SHA-256 e295b0f606808863154050298829c782647c38dbc2d559fd63bb8fe5c21da0d8.

  > average log likelihood

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort5-adversarial-088ed3ad-f0df-4764-b314-9f35d2e44160
- Author: pass · 10 Nov 2026
  sts-paper-cohort5-author-808ce157-1516-4c7f-bbc5-c584d6ddabab
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort5-source-verifier-5e3420d0-750c-4411-a2d1-9ba083db5ae1

Approved evidence · As of 10 Nov 2026

[SimPO: Simple Preference Optimization with a Reference-Free Reward (2405.14734v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2405.14734v1/) · paper method: The authors state that their experiments focus on helpfulness and do not evaluate safety, honesty and fairness comprehensively.

Permanent record ID: [cohort5.claim.simpo.scope-limit](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort5.claim.simpo.scope-limit)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific reported method or result; no experiment, proof, raw-corpus record or labor audit was independently reproduced.

Source records

- [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://sciencetostartup.com/research/data/sources/f/#source-cohort5.source.simpo.scope-limit) Locator: Physical PDF p9 limitations lines44-54; p10 limitations lines7-17; anchor physical p9, pdftotext-layout line 50 (1-based). Full pinned PDF response SHA-256 e295b0f606808863154050298829c782647c38dbc2d559fd63bb8fe5c21da0d8.

  > focus solely

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort5-adversarial-088ed3ad-f0df-4764-b314-9f35d2e44160
- Author: pass · 10 Nov 2026
  sts-paper-cohort5-author-808ce157-1516-4c7f-bbc5-c584d6ddabab
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort5-source-verifier-5e3420d0-750c-4411-a2d1-9ba083db5ae1

Approved evidence · As of 10 Nov 2026

[SimPO: Simple Preference Optimization with a Reference-Free Reward (2405.14734v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2405.14734v1/) version of [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://sciencetostartup.com/research/papers/paper.arxiv.2405.14734/).

Permanent record ID: [identity.claim.paper.arxiv.2405.14734](https://sciencetostartup.com/research/data/assertions/d/#assertion-identity.claim.paper.arxiv.2405.14734)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://sciencetostartup.com/research/data/sources/5/#source-identity.source.paper.arxiv.2405.14734) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 2\], \[5, 8\], \[14, 14\]\]; excerpt anchor p1 line 14. Raw PDF SHA-256 e295b0f606808863154050298829c782647c38dbc2d559fd63bb8fe5c21da0d8.

  > arXiv:2405.14734v1 \[cs.CL\] 23 May 2024

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://sciencetostartup.com/research/data/sources/5/#source-cohort5.source.simpo.instruct-data)
- [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://sciencetostartup.com/research/data/sources/d/#source-cohort5.source.simpo.margin)
- [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://sciencetostartup.com/research/data/sources/2/#source-cohort5.source.simpo.result)
- [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://sciencetostartup.com/research/data/sources/a/#source-cohort5.source.simpo.reward)
- [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://sciencetostartup.com/research/data/sources/f/#source-cohort5.source.simpo.scope-limit)
- [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://sciencetostartup.com/research/data/sources/5/#source-identity.source.paper.arxiv.2405.14734)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2405.14734v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2405.14734v1%2F&title=SimPO%3A%20Simple%20Preference%20Optimization%20with%20a%20Reference-Free%20Reward%20%282405.14734v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2405.14734v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2405.14734v1%2F%20%C2%B7%20SimPO%3A%20Simple%20Preference%20Optimization%20with%20a%20Reference-Free%20Reward%20%282405.14734v1%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

language_model_alignment

**Modality**

text

**Origin**

public_source_research

**Workflow**

post_training, preference_learning, evaluation
