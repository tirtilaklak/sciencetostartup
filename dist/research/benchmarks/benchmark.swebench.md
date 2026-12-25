---
title: "SWE-bench"
description: "SWE-bench: Candidate task instances must include at least one test changing from fail before the reference solution to pass after it."
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark.swebench/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark.swebench/"
last-updated: "2026-11-10"
---

# SWE-bench

Approved evidence



benchmark.swebench

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Creator-maintained family documentation and its pinned release/study distinctions received separate full-source AI reviews. Approved child-release assertions retain their exact version scope; unknowns and quarantines are not generalized to the family.

**Review depth**

full source

**Disposition**

included

## Approved findings

Approved evidence · As of 10 Nov 2026

[Original full SWE-bench as described in 2310.06770v3](https://sciencetostartup.com/research/benchmarks/benchmark.swebench.paper-2310.06770v3/) · filtered: Candidate task instances must include at least one test changing from fail before the reference solution to pass after it.

Permanent record ID: [candidate.paperfull.swebench.execution-filter](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.paperfull.swebench.execution-filter)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- The pipeline also removes installation/runtime failures; tests come from the corresponding merged PR. This is execution-based benchmark filtering, not fresh human preference labels.

Source records

- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://sciencetostartup.com/research/data/sources/e/#source-source.pdf.arxiv.2310.06770v3.execution-filter) Locator: PDF p. 2; 2.1 Benchmark Construction / Stage III

  > at least one test

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

Approved evidence · As of 10 Nov 2026

[Original full SWE-bench as described in 2310.06770v3](https://sciencetostartup.com/research/benchmarks/benchmark.swebench.paper-2310.06770v3/) · paper method: The original full SWE-bench evaluation set contains 2,294 issue/PR-derived task instances from 12 Python repositories.

Permanent record ID: [candidate.paperfull.swebench.original-full-construction](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.paperfull.swebench.original-full-construction)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- This is the full benchmark described in the pinned paper. The 300-instance Lite subset, disjoint training corpus and later releases are separate artifacts.

Source records

- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://sciencetostartup.com/research/data/sources/1/#source-source.pdf.arxiv.2310.06770v3.original-full-construction) Locator: PDF p. 3; 2.1 Benchmark Construction, first paragraph

  > 2,294 task

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

Approved evidence · As of 10 Nov 2026

[Original full SWE-bench as described in 2310.06770v3](https://sciencetostartup.com/research/benchmarks/benchmark.swebench.paper-2310.06770v3/) · benchmark task: The benchmark’s task instances in this paper are all in Python.

Permanent record ID: [candidate.paperfull.swebench.python-scope](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.paperfull.swebench.python-scope)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- The authors propose future language/domain expansion and explicitly treat retrieval baselines as a starting point, not a constraint on future agent or tool methods.

Source records

- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://sciencetostartup.com/research/data/sources/0/#source-source.pdf.arxiv.2310.06770v3.python-scope) Locator: PDF p. 10; 7 Discussion / Limitations and future directions

  > all in Python

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

Approved evidence · As of 10 Nov 2026

[Original full SWE-bench as described in 2310.06770v3](https://sciencetostartup.com/research/benchmarks/benchmark.swebench.paper-2310.06770v3/) · paper method: A submitted patch counts as solved only when all reference FAIL TO PASS and PASS TO PASS tests pass.

Permanent record ID: [candidate.paperfull.swebench.regression-test-scoring](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.paperfull.swebench.regression-test-scoring)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- Missing tests or non-pass statuses count as failures. Section 7 (p.10) warns test passing does not guarantee solution comprehensiveness, efficiency or readability.

Source records

- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://sciencetostartup.com/research/data/sources/c/#source-source.pdf.arxiv.2310.06770v3.regression-test-scoring) Locator: PDF p. 21; A.4 Evaluation Procedure / Evaluation Metrics Calculation

  > all FAIL TO PASS

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

Approved evidence · As of 10 Nov 2026

[SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://sciencetostartup.com/research/papers/paper.arxiv.2310.06770/) documents [SWE-bench](https://sciencetostartup.com/research/benchmarks/benchmark.swebench/).

Permanent record ID: [claim.swebench.task-construction](https://sciencetostartup.com/research/data/assertions/6/#assertion-claim.swebench.task-construction)

- Author-reported method or dataset description from the version-specific abstract; not an independent replication.

Source records

- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://sciencetostartup.com/research/data/sources/9/#source-source.arxiv.2310.06770v3) Locator: Abstract, benchmark construction

  > software engineering problems drawn from real GitHub issues and corresponding pull requests

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/adversarial_evidence:2026-11-09
- Author: pass · 9 Nov 2026
  codex-research-evidence-author-2026-11-09
- Source verifier: pass · 9 Nov 2026
  /root/source_verifier:2026-11-09

Approved evidence · As of 10 Nov 2026

[Original SWE-bench pinned dataset](https://sciencetostartup.com/research/benchmarks/benchmark-version.swebench.e48e2bd/) · benchmark task: The original dataset tests repository issue resolution with 2,294 test issue/PR pairs from twelve Python repositories and uses test verification against post-PR behavior.

Permanent record ID: [next.claim.swebench.construction](https://sciencetostartup.com/research/data/assertions/6/#assertion-next.claim.swebench.construction)

- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.

Source records

- [Original SWE-bench dataset card](https://sciencetostartup.com/research/data/sources/0/#source-next.revised.source.card.hf.swe_bench.L52-52) Locator: Dataset Summary; raw UTF-8 LF lines 52-52 inclusive

  > 2,294 Issue-Pull Request pairs
- [Original SWE-bench dataset card](https://sciencetostartup.com/research/data/sources/5/#source-next.revised.source.card.hf.swe_bench.L32-37) Locator: YAML test versus train split counts; raw UTF-8 LF lines 32-37 inclusive

  > num_examples: 2294

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

Approved evidence · As of 10 Nov 2026

[SWE-bench](https://sciencetostartup.com/research/benchmarks/benchmark.swebench/) · documents: The repository describes SWE-bench Verified as 500 engineer-confirmed solvable problems in collaboration with OpenAI Preparedness.

Permanent record ID: [next.claim.swebench.verified_scope](https://sciencetostartup.com/research/data/assertions/9/#assertion-next.claim.swebench.verified_scope)

- Verified-specific collaboration; not a managed annotation supplier claim for original SWE-bench.
- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.

Source records

- [SWE-bench creator repository README](https://sciencetostartup.com/research/data/sources/0/#source-next.revised.source.readme.gh.swe_bench.L38-38) Locator: News / 13 August 2024 SWE-bench Verified; raw UTF-8 LF lines 38-38 inclusive

  > 500 problems

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

## Connected evidence

- [SWE-bench creator repository README](https://sciencetostartup.com/research/data/sources/0/#source-next.revised.source.readme.gh.swe_bench.L38-38)
- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://sciencetostartup.com/research/data/sources/9/#source-source.arxiv.2310.06770v3)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark.swebench&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark.swebench%2F&title=SWE-bench#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark.swebench%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark.swebench%2F%20%C2%B7%20SWE-bench) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Modality**

text
