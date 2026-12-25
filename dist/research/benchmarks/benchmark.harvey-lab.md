---
title: "harvey-lab"
description: "harvey-lab: The pinned Harvey evaluation document scopes each rubric criterion to its declared output files and asks an LLM to judge semantic…"
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark.harvey-lab/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark.harvey-lab/"
last-updated: "2026-11-12"
---

# harvey-lab

Approved evidence



benchmark.harvey-lab

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Included after actual author, separate source-verifier and adversarial AI source-content reviews of exact approved bindings. Scope means the complete relevant available source documentation/methods actually recorded, with explicit bounded/unread pages, version differences and unknown rights, payload, construction or operations retained. No experiment, settled upstream rights, or human peer review is implied.

**Review depth**

full source

**Disposition**

included

## Approved findings

Approved evidence · As of 12 Nov 2026

[harvey-lab](https://sciencetostartup.com/research/benchmarks/benchmark.harvey-lab/) · evaluates: The pinned Harvey evaluation document scopes each rubric criterion to its declared output files and asks an LLM to judge semantic satisfaction of match_criteria, without a separate golden reference output.

Permanent record ID: [candidate.third11.harvey-lab.criteria.v3](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.third11.harvey-lab.criteria.v3)

- The documented scorer fails a criterion without calling the judge when none of that criterion's scoped output files exist, or the run has no output at all. Each judge call uses the criterion-scoped outputs rather than all matter documents or all outputs.

Source records

- [harvey-evaluation-doc](https://sciencetostartup.com/research/data/sources/4/#source-third11.source.harvey-evaluation-doc.lf3-16) Locator: Public primary source https://github.com/harveyai/harvey-labs/blob/main/docs/eval-strategies.md; exact revision git-blob:190dc2ad7f8503aca6cca316478105723f9ae955; raw response SHA256 4d54d1eb0e2a72964d7beb1bfab18224342e49fd62286c2500b4bfc633c322e6; complete retained UTF8/visible-text representation; one-based literal LF3-16 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > All tasks
- [harvey-evaluation-doc](https://sciencetostartup.com/research/data/sources/6/#source-third11.source.harvey-evaluation-doc.lf80-96) Locator: Public primary source https://github.com/harveyai/harvey-labs/blob/main/docs/eval-strategies.md; exact revision git-blob:190dc2ad7f8503aca6cca316478105723f9ae955; raw response SHA256 4d54d1eb0e2a72964d7beb1bfab18224342e49fd62286c2500b4bfc633c322e6; complete retained UTF8/visible-text representation; one-based literal LF80-96 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > ## Scoring

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  7184fe88-5c58-423c-95c9-c5f2beca6a16
- Author: pass · 12 Nov 2026
  79a21d92-f9a9-4fd9-8f9a-c75ba9afa99d
- Source verifier: pass · 12 Nov 2026
  9915c90a-05dd-4c04-b2ad-994a6fc18b54

Approved evidence · As of 12 Nov 2026

[harvey-lab](https://sciencetostartup.com/research/benchmarks/benchmark.harvey-lab/) · evaluates: The captured Harvey methodology gives each judge a binary all-criteria-pass task score and averages the two default judges’ scores; dual task values can therefore be 0, 0.5 or 1, while strict aggregate all_pass requires both judges to all-pass.

Permanent record ID: [candidate.third11.harvey-lab.dual-scoring.v2](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.third11.harvey-lab.dual-scoring.v2)

- The standard pair is Claude Sonnet 4.6 and GPT-5.5. Pooled and macro criterion pass rates are diagnostics distinct from the headline averaged all-pass rate.

Source records

- [harvey-evaluation-doc](https://sciencetostartup.com/research/data/sources/2/#source-third11.source.harvey-evaluation-doc.lf80-98) Locator: Public primary source https://github.com/harveyai/harvey-labs/blob/main/docs/eval-strategies.md; exact revision git-blob:190dc2ad7f8503aca6cca316478105723f9ae955; raw response SHA256 4d54d1eb0e2a72964d7beb1bfab18224342e49fd62286c2500b4bfc633c322e6; complete retained UTF8/visible-text representation; one-based literal LF80-98 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > ## Scoring
- [harvey-evaluation-doc](https://sciencetostartup.com/research/data/sources/3/#source-third11.source.harvey-evaluation-doc.lf112-159) Locator: Public primary source https://github.com/harveyai/harvey-labs/blob/main/docs/eval-strategies.md; exact revision git-blob:190dc2ad7f8503aca6cca316478105723f9ae955; raw response SHA256 4d54d1eb0e2a72964d7beb1bfab18224342e49fd62286c2500b4bfc633c322e6; complete retained UTF8/visible-text representation; one-based literal LF112-159 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > ### Standard

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  f98b7fce-949c-4c4e-af44-6db1a04781b0
- Author: pass · 12 Nov 2026
  normal-third-eleven-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  9f8e8208-022a-404a-80f1-c2babff02f43

Approved evidence · As of 12 Nov 2026

[harvey-lab](https://sciencetostartup.com/research/benchmarks/benchmark.harvey-lab/) · has stage: Harvey’s architecture document routes workspace tools through a per-task Podman container with network disabled, read-only source documents and a writable output overlay; the finish signal only checks that the agent’s listed deliverables exist.

Permanent record ID: [candidate.third11.harvey-lab.isolation.v2](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.third11.harvey-lab.isolation.v2)

- The finish existence check does not consult task.json and is separate from substantive rubric grading.

Source records

- [harvey-architecture-doc](https://sciencetostartup.com/research/data/sources/3/#source-third11.source.harvey-architecture-doc.lf120-122) Locator: Public primary source https://github.com/harveyai/harvey-labs/blob/main/docs/architecture.md; exact revision git-blob:4550b48a7dfeb04567c3c00603c907ad44501e36; raw response SHA256 ba3febacbd2b69e51ad5b12d01f50aec97d6e6dcdbb34a54e2f7666918689d6c; complete retained UTF8/visible-text representation; one-based literal LF120-122 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > The agent
- [harvey-architecture-doc](https://sciencetostartup.com/research/data/sources/c/#source-third11.source.harvey-architecture-doc.lf126-148) Locator: Public primary source https://github.com/harveyai/harvey-labs/blob/main/docs/architecture.md; exact revision git-blob:4550b48a7dfeb04567c3c00603c907ad44501e36; raw response SHA256 ba3febacbd2b69e51ad5b12d01f50aec97d6e6dcdbb34a54e2f7666918689d6c; complete retained UTF8/visible-text representation; one-based literal LF126-148 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > ## Tools

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  f98b7fce-949c-4c4e-af44-6db1a04781b0
- Author: pass · 12 Nov 2026
  normal-third-eleven-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  9f8e8208-022a-404a-80f1-c2babff02f43

Approved evidence · As of 12 Nov 2026

[harvey-lab](https://sciencetostartup.com/research/benchmarks/benchmark.harvey-lab/) · documents: The current Harvey evaluation document describes 2,010 tasks across 27 practice areas, while the earlier captured Mercor catalog describes 1,749 across 24; Harvey explicitly asks users to identify their release or commit because scores can change between releases.

Permanent record ID: [candidate.third11.harvey-lab.release-scope.v2](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.third11.harvey-lab.release-scope.v2)

- The two rosters are preserved as source-version scopes; neither number is silently treated as a payload recount of the other.

Source records

- [harvey-evaluation-doc](https://sciencetostartup.com/research/data/sources/e/#source-third11.source.harvey-evaluation-doc.lf196-208) Locator: Public primary source https://github.com/harveyai/harvey-labs/blob/main/docs/eval-strategies.md; exact revision git-blob:190dc2ad7f8503aca6cca316478105723f9ae955; raw response SHA256 4d54d1eb0e2a72964d7beb1bfab18224342e49fd62286c2500b4bfc633c322e6; complete retained UTF8/visible-text representation; one-based literal LF196-208 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > ## Tasks
- [mercor-catalog](https://sciencetostartup.com/research/data/sources/9/#source-third11.source.mercor-catalog.lf19-24) Locator: Public primary source https://www.mercor.com/apex/; exact revision body-sha256:cfd7c2878ffede2a5638fb607319c97e530e207945542566959ab1086f9561a5; raw response SHA256 cfd7c2878ffede2a5638fb607319c97e530e207945542566959ab1086f9561a5; complete retained UTF8/visible-text representation; one-based literal LF19-24 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > Legal
- [harvey-lab-creator-repo](https://sciencetostartup.com/research/data/sources/9/#source-third11.source.harvey-lab-creator-repo.lf94-100) Locator: Public primary source https://github.com/harveyai/harvey-labs; exact revision body-sha256:2577822e195fcc8f4bbbafe5052922ba4f74101333b0f8212565f56b91578cbf; raw response SHA256 2577822e195fcc8f4bbbafe5052922ba4f74101333b0f8212565f56b91578cbf; complete retained UTF8/visible-text representation; one-based literal LF94-100 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > In the

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  f98b7fce-949c-4c4e-af44-6db1a04781b0
- Author: pass · 12 Nov 2026
  normal-third-eleven-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  9f8e8208-022a-404a-80f1-c2babff02f43

Approved evidence · As of 12 Nov 2026

[harvey-lab](https://sciencetostartup.com/research/benchmarks/benchmark.harvey-lab/) · benchmark task: Harvey LAB’s creator documentation defines a task as instructions, source documents, declared deliverables and inline criteria; the harness runs an agent on a synthetic matter file, evaluates its output and generates reports.

Permanent record ID: [candidate.third11.harvey-lab.task-model.v2](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.third11.harvey-lab.task-model.v2)

- The dataset and execution harness are separate components of the retained LAB family.

Source records

- [harvey-lab-creator-repo](https://sciencetostartup.com/research/data/sources/5/#source-third11.source.harvey-lab-creator-repo.lf1-8) Locator: Public primary source https://github.com/harveyai/harvey-labs; exact revision body-sha256:2577822e195fcc8f4bbbafe5052922ba4f74101333b0f8212565f56b91578cbf; raw response SHA256 2577822e195fcc8f4bbbafe5052922ba4f74101333b0f8212565f56b91578cbf; complete retained UTF8/visible-text representation; one-based literal LF1-8 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > Legal Agent
- [harvey-architecture-doc](https://sciencetostartup.com/research/data/sources/1/#source-third11.source.harvey-architecture-doc.lf3-9) Locator: Public primary source https://github.com/harveyai/harvey-labs/blob/main/docs/architecture.md; exact revision git-blob:4550b48a7dfeb04567c3c00603c907ad44501e36; raw response SHA256 ba3febacbd2b69e51ad5b12d01f50aec97d6e6dcdbb34a54e2f7666918689d6c; complete retained UTF8/visible-text representation; one-based literal LF3-9 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > Harvey Labs
- [harvey-architecture-doc](https://sciencetostartup.com/research/data/sources/e/#source-third11.source.harvey-architecture-doc.lf38-67) Locator: Public primary source https://github.com/harveyai/harvey-labs/blob/main/docs/architecture.md; exact revision git-blob:4550b48a7dfeb04567c3c00603c907ad44501e36; raw response SHA256 ba3febacbd2b69e51ad5b12d01f50aec97d6e6dcdbb34a54e2f7666918689d6c; complete retained UTF8/visible-text representation; one-based literal LF38-67 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > ## Task

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  f98b7fce-949c-4c4e-af44-6db1a04781b0
- Author: pass · 12 Nov 2026
  normal-third-eleven-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  9f8e8208-022a-404a-80f1-c2babff02f43

## Connected evidence

- [harvey-architecture-doc](https://sciencetostartup.com/research/data/sources/3/#source-third11.source.harvey-architecture-doc.lf120-122)
- [harvey-architecture-doc](https://sciencetostartup.com/research/data/sources/c/#source-third11.source.harvey-architecture-doc.lf126-148)
- [harvey-architecture-doc](https://sciencetostartup.com/research/data/sources/1/#source-third11.source.harvey-architecture-doc.lf3-9)
- [harvey-architecture-doc](https://sciencetostartup.com/research/data/sources/e/#source-third11.source.harvey-architecture-doc.lf38-67)
- [harvey-evaluation-doc](https://sciencetostartup.com/research/data/sources/3/#source-third11.source.harvey-evaluation-doc.lf112-159)
- [harvey-evaluation-doc](https://sciencetostartup.com/research/data/sources/e/#source-third11.source.harvey-evaluation-doc.lf196-208)
- [harvey-evaluation-doc](https://sciencetostartup.com/research/data/sources/4/#source-third11.source.harvey-evaluation-doc.lf3-16)
- [harvey-evaluation-doc](https://sciencetostartup.com/research/data/sources/6/#source-third11.source.harvey-evaluation-doc.lf80-96)
- [harvey-evaluation-doc](https://sciencetostartup.com/research/data/sources/2/#source-third11.source.harvey-evaluation-doc.lf80-98)
- [harvey-lab-creator-repo](https://sciencetostartup.com/research/data/sources/5/#source-third11.source.harvey-lab-creator-repo.lf1-8)
- [harvey-lab-creator-repo](https://sciencetostartup.com/research/data/sources/9/#source-third11.source.harvey-lab-creator-repo.lf94-100)
- [mercor-catalog](https://sciencetostartup.com/research/data/sources/9/#source-third11.source.mercor-catalog.lf19-24)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark.harvey-lab&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark.harvey-lab%2F&title=harvey-lab#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark.harvey-lab%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark.harvey-lab%2F%20%C2%B7%20harvey-lab) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
