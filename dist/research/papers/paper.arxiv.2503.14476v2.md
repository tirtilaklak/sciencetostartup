---
title: "DAPO: An Open-Source LLM Reinforcement Learning System at Scale (2503.14476v2)"
description: "DAPO (2503.14476v2): DAPO separates lower and upper clipping ranges, increasing the upper range while retaining the lower range to encourage…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2503.14476v2/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2503.14476v2/"
last-updated: "2026-11-10"
---

# DAPO: An Open-Source LLM Reinforcement Learning System at Scale (2503.14476v2)

Approved evidence



paper.arxiv.2503.14476v2

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Scoped methods, data-collection or experiment claims were read from the exact pinned preprint version by separate author, source-verifier and adversarial AI invocations. The full cited contexts, including conditions and model/table identities, are bound to approved observations; actual partial/full/unread scopes are retained in review records. This is not a complete-paper, latest-version, corpus, proof, labor, supplier-performance or experiment-reproduction audit. Work and version remain distinct and contribute at most one reviewed paper work.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2503.14476v2](https://arxiv.org/abs/2503.14476v2)

## Approved findings

Approved evidence · As of 10 Nov 2026

[DAPO: An Open-Source LLM Reinforcement Learning System at Scale (2503.14476v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14476v2/) · paper method: DAPO separates lower and upper clipping ranges, increasing the upper range while retaining the lower range to encourage low-probability-token exploration.

Permanent record ID: [cohort8.claim.dapo.clip-higher](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort8.claim.dapo.clip-higher)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report. Proofs, model experiments, underlying data, consent/pay records and supplier participation have not been independently reproduced or audited.
- Mechanism described in the selected version; the candidate makes no universal entropy or quality guarantee.

Source records

- [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://sciencetostartup.com/research/data/sources/3/#source-cohort8.source.dapo.clip-higher) Locator: Pinned primary arXiv PDF 2503.14476v2; section 3.1 Clip-Higher; physical p5 pdftotext-layout lines 30–47 (1-based). Literal anchor p5 line 30. PDF SHA-256 f01e4fd347530cadd68e5c36b1998532a6d1adb272c817e73b927453c26e9d79; extracted-text SHA-256 9eb6c1265f16c5ed6ca1edff9c85255340ad71346715fe79223a7b49fa1f22b2.

  > decouple

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort8-adversarial-independent-20261110
- Author: pass · 10 Nov 2026
  sts-paper-cohort8-author-d922299e-3b07-4c9c-8431-c8d6606f5210
- Source verifier: pass · 10 Nov 2026
  sts-paper8-source-verifier-663e9dd0-8a60-43e9-b002-33bdab276649

Approved evidence · As of 10 Nov 2026

[DAPO: An Open-Source LLM Reinforcement Learning System at Scale (2503.14476v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14476v2/) · paper method: Dynamic sampling oversamples and excludes prompts whose sampled response group has all-correct or all-incorrect answers, continuing until the effective batch is filled.

Permanent record ID: [cohort8.claim.dapo.dynamic-sampling](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort8.claim.dapo.dynamic-sampling)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report. Proofs, model experiments, underlying data, consent/pay records and supplier participation have not been independently reproduced or audited.
- Correctness is outcome answer equivalence within the sampled group; this rule changes the prompt distribution and sampling cost.

Source records

- [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://sciencetostartup.com/research/data/sources/0/#source-cohort8.source.dapo.dynamic-sampling) Locator: Pinned primary arXiv PDF 2503.14476v2; section 3.2 Dynamic Sampling; physical p5 pdftotext-layout lines 49–61 (1-based). Literal anchor p5 line 58. PDF SHA-256 f01e4fd347530cadd68e5c36b1998532a6d1adb272c817e73b927453c26e9d79; extracted-text SHA-256 9eb6c1265f16c5ed6ca1edff9c85255340ad71346715fe79223a7b49fa1f22b2.

  > over-sample

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort8-adversarial-independent-20261110
- Author: pass · 10 Nov 2026
  sts-paper-cohort8-author-d922299e-3b07-4c9c-8431-c8d6606f5210
- Source verifier: pass · 10 Nov 2026
  sts-paper8-source-verifier-663e9dd0-8a60-43e9-b002-33bdab276649

Approved evidence · As of 10 Nov 2026

[DAPO: An Open-Source LLM Reinforcement Learning System at Scale (2503.14476v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14476v2/) · paper method: Soft overlong punishment adds a length-dependent penalty to correctness rewards within a configured interval near the generation limit.

Permanent record ID: [cohort8.claim.dapo.overlong-shaping](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort8.claim.dapo.overlong-shaping)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report. Proofs, model experiments, underlying data, consent/pay records and supplier participation have not been independently reproduced or audited.
- The penalty is bounded by the formula in Eq.13; it is distinct from masking truncated-sample loss and does not certify reasoning correctness.

Source records

- [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://sciencetostartup.com/research/data/sources/4/#source-cohort8.source.dapo.overlong-shaping) Locator: Pinned primary arXiv PDF 2503.14476v2; section 3.4 Overlong Reward Shaping; physical p7 pdftotext-layout lines 54–65 (1-based). Literal anchor p7 line 54. PDF SHA-256 f01e4fd347530cadd68e5c36b1998532a6d1adb272c817e73b927453c26e9d79; extracted-text SHA-256 9eb6c1265f16c5ed6ca1edff9c85255340ad71346715fe79223a7b49fa1f22b2.

  > Soft Overlong Punishment

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort8-adversarial-independent-20261110
- Author: pass · 10 Nov 2026
  sts-paper-cohort8-author-d922299e-3b07-4c9c-8431-c8d6606f5210
- Source verifier: pass · 10 Nov 2026
  sts-paper8-source-verifier-663e9dd0-8a60-43e9-b002-33bdab276649

Approved evidence · As of 10 Nov 2026

[DAPO: An Open-Source LLM Reinforcement Learning System at Scale (2503.14476v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14476v2/) · paper method: DAPO aggregates the policy loss over tokens across the sampled batch, replacing equal weighting of response-level average losses.

Permanent record ID: [cohort8.claim.dapo.token-loss](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort8.claim.dapo.token-loss)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report. Proofs, model experiments, underlying data, consent/pay records and supplier participation have not been independently reproduced or audited.
- Long responses can consequently contribute more total gradient weight; the claimed efficiency is recipe-specific.

Source records

- [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://sciencetostartup.com/research/data/sources/4/#source-cohort8.source.dapo.token-loss) Locator: Pinned primary arXiv PDF 2503.14476v2; section 3.3 Token-Level Policy Gradient Loss; physical p6 pdftotext-layout lines 36–61 (1-based). Literal anchor p6 line 48. PDF SHA-256 f01e4fd347530cadd68e5c36b1998532a6d1adb272c817e73b927453c26e9d79; extracted-text SHA-256 9eb6c1265f16c5ed6ca1edff9c85255340ad71346715fe79223a7b49fa1f22b2.

  > Token-level

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort8-adversarial-independent-20261110
- Author: pass · 10 Nov 2026
  sts-paper-cohort8-author-d922299e-3b07-4c9c-8431-c8d6606f5210
- Source verifier: pass · 10 Nov 2026
  sts-paper8-source-verifier-663e9dd0-8a60-43e9-b002-33bdab276649

Approved evidence · As of 10 Nov 2026

[DAPO: An Open-Source LLM Reinforcement Learning System at Scale (2503.14476v2)](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14476v2/) version of [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://sciencetostartup.com/research/papers/paper.arxiv.2503.14476/).

Permanent record ID: [identity.claim.paper.arxiv.2503.14476](https://sciencetostartup.com/research/data/assertions/b/#assertion-identity.claim.paper.arxiv.2503.14476)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://sciencetostartup.com/research/data/sources/4/#source-identity.source.paper.arxiv.2503.14476) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 2\], \[4, 8\], \[15, 15\]\]; excerpt anchor p1 line 15. Raw PDF SHA-256 f01e4fd347530cadd68e5c36b1998532a6d1adb272c817e73b927453c26e9d79.

  > arXiv:2503.14476v2 \[cs.LG\] 20 May 2025

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://sciencetostartup.com/research/data/sources/3/#source-cohort8.source.dapo.clip-higher)
- [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://sciencetostartup.com/research/data/sources/0/#source-cohort8.source.dapo.dynamic-sampling)
- [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://sciencetostartup.com/research/data/sources/4/#source-cohort8.source.dapo.overlong-shaping)
- [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://sciencetostartup.com/research/data/sources/4/#source-cohort8.source.dapo.token-loss)
- [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://sciencetostartup.com/research/data/sources/4/#source-identity.source.paper.arxiv.2503.14476)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2503.14476v2&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2503.14476v2%2F&title=DAPO%3A%20An%20Open-Source%20LLM%20Reinforcement%20Learning%20System%20at%20Scale%20%282503.14476v2%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2503.14476v2%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2503.14476v2%2F%20%C2%B7%20DAPO%3A%20An%20Open-Source%20LLM%20Reinforcement%20Learning%20System%20at%20Scale%20%282503.14476v2%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

reasoning_rl

**Modality**

text

**Origin**

public_primary_source

**Workflow**

research_evaluation, data_documentation
