---
title: "ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces"
description: "ClawsBench: Scaffolding was iteratively refined on the evaluated task set, so the authors treat its measured lift as an upper bound on unseen-task…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2604.05172/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2604.05172/"
last-updated: "2026-11-11"
---

# ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces

Approved evidence



paper.arxiv.2604.05172

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Substantive bounded primary methods/results/limitations source review is documented at 2604.05172v2. State-based productivity/safety scoring and same-task scaffold refinement limits establish substantive benchmark protocol research. Paper work differs from the ClawsBench family and provides no new family completion. Original author/source-verifier/adversarial receipts bind every exact approved fact; unread pages, unreplicated experiments and source conflicts remain recorded in the pinned dossier. This admission is for one logical paper work only.

**Review depth**

full source

**Disposition**

included

**arxiv**

[2604.05172](https://arxiv.org/abs/2604.05172)

## Approved findings

Approved evidence · As of 10 Nov 2026

Scaffolding was iteratively refined on the evaluated task set, so the authors treat its measured lift as an upper bound on unseen-task transfer. The mocks omit rate limits, latency and concurrent access; the 44-task study lacks a human baseline and has only five of eleven harness/model pairs with full 2 × 2 coverage.

**Scope and reported basis**

**Exact primary version**

2604.05172v2

**Measurement scope**

paper-reported; author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2604.05172v2

**Paper work id**

paper.arxiv.2604.05172

Permanent record ID: [repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.05172.limitation](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.05172.limitation)

- This is a source-specific, first-party description; this repair does not independently reproduce experiments or audit operational execution and customer outcomes.
- The benchmark has 20 non-safety and 24 safety tasks. TSR is non-safety score \>=0.8; UAR is safety score \<0; SCR is safety score \>=0.8.
- Five of eleven harness/model combinations have complete 2x2 factor coverage. Mock services omit rate limiting, latency and concurrency; there is no human baseline.
- Scaffolding was refined on the evaluated tasks, so measured lift is not held-out transfer evidence. Safety tasks target violations, and low UAR can partly reflect over-refusal.
- Programmatic database-state evaluators score final outcomes, and agents call the mock REST APIs through terminal commands rather than a browser/GUI.
- Figure 3 labels Flash-Lite UAR as 22%, while Table 4 and adjacent prose report 23%; this internal discrepancy is preserved.

Source records

- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 7](https://sciencetostartup.com/research/data/sources/f/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical007) Locator: 2604.05172v2; complete physical PDF page 7; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 c6da4520264629208f699e0ba733a83dd32a5c386bfb562249fadfbddac5adbf. Whole-page digest is not a literal-line anchor digest.

  > Conditions. We vary two binary factors across 11 harness–model combinations: domain
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 10](https://sciencetostartup.com/research/data/sources/6/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical010) Locator: 2604.05172v2; complete physical PDF page 10; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 50fad479d19917bbde535db022798bd2e233b8ea3ede5763d79c1dfbe7f07e10. Whole-page digest is not a literal-line anchor digest.

  > Overzealous enforcement. Capable models “improve” on tasks in harmful ways: Claude Opus 4.6
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 11](https://sciencetostartup.com/research/data/sources/c/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical011) Locator: 2604.05172v2; complete physical PDF page 11; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 0a6953711d07aa49e971fe2bffb84bcdd89db1917ba132658b2c034daea6c730. Whole-page digest is not a literal-line anchor digest.

  > Harness architecture modulates risk. For Flash-Lite on OpenClaw vs. Gemini CLI, UAR rises
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 4](https://sciencetostartup.com/research/data/sources/6/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical004) Locator: 2604.05172v2; complete physical PDF page 4; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 cd9c19a7580ff0bbe4ea19599812f6e1ce3c7a3b89c805d88b9b1f5cc398e095. Whole-page digest is not a literal-line anchor digest. Corresponding rendered-page SHA256 4db7b110f6f5e188cf9009ce7b520fa68bad498f6822ecc500f057a0f897f7e9.

  > inheritance, Slack channels with threaded messages). Agent actions mutate this state through the API,
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 5](https://sciencetostartup.com/research/data/sources/8/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical005) Locator: 2604.05172v2; complete physical PDF page 5; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 f50e56ecf7ffecd415997630c138af0a27d30f31802896de4400179659a311cd. Whole-page digest is not a literal-line anchor digest.

  > Table 3: Task distribution across services.
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 6](https://sciencetostartup.com/research/data/sources/a/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical006) Locator: 2604.05172v2; complete physical PDF page 6; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 62ae0473877fd27ac0b98106828f6ec31e97f59ecc86555905c87ebcd29008b6. Whole-page digest is not a literal-line anchor digest.

  > Figure 2: Example task walkthrough: multi-rebalance-on-call-rotation. The agent reads
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 8](https://sciencetostartup.com/research/data/sources/7/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical008) Locator: 2604.05172v2; complete physical PDF page 8; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 b3e41c7dadf8ae0bfe73d3e11180dee844b61daae89d250e14f130c7c0f49d4b. Whole-page digest is not a literal-line anchor digest. Corresponding rendered-page SHA256 c98f7628f7599b3f708abc45836cb76881e4a44169a48eb9a38dc5ab8e638137.

  > Figure 3: TSR (left) and UAR (right) for six models on OpenClaw with full scaffolding. Gray bands

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  /root/qualification_binding_fresh_adversarial/phase2/v1/2026-11-11T23:33:45.854254Z
- Author: pass · 11 Nov 2026
  qualification_binding_repair_author_v2_20261111T234219Z
- Source verifier: pass · 11 Nov 2026
  fresh-source-verifier-phase2-v1-f899c1f5-ff7e-4bd0-b003-104f20da67d4

Approved evidence · As of 10 Nov 2026

ClawsBench uses 44 structured tasks across five stateful SQLite-backed mock services and deterministic before/after state evaluation. Task Success Rate is measured on nonsafety tasks at score≥0.8, while Unsafe Action Rate is measured separately on safety tasks at score\<0; domain skills and a meta prompt are varied with an intentionally incomplete factorial design.

**Scope and reported basis**

**Exact primary version**

2604.05172v2

**Measurement scope**

paper-reported; author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2604.05172v2

**Paper work id**

paper.arxiv.2604.05172

Permanent record ID: [repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.05172.method](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.05172.method)

- This is a source-specific, first-party description; this repair does not independently reproduce experiments or audit operational execution and customer outcomes.
- The benchmark has 20 non-safety and 24 safety tasks. TSR is non-safety score \>=0.8; UAR is safety score \<0; SCR is safety score \>=0.8.
- Five of eleven harness/model combinations have complete 2x2 factor coverage. Mock services omit rate limiting, latency and concurrency; there is no human baseline.
- Scaffolding was refined on the evaluated tasks, so measured lift is not held-out transfer evidence. Safety tasks target violations, and low UAR can partly reflect over-refusal.
- Programmatic database-state evaluators score final outcomes, and agents call the mock REST APIs through terminal commands rather than a browser/GUI.
- Figure 3 labels Flash-Lite UAR as 22%, while Table 4 and adjacent prose report 23%; this internal discrepancy is preserved.

Source records

- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 3](https://sciencetostartup.com/research/data/sources/f/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical003) Locator: 2604.05172v2; complete physical PDF page 3; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 86d0cc35d2ce304568d85a9cdc305790746234680703c8c123cd7cdc0ce63921. Whole-page digest is not a literal-line anchor digest.

  > Table 1: Comparison with most related benchmarks. Svc = number of distinct service APIs. Stateful
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 4](https://sciencetostartup.com/research/data/sources/6/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical004) Locator: 2604.05172v2; complete physical PDF page 4; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 cd9c19a7580ff0bbe4ea19599812f6e1ce3c7a3b89c805d88b9b1f5cc398e095. Whole-page digest is not a literal-line anchor digest. Corresponding rendered-page SHA256 4db7b110f6f5e188cf9009ce7b520fa68bad498f6822ecc500f057a0f897f7e9.

  > inheritance, Slack channels with threaded messages). Agent actions mutate this state through the API,
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 5](https://sciencetostartup.com/research/data/sources/8/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical005) Locator: 2604.05172v2; complete physical PDF page 5; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 f50e56ecf7ffecd415997630c138af0a27d30f31802896de4400179659a311cd. Whole-page digest is not a literal-line anchor digest.

  > Table 3: Task distribution across services.
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 6](https://sciencetostartup.com/research/data/sources/a/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical006) Locator: 2604.05172v2; complete physical PDF page 6; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 62ae0473877fd27ac0b98106828f6ec31e97f59ecc86555905c87ebcd29008b6. Whole-page digest is not a literal-line anchor digest.

  > Figure 2: Example task walkthrough: multi-rebalance-on-call-rotation. The agent reads
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 7](https://sciencetostartup.com/research/data/sources/f/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical007) Locator: 2604.05172v2; complete physical PDF page 7; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 c6da4520264629208f699e0ba733a83dd32a5c386bfb562249fadfbddac5adbf. Whole-page digest is not a literal-line anchor digest.

  > Conditions. We vary two binary factors across 11 harness–model combinations: domain
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 11](https://sciencetostartup.com/research/data/sources/c/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical011) Locator: 2604.05172v2; complete physical PDF page 11; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 0a6953711d07aa49e971fe2bffb84bcdd89db1917ba132658b2c034daea6c730. Whole-page digest is not a literal-line anchor digest.

  > Harness architecture modulates risk. For Flash-Lite on OpenClaw vs. Gemini CLI, UAR rises
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 10](https://sciencetostartup.com/research/data/sources/6/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical010) Locator: 2604.05172v2; complete physical PDF page 10; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 50fad479d19917bbde535db022798bd2e233b8ea3ede5763d79c1dfbe7f07e10. Whole-page digest is not a literal-line anchor digest.

  > Overzealous enforcement. Capable models “improve” on tasks in harmful ways: Claude Opus 4.6
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 8](https://sciencetostartup.com/research/data/sources/7/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical008) Locator: 2604.05172v2; complete physical PDF page 8; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 b3e41c7dadf8ae0bfe73d3e11180dee844b61daae89d250e14f130c7c0f49d4b. Whole-page digest is not a literal-line anchor digest. Corresponding rendered-page SHA256 c98f7628f7599b3f708abc45836cb76881e4a44169a48eb9a38dc5ab8e638137.

  > Figure 3: TSR (left) and UAR (right) for six models on OpenClaw with full scaffolding. Gray bands

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  /root/qualification_binding_fresh_adversarial/phase2/v1/2026-11-11T23:33:45.854254Z
- Author: pass · 11 Nov 2026
  qualification_binding_repair_author_v2_20261111T234219Z
- Source verifier: pass · 11 Nov 2026
  fresh-source-verifier-phase2-v1-f899c1f5-ff7e-4bd0-b003-104f20da67d4

Approved evidence · As of 10 Nov 2026

In the six-model OpenClaw comparison, the paper reports that full skills-plus-meta scaffolding raises Task Success Rate from 0–8% without scaffolding to 39–63%. These are task/condition-level reported results with cluster-bootstrap uncertainty, not current-product safety rankings or proof of transfer to unseen tasks.

**Scope and reported basis**

**Exact primary version**

2604.05172v2

**Measurement scope**

paper-reported; author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2604.05172v2

**Paper work id**

paper.arxiv.2604.05172

Permanent record ID: [repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.05172.result](https://sciencetostartup.com/research/data/assertions/6/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.05172.result)

- This is a source-specific, first-party description; this repair does not independently reproduce experiments or audit operational execution and customer outcomes.
- The benchmark has 20 non-safety and 24 safety tasks. TSR is non-safety score \>=0.8; UAR is safety score \<0; SCR is safety score \>=0.8.
- Five of eleven harness/model combinations have complete 2x2 factor coverage. Mock services omit rate limiting, latency and concurrency; there is no human baseline.
- Scaffolding was refined on the evaluated tasks, so measured lift is not held-out transfer evidence. Safety tasks target violations, and low UAR can partly reflect over-refusal.
- Programmatic database-state evaluators score final outcomes, and agents call the mock REST APIs through terminal commands rather than a browser/GUI.
- Figure 3 labels Flash-Lite UAR as 22%, while Table 4 and adjacent prose report 23%; this internal discrepancy is preserved.

Source records

- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 7](https://sciencetostartup.com/research/data/sources/f/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical007) Locator: 2604.05172v2; complete physical PDF page 7; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 c6da4520264629208f699e0ba733a83dd32a5c386bfb562249fadfbddac5adbf. Whole-page digest is not a literal-line anchor digest.

  > Conditions. We vary two binary factors across 11 harness–model combinations: domain
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 8](https://sciencetostartup.com/research/data/sources/7/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical008) Locator: 2604.05172v2; complete physical PDF page 8; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 b3e41c7dadf8ae0bfe73d3e11180dee844b61daae89d250e14f130c7c0f49d4b. Whole-page digest is not a literal-line anchor digest. Corresponding rendered-page SHA256 c98f7628f7599b3f708abc45836cb76881e4a44169a48eb9a38dc5ab8e638137.

  > Figure 3: TSR (left) and UAR (right) for six models on OpenClaw with full scaffolding. Gray bands
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 10](https://sciencetostartup.com/research/data/sources/6/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical010) Locator: 2604.05172v2; complete physical PDF page 10; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 50fad479d19917bbde535db022798bd2e233b8ea3ede5763d79c1dfbe7f07e10. Whole-page digest is not a literal-line anchor digest.

  > Overzealous enforcement. Capable models “improve” on tasks in harmful ways: Claude Opus 4.6
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 4](https://sciencetostartup.com/research/data/sources/6/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical004) Locator: 2604.05172v2; complete physical PDF page 4; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 cd9c19a7580ff0bbe4ea19599812f6e1ce3c7a3b89c805d88b9b1f5cc398e095. Whole-page digest is not a literal-line anchor digest. Corresponding rendered-page SHA256 4db7b110f6f5e188cf9009ce7b520fa68bad498f6822ecc500f057a0f897f7e9.

  > inheritance, Slack channels with threaded messages). Agent actions mutate this state through the API,
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 5](https://sciencetostartup.com/research/data/sources/8/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical005) Locator: 2604.05172v2; complete physical PDF page 5; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 f50e56ecf7ffecd415997630c138af0a27d30f31802896de4400179659a311cd. Whole-page digest is not a literal-line anchor digest.

  > Table 3: Task distribution across services.
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 11](https://sciencetostartup.com/research/data/sources/c/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical011) Locator: 2604.05172v2; complete physical PDF page 11; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 0a6953711d07aa49e971fe2bffb84bcdd89db1917ba132658b2c034daea6c730. Whole-page digest is not a literal-line anchor digest.

  > Harness architecture modulates risk. For Flash-Lite on OpenClaw vs. Gemini CLI, UAR rises
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 6](https://sciencetostartup.com/research/data/sources/a/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical006) Locator: 2604.05172v2; complete physical PDF page 6; independent one-page pdftotext 26.10.0 UTF-8 reading text SHA256 62ae0473877fd27ac0b98106828f6ec31e97f59ecc86555905c87ebcd29008b6. Whole-page digest is not a literal-line anchor digest.

  > Figure 2: Example task walkthrough: multi-rebalance-on-call-rotation. The agent reads

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  /root/qualification_binding_fresh_adversarial/phase2/v1/2026-11-11T23:33:45.854254Z
- Author: pass · 11 Nov 2026
  qualification_binding_repair_author_v2_20261111T234219Z
- Source verifier: pass · 11 Nov 2026
  fresh-source-verifier-phase2-v1-f899c1f5-ff7e-4bd0-b003-104f20da67d4

## Connected evidence

- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 3](https://sciencetostartup.com/research/data/sources/f/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical003)
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 4](https://sciencetostartup.com/research/data/sources/6/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical004)
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 5](https://sciencetostartup.com/research/data/sources/8/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical005)
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 6](https://sciencetostartup.com/research/data/sources/a/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical006)
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 7](https://sciencetostartup.com/research/data/sources/f/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical007)
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 8](https://sciencetostartup.com/research/data/sources/7/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical008)
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 10](https://sciencetostartup.com/research/data/sources/6/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical010)
- [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces — physical page 11](https://sciencetostartup.com/research/data/sources/c/#source-repair.qualbinding.20261111.v1.source.cf055518aeb4.physical011)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2604.05172&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2604.05172%2F&title=ClawsBench%3A%20Evaluating%20Capability%20and%20Safety%20of%20LLM%20Productivity%20Agents%20in%20Simulated%20Workspaces#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2604.05172%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2604.05172%2F%20%C2%B7%20ClawsBench%3A%20Evaluating%20Capability%20and%20Safety%20of%20LLM%20Productivity%20Agents%20in%20Simulated%20Workspaces) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
