---
title: "On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning (2611.09872v1)"
description: "This version: When all sampled rollouts for a prompt share one answer, the method caches them; if a later majority conflicts with that answer…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2611.09872v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2611.09872v1/"
last-updated: "2026-11-10"
---

# On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning (2611.09872v1)

Approved evidence



paper.arxiv.2611.09872v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Scoped methods, data-collection or experiment claims were read from the exact pinned preprint version by separate author, source-verifier and adversarial AI invocations. The full cited contexts, including conditions and model/table identities, are bound to approved observations; actual partial/full/unread scopes are retained in review records. This is not a complete-paper, latest-version, corpus, proof, labor, supplier-performance or experiment-reproduction audit. Work and version remain distinct and contribute at most one reviewed paper work.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2611.09872v1](https://arxiv.org/abs/2611.09872v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning (2611.09872v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2611.09872v1/) · paper method: When all sampled rollouts for a prompt share one answer, the method caches them; if a later majority conflicts with that answer, it discards the new pseudo-pairs and uses a cache loss.

Permanent record ID: [cohort8.claim.reliablettrl.cache-replay](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort8.claim.reliablettrl.cache-replay)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report. Proofs, model experiments, underlying data, consent/pay records and supplier participation have not been independently reproduced or audited.
- The safeguard preserves earlier self-consistency, which can itself be wrong; it does not correct population-majority bias.

Source records

- [On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/d/#source-cohort8.source.reliablettrl.cache-replay) Locator: Pinned primary arXiv PDF 2611.09872v1; section 4 Cache-Based Stabilization; physical p5 pdftotext-layout lines 38–61 (1-based). Literal anchor p5 line 43. PDF SHA-256 6ae04bce5f0f268407f8d96ed4e16e6ffa39e0c193cb2e2b91c709c96cd7ba77; extracted-text SHA-256 9518efcd82fc9c837116a1fa3bc81f4235ae85865d851eaa70a59459ad484303.

  > cache

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort8-adversarial-independent-20261110
- Author: pass · 10 Nov 2026
  sts-paper-cohort8-author-d922299e-3b07-4c9c-8431-c8d6606f5210
- Source verifier: pass · 10 Nov 2026
  sts-paper8-source-verifier-663e9dd0-8a60-43e9-b002-33bdab276649

Approved evidence · As of 10 Nov 2026

[On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning (2611.09872v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2611.09872v1/) · paper method: PC-Dr.DPO sets each prompt’s robust temperature from its observed majority fraction, with weaker majorities receiving sharper within-prompt weighting.

Permanent record ID: [cohort8.claim.reliablettrl.conditional-temperature](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort8.claim.reliablettrl.conditional-temperature)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report. Proofs, model experiments, underlying data, consent/pay records and supplier participation have not been independently reproduced or audited.
- Temperature is held fixed during policy differentiation; observed agreement is not an oracle correctness estimate.

Source records

- [On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/1/#source-cohort8.source.reliablettrl.conditional-temperature) Locator: Pinned primary arXiv PDF 2611.09872v1; section 4 Prompt-Conditional Robust DPO; physical p5 pdftotext-layout lines 1–23; physical p6 pdftotext-layout lines 70–78 (1-based). Literal anchor p5 line 9. PDF SHA-256 6ae04bce5f0f268407f8d96ed4e16e6ffa39e0c193cb2e2b91c709c96cd7ba77; extracted-text SHA-256 9518efcd82fc9c837116a1fa3bc81f4235ae85865d851eaa70a59459ad484303.

  > temperature

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort8-adversarial-independent-20261110
- Author: pass · 10 Nov 2026
  sts-paper-cohort8-author-d922299e-3b07-4c9c-8431-c8d6606f5210
- Source verifier: pass · 10 Nov 2026
  sts-paper8-source-verifier-663e9dd0-8a60-43e9-b002-33bdab276649

Approved evidence · As of 10 Nov 2026

[On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning (2611.09872v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2611.09872v1/) · paper method: The analysis separates population-majority bias, where the policy’s modal answer is wrong, from finite-rollout variation, where sampled majorities differ from that mode.

Permanent record ID: [cohort8.claim.reliablettrl.error-types](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort8.claim.reliablettrl.error-types)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report. Proofs, model experiments, underlying data, consent/pay records and supplier participation have not been independently reproduced or audited.
- Analysis fixes the behavior policy for each update and uses an iid preference-pair abstraction; proof verification was not performed.

Source records

- [On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/c/#source-cohort8.source.reliablettrl.error-types) Locator: Pinned primary arXiv PDF 2611.09872v1; section 3 Analysis; physical p3 pdftotext-layout lines 62–78 (1-based). Literal anchor p3 line 66. PDF SHA-256 6ae04bce5f0f268407f8d96ed4e16e6ffa39e0c193cb2e2b91c709c96cd7ba77; extracted-text SHA-256 9518efcd82fc9c837116a1fa3bc81f4235ae85865d851eaa70a59459ad484303.

  > population-majority bias

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort8-adversarial-independent-20261110
- Author: pass · 10 Nov 2026
  sts-paper-cohort8-author-d922299e-3b07-4c9c-8431-c8d6606f5210
- Source verifier: pass · 10 Nov 2026
  sts-paper8-source-verifier-663e9dd0-8a60-43e9-b002-33bdab276649

Approved evidence · As of 10 Nov 2026

[On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning (2611.09872v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2611.09872v1/) · paper method: The evaluation adapts on each full evaluation set or official test split using fixed benchmark budgets and reports the final checkpoint rather than the best intermediate checkpoint.

Permanent record ID: [cohort8.claim.reliablettrl.final-checkpoint](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort8.claim.reliablettrl.final-checkpoint)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report. Proofs, model experiments, underlying data, consent/pay records and supplier participation have not been independently reproduced or audited.
- Six benchmarks include MMLU-Pro mathematics only; comparison metrics and collapse markers belong to the selected version, not a general all-task guarantee.

Source records

- [On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/f/#source-cohort8.source.reliablettrl.final-checkpoint) Locator: Pinned primary arXiv PDF 2611.09872v1; section 5 Experimental Setup; physical p6 pdftotext-layout lines 59–78 (1-based). Literal anchor p6 line 74. PDF SHA-256 6ae04bce5f0f268407f8d96ed4e16e6ffa39e0c193cb2e2b91c709c96cd7ba77; extracted-text SHA-256 9518efcd82fc9c837116a1fa3bc81f4235ae85865d851eaa70a59459ad484303.

  > final checkpoint

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort8-adversarial-independent-20261110
- Author: pass · 10 Nov 2026
  sts-paper-cohort8-author-d922299e-3b07-4c9c-8431-c8d6606f5210
- Source verifier: pass · 10 Nov 2026
  sts-paper8-source-verifier-663e9dd0-8a60-43e9-b002-33bdab276649

Approved evidence · As of 10 Nov 2026

[On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning (2611.09872v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2611.09872v1/) version of [On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning](https://sciencetostartup.com/research/papers/paper.arxiv.2611.09872/).

Permanent record ID: [identity.claim.paper.arxiv.2611.09872](https://sciencetostartup.com/research/data/assertions/9/#assertion-identity.claim.paper.arxiv.2611.09872)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/0/#source-identity.source.paper.arxiv.2611.09872) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 7\], \[17, 17\]\]; excerpt anchor p1 line 17. Raw PDF SHA-256 6ae04bce5f0f268407f8d96ed4e16e6ffa39e0c193cb2e2b91c709c96cd7ba77.

  > arXiv:2611.09872v1 \[cs.AI\] 6 Nov 2026

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/d/#source-cohort8.source.reliablettrl.cache-replay)
- [On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/1/#source-cohort8.source.reliablettrl.conditional-temperature)
- [On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/c/#source-cohort8.source.reliablettrl.error-types)
- [On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/f/#source-cohort8.source.reliablettrl.final-checkpoint)
- [On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/0/#source-identity.source.paper.arxiv.2611.09872)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2611.09872v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2611.09872v1%2F&title=On%20the%20Reliability%20of%20Majority-Vote%20Pseudo-Labels%20in%20Test-Time%20Reinforcement%20Learning%20%282611.09872v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2611.09872v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2611.09872v1%2F%20%C2%B7%20On%20the%20Reliability%20of%20Majority-Vote%20Pseudo-Labels%20in%20Test-Time%20Reinforcement%20Learning%20%282611.09872v1%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

test_time_rl

**Modality**

text

**Origin**

public_primary_source

**Workflow**

research_evaluation, data_documentation
