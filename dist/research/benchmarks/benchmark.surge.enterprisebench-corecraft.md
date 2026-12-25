---
title: "surge enterprisebench-corecraft"
description: "surge enterprisebench-corecraft: The captured CoreCraft creator article evaluates agents through a lightweight Vercel AI SDK harness…"
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark.surge.enterprisebench-corecraft/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark.surge.enterprisebench-corecraft/"
last-updated: "2026-11-12"
---

# surge enterprisebench-corecraft

Approved evidence



benchmark.surge.enterprisebench-corecraft

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Included after actual author, separate source-verifier and adversarial AI source-content reviews of exact approved bindings. Scope means the complete relevant available source documentation/methods actually recorded, with explicit bounded/unread pages, version differences and unknown rights, payload, construction or operations retained. No experiment, settled upstream rights, or human peer review is implied.

**Review depth**

full source

**Disposition**

included

## Approved findings

Approved evidence · As of 12 Nov 2026

[surge enterprisebench-corecraft](https://sciencetostartup.com/research/benchmarks/benchmark.surge.enterprisebench-corecraft/) · has stage: The captured CoreCraft creator article evaluates agents through a lightweight Vercel AI SDK harness with company-policy/system context and MCP schemas, permitting a tool-calling loop of up to one thousand steps.

Permanent record ID: [candidate.add17.corecraft.agent-protocol.v2](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.add17.corecraft.agent-protocol.v2)

- The article calls a trajectory a single conversation turn with an internal tool loop; that is not the same as one tool call or a static QA example.

Source records

- [surge-enterprisebench-corecraft](https://sciencetostartup.com/research/data/sources/d/#source-add17.source.surge-enterprisebench-corecraft.lf83-85) Locator: Public primary source https://surgehq.ai/blog/enterprisebench-corecraft; exact revision body-sha256:06e3008dcf989c0d54aa90dda31ca01fc15d476f86fbb0415edb8d1a924c140e; raw response SHA256 06e3008dcf989c0d54aa90dda31ca01fc15d476f86fbb0415edb8d1a924c140e; complete retained UTF8/visible-text representation; one-based literal LF83-85 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > We ran
- [corecraft-paper](https://sciencetostartup.com/research/data/sources/f/#source-add17.source.corecraft-paper.p003.lf39-52) Locator: Public primary source https://arxiv.org/pdf/2602.16179v5; exact revision 2602.16179v5; raw response SHA256 17c8dea1085ca21673f859bc8da9d5a9417302d1338a38b542ec0714fa1f75f8; physical PDF page 3, separately extracted with pdftotext -layout UTF8; one-based literal LF39-52 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > 3.2    World

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  81176366-c62f-4125-8f52-641a75b6702b
- Author: pass · 12 Nov 2026
  normal-additional-seventeen-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  c1a14700-8f9c-48e3-a581-441759065d35

Approved evidence · As of 12 Nov 2026

[surge enterprisebench-corecraft](https://sciencetostartup.com/research/benchmarks/benchmark.surge.enterprisebench-corecraft/) · evaluates: CoreCraft’s v5 paper uses expert-authored completeness, correctness, constraint and format criteria; task-level success requires all criteria, while RL training rewards the fraction of criteria satisfied as judged by an LLM.

Permanent record ID: [candidate.add17.corecraft.rubrics.v2](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.add17.corecraft.rubrics.v2)

- A dense training reward is distinct from the strict end-to-end evaluation metric.

Source records

- [corecraft-paper](https://sciencetostartup.com/research/data/sources/1/#source-add17.source.corecraft-paper.p004.lf16-25) Locator: Public primary source https://arxiv.org/pdf/2602.16179v5; exact revision 2602.16179v5; raw response SHA256 17c8dea1085ca21673f859bc8da9d5a9417302d1338a38b542ec0714fa1f75f8; physical PDF page 4, separately extracted with pdftotext -layout UTF8; one-based literal LF16-25 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > 3.4    Rubric
- [corecraft-paper](https://sciencetostartup.com/research/data/sources/d/#source-add17.source.corecraft-paper.p007.lf1-29) Locator: Public primary source https://arxiv.org/pdf/2602.16179v5; exact revision 2602.16179v5; raw response SHA256 17c8dea1085ca21673f859bc8da9d5a9417302d1338a38b542ec0714fa1f75f8; physical PDF page 7, separately extracted with pdftotext -layout UTF8; one-based literal LF1-29 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > Reward Computation:

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  81176366-c62f-4125-8f52-641a75b6702b
- Author: pass · 12 Nov 2026
  normal-additional-seventeen-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  c1a14700-8f9c-48e3-a581-441759065d35

Approved evidence · As of 12 Nov 2026

[surge enterprisebench-corecraft](https://sciencetostartup.com/research/benchmarks/benchmark.surge.enterprisebench-corecraft/) · dataset size: CoreCraft’s paper describes one thousand training tasks and one hundred fifty held-out tasks from a random split of the same environment for its GLM 4.6 training experiment.

Permanent record ID: [candidate.add17.corecraft.training-split.v2](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.add17.corecraft.training-split.v2)

- The article explicitly distinguishes this held-out evaluation slice from the current benchmark task set; the split is not a claim that the entire evolving benchmark contains exactly 1,150 tasks.

Source records

- [corecraft-paper](https://sciencetostartup.com/research/data/sources/a/#source-add17.source.corecraft-paper.p006.lf27-48) Locator: Public primary source https://arxiv.org/pdf/2602.16179v5; exact revision 2602.16179v5; raw response SHA256 17c8dea1085ca21673f859bc8da9d5a9417302d1338a38b542ec0714fa1f75f8; physical PDF page 6, separately extracted with pdftotext -layout UTF8; one-based literal LF27-48 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > 5     Training
- [surge-enterprisebench-corecraft](https://sciencetostartup.com/research/data/sources/c/#source-add17.source.surge-enterprisebench-corecraft.lf156-161) Locator: Public primary source https://surgehq.ai/blog/enterprisebench-corecraft; exact revision body-sha256:06e3008dcf989c0d54aa90dda31ca01fc15d476f86fbb0415edb8d1a924c140e; raw response SHA256 06e3008dcf989c0d54aa90dda31ca01fc15d476f86fbb0415edb8d1a924c140e; complete retained UTF8/visible-text representation; one-based literal LF156-161 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > Training on

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  81176366-c62f-4125-8f52-641a75b6702b
- Author: pass · 12 Nov 2026
  normal-additional-seventeen-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  c1a14700-8f9c-48e3-a581-441759065d35

Approved evidence · As of 12 Nov 2026

[surge enterprisebench-corecraft](https://sciencetostartup.com/research/benchmarks/benchmark.surge.enterprisebench-corecraft/) · benchmark task: CoreCraft’s v5 paper defines a fictional PC-retailer customer-support world with persistent Docker state, more than 2,500 entities across fourteen types and twenty-three MCP tools spanning queries, communications and state-changing operations.

Permanent record ID: [candidate.add17.corecraft.world.v2](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.add17.corecraft.world.v2)

- The entity graph and tool inventory are environment components, not additional benchmark families or real customer records.

Source records

- [corecraft-paper](https://sciencetostartup.com/research/data/sources/2/#source-add17.source.corecraft-paper.p003.lf28-52) Locator: Public primary source https://arxiv.org/pdf/2602.16179v5; exact revision 2602.16179v5; raw response SHA256 17c8dea1085ca21673f859bc8da9d5a9417302d1338a38b542ec0714fa1f75f8; physical PDF page 3, separately extracted with pdftotext -layout UTF8; one-based literal LF28-52 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > 3     The
- [corecraft-paper](https://sciencetostartup.com/research/data/sources/6/#source-add17.source.corecraft-paper.p007.lf31-53) Locator: Public primary source https://arxiv.org/pdf/2602.16179v5; exact revision 2602.16179v5; raw response SHA256 17c8dea1085ca21673f859bc8da9d5a9417302d1338a38b542ec0714fa1f75f8; physical PDF page 7, separately extracted with pdftotext -layout UTF8; one-based literal LF31-53 inclusive (terminal empty line counted if present). Full declared span is supporting context; short literal excerpt is an anchor only.

  > 5.5    Environment

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  81176366-c62f-4125-8f52-641a75b6702b
- Author: pass · 12 Nov 2026
  normal-additional-seventeen-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  c1a14700-8f9c-48e3-a581-441759065d35

## Connected evidence

- [corecraft-paper](https://sciencetostartup.com/research/data/sources/2/#source-add17.source.corecraft-paper.p003.lf28-52)
- [corecraft-paper](https://sciencetostartup.com/research/data/sources/f/#source-add17.source.corecraft-paper.p003.lf39-52)
- [corecraft-paper](https://sciencetostartup.com/research/data/sources/1/#source-add17.source.corecraft-paper.p004.lf16-25)
- [corecraft-paper](https://sciencetostartup.com/research/data/sources/a/#source-add17.source.corecraft-paper.p006.lf27-48)
- [corecraft-paper](https://sciencetostartup.com/research/data/sources/d/#source-add17.source.corecraft-paper.p007.lf1-29)
- [corecraft-paper](https://sciencetostartup.com/research/data/sources/6/#source-add17.source.corecraft-paper.p007.lf31-53)
- [surge-enterprisebench-corecraft](https://sciencetostartup.com/research/data/sources/c/#source-add17.source.surge-enterprisebench-corecraft.lf156-161)
- [surge-enterprisebench-corecraft](https://sciencetostartup.com/research/data/sources/d/#source-add17.source.surge-enterprisebench-corecraft.lf83-85)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark.surge.enterprisebench-corecraft&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark.surge.enterprisebench-corecraft%2F&title=surge%20enterprisebench-corecraft#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark.surge.enterprisebench-corecraft%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark.surge.enterprisebench-corecraft%2F%20%C2%B7%20surge%20enterprisebench-corecraft) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
