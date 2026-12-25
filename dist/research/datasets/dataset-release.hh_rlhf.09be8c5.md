---
title: "HH-RLHF pinned preference and red-team artifacts"
description: "HH-RLHF pinned preference and red-team artifacts: Preference modeling artifacts contain chosen/rejected response pairs; helpfulness includes base…"
canonical: "https://sciencetostartup.com/research/datasets/dataset-release.hh_rlhf.09be8c5/"
url: "https://sciencetostartup.com/research/datasets/dataset-release.hh_rlhf.09be8c5/"
last-updated: "2026-11-10"
---

# HH-RLHF pinned preference and red-team artifacts

Approved evidence



dataset-release.hh_rlhf.09be8c5

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Source-version metadata and scoped assertions; only the unchanged assertions with three separate passing AI reviews are approved.

**Review depth**

full source

**Disposition**

included

**artifact**

https://huggingface.co/datasets/Anthropic/hh-rlhf/resolve/09be8c5bbc57cb3887f3a9732ad6aa7ec602a1fa/README.md

**source_version**

09be8c5bbc57cb3887f3a9732ad6aa7ec602a1fa

## Approved findings

Approved evidence · As of 10 Nov 2026

[HH-RLHF pinned preference and red-team artifacts](https://sciencetostartup.com/research/datasets/dataset-release.hh_rlhf.09be8c5/) documents [HH-RLHF](https://sciencetostartup.com/research/datasets/dataset.hh_rlhf/).

Permanent record ID: [identity.claim.dataset.hh-rlhf](https://sciencetostartup.com/research/data/assertions/4/#assertion-identity.claim.dataset.hh-rlhf)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [Anthropic HH-RLHF dataset card](https://sciencetostartup.com/research/data/sources/1/#source-identity.source.dataset.hh-rlhf) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[7, 7\], \[9, 9\], \[12, 13\]\]; excerpt anchor line 7. raw response SHA-256 f75f40db0268656ba07736ec8e59a9720c1910ce554c85354cec74b1c8bda175.

  > # Dataset Card for HH-RLHF

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

Approved evidence · As of 10 Nov 2026

[HH-RLHF pinned preference and red-team artifacts](https://sciencetostartup.com/research/datasets/dataset-release.hh_rlhf.09be8c5/) · human annotation: Preference modeling artifacts contain chosen/rejected response pairs; helpfulness includes base, rejection-sampled and online tranches while harmlessness uses base-model data.

Permanent record ID: [next.claim.hh_rlhf.format](https://sciencetostartup.com/research/data/assertions/5/#assertion-next.claim.hh_rlhf.format)

- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.

Source records

- [Anthropic HH-RLHF dataset card](https://sciencetostartup.com/research/data/sources/2/#source-next.revised.source.card.hf.hh_rlhf.L22-26) Locator: Human preference data / format and tranches; raw UTF-8 LF lines 22-26 inclusive

  > "chosen" and one "rejected"

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

Approved evidence · As of 10 Nov 2026

[HH-RLHF pinned preference and red-team artifacts](https://sciencetostartup.com/research/datasets/dataset-release.hh_rlhf.09be8c5/) · access terms: Creator intends preference data for reward-model RLHF training and distinguishes red-team transcripts from preference-model and dialogue-agent fine-tuning data.

Permanent record ID: [next.claim.hh_rlhf.purpose](https://sciencetostartup.com/research/data/assertions/c/#assertion-next.claim.hh_rlhf.purpose)

- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.

Source records

- [Anthropic HH-RLHF dataset card](https://sciencetostartup.com/research/data/sources/b/#source-next.revised.source.card.hf.hh_rlhf.L13-14) Locator: Dataset Summary / intended purposes; raw UTF-8 LF lines 13-14 inclusive

  > subsequent RLHF training

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

Approved evidence · As of 10 Nov 2026

[HH-RLHF pinned preference and red-team artifacts](https://sciencetostartup.com/research/datasets/dataset-release.hh_rlhf.09be8c5/) · human annotation: The study did not select workers by direct label-agreement metrics and reports approximately 63% researcher-worker agreement retrospectively.

Permanent record ID: [next.claim.hh_rlhf.quality_limits](https://sciencetostartup.com/research/data/assertions/0/#assertion-next.claim.hh_rlhf.quality_limits)

- Historical study-specific measurement, not a general platform quality claim.
- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.

Source records

- [Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback, v1](https://sciencetostartup.com/research/data/sources/7/#source-next.revised.source.paper.html.2204.05862v1.L729-729) Locator: Section 2.1; paragraph S2.SS1.p2.2; raw HTML UTF-8 LF lines 729-729 inclusive

  > poor average agreement (about 63%)

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

Approved evidence · As of 10 Nov 2026

[HH-RLHF pinned preference and red-team artifacts](https://sciencetostartup.com/research/datasets/dataset-release.hh_rlhf.09be8c5/) · recruited: The study recruited US master-qualified MTurk workers and Upwork contractors, using writing spot-checks and lightweight vetting.

Permanent record ID: [next.claim.hh_rlhf.recruitment](https://sciencetostartup.com/research/data/assertions/6/#assertion-next.claim.hh_rlhf.recruitment)

- Platform recruitment is not a data-supply edge for a managed annotation vendor.
- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.

Source records

- [Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback, v1](https://sciencetostartup.com/research/data/sources/d/#source-next.revised.source.paper.html.2204.05862v1.L680-680) Locator: Section 2.1; paragraph S2.SS1.p1.2; raw HTML UTF-8 LF lines 680-680 inclusive

  > spot-checks of their writing
- [Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback, v1](https://sciencetostartup.com/research/data/sources/3/#source-next.revised.source.paper.html.2204.05862v1.L726-726) Locator: Section 2.1; paragraph S2.I2.i4.p1.1; raw HTML UTF-8 LF lines 726-726 inclusive

  > hired crowdworkers on Upwork
- [Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback, v1](https://sciencetostartup.com/research/data/sources/4/#source-next.revised.source.paper.html.2204.05862v1.L3760-3760) Locator: Appendix D.1; paragraph A4.SS1.p1.1; raw HTML UTF-8 LF lines 3760-3760 inclusive

  > US-based MTurk workers

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

## Connected evidence

- [Anthropic HH-RLHF dataset card](https://sciencetostartup.com/research/data/sources/1/#source-identity.source.dataset.hh-rlhf)
- [Anthropic HH-RLHF dataset card](https://sciencetostartup.com/research/data/sources/b/#source-next.revised.source.card.hf.hh_rlhf.L13-14)
- [Anthropic HH-RLHF dataset card](https://sciencetostartup.com/research/data/sources/2/#source-next.revised.source.card.hf.hh_rlhf.L22-26)
- [Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback, v1](https://sciencetostartup.com/research/data/sources/4/#source-next.revised.source.paper.html.2204.05862v1.L3760-3760)
- [Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback, v1](https://sciencetostartup.com/research/data/sources/d/#source-next.revised.source.paper.html.2204.05862v1.L680-680)
- [Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback, v1](https://sciencetostartup.com/research/data/sources/3/#source-next.revised.source.paper.html.2204.05862v1.L726-726)
- [Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback, v1](https://sciencetostartup.com/research/data/sources/7/#source-next.revised.source.paper.html.2204.05862v1.L729-729)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=dataset-release.hh_rlhf.09be8c5&edition=research-2026-11-12.1&record=%2Fresearch%2Fdatasets%2Fdataset-release.hh_rlhf.09be8c5%2F&title=HH-RLHF%20pinned%20preference%20and%20red-team%20artifacts#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20dataset-release.hh_rlhf.09be8c5%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fdatasets%2Fdataset-release.hh_rlhf.09be8c5%2F%20%C2%B7%20HH-RLHF%20pinned%20preference%20and%20red-team%20artifacts) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
