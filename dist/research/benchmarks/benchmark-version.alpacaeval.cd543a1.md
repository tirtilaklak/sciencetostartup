---
title: "AlpacaEval creator documentation at cd543a1"
description: "AlpacaEval creator documentation at cd543a1: The README declares Apache-2.0 for code and CC BY-NC 4.0 for data."
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark-version.alpacaeval.cd543a1/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark-version.alpacaeval.cd543a1/"
last-updated: "2026-11-11"
---

# AlpacaEval creator documentation at cd543a1

Approved evidence



benchmark-version.alpacaeval.cd543a1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Creator-maintained family/release documentation received separate AI source-content review of construction, label origin, format, evaluation conditions and stated access/license limitations. This is documentation review, not download or independent recount of corpus rows. The pinned release and parent family remain distinct; rights conflicts and version-specific unknowns are preserved in approved assertions.

**Review depth**

full source

**Disposition**

included

**artifact**

https://raw.githubusercontent.com/tatsu-lab/alpaca_eval/cd543a149df89434d8a54582c0151c0b945c3d20/README.md

**repository_commit**

cd543a149df89434d8a54582c0151c0b945c3d20

## Approved findings

Approved evidence · As of 10 Nov 2026

[AlpacaEval creator documentation at cd543a1](https://sciencetostartup.com/research/benchmarks/benchmark-version.alpacaeval.cd543a1/) · licenses: The README declares Apache-2.0 for code and CC BY-NC 4.0 for data.

Permanent record ID: [cohort2.dataset.claim.alpacaeval.component-license](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort2.dataset.claim.alpacaeval.component-license)

- The code/data declarations are separate; this is not an audit of every upstream output provider term.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [AlpacaEval README.md](https://sciencetostartup.com/research/data/sources/5/#source-cohort2.dataset.source.alpacaeval.L3-4) Locator: Code and Data License badges; raw UTF-8 LF lines 3-4 inclusive

  > Data License

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[AlpacaEval creator documentation at cd543a1](https://sciencetostartup.com/research/benchmarks/benchmark-version.alpacaeval.cd543a1/) · benchmark task: AlpacaEval 2.0 uses weighted_alpaca_eval_gpt4_turbo as annotator with gpt4_turbo reference outputs; the original uses alpaca_eval_gpt4 with text_davinci_003.

Permanent record ID: [cohort2.dataset.claim.alpacaeval.judge-version](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort2.dataset.claim.alpacaeval.judge-version)

- A win rate is conditional on annotator and reference outputs; generic model aliases do not establish served API revision identity.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [AlpacaEval README.md](https://sciencetostartup.com/research/data/sources/b/#source-cohort2.dataset.source.alpacaeval.L179-184) Locator: Models and leaderboards; raw UTF-8 LF lines 179-184 inclusive

  > weighted_alpaca_eval_gpt4_turbo

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[AlpacaEval creator documentation at cd543a1](https://sciencetostartup.com/research/benchmarks/benchmark-version.alpacaeval.cd543a1/) · benchmark task: Length-controlled win rates fit a preference model including output-length difference and average counterfactual preferences at zero length difference.

Permanent record ID: [cohort2.dataset.claim.alpacaeval.length-controlled](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort2.dataset.claim.alpacaeval.length-controlled)

- This is an adjusted metric distinct from raw win rates; no performance or human-correlation claim is imported.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [AlpacaEval README.md](https://sciencetostartup.com/research/data/sources/d/#source-cohort2.dataset.source.alpacaeval.L1246-1253) Locator: Length-Controlled Win Rates; raw UTF-8 LF lines 1246-1253 inclusive

  > length difference to 0

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[AlpacaEval creator documentation at cd543a1](https://sciencetostartup.com/research/benchmarks/benchmark-version.alpacaeval.cd543a1/) · documents: The creators caution that the instruction set may miss advanced usage, automatic evaluators can favor style over factuality, and AlpacaEval does not measure model harms.

Permanent record ID: [cohort2.dataset.claim.alpacaeval.limitations](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort2.dataset.claim.alpacaeval.limitations)

- These stated scope limitations prevent interpreting the benchmark as a model-release safety assessment.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [AlpacaEval README.md](https://sciencetostartup.com/research/data/sources/9/#source-cohort2.dataset.source.alpacaeval.L98-104) Locator: When not to use AlpacaEval; raw UTF-8 LF lines 98-104 inclusive

  > does not measure the risks

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/dataset_cohort2_adversarial:4cc88710-af1c-49ce-a54f-63fdd5af80ed
- Author: pass · 9 Nov 2026
  /root/dataset_cohort2_author:d496d233-40d4-45d8-bb20-0a45e80acd1a
- Source verifier: pass · 9 Nov 2026
  /root/dataset_cohort2_verifier:8b57e901-aacd-4238-9326-036934ce0ca8

Approved evidence · As of 10 Nov 2026

[AlpacaEval creator documentation at cd543a1](https://sciencetostartup.com/research/benchmarks/benchmark-version.alpacaeval.cd543a1/) documents [AlpacaEval](https://sciencetostartup.com/research/benchmarks/benchmark.alpacaeval/).

Permanent record ID: [identity.claim.benchmark.alpacaeval](https://sciencetostartup.com/research/data/assertions/f/#assertion-identity.claim.benchmark.alpacaeval)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [AlpacaEval README.md](https://sciencetostartup.com/research/data/sources/1/#source-identity.source.benchmark.alpacaeval) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[1, 1\], \[3, 5\], \[59, 59\], \[62, 63\]\]; excerpt anchor line 1. raw response SHA-256 27576663fb6f13adf5b3adea8d7840f47ffe366fca74177fe6aac92e8b6ff11c.

  > AlpacaEval

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

Approved evidence · As of 10 Nov 2026

[AlpacaEval creator documentation at cd543a1](https://sciencetostartup.com/research/benchmarks/benchmark-version.alpacaeval.cd543a1/) · human annotation: The release documents about 20K human preference annotations, including 2.5K cross-annotations from four annotators over roughly 650 examples.

Permanent record ID: [repair20261111.claim.current-reference134](https://sciencetostartup.com/research/data/assertions/3/#assertion-repair20261111.claim.current-reference134)

- Those human validation data are distinct from automatic model-versus-reference judgments.
- This assertion originated as an author proposal; separate review receipts determine its current status.

Source records

- [AlpacaEval README.md](https://sciencetostartup.com/research/data/sources/a/#source-repair20261111.source.current-reference134.1) Locator: raw_utf8_lf LF lines70-84 inclusive; manifestation SHA-256 27576663fb6f13adf5b3adea8d7840f47ffe366fca74177fe6aac92e8b6ff11c. Coordinates use exact LF splitting, no trimming; raw response SHA-256 27576663fb6f13adf5b3adea8d7840f47ffe366fca74177fe6aac92e8b6ff11c. Extraction recipe and complete support spans pinned in citation-repairs-finish-2026-11-11 manifestation sidecar.

  > 20K human preferences

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  /root/citation_repairs_blind_adversarial:blind-adversarial-2026-11-11-v1
- Author: pass · 11 Nov 2026
  /root/citation_repairs_finish_owner
- Source verifier: pass · 11 Nov 2026
  /root/citation_repairs_blind_verifier:citation-repairs-blind-verifier-2026-11-11

## Connected evidence

- [AlpacaEval README.md](https://sciencetostartup.com/research/data/sources/d/#source-cohort2.dataset.source.alpacaeval.L1246-1253)
- [AlpacaEval README.md](https://sciencetostartup.com/research/data/sources/b/#source-cohort2.dataset.source.alpacaeval.L179-184)
- [AlpacaEval README.md](https://sciencetostartup.com/research/data/sources/5/#source-cohort2.dataset.source.alpacaeval.L3-4)
- [AlpacaEval README.md](https://sciencetostartup.com/research/data/sources/9/#source-cohort2.dataset.source.alpacaeval.L98-104)
- [AlpacaEval README.md](https://sciencetostartup.com/research/data/sources/1/#source-identity.source.benchmark.alpacaeval)
- [AlpacaEval README.md](https://sciencetostartup.com/research/data/sources/a/#source-repair20261111.source.current-reference134.1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark-version.alpacaeval.cd543a1&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark-version.alpacaeval.cd543a1%2F&title=AlpacaEval%20creator%20documentation%20at%20cd543a1#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark-version.alpacaeval.cd543a1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark-version.alpacaeval.cd543a1%2F%20%C2%B7%20AlpacaEval%20creator%20documentation%20at%20cd543a1) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
