---
title: "RewardBench (additional family)"
description: "RewardBench (additional family): RewardBench declares ODC-BY aggregation while requiring users to follow the licenses of its components, including listed…"
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark.rewardbench/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark.rewardbench/"
last-updated: "2026-11-10"
---

# RewardBench (additional family)

Approved evidence



benchmark.rewardbench

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Creator-maintained family documentation and its pinned release/study distinctions received separate full-source AI reviews. Approved child-release assertions retain their exact version scope; unknowns and quarantines are not generalized to the family.

**Review depth**

full source

**Disposition**

included

**primary_source**

https://huggingface.co/datasets/allenai/reward-bench/resolve/168d848cdbbea9764fae4a544dc9ca1e6cca4931/README.md

## Approved findings

Approved evidence · As of 10 Nov 2026

[RewardBench 1 filtered/raw datasets](https://sciencetostartup.com/research/benchmarks/benchmark-version.rewardbench.168d848/) documents [RewardBench (additional family)](https://sciencetostartup.com/research/benchmarks/benchmark.rewardbench/).

Permanent record ID: [identity.claim.benchmark.rewardbench](https://sciencetostartup.com/research/data/assertions/2/#assertion-identity.claim.benchmark.rewardbench)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [RewardBench 1 evaluation dataset card](https://sciencetostartup.com/research/data/sources/9/#source-identity.source.benchmark.rewardbench) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[48, 48\], \[50, 52\], \[69, 69\], \[71, 73\]\]; excerpt anchor line 48. raw response SHA-256 819086ae803ffe3d3126eb2c188b8c67e2a0acb91b67096727f59f5aff423256.

  > # Reward Bench Evaluation Dataset Card

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

Approved evidence · As of 10 Nov 2026

[RewardBench 1 filtered/raw datasets](https://sciencetostartup.com/research/benchmarks/benchmark-version.rewardbench.168d848/) · access terms: RewardBench declares ODC-BY aggregation while requiring users to follow the licenses of its components, including listed noncommercial sources.

Permanent record ID: [next.claim.rewardbench.terms](https://sciencetostartup.com/research/data/assertions/d/#assertion-next.claim.rewardbench.terms)

- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.

Source records

- [RewardBench 1 evaluation dataset card](https://sciencetostartup.com/research/data/sources/9/#source-next.revised.source.card.hf.rewardbench.L162-175) Locator: License information and component-license table; raw UTF-8 LF lines 162-175 inclusive

  > licenses of the subsequent parts

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

Approved evidence · As of 10 Nov 2026

[RewardBench 1 filtered/raw datasets](https://sciencetostartup.com/research/benchmarks/benchmark-version.rewardbench.168d848/) · benchmark task: V1 succeeds when a chosen response receives a higher score than its rejected alternative; section aggregation weights prompts and balances math against code.

Permanent record ID: [next.claim.rewardbench.v1.scoring](https://sciencetostartup.com/research/data/assertions/7/#assertion-next.claim.rewardbench.v1.scoring)

- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.

Source records

- [RewardBench 1 evaluation dataset card](https://sciencetostartup.com/research/data/sources/4/#source-next.revised.source.card.hf.rewardbench.L58-67) Locator: Scoring, section weighting and math/code balance; raw UTF-8 LF lines 58-67 inclusive

  > weighed equally

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

Approved evidence · As of 10 Nov 2026

[RewardBench 2](https://sciencetostartup.com/research/benchmarks/benchmark-version.rewardbench2.7ff0885/) · benchmark task: V2 averages six categories; five compare one chosen response against three rejected responses while Ties uses a distinct correctness-and-margin metric.

Permanent record ID: [next.claim.rewardbench.v2.scoring](https://sciencetostartup.com/research/data/assertions/c/#assertion-next.claim.rewardbench.v2.scoring)

- Not comparable to v1 pairwise scores without a matched protocol.
- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.

Source records

- [RewardBench 2 evaluation dataset card](https://sciencetostartup.com/research/data/sources/2/#source-next.revised.source.card.hf.rewardbench2.L69-79) Locator: Six categories and full best-of-four / Ties scoring; raw UTF-8 LF lines 69-79 inclusive

  > these six subsets

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

## Connected evidence

- [RewardBench 1 evaluation dataset card](https://sciencetostartup.com/research/data/sources/9/#source-identity.source.benchmark.rewardbench)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark.rewardbench&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark.rewardbench%2F&title=RewardBench%20%28additional%20family%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark.rewardbench%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark.rewardbench%2F%20%C2%B7%20RewardBench%20%28additional%20family%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Modality**

text
