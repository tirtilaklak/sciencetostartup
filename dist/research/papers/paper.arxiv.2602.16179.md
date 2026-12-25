---
title: "EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments"
description: "EnterpriseBench Corecraft: The current frontier benchmark uses tasks added after training and is distinct from the training-time evaluation split…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2602.16179/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2602.16179/"
last-updated: "2026-11-10"
---

# EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments

Approved evidence



paper.arxiv.2602.16179

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Substantive bounded primary methods/results/limitations source review is documented at 2602.16179v5. Corecraft1000/150training split and evolving benchmark footnote establish a distinct training study. It remains linked conceptually to the earlier hierarchy study without claiming independent replication or family duplication. Original author/source-verifier/adversarial receipts bind every exact approved fact; unread pages, unreplicated experiments and source conflicts remain recorded in the pinned dossier. This admission is for one logical paper work only.

**Review depth**

full source

**Disposition**

included

**arxiv**

[2602.16179](https://arxiv.org/abs/2602.16179)

## Approved findings

Approved evidence · As of 10 Nov 2026

The current frontier benchmark uses tasks added after training and is distinct from the training-time evaluation split; testing other base model families, more epochs and degraded-environment ablations remains future work.

**Scope and reported basis**

**Exact primary version**

2602.16179v5

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2602.16179v5

**Paper work id**

paper.arxiv.2602.16179

Permanent record ID: [mandatory2.claim.arxiv.2602.16179.limitation](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2602.16179.limitation)

- Applies to the pinned primary version 2602.16179v5 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments — limitation context](https://sciencetostartup.com/research/data/sources/2/#source-mandatory2.source.arxiv.2602.16179.limitation.17c8dea1085c) Locator: Table3 footnote1 and Section7.1, Future Work; physical PDF pages 8,11; anchor physical page 8 LF line 84 (1-based, LF byte 0x0A only, blank lines count). Reading-text recipe: pdftotext -f N -l N -enc UTF-8 PINNED.pdf PAGE.read.txt; pdftotext version 26.10.0; anchor text SHA-256 133f660d60feb788cb0df0da25dfe01f77996e9e34c479331df4358dcb1d3e0a. Raw PDF SHA-256 17c8dea1085ca21673f859bc8da9d5a9417302d1338a38b542ec0714fa1f75f8. No form-feed splitting.

  > split available at training time.

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-cohort2-adversarial-2026-11-10-root-mandatory_family_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-cohort2-author-2026-11-10-root-mandatory_paper_cohort2_author
- Source verifier: pass · 10 Nov 2026
  mandatory_paper_cohort2_source_verifier-20261110

Approved evidence · As of 10 Nov 2026

The Corecraft training study fine-tunes GLM 4.6 with GRPO using 16 rollouts per prompt and LM-judged rubric fractions as dense rewards; strict task pass rate separately requires all criteria to be satisfied.

**Scope and reported basis**

**Exact primary version**

2602.16179v5

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2602.16179v5

**Paper work id**

paper.arxiv.2602.16179

Permanent record ID: [mandatory2.claim.arxiv.2602.16179.method](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2602.16179.method)

- Applies to the pinned primary version 2602.16179v5 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments — method context](https://sciencetostartup.com/research/data/sources/1/#source-mandatory2.source.arxiv.2602.16179.method.17c8dea1085c) Locator: Sections5.1-5.4, training/reward computation; physical PDF pages 6,7; anchor physical page 6 LF line 45 (1-based, LF byte 0x0A only, blank lines count). Reading-text recipe: pdftotext -f N -l N -enc UTF-8 PINNED.pdf PAGE.read.txt; pdftotext version 26.10.0; anchor text SHA-256 e4238d2545cf500d724be97a9f3ff5524765ea30ac7063c9612a0d4bc70542bd. Raw PDF SHA-256 17c8dea1085ca21673f859bc8da9d5a9417302d1338a38b542ec0714fa1f75f8. No form-feed splitting.

  > Data We use GLM 4.6

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-cohort2-adversarial-2026-11-10-root-mandatory_family_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-cohort2-author-2026-11-10-root-mandatory_paper_cohort2_author
- Source verifier: pass · 10 Nov 2026
  mandatory_paper_cohort2_source_verifier-20261110

Approved evidence · As of 10 Nov 2026

Training uses 1, 000 tasks and 150 randomly held-out evaluation tasks in one fictional retailer world with more than 2, 500 entities, 14 entity types and 23 MCP tools; the base model is a 357 B mixture of experts with 32 B active parameters.

**Scope and reported basis**

**Exact primary version**

2602.16179v5

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2602.16179v5

**Paper work id**

paper.arxiv.2602.16179

Permanent record ID: [mandatory2.claim.arxiv.2602.16179.provenance](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory2.claim.arxiv.2602.16179.provenance)

- Applies to the pinned primary version 2602.16179v5 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments — provenance context](https://sciencetostartup.com/research/data/sources/e/#source-mandatory2.source.arxiv.2602.16179.provenance.17c8dea1085c) Locator: Sections5.1 and5.5, split and world architecture; physical PDF pages 6,7; anchor physical page 7 LF line 46 (1-based, LF byte 0x0A only, blank lines count). Reading-text recipe: pdftotext -f N -l N -enc UTF-8 PINNED.pdf PAGE.read.txt; pdftotext version 26.10.0; anchor text SHA-256 6196c73b4064828ba3ee330991adda204af90ee9726e4291a210f2541eaa92a3. Raw PDF SHA-256 17c8dea1085ca21673f859bc8da9d5a9417302d1338a38b542ec0714fa1f75f8. No form-feed splitting.

  > 2,500 entities spanning 14 entity

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-cohort2-adversarial-2026-11-10-root-mandatory_family_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-cohort2-author-2026-11-10-root-mandatory_paper_cohort2_author
- Source verifier: pass · 10 Nov 2026
  mandatory_paper_cohort2_source_verifier-20261110

Approved evidence · As of 10 Nov 2026

Table 3 reports the trained GLM 4.6 task pass rate increasing from 25.37% to 36.76% afterone epoch, an 11.39 percentage-point gain on the held-out split available during training.

**Scope and reported basis**

**Exact primary version**

2602.16179v5

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2602.16179v5

**Paper work id**

paper.arxiv.2602.16179

Permanent record ID: [mandatory2.claim.arxiv.2602.16179.result](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory2.claim.arxiv.2602.16179.result)

- Applies to the pinned primary version 2602.16179v5 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments — result context](https://sciencetostartup.com/research/data/sources/4/#source-mandatory2.source.arxiv.2602.16179.result.17c8dea1085c) Locator: Section6.1, Table3 and footnote1, training-time split; physical PDF page 8; anchor physical page 8 LF line 63 (1-based, LF byte 0x0A only, blank lines count). Reading-text recipe: pdftotext -f N -l N -enc UTF-8 PINNED.pdf PAGE.read.txt; pdftotext version 26.10.0; anchor text SHA-256 133f660d60feb788cb0df0da25dfe01f77996e9e34c479331df4358dcb1d3e0a. Raw PDF SHA-256 17c8dea1085ca21673f859bc8da9d5a9417302d1338a38b542ec0714fa1f75f8. No form-feed splitting.

  > GLM 4.6 improves from 25.37%

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-cohort2-adversarial-2026-11-10-root-mandatory_family_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-cohort2-author-2026-11-10-root-mandatory_paper_cohort2_author
- Source verifier: pass · 10 Nov 2026
  mandatory_paper_cohort2_source_verifier-20261110

Approved evidence · As of 10 Nov 2026

Table 4 reports Toolathlon transfer accuracy rising from 18.8% to 25.6% and tau2-Bench Retail from 68.7% to 76.1% after Corecraft training; these are separate external benchmarks and differ from Corecraft task pass rate.

**Scope and reported basis**

**Exact primary version**

2602.16179v5

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2602.16179v5

**Paper work id**

paper.arxiv.2602.16179

Permanent record ID: [mandatory2.claim.arxiv.2602.16179.result_transfer](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory2.claim.arxiv.2602.16179.result_transfer)

- Applies to the pinned primary version 2602.16179v5 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments — result_transfer context](https://sciencetostartup.com/research/data/sources/e/#source-mandatory2.source.arxiv.2602.16179.result_transfer.17c8dea1085c) Locator: Section6.3 and Table4, external benchmark transfer; physical PDF page 9; anchor physical page 9 LF line 16 (1-based, LF byte 0x0A only, blank lines count). Reading-text recipe: pdftotext -f N -l N -enc UTF-8 PINNED.pdf PAGE.read.txt; pdftotext version 26.10.0; anchor text SHA-256 e173bd8f1e5491b73a5231f671e0ce9be87ae98f749734a5ecc0bd77a1d20b07. Raw PDF SHA-256 17c8dea1085ca21673f859bc8da9d5a9417302d1338a38b542ec0714fa1f75f8. No form-feed splitting.

  > 68.7% 18.8% 95.5% 93.5% 76.1%

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-cohort2-adversarial-2026-11-10-root-mandatory_family_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-cohort2-author-2026-11-10-root-mandatory_paper_cohort2_author
- Source verifier: pass · 10 Nov 2026
  mandatory_paper_cohort2_source_verifier-20261110

## Connected evidence

- [EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments — limitation context](https://sciencetostartup.com/research/data/sources/2/#source-mandatory2.source.arxiv.2602.16179.limitation.17c8dea1085c)
- [EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments — method context](https://sciencetostartup.com/research/data/sources/1/#source-mandatory2.source.arxiv.2602.16179.method.17c8dea1085c)
- [EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments — provenance context](https://sciencetostartup.com/research/data/sources/e/#source-mandatory2.source.arxiv.2602.16179.provenance.17c8dea1085c)
- [EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments — result context](https://sciencetostartup.com/research/data/sources/4/#source-mandatory2.source.arxiv.2602.16179.result.17c8dea1085c)
- [EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments — result_transfer context](https://sciencetostartup.com/research/data/sources/e/#source-mandatory2.source.arxiv.2602.16179.result_transfer.17c8dea1085c)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2602.16179&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2602.16179%2F&title=EnterpriseBench%20Corecraft%3A%20Training%20Generalizable%20Agents%20on%20High-Fidelity%20RL%20Environments#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2602.16179%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2602.16179%2F%20%C2%B7%20EnterpriseBench%20Corecraft%3A%20Training%20Generalizable%20Agents%20on%20High-Fidelity%20RL%20Environments) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
