---
title: "HCAST"
description: "HCAST baseliners commit work to a repository and record screens and spoken work through Loom; the authors manually review most successful baselines…"
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark.metr-hcast/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark.metr-hcast/"
last-updated: "2026-11-12"
---

# HCAST

Approved evidence



benchmark.metr-hcast

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

The full HCAST primary paper and pinned public README/LICENSE support a source-defined benchmark family with human-calibrated tasks, scoring and quality controls. Original Time Horizon inputs, internal code/scoring groups and the public example subset are scoped components of this family, not new families. A separate bounded identity review corroborates the source-defined benchmark boundary. Pinned README deprecation remains historical; no full withheld-payload, current maintenance, reproduction or upstream rights clearance is asserted. Actual author, separate source-verifier and adversarial source-content review records bind every approved claim at its exact scientific digest. This metadata classification does not freeze core eligibility.

**Review depth**

full source

**Disposition**

included

## Approved findings

Approved evidence · As of 12 Nov 2026

[HCAST](https://sciencetostartup.com/research/benchmarks/benchmark.metr-hcast/) · adjudicated: HCAST baseliners commit work to a repository and record screens and spoken work through Loom; the authors manually review most successful baselines, prioritizing unusual times and disagreement among attempts.

Permanent record ID: [candidate.next8.metr.hcast.baseline-recording-and-correction.v1](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.metr.hcast.baseline-recording-and-correction.v1)

- Some early baselines were collected without screen recording.
- Authors review all reported score or clock errors and report implementing score changes in 30% of reported cases and time changes in 71% of reported cases; these percentages concern reports, not all baseline attempts.

Source records

- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/2/#source-next8.source.metr.family.hcast-baseline-records.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF1159–1194, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > E.1 Baselining In general, baseliners are not allowed to complete multiple tasks from the same

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  d9e9e978-7145-4ab7-9cc7-5f523922d22f
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_metr_family_actual_20261112T032758531313Z_c4f257b4

Approved evidence · As of 12 Nov 2026

[HCAST](https://sciencetostartup.com/research/benchmarks/benchmark.metr-hcast/) · recruited: HCAST recruited technical human baseliners mainly through METR employees’ professional networks and required the large majority to pass domain-specific qualification tasks before main-suite work.

Permanent record ID: [candidate.next8.metr.hcast.baseliner-recruitment-and-qualification.v1](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.hcast.baseliner-recruitment-and-qualification.v1)

- Typical backgrounds were a degree from a top-100 global university or more than three years of relevant professional experience; this is a description of the recruited pool, not a universal expertise guarantee.
- General-reasoning tasks have no separate qualification: passing a qualification in any domain suffices, while the two specified cryptography tasks additionally require demonstrated cryptography expertise.

Source records

- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/e/#source-next8.source.metr.family.hcast-recruitment.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF284–318, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > 2.4 Human Baselines Baseliners Once a task passes QA, we have human baseliners with relevant
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.metr.family.hcast-qualifications.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF1204–1220, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > E.2 Qualification tasks Before beginning work on the main suite of tasks, the large majority

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  d9e9e978-7145-4ab7-9cc7-5f523922d22f
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_metr_family_actual_20261112T032758531313Z_c4f257b4

Approved evidence · As of 12 Nov 2026

[HCAST](https://sciencetostartup.com/research/benchmarks/benchmark.metr-hcast/) · benchmark task: Each HCAST task supplies instructions, a container where the agent runs as the agent user, and a scoring function running as root; continuously scored tasks are binarized at heuristically chosen success thresholds.

Permanent record ID: [candidate.next8.metr.hcast.container-and-score.v1](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.metr.hcast.container-and-score.v1)

- Most tasks already return binary scores, and scoring code is hidden from agents by default with task-specific exceptions.
- Human baseliners use the same task environment and instructions, but receive some additional web access and the exact success thresholds even when agents are not told those thresholds.

Source records

- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/8/#source-next8.source.metr.family.hcast-structure.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF228–247, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > 2.2 Task Structure Each tasks consists of an instruction string, a containerized environment where the
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/e/#source-next8.source.metr.family.hcast-recruitment.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF284–318, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > 2.4 Human Baselines Baseliners Once a task passes QA, we have human baseliners with relevant

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  d9e9e978-7145-4ab7-9cc7-5f523922d22f
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_metr_family_actual_20261112T032758531313Z_c4f257b4

Approved evidence · As of 12 Nov 2026

[HCAST](https://sciencetostartup.com/research/benchmarks/benchmark.metr-hcast/) · documents: HCAST’s author-assigned contamination categories include 125 tasks with private solutions, 31 with public solutions judged hard to memorize, and 33 with public solutions judged easy to memorize.

Permanent record ID: [candidate.next8.metr.hcast.contamination-strata.v1](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.metr.hcast.contamination-strata.v1)

- The private-solution subtotal comprises 86 tasks with private problem statements and 39 with public problem statements.
- These labels are author judgments and may be mistaken, including when a similar problem exists elsewhere without the authors’ knowledge.

Source records

- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/a/#source-next8.source.metr.family.hcast-contamination.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF508–554, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > 3.3 Contamination Risk Large language models and AI agents are capable of memorizing substantial amounts

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  d9e9e978-7145-4ab7-9cc7-5f523922d22f
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_metr_family_actual_20261112T032758531313Z_c4f257b4

Approved evidence · As of 12 Nov 2026

[HCAST](https://sciencetostartup.com/research/benchmarks/benchmark.metr-hcast/) · documents: HCAST’s contribution statement credits Chris Canal and Daniel O’Connell with helping manage task QA/testing and baselining, and its byline identifies both with Equistamp.

Permanent record ID: [candidate.next8.metr.hcast.equistamp-affiliated-contribution.v1](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.metr.hcast.equistamp-affiliated-contribution.v1)

- This identifies the named authors’ reported roles and affiliation; it does not establish an organizational contract, payment relationship or ownership of HCAST.

Source records

- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.metr.family.hcast-contributions.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF945–969, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > A Author Contributions David Rein managed task collection, QA/testing, and baselining, and wrote the majority
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/a/#source-next8.source.metr.family.hcast-byline.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF6–21, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > HCAST: Human-Calibrated Autonomy Software Tasks David Rein†1 , Joel Becker1 , Amy Deng1 , Seraphina

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  d9e9e978-7145-4ab7-9cc7-5f523922d22f
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_metr_family_actual_20261112T032758531313Z_c4f257b4

Approved evidence · As of 12 Nov 2026

[HCAST](https://sciencetostartup.com/research/benchmarks/benchmark.metr-hcast/) · benchmark task: HCAST v1 contains 189 individually created tasks: METR employees and contractors created 143, while 46 came through its independent-contributor task bounty.

Permanent record ID: [candidate.next8.metr.hcast.human-task-construction.v1](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.metr.hcast.human-task-construction.v1)

- The paper groups these tasks into 78 internal task families sharing setup code and scoring logic; those internal groups are components of this benchmark.
- The authors target software engineering, machine learning, cybersecurity and general reasoning activities that can be completed by writing and running code, with limited reliance on vision or other modalities.

Source records

- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.metr.family.hcast-creation.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF160–185, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > 2 Benchmark Creation Process We create 189 tasks across machine learning, cybersecurity, software engineering, and
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/8/#source-next8.source.metr.family.hcast-structure.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF228–247, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > 2.2 Task Structure Each tasks consists of an instruction string, a containerized environment where the

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  d9e9e978-7145-4ab7-9cc7-5f523922d22f
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_metr_family_actual_20261112T032758531313Z_c4f257b4

Approved evidence · As of 12 Nov 2026

[HCAST](https://sciencetostartup.com/research/benchmarks/benchmark.metr-hcast/) · filtered: HCAST combines fresh-human task testing with manually reviewed agent attempts: an unexposed person attempts a task in most task families, and reviewers read all 945 transcripts from five agent attempts on each of the 189 tasks.

Permanent record ID: [candidate.next8.metr.hcast.manual-task-quality-control.v1](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.metr.hcast.manual-task-quality-control.v1)

- Agent QA usually used Claude 3.5 Sonnet (new), with other models sometimes used; reviewers checked both unintended successful exploits and failures caused by missing resources or scoring errors.
- Gold reference solutions were implemented where feasible for regression checks when tasks were revised.

Source records

- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.metr.family.hcast-qa.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF249–282, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > 2.3 Quality Assurance (QA) and Review Human QA Runs For the majority of task families,

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  d9e9e978-7145-4ab7-9cc7-5f523922d22f
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_metr_family_actual_20261112T032758531313Z_c4f257b4

Approved evidence · As of 12 Nov 2026

[HCAST](https://sciencetostartup.com/research/benchmarks/benchmark.metr-hcast/) · documents: The HCAST v1 human reference comprises 563 attempts by 140 people, including 341 successful attempts; 110 tasks use the geometric mean of successful baseline times, and 79 use forecasts by a task creator or familiar author.

Permanent record ID: [candidate.next8.metr.hcast.measured-and-forecast-human-times.v1](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.metr.hcast.measured-and-forecast-human-times.v1)

- Of the 79 tasks without a successful baseline, 29 had only unsuccessful human attempts and 50 had no collected baseline; forecasts therefore are not measured successful completion times.
- The authors report remaining timing errors as a limitation, despite retroactive correction of egregious timing-software errors.

Source records

- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.metr.family.hcast-human-reference.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF431–474, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > We have 140 individuals attempt the majority of the tasks—in total, attempts were made on
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/e/#source-next8.source.metr.family.hcast-human-reference-limits.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF774–781, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > Practical challenges in gathering human baselines Human baselines are slow and expen- sive to collect,

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  d9e9e978-7145-4ab7-9cc7-5f523922d22f
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_metr_family_actual_20261112T032758531313Z_c4f257b4

Approved evidence · As of 12 Nov 2026

[HCAST](https://sciencetostartup.com/research/benchmarks/benchmark.metr-hcast/) · generated: HCAST’s appendix task-family summaries were generated by claude-3-7-sonnet-20250219 from task code, tracked metadata truncated to 10,000 characters, and descriptive information supplied by task authors.

Permanent record ID: [candidate.next8.metr.hcast.model-generated-appendix-summaries.v1](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.metr.hcast.model-generated-appendix-summaries.v1)

- The summarization prompt also included five few-shot examples and instructions for clear, short summaries.
- This is provenance for the appendix descriptions; the paper separately attributes task creation to METR employees, contractors and bounty contributors.

Source records

- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/6/#source-next8.source.metr.family.hcast-summary-generation.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF1244–1269, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > F Task Summaries Below, we include a table that summarizes all 78 task families we
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.metr.family.hcast-creation.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF160–185, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > 2 Benchmark Creation Process We create 189 tasks across machine learning, cybersecurity, software engineering, and

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  d9e9e978-7145-4ab7-9cc7-5f523922d22f
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_metr_family_actual_20261112T032758531313Z_c4f257b4

Approved evidence · As of 12 Nov 2026

[HCAST](https://sciencetostartup.com/research/benchmarks/benchmark.metr-hcast/) · human annotation: HCAST reports paying baseliners $50–100 per hour plus $25–150 per hour in performance bonuses; Appendix E.2.1 defines a successful-completion bonus of (r/2)×t, where r is the baseliner’s hourly rate and t is the average time spent on that task by all baseliners.

Permanent record ID: [candidate.next8.metr.hcast.paid-human-incentives.v1](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.metr.hcast.paid-human-incentives.v1)

- A further r×t bonus rewards the fastest successful completion; if no attempt succeeds, that speed bonus is shared equally among those who attempted and failed.
- A small number of early baselines used hourly wages without these incentives, and the authors describe the speed incentive as pushing estimated human times toward a lower bound.

Source records

- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/e/#source-next8.source.metr.family.hcast-recruitment.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF284–318, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > 2.4 Human Baselines Baseliners Once a task passes QA, we have human baseliners with relevant
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/8/#source-next8.source.metr.family.hcast-incentives.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF1222–1241, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor. Physical PDF page23 actually viewed: success bonus is (r/2)×t. Machine extraction at LF1223 reverses the fraction order; the original page image governs the equation.

  > For each task a baseliner completes successfully, we pay a bonus of

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  d9e9e978-7145-4ab7-9cc7-5f523922d22f
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_metr_family_actual_20261112T032758531313Z_c4f257b4

Approved evidence · As of 12 Nov 2026

[HCAST](https://sciencetostartup.com/research/benchmarks/benchmark.metr-hcast/) · access terms: The HCAST v1 paper releases 11 example task families and withholds the remainder to limit contamination and hill-climbing; the captured hcast-public README identifies its contents as a subset and marks the tasks deprecated.

Permanent record ID: [candidate.next8.metr.hcast.public-subset-license-and-access.v1](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.hcast.public-subset-license-and-access.v1)

- At commit 03438239d200fb3e89a5ddfc62ab4d23cc1866fb, the public repository is MIT licensed, with copyright and permission-notice retention required; the repository separately makes informal requests against training-data inclusion and exposed solutions.
- The README says some task assets are stored in DVC and must be downloaded to inspect them; the public repository’s terms and subset description do not establish access to the full withheld benchmark.

Source records

- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/6/#source-next8.source.metr.family.hcast-public-release.v1) Locator: Pinned arxiv:2503.17354v1; complete 1-based Python str.splitlines LF134–151, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > humans on HCAST, by allowing us to analyze the time (for humans) of tasks that
- [METR/hcast-public README.md](https://sciencetostartup.com/research/data/sources/a/#source-next8.source.metr.family.hcast-readme.v1) Locator: Pinned git:03438239d200fb3e89a5ddfc62ab4d23cc1866fb; complete 1-based Python str.splitlines LF1–38, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > # DEPRECATED \> \[!WARNING\] \> The HCAST tasks are now deprecated. We're not accepting contributions
- [METR/hcast-public LICENSE](https://sciencetostartup.com/research/data/sources/f/#source-next8.source.metr.family.hcast-license.v1) Locator: Pinned git:03438239d200fb3e89a5ddfc62ab4d23cc1866fb; complete 1-based Python str.splitlines LF1–29, inclusive. Entire span supports the statement and qualifications; excerpt is a short literal anchor.

  > MIT License Copyright (c) 2024 METR Permission is hereby granted, free of charge, to any

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  d9e9e978-7145-4ab7-9cc7-5f523922d22f
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_metr_family_actual_20261112T032758531313Z_c4f257b4

## Connected evidence

- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/2/#source-next8.source.metr.family.hcast-baseline-records.v1)
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/a/#source-next8.source.metr.family.hcast-byline.v1)
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/a/#source-next8.source.metr.family.hcast-contamination.v1)
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.metr.family.hcast-contributions.v1)
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.metr.family.hcast-creation.v1)
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/e/#source-next8.source.metr.family.hcast-human-reference-limits.v1)
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/c/#source-next8.source.metr.family.hcast-human-reference.v1)
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/8/#source-next8.source.metr.family.hcast-incentives.v1)
- [METR/hcast-public LICENSE](https://sciencetostartup.com/research/data/sources/f/#source-next8.source.metr.family.hcast-license.v1)
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/6/#source-next8.source.metr.family.hcast-public-release.v1)
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.metr.family.hcast-qa.v1)
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.metr.family.hcast-qualifications.v1)
- [METR/hcast-public README.md](https://sciencetostartup.com/research/data/sources/a/#source-next8.source.metr.family.hcast-readme.v1)
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/e/#source-next8.source.metr.family.hcast-recruitment.v1)
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/8/#source-next8.source.metr.family.hcast-structure.v1)
- [HCAST primary documentation](https://sciencetostartup.com/research/data/sources/6/#source-next8.source.metr.family.hcast-summary-generation.v1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark.metr-hcast&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark.metr-hcast%2F&title=HCAST#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark.metr-hcast%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark.metr-hcast%2F%20%C2%B7%20HCAST) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
