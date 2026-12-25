---
title: "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (2501.12948v1)"
description: "DeepSeek-R1 (2501.12948v1): Table 6 reports AIME 2024 pass@1 of 72.6 for DeepSeek-R1-Distill-Qwen-32B versus 47.0 for DeepSeek-R1-Zero-Qwen-32B."
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2501.12948v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2501.12948v1/"
last-updated: "2026-11-10"
---

# DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (2501.12948v1)

Approved evidence



paper.arxiv.2501.12948v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Scoped methods, data-collection or experiment claims were read from the exact pinned preprint version by separate author, source-verifier and adversarial AI invocations. The full cited contexts, including conditions and model/table identities, are bound to approved observations; actual partial/full/unread scopes are retained in review records. This is not a complete-paper, latest-version, corpus, proof, labor, supplier-performance or experiment-reproduction audit. Work and version remain distinct and contribute at most one reviewed paper work.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2501.12948v1](https://arxiv.org/abs/2501.12948v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (2501.12948v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2501.12948v1/) · paper method: Table 6 reports AIME 2024 pass@1 of 72.6 for DeepSeek-R1-Distill-Qwen-32B versus 47.0 for DeepSeek-R1-Zero-Qwen-32B.

Permanent record ID: [cohort5.claim.deepseekr1.distill-result](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort5.claim.deepseekr1.distill-result)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific reported method or result; no experiment, proof, raw-corpus record or labor audit was independently reproduced.
- Scores are percentages estimated with nonzero-temperature sampling, not cons@64. The RL-only comparison is a specific Qwen 32B training run exceeding 10,000 steps (p14).

Source records

- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://sciencetostartup.com/research/data/sources/2/#source-cohort5.source.deepseekr1.distill-result) Locator: Physical PDF p15 lines1-18 (Table6 model names, AIME pass@1 and distinct cons@64 columns, result rows) AND physical PDF p12 lines36-51 (nonzero-temperature sampling, pass@1 computation and cons@64 definition) AND physical PDF p14 lines44-51 (specific Qwen32B RL-only comparator trained over10K steps); anchor physical p15, pdftotext-layout line 5 (1-based). The excerpt is a navigation anchor; the complete wording and qualifications rely on every listed contextual span, including headers, metric definitions, comparators and protocol where stated. Physical PDF pages, not printed section-page numbers. Full pinned PDF response SHA-256 52d8ca3ac93e88cef9944e1fd03b0e04aec5954495a8250fb2fadf8fa20a4dad.

  > DeepSeek-R1-Distill-Qwen-32B

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort5-adversarial-revision003-blind-6d270426-8147-417a-85a7-314a181cc40f
- Author: pass · 10 Nov 2026
  sts-paper-cohort5-author-revision003-df29b5a1-aa3e-44a8-910b-405d9ce2a777
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort5-source-verifier-revision003-462ad072-0194-4135-9e1f-8345ce6f21f1

Approved evidence · As of 10 Nov 2026

[DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (2501.12948v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2501.12948v1/) · paper method: The six described Qwen/Llama distilled models are fine-tuned with the approximately 800,000 curated samples using SFT, without a distillation-stage RL step.

Permanent record ID: [cohort5.claim.deepseekr1.distilled-training](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort5.claim.deepseekr1.distilled-training)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific reported method or result; no experiment, proof, raw-corpus record or labor audit was independently reproduced.

Source records

- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://sciencetostartup.com/research/data/sources/8/#source-cohort5.source.deepseekr1.distilled-training) Locator: Physical PDF p11 section2.4 lines29-41; anchor physical p11, pdftotext-layout line 38 (1-based). Full pinned PDF response SHA-256 52d8ca3ac93e88cef9944e1fd03b0e04aec5954495a8250fb2fadf8fa20a4dad.

  > only SFT

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort5-adversarial-088ed3ad-f0df-4764-b314-9f35d2e44160
- Author: pass · 10 Nov 2026
  sts-paper-cohort5-author-808ce157-1516-4c7f-bbc5-c584d6ddabab
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort5-source-verifier-5e3420d0-750c-4411-a2d1-9ba083db5ae1

Approved evidence · As of 10 Nov 2026

[DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (2501.12948v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2501.12948v1/) · paper method: R1 cold-start collection includes model-generated or R1-Zero responses refined through post-processing by human annotators.

Permanent record ID: [cohort5.claim.deepseekr1.human-coldstart](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort5.claim.deepseekr1.human-coldstart)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific reported method or result; no experiment, proof, raw-corpus record or labor audit was independently reproduced.

Source records

- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://sciencetostartup.com/research/data/sources/9/#source-cohort5.source.deepseekr1.human-coldstart) Locator: Physical PDF p9 section2.3.1 lines48-58; anchor physical p9, pdftotext-layout line 55 (1-based). Full pinned PDF response SHA-256 52d8ca3ac93e88cef9944e1fd03b0e04aec5954495a8250fb2fadf8fa20a4dad.

  > by human

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort5-adversarial-088ed3ad-f0df-4764-b314-9f35d2e44160
- Author: pass · 10 Nov 2026
  sts-paper-cohort5-author-808ce157-1516-4c7f-bbc5-c584d6ddabab
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort5-source-verifier-5e3420d0-750c-4411-a2d1-9ba083db5ae1

Approved evidence · As of 10 Nov 2026

[DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (2501.12948v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2501.12948v1/) · paper method: The rejection-sampling stage retains correct responses and collects approximately 600,000 reasoning training samples.

Permanent record ID: [cohort5.claim.deepseekr1.reasoning-sft](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort5.claim.deepseekr1.reasoning-sft)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific reported method or result; no experiment, proof, raw-corpus record or labor audit was independently reproduced.
- Some new data are judged by DeepSeek-V3 with reference answers; filtering also excludes mixed-language and difficult-to-read traces.

Source records

- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://sciencetostartup.com/research/data/sources/4/#source-cohort5.source.deepseekr1.reasoning-sft) Locator: Physical PDF p10 section2.3.3 lines30-47; anchor physical p10, pdftotext-layout line 47 (1-based). Full pinned PDF response SHA-256 52d8ca3ac93e88cef9944e1fd03b0e04aec5954495a8250fb2fadf8fa20a4dad.

  > 600k reasoning

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort5-adversarial-088ed3ad-f0df-4764-b314-9f35d2e44160
- Author: pass · 10 Nov 2026
  sts-paper-cohort5-author-808ce157-1516-4c7f-bbc5-c584d6ddabab
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort5-source-verifier-5e3420d0-750c-4411-a2d1-9ba083db5ae1

Approved evidence · As of 10 Nov 2026

[DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (2501.12948v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2501.12948v1/) · paper method: DeepSeek-R1-Zero uses accuracy and format rewards and does not use an outcome or process neural reward model in the described training.

Permanent record ID: [cohort5.claim.deepseekr1.zero-reward](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort5.claim.deepseekr1.zero-reward)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific reported method or result; no experiment, proof, raw-corpus record or labor audit was independently reproduced.
- This claim concerns R1-Zero; it does not describe every stage of DeepSeek-R1.

Source records

- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://sciencetostartup.com/research/data/sources/0/#source-cohort5.source.deepseekr1.zero-reward) Locator: Physical PDF p6 section2.2.2 lines11-27; anchor physical p6, pdftotext-layout line 14 (1-based). Full pinned PDF response SHA-256 52d8ca3ac93e88cef9944e1fd03b0e04aec5954495a8250fb2fadf8fa20a4dad.

  > rule-based reward system

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort5-adversarial-088ed3ad-f0df-4764-b314-9f35d2e44160
- Author: pass · 10 Nov 2026
  sts-paper-cohort5-author-808ce157-1516-4c7f-bbc5-c584d6ddabab
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort5-source-verifier-5e3420d0-750c-4411-a2d1-9ba083db5ae1

Approved evidence · As of 10 Nov 2026

[DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (2501.12948v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2501.12948v1/) version of [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://sciencetostartup.com/research/papers/paper.arxiv.2501.12948/).

Permanent record ID: [identity.claim.paper.arxiv.2501.12948](https://sciencetostartup.com/research/data/assertions/f/#assertion-identity.claim.paper.arxiv.2501.12948)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://sciencetostartup.com/research/data/sources/5/#source-identity.source.paper.arxiv.2501.12948) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 2\], \[4, 4\], \[6, 6\], \[15, 15\]\]; excerpt anchor p1 line 15. Raw PDF SHA-256 52d8ca3ac93e88cef9944e1fd03b0e04aec5954495a8250fb2fadf8fa20a4dad.

  > arXiv:2501.12948v1 \[cs.CL\] 22 Jan 2025

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://sciencetostartup.com/research/data/sources/2/#source-cohort5.source.deepseekr1.distill-result)
- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://sciencetostartup.com/research/data/sources/8/#source-cohort5.source.deepseekr1.distilled-training)
- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://sciencetostartup.com/research/data/sources/9/#source-cohort5.source.deepseekr1.human-coldstart)
- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://sciencetostartup.com/research/data/sources/4/#source-cohort5.source.deepseekr1.reasoning-sft)
- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://sciencetostartup.com/research/data/sources/0/#source-cohort5.source.deepseekr1.zero-reward)
- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://sciencetostartup.com/research/data/sources/5/#source-identity.source.paper.arxiv.2501.12948)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2501.12948v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2501.12948v1%2F&title=DeepSeek-R1%3A%20Incentivizing%20Reasoning%20Capability%20in%20LLMs%20via%20Reinforcement%20Learning%20%282501.12948v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2501.12948v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2501.12948v1%2F%20%C2%B7%20DeepSeek-R1%3A%20Incentivizing%20Reasoning%20Capability%20in%20LLMs%20via%20Reinforcement%20Learning%20%282501.12948v1%29) · GitHub requires sign-in.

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
