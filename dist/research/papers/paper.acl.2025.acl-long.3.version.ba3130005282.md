---
title: "M-RewardBench: Evaluating Reward Models in Multilingual Settings (ACL-2025.acl-long.3-published)"
description: "M-RewardBench (ACL-2025.acl-long.3-published): The translation component draws from MAPLE, which supplies five human-rated translations per source…"
canonical: "https://sciencetostartup.com/research/papers/paper.acl.2025.acl-long.3.version.ba3130005282/"
url: "https://sciencetostartup.com/research/papers/paper.acl.2025.acl-long.3.version.ba3130005282/"
last-updated: "2026-11-10"
---

# M-RewardBench: Evaluating Reward Models in Multilingual Settings (ACL-2025.acl-long.3-published)

Approved evidence



paper.acl.2025.acl-long.3.version.ba3130005282

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

The exact inspected paper version has separate author, source-verifier and adversarial AI reviews. Each dossier separately examines methods, main results or worked examples, and limitations, with explicit source spans and unknowns. Full-source depth means that bounded source-content examination, not whole-document, appendix, proof, model-run, corpus, legal or operational verification. Each distinct work contributes at most once; version children and related artifact mentions add no extra paper, dataset or benchmark coverage.

**Review depth**

full source

**Disposition**

included

**acl_version**

ACL-2025.acl-long.3-published; anthology metadata commit ba3130005282c6474307cceec936373fe55d15ff

## Approved findings

Approved evidence · As of 10 Nov 2026

[M-RewardBench: Evaluating Reward Models in Multilingual Settings (ACL-2025.acl-long.3-published)](https://sciencetostartup.com/research/papers/paper.acl.2025.acl-long.3.version.ba3130005282/) · paper method: The translation component draws from MAPLE, which supplies five human-rated translations per source with scores 1–6.

Permanent record ID: [cohort7.claim.mreward.maple](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort7.claim.mreward.maple)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- MAPLE derives from WMT20/21 and covers de→en,zh→en,en→de,en→zh. Describes the paper’s source material, not a separate dataset review.

Source records

- [M-RewardBench: Evaluating Reward Models in Multilingual Settings](https://sciencetostartup.com/research/data/sources/6/#source-cohort7.source.mreward.maple) Locator: Pinned primary PDF ACL-2025.acl-long.3-published; physical p3 pdftotext-layout lines39-54 (1-based). Literal anchor p3 line51. PDF SHA-256 2da13cb132c7933424941b495ac9b7a94e9659d04030a79eb78310266be7418e; extracted-text SHA-256 d1948ee9de3bfdd00e75ae9ead88086044761e49b706bc5e8dae339b948a3b5a.

  > 1 to 6

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[M-RewardBench: Evaluating Reward Models in Multilingual Settings (ACL-2025.acl-long.3-published)](https://sciencetostartup.com/research/papers/paper.acl.2025.acl-long.3.version.ba3130005282/) · paper method: The experiment setup describes selecting 25 reward models spanning 3 B–104 B parameters and generative, classifier and implicit-DPO types.

Permanent record ID: [cohort7.claim.mreward.models](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort7.claim.mreward.models)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- Representative author selection, not all available models. Types and parameter interval describe this version’s experiment; no current-model ranking is inferred.
- Internal inventory discrepancy: section5.1 physical p4 lines85–93 refers to all24 models, whereas section4 physical p3 lines47–59 says25. This claim records the setup statement only; no reconciled evaluated-model denominator is asserted.

Source records

- [M-RewardBench: Evaluating Reward Models in Multilingual Settings](https://sciencetostartup.com/research/data/sources/0/#source-cohort7.source.mreward.models) Locator: Pinned primary PDF ACL-2025.acl-long.3-published; physical p3 pdftotext-layout lines45-59; physical p4 pdftotext-layout lines81-93 (1-based). Literal anchor p3 line48. PDF SHA-256 2da13cb132c7933424941b495ac9b7a94e9659d04030a79eb78310266be7418e; extracted-text SHA-256 d1948ee9de3bfdd00e75ae9ead88086044761e49b706bc5e8dae339b948a3b5a.

  > 25 representative models

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[M-RewardBench: Evaluating Reward Models in Multilingual Settings (ACL-2025.acl-long.3-published)](https://sciencetostartup.com/research/papers/paper.acl.2025.acl-long.3.version.ba3130005282/) · paper method: General-task instances are translated from RewardBench into 23 languages with Google Translate and human-reviewed filtering.

Permanent record ID: [cohort7.claim.mreward.translation](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort7.claim.mreward.translation)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- Instances with substantial translation errors or English-specific concepts are filtered; categories retain Chat,Chat-Hard,Safety and Reasoning. This is not fresh native-language preference collection.

Source records

- [M-RewardBench: Evaluating Reward Models in Multilingual Settings](https://sciencetostartup.com/research/data/sources/6/#source-cohort7.source.mreward.translation) Locator: Pinned primary PDF ACL-2025.acl-long.3-published; physical p3 pdftotext-layout lines19-37 (1-based). Literal anchor p3 line23. PDF SHA-256 2da13cb132c7933424941b495ac9b7a94e9659d04030a79eb78310266be7418e; extracted-text SHA-256 d1948ee9de3bfdd00e75ae9ead88086044761e49b706bc5e8dae339b948a3b5a.

  > 23 languages

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[M-RewardBench: Evaluating Reward Models in Multilingual Settings (ACL-2025.acl-long.3-published)](https://sciencetostartup.com/research/papers/paper.acl.2025.acl-long.3.version.ba3130005282/) · paper method: The benchmark constructs 100 easy and 100 hard chosen/rejected translation pairs for each of four translation directions.

Permanent record ID: [cohort7.claim.mreward.translation-pairs](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort7.claim.mreward.translation-pairs)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- Easy pairs use highest/lowest ratings with an absolute human-score gap≥0.25; hard pairs use two of the remaining three translations with gap≥0.50.31 MAPLE prompt templates are sampled with replacement100 times; no pooled-language denominator is substituted.

Source records

- [M-RewardBench: Evaluating Reward Models in Multilingual Settings](https://sciencetostartup.com/research/data/sources/6/#source-cohort7.source.mreward.translation-pairs) Locator: Pinned primary PDF ACL-2025.acl-long.3-published; physical p3 pdftotext-layout lines19-60 (1-based). Literal anchor p3 line26. PDF SHA-256 2da13cb132c7933424941b495ac9b7a94e9659d04030a79eb78310266be7418e; extracted-text SHA-256 d1948ee9de3bfdd00e75ae9ead88086044761e49b706bc5e8dae339b948a3b5a.

  > 100 such chosen-rejected

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[M-RewardBench: Evaluating Reward Models in Multilingual Settings (ACL-2025.acl-long.3-published)](https://sciencetostartup.com/research/papers/paper.acl.2025.acl-long.3.version.ba3130005282/) version of [M-RewardBench: Evaluating Reward Models in Multilingual Settings](https://sciencetostartup.com/research/papers/paper.acl.2025.acl-long.3/).

Permanent record ID: [identity.claim.paper.acl.2025.acl-long.3](https://sciencetostartup.com/research/data/assertions/9/#assertion-identity.claim.paper.acl.2025.acl-long.3)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [M-RewardBench: Evaluating Reward Models in Multilingual Settings](https://sciencetostartup.com/research/data/sources/9/#source-identity.source.paper.acl.2025.acl-long.3) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 7\], \[60, 62\]\]; excerpt anchor p1 line 1. Raw PDF SHA-256 2da13cb132c7933424941b495ac9b7a94e9659d04030a79eb78310266be7418e.

  > M-R EWARD B ENCH: Evaluating Reward Models in Multilingual Settings

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [M-RewardBench: Evaluating Reward Models in Multilingual Settings](https://sciencetostartup.com/research/data/sources/6/#source-cohort7.source.mreward.maple)
- [M-RewardBench: Evaluating Reward Models in Multilingual Settings](https://sciencetostartup.com/research/data/sources/0/#source-cohort7.source.mreward.models)
- [M-RewardBench: Evaluating Reward Models in Multilingual Settings](https://sciencetostartup.com/research/data/sources/6/#source-cohort7.source.mreward.translation)
- [M-RewardBench: Evaluating Reward Models in Multilingual Settings](https://sciencetostartup.com/research/data/sources/6/#source-cohort7.source.mreward.translation-pairs)
- [M-RewardBench: Evaluating Reward Models in Multilingual Settings](https://sciencetostartup.com/research/data/sources/9/#source-identity.source.paper.acl.2025.acl-long.3)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.acl.2025.acl-long.3.version.ba3130005282&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.acl.2025.acl-long.3.version.ba3130005282%2F&title=M-RewardBench%3A%20Evaluating%20Reward%20Models%20in%20Multilingual%20Settings%20%28ACL-2025.acl-long.3-published%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.acl.2025.acl-long.3.version.ba3130005282%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.acl.2025.acl-long.3.version.ba3130005282%2F%20%C2%B7%20M-RewardBench%3A%20Evaluating%20Reward%20Models%20in%20Multilingual%20Settings%20%28ACL-2025.acl-long.3-published%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

multilingual_feedback

**Modality**

text

**Origin**

public_primary_source

**Workflow**

research_evaluation, data_documentation
