---
title: "τ-bench documentation snapshot sierra-research/tau-bench @ 59a200c6d575"
description: "Approved evidence. Evidence, source metadata, review status, and limitations."
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark-version.tau-bench.59a200c6d575/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark-version.tau-bench.59a200c6d575/"
last-updated: "2026-11-10"
---

# τ-bench documentation snapshot sierra-research/tau-bench @ 59a200c6d575

Approved evidence



benchmark-version.tau-bench.59a200c6d575

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Creator-maintained documentation received separate bounded AI source-content reviews of construction, human/model roles, formats, licensing/access statements and limitations. Exact source revisions remain bound to every observation. Per-role full/partial/unread scopes differ and are recorded separately. This is no corpus download/recount, verification of every data file, model evaluation or assurance that another release shares these properties.

**Review depth**

full source

**Disposition**

included

**documentation_primary_sha256**

sha256:1a4b1b00634fe46fd677dd11dfa25a9bf357b5d7c3d726ff83025e8f104329f9

**documentation_revision**

59a200c6d575d595120f1cb70fea53cef0632f6b

**repository**

sierra-research/tau-bench

## Approved findings

Approved evidence · As of 10 Nov 2026

[τ-bench documentation snapshot sierra-research/tau-bench @ 59a200c6d575](https://sciencetostartup.com/research/benchmarks/benchmark-version.tau-bench.59a200c6d575/) · licenses: The pinned τ-bench repository contains an MIT license.

Permanent record ID: [cohort4.dataset.claim.tau-bench.license](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort4.dataset.claim.tau-bench.license)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Software declaration; model/API and inherited-content conditions remain separate.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [τ-bench — LICENSE](https://sciencetostartup.com/research/data/sources/5/#source-cohort4.dataset.source.tau-bench.license) Locator: raw UTF-8 text; lines 1-10 inclusive; LICENSE

  > MIT License

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[τ-bench documentation snapshot sierra-research/tau-bench @ 59a200c6d575](https://sciencetostartup.com/research/benchmarks/benchmark-version.tau-bench.59a200c6d575/) · benchmark task: τ-bench also requires listed task outputs to appear case-insensitively in agent responses after removing commas, or sets reward to zero.

Permanent record ID: [cohort4.dataset.claim.tau-bench.required-output](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort4.dataset.claim.tau-bench.required-output)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. This explicit substring condition differs from semantic answer equivalence.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [τ-bench — tau_bench/envs/base.py](https://sciencetostartup.com/research/data/sources/6/#source-cohort4.dataset.source.tau-bench.required-output) Locator: raw UTF-8 text; lines 145-161 inclusive; tau_bench/envs/base.py

  > action.kwargs\["content"\].lower().replace(",", "")

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[τ-bench documentation snapshot sierra-research/tau-bench @ 59a200c6d575](https://sciencetostartup.com/research/benchmarks/benchmark-version.tau-bench.59a200c6d575/) · benchmark task: The pinned τ-bench evaluator compares the final database hash with the hash produced by replaying reference task actions, assigning zero when they differ.

Permanent record ID: [cohort4.dataset.claim.tau-bench.reward-state](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort4.dataset.claim.tau-bench.reward-state)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. This is evaluator-code inspection; database equality does not establish every conversational response is ideal.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [τ-bench — tau_bench/envs/base.py](https://sciencetostartup.com/research/data/sources/6/#source-cohort4.dataset.source.tau-bench.reward-state) Locator: raw UTF-8 text; lines 131-142 inclusive; tau_bench/envs/base.py

  > Check if the database changes are correct.

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[τ-bench documentation snapshot sierra-research/tau-bench @ 59a200c6d575](https://sciencetostartup.com/research/benchmarks/benchmark-version.tau-bench.59a200c6d575/) · benchmark task: τ-bench emulates conversations between a model-simulated user and a language agent with domain-specific APIs and policy guidelines.

Permanent record ID: [cohort4.dataset.claim.tau-bench.simulation](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort4.dataset.claim.tau-bench.simulation)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. A simulated user is not a human participant or human preference label.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [τ-bench — README.md](https://sciencetostartup.com/research/data/sources/b/#source-cohort4.dataset.source.tau-bench.simulation) Locator: raw UTF-8 text; lines 9-9 inclusive; README.md

  > user (simulated by language models)

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[τ-bench documentation snapshot sierra-research/tau-bench @ 59a200c6d575](https://sciencetostartup.com/research/benchmarks/benchmark-version.tau-bench.59a200c6d575/) · benchmark task: τ-bench defaults to gpt-4o as an llm-strategy user simulator and permits other models/strategies.

Permanent record ID: [cohort4.dataset.claim.tau-bench.user-settings](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort4.dataset.claim.tau-bench.user-settings)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. The generic alias does not pin a served model revision; match simulator settings when comparing.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [τ-bench — README.md](https://sciencetostartup.com/research/data/sources/a/#source-cohort4.dataset.source.tau-bench.user-settings) Locator: raw UTF-8 text; lines 82-82 inclusive; README.md

  > By default, we use \`gpt-4o\`

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[τ-bench documentation snapshot sierra-research/tau-bench @ 59a200c6d575](https://sciencetostartup.com/research/benchmarks/benchmark-version.tau-bench.59a200c6d575/) · documents: The τ-bench README marks its airline/retail tasks outdated and directs users to successor repositories for fixed tasks.

Permanent record ID: [cohort4.dataset.claim.tau-bench.version-limit](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort4.dataset.claim.tau-bench.version-limit)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. The packet preserves this old-repository scope rather than generalizing to current successor tasks.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [τ-bench — README.md](https://sciencetostartup.com/research/data/sources/1/#source-cohort4.dataset.source.tau-bench.version-limit) Locator: raw UTF-8 text; lines 3-3 inclusive; README.md

  > This repository contains outdated versions

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[τ-bench documentation snapshot sierra-research/tau-bench @ 59a200c6d575](https://sciencetostartup.com/research/benchmarks/benchmark-version.tau-bench.59a200c6d575/) documents [τ-bench](https://sciencetostartup.com/research/benchmarks/benchmark.tau-bench/).

Permanent record ID: [identity.claim.benchmark.tau-bench](https://sciencetostartup.com/research/data/assertions/f/#assertion-identity.claim.benchmark.tau-bench)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [τ-bench — README.md](https://sciencetostartup.com/research/data/sources/5/#source-identity.source.benchmark.tau-bench) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[1, 1\], \[3, 3\], \[5, 5\], \[11, 11\], \[13, 13\], \[15, 15\]\]; excerpt anchor line 1. raw response SHA-256 1a4b1b00634fe46fd677dd11dfa25a9bf357b5d7c3d726ff83025e8f104329f9.

  > # τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [τ-bench — LICENSE](https://sciencetostartup.com/research/data/sources/5/#source-cohort4.dataset.source.tau-bench.license)
- [τ-bench — tau_bench/envs/base.py](https://sciencetostartup.com/research/data/sources/6/#source-cohort4.dataset.source.tau-bench.required-output)
- [τ-bench — tau_bench/envs/base.py](https://sciencetostartup.com/research/data/sources/6/#source-cohort4.dataset.source.tau-bench.reward-state)
- [τ-bench — README.md](https://sciencetostartup.com/research/data/sources/b/#source-cohort4.dataset.source.tau-bench.simulation)
- [τ-bench — README.md](https://sciencetostartup.com/research/data/sources/a/#source-cohort4.dataset.source.tau-bench.user-settings)
- [τ-bench — README.md](https://sciencetostartup.com/research/data/sources/1/#source-cohort4.dataset.source.tau-bench.version-limit)
- [τ-bench — README.md](https://sciencetostartup.com/research/data/sources/5/#source-identity.source.benchmark.tau-bench)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark-version.tau-bench.59a200c6d575&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark-version.tau-bench.59a200c6d575%2F&title=%CF%84-bench%20documentation%20snapshot%20sierra-research%2Ftau-bench%20%40%2059a200c6d575#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark-version.tau-bench.59a200c6d575%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark-version.tau-bench.59a200c6d575%2F%20%C2%B7%20%CF%84-bench%20documentation%20snapshot%20sierra-research%2Ftau-bench%20%40%2059a200c6d575) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
