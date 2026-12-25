---
title: "ProgramBench: Can Language Models Rebuild Programs From Scratch?"
description: "ProgramBench construction uses mini-SWE-agent with Claude Sonnet 4.5 inside Ubuntu 22.04 containers to build reference executables, generate behavioral…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2605.03546/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2605.03546/"
last-updated: "2026-11-12"
---

# ProgramBench: Can Language Models Rebuild Programs From Scratch?

Approved evidence



paper.arxiv.2605.03546

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Distinct primary paper work or creator-defined benchmark family. Actual full primary-text and declared selected-visual/creator-document scopes have exact author, separate source-verifier and adversarial AI source-content reviews for every approved assertion. Initial first-peer-submitted drafts and the six original revise decisions remain preserved. Paper methods, current release versions, component tasks, and altered evaluation protocols are distinguished; no clinical accuracy, full payload recount, experiment reproduction, complete upstream rights clearance, worker employer/pay or supplier contribution is inferred beyond the cited explicit source statements. This metadata admission is not a frozen-core denominator decision.

**Review depth**

full source

**Disposition**

included

**arxiv**

[2605.03546](https://arxiv.org/abs/2605.03546)

## Approved findings

Approved evidence · As of 12 Nov 2026

[ProgramBench: Can Language Models Rebuild Programs From Scratch?](https://sciencetostartup.com/research/papers/paper.arxiv.2605.03546/) · documents: ProgramBench construction uses mini-SWE-agent with Claude Sonnet 4.5 inside Ubuntu 22.04 containers to build reference executables, generate behavioral tests and remove implementation details for inference.

Permanent record ID: [candidate.normal18.programbench.agent-construction](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.programbench.agent-construction)

- **Original author-stage note:** Actual new author-only source-content proposal. Distinct source-verifier/adversarial exact-digest reviews and coordinator admission are pending. No replication, independently adjudicated rights, commercial supplier credit, or deep credit is implied.
- The test-generation agent can inspect original source, documentation and existing tests, unlike the reconstruction task worker.
- The author did not run this construction pipeline or infer a contracted human annotation workforce from repository contributors or author affiliations.

Source records

- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/6/#source-normal18.source.programbench.agent-construction.0) Locator: Pinned ProgramBench primary manuscript v1; 1-based Python str.splitlines lines154-174 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > 2.2
- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/4/#source-normal18.source.programbench.agent-construction.1) Locator: Pinned ProgramBench primary manuscript v1; 1-based Python str.splitlines lines217-226 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > Build

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  adversarial-nextfive-exact59-c1cb2a05-48d1-45c1-9c4b-73b549d47762
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:normal18-author:2026-11-11T23:58:19.535811+00:00
- Source verifier: pass · 11 Nov 2026
  /root/coverage_nine_primary_blind_verifier:next-five:2026-11-12T01:11:28.119419+00:00

Approved evidence · As of 12 Nov 2026

[ProgramBench: Can Language Models Rebuild Programs From Scratch?](https://sciencetostartup.com/research/papers/paper.arxiv.2605.03546/) · documents: The published construction pipeline flags weak assertions for agent revision, then discards tests that do not pass the reference executable deterministically or that pass a dummy binary.

Permanent record ID: [candidate.normal18.programbench.assertion-quality-method.precision-v2](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.normal18.programbench.assertion-quality-method.precision-v2)

- **Original author-stage note:** Actual new author-only source-content proposal. Distinct source-verifier/adversarial exact-digest reviews and coordinator admission are pending. No replication, independently adjudicated rights, commercial supplier credit, or deep credit is implied.
- The listed linter rules include exit-code-only checks, short substrings, disjunctions and swallowed exceptions.
- The author did not independently execute the tests or establish that these checks eliminate all weak assertions.

Source records

- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/c/#source-normal18.source.programbench.assertion-quality-method.precision-v2.0) Locator: Pinned ProgramBench primary manuscript v1; 1-based Python str.splitlines lines163-174 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > Generate
- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/d/#source-normal18.source.programbench.assertion-quality-method.precision-v2.1) Locator: Pinned ProgramBench primary manuscript v1; 1-based Python str.splitlines lines1539-1569 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > Rule

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  adversarial-nextfive-exact59-c1cb2a05-48d1-45c1-9c4b-73b549d47762
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:normal18-author:2026-11-11T23:58:19.535811+00:00
- Source verifier: pass · 11 Nov 2026
  /root/coverage_nine_primary_blind_verifier:next-five:2026-11-12T01:11:28.119419+00:00

Approved evidence · As of 12 Nov 2026

[ProgramBench: Can Language Models Rebuild Programs From Scratch?](https://sciencetostartup.com/research/papers/paper.arxiv.2605.03546/) · documents: The paper evaluates nine models with a single mini-SWE-agent scaffold, specifying 20 CPUs, 60 GB RAM, a 1,000-step limit and six hours per run.

Permanent record ID: [candidate.normal18.programbench.baseline-configuration](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.programbench.baseline-configuration)

- **Original author-stage note:** Actual new author-only source-content proposal. Distinct source-verifier/adversarial exact-digest reviews and coordinator admission are pending. No replication, independently adjudicated rights, commercial supplier credit, or deep credit is implied.
- Appendix B specifies three-minute per-action timeouts, no inference cost cap and prompt caching for reported costs.
- The author did not execute models, validate runtime equivalence across providers or present historical reported costs as current prices.

Source records

- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/e/#source-normal18.source.programbench.baseline-configuration.0) Locator: Pinned ProgramBench primary manuscript v1; 1-based Python str.splitlines lines267-281 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > 3
- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/c/#source-normal18.source.programbench.baseline-configuration.1) Locator: Pinned ProgramBench primary manuscript v1; 1-based Python str.splitlines lines1835-1845 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > All

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  adversarial-nextfive-exact59-c1cb2a05-48d1-45c1-9c4b-73b549d47762
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:normal18-author:2026-11-11T23:58:19.535811+00:00
- Source verifier: pass · 11 Nov 2026
  /root/coverage_nine_primary_blind_verifier:next-five:2026-11-12T01:11:28.119419+00:00

Approved evidence · As of 12 Nov 2026

[ProgramBench: Can Language Models Rebuild Programs From Scratch?](https://sciencetostartup.com/research/papers/paper.arxiv.2605.03546/) documents [ProgramBench](https://sciencetostartup.com/research/benchmarks/benchmark.programbench/).

Permanent record ID: [candidate.normal18.programbench.documents-family](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.programbench.documents-family)

- **Original author-stage note:** Actual new author-only source-content proposal. Distinct source-verifier/adversarial exact-digest reviews and coordinator admission are pending. No replication, independently adjudicated rights, commercial supplier credit, or deep credit is implied.
- The primary directly links the facebookresearch/ProgramBench repository.

Source records

- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/7/#source-normal18.source.programbench.documents-family.0) Locator: Pinned ProgramBench primary manuscript v1; 1-based Python str.splitlines lines10-30 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > Turning

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  adversarial-nextfive-exact59-c1cb2a05-48d1-45c1-9c4b-73b549d47762
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:normal18-author:2026-11-11T23:58:19.535811+00:00
- Source verifier: pass · 11 Nov 2026
  /root/coverage_nine_primary_blind_verifier:next-five:2026-11-12T01:11:28.119419+00:00

Approved evidence · As of 12 Nov 2026

[ProgramBench: Can Language Models Rebuild Programs From Scratch?](https://sciencetostartup.com/research/papers/paper.arxiv.2605.03546/) · documents: In its internet-access ablation, ProgramBench uses nine model judges from three model families to classify source lookup or binary wrapping, flagging a task when at least five judges identify a violation.

Permanent record ID: [candidate.normal18.programbench.judge-ablation-scope](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.normal18.programbench.judge-ablation-scope)

- **Original author-stage note:** Actual new author-only source-content proposal. Distinct source-verifier/adversarial exact-digest reviews and coordinator admission are pending. No replication, independently adjudicated rights, commercial supplier credit, or deep credit is implied.
- The paper reports disagreement over dependency caches and API documentation and treats reliable detection as unresolved.
- Model-panel labels are retained as the authors' ablation method, without inferring independently established human ground truth.

Source records

- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/7/#source-normal18.source.programbench.judge-ablation-scope.0) Locator: Pinned ProgramBench primary manuscript v1; 1-based Python str.splitlines lines977-1023 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > A.2.2

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  adversarial-nextfive-exact59-c1cb2a05-48d1-45c1-9c4b-73b549d47762
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:normal18-author:2026-11-11T23:58:19.535811+00:00
- Source verifier: pass · 11 Nov 2026
  /root/coverage_nine_primary_blind_verifier:next-five:2026-11-12T01:11:28.119419+00:00

Approved evidence · As of 12 Nov 2026

[ProgramBench: Can Language Models Rebuild Programs From Scratch?](https://sciencetostartup.com/research/papers/paper.arxiv.2605.03546/) · documents: Appendix A.3.4 reports manual inspection of test suites for five repositories identified as plausible risks for implementation-dependent output, finding no such numerical-output assertions in those inspected suites.

Permanent record ID: [candidate.normal18.programbench.manual-review-scope](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.programbench.manual-review-scope)

- **Original author-stage note:** Actual new author-only source-content proposal. Distinct source-verifier/adversarial exact-digest reviews and coordinator admission are pending. No replication, independently adjudicated rights, commercial supplier credit, or deep credit is implied.
- The manuscript separately states that it did not carry out a formal human feasibility study.
- These are the benchmark authors' reports; the current author did not independently inspect the test suites, measure human completion times or establish review labor headcounts and terms.

Source records

- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/f/#source-normal18.source.programbench.manual-review-scope.0) Locator: Pinned ProgramBench primary manuscript v1; 1-based Python str.splitlines lines1515-1533 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > We
- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/a/#source-normal18.source.programbench.manual-review-scope.1) Locator: Pinned ProgramBench primary manuscript v1; 1-based Python str.splitlines lines1182-1188 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > A.2.4

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  adversarial-nextfive-exact59-c1cb2a05-48d1-45c1-9c4b-73b549d47762
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:normal18-author:2026-11-11T23:58:19.535811+00:00
- Source verifier: pass · 11 Nov 2026
  /root/coverage_nine_primary_blind_verifier:next-five:2026-11-12T01:11:28.119419+00:00

## Connected evidence

- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/6/#source-normal18.source.programbench.agent-construction.0)
- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/4/#source-normal18.source.programbench.agent-construction.1)
- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/c/#source-normal18.source.programbench.assertion-quality-method.precision-v2.0)
- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/d/#source-normal18.source.programbench.assertion-quality-method.precision-v2.1)
- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/e/#source-normal18.source.programbench.baseline-configuration.0)
- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/c/#source-normal18.source.programbench.baseline-configuration.1)
- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/7/#source-normal18.source.programbench.documents-family.0)
- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/7/#source-normal18.source.programbench.judge-ablation-scope.0)
- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/f/#source-normal18.source.programbench.manual-review-scope.0)
- [ProgramBench primary manuscript v1](https://sciencetostartup.com/research/data/sources/a/#source-normal18.source.programbench.manual-review-scope.1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2605.03546&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2605.03546%2F&title=ProgramBench%3A%20Can%20Language%20Models%20Rebuild%20Programs%20From%20Scratch%3F#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2605.03546%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2605.03546%2F%20%C2%B7%20ProgramBench%3A%20Can%20Language%20Models%20Rebuild%20Programs%20From%20Scratch%3F) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
