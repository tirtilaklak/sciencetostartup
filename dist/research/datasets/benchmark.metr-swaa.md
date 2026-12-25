---
title: "SWAA task collection"
description: "SWAA task collection: Software Atomic Actions (SWAA) consists of 66 short tasks representing software-engineering actions under one minute…"
canonical: "https://sciencetostartup.com/research/datasets/benchmark.metr-swaa/"
url: "https://sciencetostartup.com/research/datasets/benchmark.metr-swaa/"
last-updated: "2026-11-12"
---

# SWAA task collection

Approved evidence



benchmark.metr-swaa

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

The primary Time Horizon paper explicitly constructs a named 66-task SWAA collection with its own development, filtering and human reference procedures. Independent identity review supports a named task-collection boundary while withholding stronger standalone benchmark typing. The retained inventory identifier keeps its historical benchmark prefix; the semantic entity kind is dataset_family. SWAA is an input component of the composite Time Horizon protocol, not an independently operated benchmark established here. Preliminary tasks, five internal groups and prompt-development tasks are not separate families. No inspected full payload or release-rights clearance is asserted. Actual author, separate source-verifier and adversarial source-content review records bind every approved claim at its exact scientific digest. This metadata classification does not freeze core eligibility.

**Review depth**

full source

**Disposition**

included

## Approved findings

Approved evidence · As of 12 Nov 2026

[SWAA task collection](https://sciencetostartup.com/research/datasets/benchmark.metr-swaa/) · benchmark task: Software Atomic Actions (SWAA) consists of 66 short tasks representing software-engineering actions under one minute, using multiple-choice decisions and fill-in-the-blank completion questions.

Permanent record ID: [candidate.next8.metr.swaa.atomic-task-content.v1](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.swaa.atomic-task-content.v1)

- Its five internal groups cover file selection, alert triage, request routing, code completion and simple arithmetic; these groups are components of SWAA.
- The benchmark is intended to extend measurement below the roughly one-minute lower end of HCAST tasks.

Source records

- [Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/data/sources/8/#source-next8.source.metr.family.swaa-creation.v1) Locator: Pinned arxiv:2503.14499v4; complete 1-based Python str.splitlines LF845–892, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > B.1.3 Software atomic actions (SWAA) suite HCAST is designed to be a diverse set of

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  d9e9e978-7145-4ab7-9cc7-5f523922d22f
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_metr_family_actual_20261112T032758531313Z_c4f257b4

Approved evidence · As of 12 Nov 2026

[SWAA task collection](https://sciencetostartup.com/research/datasets/benchmark.metr-swaa/) · filtered: SWAA’s authors wrote an initial 71 tasks without seeing AI attempts or running models on the developing tasks, then retained 66 after excluding tasks that more than one human baseliner failed.

Permanent record ID: [candidate.next8.metr.swaa.blind-task-development-and-filter.v1](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.metr.swaa.blind-task-development-and-filter.v1)

- Development of the few-shot evaluation prompt used a separate development task suite.
- The stated blinding concerns task development relative to model performance; human baseline failures still affected final task selection.

Source records

- [Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/data/sources/8/#source-next8.source.metr.family.swaa-creation.v1) Locator: Pinned arxiv:2503.14499v4; complete 1-based Python str.splitlines LF845–892, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > B.1.3 Software atomic actions (SWAA) suite HCAST is designed to be a diverse set of

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  d9e9e978-7145-4ab7-9cc7-5f523922d22f
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_metr_family_actual_20261112T032758531313Z_c4f257b4

Approved evidence · As of 12 Nov 2026

[SWAA task collection](https://sciencetostartup.com/research/datasets/benchmark.metr-swaa/) · human annotation: SWAA human baselines were collected from internal employees with relevant expertise using a custom web application, with four baselines per decision task and three per fill-in-the-blank task.

Permanent record ID: [candidate.next8.metr.swaa.internal-human-reference-protocol.v1](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.swaa.internal-human-reference-protocol.v1)

- Timing begins after general instructions and ends when a response is chosen, including reading the question and choosing an answer while excluding context acquisition.
- Decision tasks permit one selection; fill-in-the-blank tasks permit repeated attempts until correct or skipped.

Source records

- [Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.metr.family.swaa-human-reference.v1) Locator: Pinned arxiv:2503.14499v4; complete 1-based Python str.splitlines LF969–983, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > C.1.3 SWAA baselines Unlike HCAST and RE-Bench, which were baselined by external contractors, SWAA is

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  d9e9e978-7145-4ab7-9cc7-5f523922d22f
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_metr_family_actual_20261112T032758531313Z_c4f257b4

Approved evidence · As of 12 Nov 2026

[SWAA task collection](https://sciencetostartup.com/research/datasets/benchmark.metr-swaa/) · documents: The time-horizon paper credits Thomas Kwa with leading SWAA task development and Amy Deng with creating most SWAA tasks and collecting their human baselines and AI agent results.

Permanent record ID: [candidate.next8.metr.swaa.named-data-production-roles.v1](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.swaa.named-data-production-roles.v1)

- The same contribution statement credits Amy Deng with investigating agent and task failures; these are reported research-production roles, not evidence of a separate commercial data supplier.

Source records

- [Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.metr.family.swaa-contributions.v1) Locator: Pinned arxiv:2503.14499v4; complete 1-based Python str.splitlines LF2091–2100, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > J Author contributions Acknowledgments and Disclosure of Funding Thomas Kwa led the development of SWAA

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  d9e9e978-7145-4ab7-9cc7-5f523922d22f
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_metr_family_actual_20261112T032758531313Z_c4f257b4

## Connected evidence

- [Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.metr.family.swaa-contributions.v1)
- [Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/data/sources/8/#source-next8.source.metr.family.swaa-creation.v1)
- [Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.metr.family.swaa-human-reference.v1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark.metr-swaa&edition=research-2026-11-12.1&record=%2Fresearch%2Fdatasets%2Fbenchmark.metr-swaa%2F&title=SWAA%20task%20collection#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark.metr-swaa%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fdatasets%2Fbenchmark.metr-swaa%2F%20%C2%B7%20SWAA%20task%20collection) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
