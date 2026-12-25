---
title: "Original full SWE-bench as described in 2310.06770v3"
description: "Original full SWE-bench as described in 2310.06770v3: Candidate task instances must include at least one test changing from fail before the reference…"
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark.swebench.paper-2310.06770v3/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark.swebench.paper-2310.06770v3/"
last-updated: "2026-11-10"
---

# Original full SWE-bench as described in 2310.06770v3

Approved evidence



benchmark.swebench.paper-2310.06770v3

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Source-version metadata and scoped assertions; only the unchanged assertions with three separate passing AI reviews are approved.

**Review depth**

full source

**Disposition**

included

**paper_version**

2310.06770v3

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

## Connected evidence

- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://sciencetostartup.com/research/data/sources/e/#source-source.pdf.arxiv.2310.06770v3.execution-filter)
- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://sciencetostartup.com/research/data/sources/1/#source-source.pdf.arxiv.2310.06770v3.original-full-construction)
- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://sciencetostartup.com/research/data/sources/0/#source-source.pdf.arxiv.2310.06770v3.python-scope)
- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://sciencetostartup.com/research/data/sources/c/#source-source.pdf.arxiv.2310.06770v3.regression-test-scoring)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark.swebench.paper-2310.06770v3&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark.swebench.paper-2310.06770v3%2F&title=Original%20full%20SWE-bench%20as%20described%20in%202310.06770v3#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark.swebench.paper-2310.06770v3%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark.swebench.paper-2310.06770v3%2F%20%C2%B7%20Original%20full%20SWE-bench%20as%20described%20in%202310.06770v3) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Modality**

text
