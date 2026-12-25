---
title: "LIMA: Less Is More for Alignment (2305.11206v1)"
description: "LIMA (2305.11206v1): The quality/diversity/quantity ablations fine-tune 7B models and use ChatGPT scores; the paper explicitly acknowledges possible…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2305.11206v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2305.11206v1/"
last-updated: "2026-11-10"
---

# LIMA: Less Is More for Alignment (2305.11206v1)

Approved evidence



paper.arxiv.2305.11206v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Pinned paper methods, results, limitations and assertion-relevant appendix passages received separate AI source-content review. The disclosed page ledgers retain partial and unread material; full_source means substantive source review beyond metadata, not exhaustive reading, proof certification, reproduction or an audit of underlying records. Dataset and supplier identities are not promoted from paper mentions.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2305.11206v1](https://arxiv.org/abs/2305.11206v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[LIMA: Less Is More for Alignment (2305.11206v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2305.11206v1/) · paper method: The quality/diversity/quantity ablations fine-tune 7B models and use ChatGPT scores; the paper explicitly acknowledges possible confounding when using Stack Exchange versus wikiHow as a diversity proxy.

Permanent record ID: [cohort3.claim.lima.ablation-scope](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort3.claim.lima.ablation-scope)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.
- The source comparison does not isolate diversity alone, and the result does not establish universal diminishing returns to instruction data.

Source records

- [LIMA: Less Is More for Alignment](https://sciencetostartup.com/research/data/sources/4/#source-cohort3.source.lima.ablation-scope) Locator: Physical PDF pp6-8, section5 and Figures5-6; excerpt at physical p6, pdftotext-layout line 53 (1-based).

  > other conflating factors

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[LIMA: Less Is More for Alignment (2305.11206v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2305.11206v1/) · paper method: In the paper’s human preference evaluation over 300 test prompts, LIMA versus April-2023 GPT-4 responses records 18% wins, 25% ties and 57% losses.

Permanent record ID: [cohort3.claim.lima.dated-human-comparison](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort3.claim.lima.dated-human-comparison)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.
- Wins plus ties are 43%; this is not a 43% win rate or a current product comparison.

Source records

- [LIMA: Less Is More for Alignment](https://sciencetostartup.com/research/data/sources/f/#source-cohort3.source.lima.dated-human-comparison) Locator: Physical PDF pp4-5, section4.1 and Figure1; excerpt at physical p5, pdftotext-layout line 22 (1-based).

  > Responses from all

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[LIMA: Less Is More for Alignment (2305.11206v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2305.11206v1/) · paper method: The discussion identifies substantial manual curation effort and limited robustness: unlucky decoding samples or adversarial prompts can produce weak LIMA responses.

Permanent record ID: [cohort3.claim.lima.limitations](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort3.claim.lima.limitations)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [LIMA: Less Is More for Alignment](https://sciencetostartup.com/research/data/sources/8/#source-cohort3.source.lima.limitations) Locator: Physical PDF p10, section7 Discussion; excerpt at physical p10, pdftotext-layout line 4 (1-based).

  > mental effort

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[LIMA: Less Is More for Alignment (2305.11206v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2305.11206v1/) · paper method: LIMA fine-tunes pretrained LLaMa 65B on exactly 1,000 curated demonstration sequences; Table 1 separates community-derived examples, 50 Natural Instructions examples and 200 paper-author training examples.

Permanent record ID: [cohort3.claim.lima.training](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort3.claim.lima.training)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific author-reported study; experiments, raw dataset records and formal proofs were not independently reproduced or verified.

Source records

- [LIMA: Less Is More for Alignment](https://sciencetostartup.com/research/data/sources/4/#source-cohort3.source.lima.training) Locator: Physical PDF pp2-4, Table 1 and sections2-3; excerpt at physical p4, pdftotext-layout line 18 (1-based).

  > 1,000-example alignment training set

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  5a283b85-c491-4804-8b3b-b24a1c8bcb71
- Author: pass · 9 Nov 2026
  sts-paper-cohort3-author-fd554b59-706d-43c4-9e6b-89b02f1ce36e
- Source verifier: pass · 10 Nov 2026
  ed9f6a86-b7d3-4fd0-bc83-a9e50f86b226

Approved evidence · As of 10 Nov 2026

[LIMA: Less Is More for Alignment (2305.11206v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2305.11206v1/) version of [LIMA: Less Is More for Alignment](https://sciencetostartup.com/research/papers/paper.arxiv.2305.11206/).

Permanent record ID: [identity.claim.paper.arxiv.2305.11206](https://sciencetostartup.com/research/data/assertions/9/#assertion-identity.claim.paper.arxiv.2305.11206)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [LIMA: Less Is More for Alignment](https://sciencetostartup.com/research/data/sources/8/#source-identity.source.paper.arxiv.2305.11206) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 1\], \[4, 4\], \[6, 6\], \[11, 11\]\]; excerpt anchor p1 line 11. Raw PDF SHA-256 759ddebaa24a03ee772a70d3a0ecc546f53310f209de0f8f6052a3dddb289144.

  > arXiv:2305.11206v1 \[cs.CL\] 18 May 2023

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [LIMA: Less Is More for Alignment](https://sciencetostartup.com/research/data/sources/4/#source-cohort3.source.lima.ablation-scope)
- [LIMA: Less Is More for Alignment](https://sciencetostartup.com/research/data/sources/f/#source-cohort3.source.lima.dated-human-comparison)
- [LIMA: Less Is More for Alignment](https://sciencetostartup.com/research/data/sources/8/#source-cohort3.source.lima.limitations)
- [LIMA: Less Is More for Alignment](https://sciencetostartup.com/research/data/sources/4/#source-cohort3.source.lima.training)
- [LIMA: Less Is More for Alignment](https://sciencetostartup.com/research/data/sources/8/#source-identity.source.paper.arxiv.2305.11206)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2305.11206v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2305.11206v1%2F&title=LIMA%3A%20Less%20Is%20More%20for%20Alignment%20%282305.11206v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2305.11206v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2305.11206v1%2F%20%C2%B7%20LIMA%3A%20Less%20Is%20More%20for%20Alignment%20%282305.11206v1%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

general_language

**Modality**

text

**Workflow**

instruction_finetuning, data_curation, human_evaluation
