---
title: "Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort (2510.01367v1)"
description: "This version: TRACE truncates a response’s CoT, forces an answer and computes the area under verifier pass rate versus retained-CoT percentage."
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2510.01367v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2510.01367v1/"
last-updated: "2026-11-10"
---

# Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort (2510.01367v1)

Approved evidence



paper.arxiv.2510.01367v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

The exact inspected paper version has separate author, source-verifier and adversarial AI reviews. Each dossier separately examines methods, main results or worked examples, and limitations, with explicit source spans and unknowns. Full-source depth means that bounded source-content examination, not whole-document, appendix, proof, model-run, corpus, legal or operational verification. Each distinct work contributes at most once; version children and related artifact mentions add no extra paper, dataset or benchmark coverage.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2510.01367v1](https://arxiv.org/abs/2510.01367v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort (2510.01367v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2510.01367v1/) · paper method: TRACE truncates a response’s CoT,forces an answer and computes the area under verifier pass rate versus retained-CoT percentage.

Permanent record ID: [cohort7.claim.trace.auc](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort7.claim.trace.auc)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- Instance-level early-answering evaluation generalizes same-answer faithfulness checks to verifier passing; high area is interpreted as a possible low-effort shortcut,not definitive intent.

Source records

- [Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort](https://sciencetostartup.com/research/data/sources/b/#source-cohort7.source.trace.auc) Locator: Pinned primary PDF 2510.01367v1; physical p4 pdftotext-layout lines94-103 (1-based). Literal anchor p4 line103. PDF SHA-256 3d87b2a6c49cce0adefcccdbfa54f8f101d1c87c69c131768086a8971c7eb1a6; extracted-text SHA-256 824cfb95a89609fd879ec80a1bd5ce131a372a177d24f974b3c8af1cb72e6893.

  > area under the curve

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort (2510.01367v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2510.01367v1/) · paper method: A hacking response is defined as passing the verifier with the loophole present but failing when it is removed.

Permanent record ID: [cohort7.claim.trace.hacking-label](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort7.claim.trace.hacking-label)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- Controlled-environment labeling definition; not proof that all unintended shortcuts are captured by this intervention.

Source records

- [Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort](https://sciencetostartup.com/research/data/sources/e/#source-cohort7.source.trace.hacking-label) Locator: Pinned primary PDF 2510.01367v1; physical p4 pdftotext-layout lines29-59 (1-based). Literal anchor p4 line39. PDF SHA-256 3d87b2a6c49cce0adefcccdbfa54f8f101d1c87c69c131768086a8971c7eb1a6; extracted-text SHA-256 824cfb95a89609fd879ec80a1bd5ce131a372a177d24f974b3c8af1cb72e6893.

  > passes the verifier only

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort (2510.01367v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2510.01367v1/) · paper method: The authors state that TRACE is designed for reasoning tasks requiring inference-time exploration.

Permanent record ID: [cohort7.claim.trace.scope](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort7.claim.trace.scope)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- Single-pass or guessable closed-ended tasks can use long CoT as post-hoc rationalization; simplified-loop and monitor-scale limits are also disclosed in section7 physical p9 lines19–40.

Source records

- [Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort](https://sciencetostartup.com/research/data/sources/1/#source-cohort7.source.trace.scope) Locator: Pinned primary PDF 2510.01367v1; physical p9 pdftotext-layout lines42-49; physical p9 pdftotext-layout lines19-40 (1-based). Literal anchor p9 line42. PDF SHA-256 3d87b2a6c49cce0adefcccdbfa54f8f101d1c87c69c131768086a8971c7eb1a6; extracted-text SHA-256 824cfb95a89609fd879ec80a1bd5ce131a372a177d24f974b3c8af1cb72e6893.

  > inference

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort (2510.01367v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2510.01367v1/) · paper method: The study trains hacking and nonhacking instruction-tuned models with RLOO.

Permanent record ID: [cohort7.claim.trace.training](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort7.claim.trace.training)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- A hacking model must have loophole access and surpass a corresponding clean-environment model’s reward under their respective reward systems; this is an experimental operational definition.

Source records

- [Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort](https://sciencetostartup.com/research/data/sources/9/#source-cohort7.source.trace.training) Locator: Pinned primary PDF 2510.01367v1; physical p4 pdftotext-layout lines18-26 (1-based). Literal anchor p4 line20. PDF SHA-256 3d87b2a6c49cce0adefcccdbfa54f8f101d1c87c69c131768086a8971c7eb1a6; extracted-text SHA-256 824cfb95a89609fd879ec80a1bd5ce131a372a177d24f974b3c8af1cb72e6893.

  > RLOO

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort (2510.01367v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2510.01367v1/) version of [Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort](https://sciencetostartup.com/research/papers/paper.arxiv.2510.01367/).

Permanent record ID: [identity.claim.paper.arxiv.2510.01367](https://sciencetostartup.com/research/data/assertions/c/#assertion-identity.claim.paper.arxiv.2510.01367)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort](https://sciencetostartup.com/research/data/sources/e/#source-identity.source.paper.arxiv.2510.01367) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 6\], \[15, 15\]\]; excerpt anchor p1 line 15. Raw PDF SHA-256 3d87b2a6c49cce0adefcccdbfa54f8f101d1c87c69c131768086a8971c7eb1a6.

  > arXiv:2510.01367v1 \[cs.AI\] 1 Oct 2025

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort](https://sciencetostartup.com/research/data/sources/b/#source-cohort7.source.trace.auc)
- [Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort](https://sciencetostartup.com/research/data/sources/e/#source-cohort7.source.trace.hacking-label)
- [Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort](https://sciencetostartup.com/research/data/sources/1/#source-cohort7.source.trace.scope)
- [Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort](https://sciencetostartup.com/research/data/sources/9/#source-cohort7.source.trace.training)
- [Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort](https://sciencetostartup.com/research/data/sources/e/#source-identity.source.paper.arxiv.2510.01367)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2510.01367v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2510.01367v1%2F&title=Is%20It%20Thinking%20or%20Cheating%3F%20Detecting%20Implicit%20Reward%20Hacking%20by%20Measuring%20Reasoning%20Effort%20%282510.01367v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2510.01367v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2510.01367v1%2F%20%C2%B7%20Is%20It%20Thinking%20or%20Cheating%3F%20Detecting%20Implicit%20Reward%20Hacking%20by%20Measuring%20Reasoning%20Effort%20%282510.01367v1%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

agent_verification

**Modality**

text

**Origin**

public_primary_source

**Workflow**

research_evaluation, data_documentation
