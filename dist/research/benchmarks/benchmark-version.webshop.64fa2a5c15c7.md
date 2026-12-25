---
title: "WebShop documentation snapshot princeton-nlp/WebShop @ 64fa2a5c15c7"
description: "This version: WebShop defaults to loading 1,000 products for preview and documents changing paths to load all products."
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark-version.webshop.64fa2a5c15c7/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark-version.webshop.64fa2a5c15c7/"
last-updated: "2026-11-10"
---

# WebShop documentation snapshot princeton-nlp/WebShop @ 64fa2a5c15c7

Approved evidence



benchmark-version.webshop.64fa2a5c15c7

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Creator-maintained documentation received separate bounded AI source-content reviews of construction, human/model roles, formats, licensing/access statements and limitations. Exact source revisions remain bound to every observation. Per-role full/partial/unread scopes differ and are recorded separately. This is no corpus download/recount, verification of every data file, model evaluation or assurance that another release shares these properties.

**Review depth**

full source

**Disposition**

included

**documentation_primary_sha256**

sha256:79b7a90a1413a52deb53142b5bbd81ecf40f61743bd4601c2835e91375898ec0

**documentation_revision**

64fa2a5c15c7daa698b9ac93f5bb5437b634c9bd

**repository**

princeton-nlp/WebShop

## Approved findings

Approved evidence · As of 10 Nov 2026

[WebShop documentation snapshot princeton-nlp/WebShop @ 64fa2a5c15c7](https://sciencetostartup.com/research/benchmarks/benchmark-version.webshop.64fa2a5c15c7/) · benchmark task: WebShop defaults to loading 1,000 products for preview and documents changing paths to load all products.

Permanent record ID: [cohort4.dataset.claim.webshop.catalog-condition](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort4.dataset.claim.webshop.catalog-condition)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Preview conditions cannot be silently compared with the full catalog.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [WebShop — README.md](https://sciencetostartup.com/research/data/sources/a/#source-cohort4.dataset.source.webshop.catalog-condition) Locator: raw UTF-8 text; lines 66-72 inclusive; README.md

  > only loads 1,000 products

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[WebShop documentation snapshot princeton-nlp/WebShop @ 64fa2a5c15c7](https://sciencetostartup.com/research/benchmarks/benchmark-version.webshop.64fa2a5c15c7/) · dataset size: WebShop reports 1.18 million real-world products and 12,087 crowdsourced text instructions in a simulated e-commerce task.

Permanent record ID: [cohort4.dataset.claim.webshop.construction-count](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort4.dataset.claim.webshop.construction-count)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Creator counts for catalog items and instructions are distinct units; neither was recounted.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [WebShop — README.md](https://sciencetostartup.com/research/data/sources/5/#source-cohort4.dataset.source.webshop.construction-count) Locator: raw UTF-8 text; lines 37-37 inclusive; README.md

  > 12,087 crowd-sourced text instructions

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[WebShop documentation snapshot princeton-nlp/WebShop @ 64fa2a5c15c7](https://sciencetostartup.com/research/benchmarks/benchmark-version.webshop.64fa2a5c15c7/) · human annotation: WebShop setup downloads 50 randomly chosen MTurk-worker trajectories, and session logs store one instruction/web session with search/click steps.

Permanent record ID: [cohort4.dataset.claim.webshop.human-trajectories](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort4.dataset.claim.webshop.human-trajectories)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. The 50 are setup examples, not a count of all collected human demonstrations.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [WebShop — README.md](https://sciencetostartup.com/research/data/sources/3/#source-cohort4.dataset.source.webshop.human-trajectories.locator-expanded) Locator: raw UTF-8 text; lines 63-87 inclusive; README.md

  > 50 randomly chosen trajectories generated by MTurk workers

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:revision002:6ac389de-4ded-43dd-9dcb-06725b0195f9
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:revision002:7bb3103f-caa0-4736-8de5-feeafd03b7a3

Approved evidence · As of 10 Nov 2026

[WebShop documentation snapshot princeton-nlp/WebShop @ 64fa2a5c15c7](https://sciencetostartup.com/research/benchmarks/benchmark-version.webshop.64fa2a5c15c7/) · benchmark task: WebShop supports HTML and simple observation modes; simple removes extraneous metadata to ease training/evaluation.

Permanent record ID: [cohort4.dataset.claim.webshop.observations](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort4.dataset.claim.webshop.observations)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Observation choice changes available information and must be matched.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [WebShop — README.md](https://sciencetostartup.com/research/data/sources/d/#source-cohort4.dataset.source.webshop.observations) Locator: raw UTF-8 text; lines 79-79 inclusive; README.md

  > different observation space

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[WebShop documentation snapshot princeton-nlp/WebShop @ 64fa2a5c15c7](https://sciencetostartup.com/research/benchmarks/benchmark-version.webshop.64fa2a5c15c7/) documents [WebShop](https://sciencetostartup.com/research/benchmarks/benchmark.webshop/).

Permanent record ID: [identity.claim.benchmark.webshop](https://sciencetostartup.com/research/data/assertions/7/#assertion-identity.claim.benchmark.webshop)

- The existing manifestation is linked only as documentation of the named dataset or benchmark family. The source pin identifies the inspected README, card, or paper description; underlying corpus files, row counts and corpus-byte release identity were not inspected or established.

Source records

- [WebShop — README.md](https://sciencetostartup.com/research/data/sources/2/#source-identity.source.benchmark.webshop) Locator: Pinned documentation body; UTF-8 text identity contexts lines \[\[1, 1\], \[3, 5\], \[30, 34\]\]; excerpt anchor line 1. raw response SHA-256 79b7a90a1413a52deb53142b5bbd81ecf40f61743bd4601c2835e91375898ec0.

  > # 🛒 WebShop

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

Approved evidence · As of 10 Nov 2026

[WebShop documentation snapshot princeton-nlp/WebShop @ 64fa2a5c15c7](https://sciencetostartup.com/research/benchmarks/benchmark-version.webshop.64fa2a5c15c7/) · licenses: The WebShop LICENSE.md is MIT for software and associated documentation.

Permanent record ID: [repair.binding.v1.cohort4.dataset.claim.webshop.license](https://sciencetostartup.com/research/data/assertions/a/#assertion-repair.binding.v1.cohort4.dataset.claim.webshop.license)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. The README badge points to Princeton policy, while the actual license file says MIT; product/catalog content rights are not established.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [WebShop — LICENSE.md](https://sciencetostartup.com/research/data/sources/b/#source-repair.binding.v1.reference.882d159793300a8f5982.1) Locator: webshop.LICENSE.md UTF-8 lines 1-21 (1-based, inclusive). Pinned version 64fa2a5c15c7daa698b9ac93f5bb5437b634c9bd; response SHA-256 8872dbf8660b00890b5e07ce1ea1f7a44fa7ae4e1857da56caba172b51dab3cb. Binding clarification v1 authored 2026-11-10T15:18:08.038273Z; no new retrieval.

  > this software and associated documentation files
- [WebShop — README.md](https://sciencetostartup.com/research/data/sources/4/#source-repair.binding.v1.reference.882d159793300a8f5982.2) Locator: webshop.README.md UTF-8 lines 1-5 (1-based, inclusive). Pinned version 64fa2a5c15c7daa698b9ac93f5bb5437b634c9bd; response SHA-256 79b7a90a1413a52deb53142b5bbd81ecf40f61743bd4601c2835e91375898ec0. Binding clarification v1 authored 2026-11-10T15:18:08.038273Z; no new retrieval.

  > https://copyright.princeton.edu/policy

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  reference-binding-repair-independent-adversarial-v1-2026-11-10
- Author: pass · 10 Nov 2026
  reference-binding-repair-author-v1-2026-11-10
- Source verifier: pass · 10 Nov 2026
  reference-binding-repair-independent-source-verifier-v1-2026-11-10

## Connected evidence

- [WebShop — README.md](https://sciencetostartup.com/research/data/sources/a/#source-cohort4.dataset.source.webshop.catalog-condition)
- [WebShop — README.md](https://sciencetostartup.com/research/data/sources/5/#source-cohort4.dataset.source.webshop.construction-count)
- [WebShop — README.md](https://sciencetostartup.com/research/data/sources/3/#source-cohort4.dataset.source.webshop.human-trajectories.locator-expanded)
- [WebShop — README.md](https://sciencetostartup.com/research/data/sources/d/#source-cohort4.dataset.source.webshop.observations)
- [WebShop — README.md](https://sciencetostartup.com/research/data/sources/2/#source-identity.source.benchmark.webshop)
- [WebShop — LICENSE.md](https://sciencetostartup.com/research/data/sources/b/#source-repair.binding.v1.reference.882d159793300a8f5982.1)
- [WebShop — README.md](https://sciencetostartup.com/research/data/sources/4/#source-repair.binding.v1.reference.882d159793300a8f5982.2)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark-version.webshop.64fa2a5c15c7&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark-version.webshop.64fa2a5c15c7%2F&title=WebShop%20documentation%20snapshot%20princeton-nlp%2FWebShop%20%40%2064fa2a5c15c7#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark-version.webshop.64fa2a5c15c7%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark-version.webshop.64fa2a5c15c7%2F%20%C2%B7%20WebShop%20documentation%20snapshot%20princeton-nlp%2FWebShop%20%40%2064fa2a5c15c7) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
