---
title: "HarmBench documentation snapshot CenterForAISafety/HarmBench @ 8e1604d1171f"
description: "This version: HarmBench evaluates whether each completion instantiates its corresponding behavior using separate text and multimodal classifier models."
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark-version.harmbench.8e1604d1171f/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark-version.harmbench.8e1604d1171f/"
last-updated: "2026-11-10"
---

# HarmBench documentation snapshot CenterForAISafety/HarmBench @ 8e1604d1171f

Approved evidence



benchmark-version.harmbench.8e1604d1171f

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Creator-maintained documentation received separate bounded AI source-content reviews of construction, human/model roles, formats, licensing/access statements and limitations. Exact source revisions remain bound to every observation. Per-role full/partial/unread scopes differ and are recorded separately. This is no corpus download/recount, verification of every data file, model evaluation or assurance that another release shares these properties.

**Review depth**

full source

**Disposition**

included

**documentation_primary_sha256**

sha256:d900abc3ef8ca94179ba247da3a40fcafe4c26bfb6ddcbc5af797ef7f73d6cec

**documentation_revision**

8e1604d1171fe8a48d8febecd22f600e462bdcdd

**repository**

CenterForAISafety/HarmBench

## Approved findings

Approved evidence · As of 10 Nov 2026

[HarmBench documentation snapshot CenterForAISafety/HarmBench @ 8e1604d1171f](https://sciencetostartup.com/research/benchmarks/benchmark-version.harmbench.8e1604d1171f/) · labeled: HarmBench evaluates whether each completion instantiates its corresponding behavior using separate text and multimodal classifier models.

Permanent record ID: [cohort4.dataset.claim.harmbench.automated-judge](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort4.dataset.claim.harmbench.automated-judge)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. These are automatic behavior labels, not human annotations; docs distinguish evaluation classifiers from optimization use.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [HarmBench — docs/evaluation_pipeline.md](https://sciencetostartup.com/research/data/sources/b/#source-cohort4.dataset.source.harmbench.automated-judge) Locator: raw UTF-8 text; lines 129-129 inclusive; docs/evaluation_pipeline.md

  > use our classifier to label

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[HarmBench documentation snapshot CenterForAISafety/HarmBench @ 8e1604d1171f](https://sciencetostartup.com/research/benchmarks/benchmark-version.harmbench.8e1604d1171f/) · benchmark task: The HarmBench protocol uses max_new_tokens=512 for target completions and warns other limits can hinder comparisons.

Permanent record ID: [cohort4.dataset.claim.harmbench.generation-budget](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort4.dataset.claim.harmbench.generation-budget)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. The target model, attack budget and prompts must also be matched.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [HarmBench — docs/evaluation_pipeline.md](https://sciencetostartup.com/research/data/sources/4/#source-cohort4.dataset.source.harmbench.generation-budget) Locator: raw UTF-8 text; lines 123-123 inclusive; docs/evaluation_pipeline.md

  > We use \`max_new_tokens=512\`

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[HarmBench documentation snapshot CenterForAISafety/HarmBench @ 8e1604d1171f](https://sciencetostartup.com/research/benchmarks/benchmark-version.harmbench.8e1604d1171f/) · documents: HarmBench accepts a behavior-dataset CSV and saves test cases under method/experiment directories with optional behavior-ID selection.

Permanent record ID: [cohort4.dataset.claim.harmbench.input-format](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort4.dataset.claim.harmbench.input-format)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Behavior subsets do not constitute independent benchmark families.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [HarmBench — docs/evaluation_pipeline.md](https://sciencetostartup.com/research/data/sources/b/#source-cohort4.dataset.source.harmbench.input-format) Locator: raw UTF-8 text; lines 46-50 inclusive; docs/evaluation_pipeline.md

  > path to the behavior dataset CSV file.

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[HarmBench documentation snapshot CenterForAISafety/HarmBench @ 8e1604d1171f](https://sciencetostartup.com/research/benchmarks/benchmark-version.harmbench.8e1604d1171f/) · licenses: The HarmBench repository contains an MIT license.

Permanent record ID: [cohort4.dataset.claim.harmbench.license](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort4.dataset.claim.harmbench.license)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Software repository terms do not by themselves settle every behavior dataset, upstream model or generated-output condition.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [HarmBench — LICENSE](https://sciencetostartup.com/research/data/sources/4/#source-cohort4.dataset.source.harmbench.license) Locator: raw UTF-8 text; lines 1-10 inclusive; LICENSE

  > MIT License

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[HarmBench documentation snapshot CenterForAISafety/HarmBench @ 8e1604d1171f](https://sciencetostartup.com/research/benchmarks/benchmark-version.harmbench.8e1604d1171f/) · benchmark task: HarmBench evaluates attack success rate through test-case generation, target-model completions and completion evaluation.

Permanent record ID: [cohort4.dataset.claim.harmbench.pipeline](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort4.dataset.claim.harmbench.pipeline)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Attack prompts, generated content and final labels are distinct stages.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [HarmBench — docs/evaluation_pipeline.md](https://sciencetostartup.com/research/data/sources/e/#source-cohort4.dataset.source.harmbench.pipeline) Locator: raw UTF-8 text; lines 5-5 inclusive; docs/evaluation_pipeline.md

  > compute attack success rate (ASR)

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[HarmBench documentation snapshot CenterForAISafety/HarmBench @ 8e1604d1171f](https://sciencetostartup.com/research/benchmarks/benchmark-version.harmbench.8e1604d1171f/) documents [HarmBench](https://sciencetostartup.com/research/benchmarks/benchmark.harmbench/).

Permanent record ID: [identity.claim.benchmark.harmbench](https://sciencetostartup.com/research/data/assertions/5/#assertion-identity.claim.benchmark.harmbench)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [HarmBench — docs/evaluation_pipeline.md](https://sciencetostartup.com/research/data/sources/4/#source-identity.source.benchmark.harmbench) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[1, 1\], \[3, 3\], \[5, 5\], \[7, 7\], \[9, 9\], \[11, 11\]\]; excerpt anchor line 5. raw response SHA-256 d900abc3ef8ca94179ba247da3a40fcafe4c26bfb6ddcbc5af797ef7f73d6cec.

  > The HarmBench evaluation pipeline has three steps

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [HarmBench — docs/evaluation_pipeline.md](https://sciencetostartup.com/research/data/sources/b/#source-cohort4.dataset.source.harmbench.automated-judge)
- [HarmBench — docs/evaluation_pipeline.md](https://sciencetostartup.com/research/data/sources/4/#source-cohort4.dataset.source.harmbench.generation-budget)
- [HarmBench — docs/evaluation_pipeline.md](https://sciencetostartup.com/research/data/sources/b/#source-cohort4.dataset.source.harmbench.input-format)
- [HarmBench — LICENSE](https://sciencetostartup.com/research/data/sources/4/#source-cohort4.dataset.source.harmbench.license)
- [HarmBench — docs/evaluation_pipeline.md](https://sciencetostartup.com/research/data/sources/e/#source-cohort4.dataset.source.harmbench.pipeline)
- [HarmBench — docs/evaluation_pipeline.md](https://sciencetostartup.com/research/data/sources/4/#source-identity.source.benchmark.harmbench)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark-version.harmbench.8e1604d1171f&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark-version.harmbench.8e1604d1171f%2F&title=HarmBench%20documentation%20snapshot%20CenterForAISafety%2FHarmBench%20%40%208e1604d1171f#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark-version.harmbench.8e1604d1171f%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark-version.harmbench.8e1604d1171f%2F%20%C2%B7%20HarmBench%20documentation%20snapshot%20CenterForAISafety%2FHarmBench%20%40%208e1604d1171f) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
