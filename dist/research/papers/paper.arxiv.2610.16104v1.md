---
title: "SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning (2610.16104v1)"
description: "SelectTTRL (2610.16104v1): Percentile selection is fixed before adaptation without target ground-truth answers, while all target questions remain…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2610.16104v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2610.16104v1/"
last-updated: "2026-11-10"
---

# SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning (2610.16104v1)

Approved evidence



paper.arxiv.2610.16104v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Scoped methods, data-collection or experiment claims were read from the exact pinned preprint version by separate author, source-verifier and adversarial AI invocations. The full cited contexts, including conditions and model/table identities, are bound to approved observations; actual partial/full/unread scopes are retained in review records. This is not a complete-paper, latest-version, corpus, proof, labor, supplier-performance or experiment-reproduction audit. Work and version remain distinct and contribute at most one reviewed paper work.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2610.16104v1](https://arxiv.org/abs/2610.16104v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning (2610.16104v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2610.16104v1/) · paper method: Percentile selection is fixed before adaptation without target ground-truth answers, while all target questions remain in the evaluation set.

Permanent record ID: [cohort8.claim.selectttrl.all-evaluated](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort8.claim.selectttrl.all-evaluated)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report. Proofs, model experiments, underlying data, consent/pay records and supplier participation have not been independently reproduced or audited.
- The selected subset is defined by floor-based percentile ranks and fixed-identifier tie breaking, not post-hoc selection of only correctly answered targets.

Source records

- [SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/d/#source-cohort8.source.selectttrl.all-evaluated) Locator: Pinned primary arXiv PDF 2610.16104v1; section 3.3 Selection; physical p5 pdftotext-layout lines 9–20; physical p4 pdftotext-layout lines 5–9 (1-based). Literal anchor p5 line 19. PDF SHA-256 598550ad70ebfc786fd27b18f2383d54d433bee3c7a6d2abb82f72060d2b94f1; extracted-text SHA-256 1597ae13769f934ef8cd239fba64fae9ac5166edaa697e498881d5f66141a280.

  > all questions

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort8-adversarial-independent-20261110
- Author: pass · 10 Nov 2026
  sts-paper-cohort8-author-d922299e-3b07-4c9c-8431-c8d6606f5210
- Source verifier: pass · 10 Nov 2026
  sts-paper8-source-verifier-663e9dd0-8a60-43e9-b002-33bdab276649

Approved evidence · As of 10 Nov 2026

[SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning (2610.16104v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2610.16104v1/) · paper method: SelectTTRL constructs a frozen correctness-related activation direction from paired correct and incorrect answers in a separate TruthfulQA-derived labeled calibration set.

Permanent record ID: [cohort8.claim.selectttrl.calibration](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort8.claim.selectttrl.calibration)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report. Proofs, model experiments, underlying data, consent/pay records and supplier participation have not been independently reproduced or audited.
- Target labels are not used for this direction, but external calibration labels are used; the method is not wholly label-free.

Source records

- [SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/f/#source-cohort8.source.selectttrl.calibration) Locator: Pinned primary arXiv PDF 2610.16104v1; section 3.1 Correctness-related direction; physical p4 pdftotext-layout lines 11–36 (1-based). Literal anchor p4 line 16. PDF SHA-256 598550ad70ebfc786fd27b18f2383d54d433bee3c7a6d2abb82f72060d2b94f1; extracted-text SHA-256 1597ae13769f934ef8cd239fba64fae9ac5166edaa697e498881d5f66141a280.

  > TruthfulQA

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort8-adversarial-independent-20261110
- Author: pass · 10 Nov 2026
  sts-paper-cohort8-author-d922299e-3b07-4c9c-8431-c8d6606f5210
- Source verifier: pass · 10 Nov 2026
  sts-paper8-source-verifier-663e9dd0-8a60-43e9-b002-33bdab276649

Approved evidence · As of 10 Nov 2026

[SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning (2610.16104v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2610.16104v1/) · paper method: In the reported experiment, subset baselines retain the same question fraction and vary the selection rule while keeping the TTRL procedure, budget and hyperparameters fixed.

Permanent record ID: [cohort8.claim.selectttrl.controlled-rule](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort8.claim.selectttrl.controlled-rule)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report. Proofs, model experiments, underlying data, consent/pay records and supplier participation have not been independently reproduced or audited.
- Non-thinking mode; SelectTTRL selects the 25th–60th percentile interval, i.e. 35% of targets, uses 32 voting/16 update samples, and runs on 4 A800 80 GB GPUs. The candidate asserts the comparison protocol, not a generic speedup.

Source records

- [SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/6/#source-cohort8.source.selectttrl.controlled-rule) Locator: Pinned primary arXiv PDF 2610.16104v1; section 5.1 Experimental Setup; physical p8 pdftotext-layout lines 22–30 (1-based). Literal anchor p8 line 25. PDF SHA-256 598550ad70ebfc786fd27b18f2383d54d433bee3c7a6d2abb82f72060d2b94f1; extracted-text SHA-256 1597ae13769f934ef8cd239fba64fae9ac5166edaa697e498881d5f66141a280.

  > non-thinking mode

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort8-adversarial-independent-20261110
- Author: pass · 10 Nov 2026
  sts-paper-cohort8-author-d922299e-3b07-4c9c-8431-c8d6606f5210
- Source verifier: pass · 10 Nov 2026
  sts-paper8-source-verifier-663e9dd0-8a60-43e9-b002-33bdab276649

Approved evidence · As of 10 Nov 2026

[SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning (2610.16104v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2610.16104v1/) · paper method: Initial target responses are scored and ranked, then only a prescribed percentile interval receives standard TTRL multi-response sampling and policy updates.

Permanent record ID: [cohort8.claim.selectttrl.subset-budget](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort8.claim.selectttrl.subset-budget)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report. Proofs, model experiments, underlying data, consent/pay records and supplier participation have not been independently reproduced or audited.
- Excluded questions still incur initial-response scoring cost; the method changes selection rather than the underlying TTRL rule.

Source records

- [SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/3/#source-cohort8.source.selectttrl.subset-budget) Locator: Pinned primary arXiv PDF 2610.16104v1; section 3 Framework; physical p4 pdftotext-layout lines 5–9 (1-based). Literal anchor p4 line 7. PDF SHA-256 598550ad70ebfc786fd27b18f2383d54d433bee3c7a6d2abb82f72060d2b94f1; extracted-text SHA-256 1597ae13769f934ef8cd239fba64fae9ac5166edaa697e498881d5f66141a280.

  > percentile interval

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  paper-cohort8-adversarial-independent-20261110
- Author: pass · 10 Nov 2026
  sts-paper-cohort8-author-d922299e-3b07-4c9c-8431-c8d6606f5210
- Source verifier: pass · 10 Nov 2026
  sts-paper8-source-verifier-663e9dd0-8a60-43e9-b002-33bdab276649

Approved evidence · As of 10 Nov 2026

[SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning (2610.16104v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2610.16104v1/) version of [SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning](https://sciencetostartup.com/research/papers/paper.arxiv.2610.16104/).

Permanent record ID: [identity.claim.paper.arxiv.2610.16104](https://sciencetostartup.com/research/data/assertions/9/#assertion-identity.claim.paper.arxiv.2610.16104)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/f/#source-identity.source.paper.arxiv.2610.16104) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 5\], \[8, 8\], \[15, 15\]\]; excerpt anchor p1 line 15. Raw PDF SHA-256 598550ad70ebfc786fd27b18f2383d54d433bee3c7a6d2abb82f72060d2b94f1.

  > arXiv:2610.16104v1 \[cs.LG\] 12 Oct 2026

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/d/#source-cohort8.source.selectttrl.all-evaluated)
- [SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/f/#source-cohort8.source.selectttrl.calibration)
- [SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/6/#source-cohort8.source.selectttrl.controlled-rule)
- [SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/3/#source-cohort8.source.selectttrl.subset-budget)
- [SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning](https://sciencetostartup.com/research/data/sources/f/#source-identity.source.paper.arxiv.2610.16104)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2610.16104v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2610.16104v1%2F&title=SelectTTRL%3A%20Representation-Guided%20Data%20Selection%20for%20Efficient%20Test-Time%20Reinforcement%20Learning%20%282610.16104v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2610.16104v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2610.16104v1%2F%20%C2%B7%20SelectTTRL%3A%20Representation-Guided%20Data%20Selection%20for%20Efficient%20Test-Time%20Reinforcement%20Learning%20%282610.16104v1%29) · GitHub requires sign-in.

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
