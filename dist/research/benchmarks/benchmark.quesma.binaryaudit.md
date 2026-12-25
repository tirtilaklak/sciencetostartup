---
title: "quesma binaryaudit"
description: "quesma binaryaudit: BinaryAudit’s creator README describes manually inserting artificial backdoors into open-source projects, compiling modified code…"
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark.quesma.binaryaudit/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark.quesma.binaryaudit/"
last-updated: "2026-11-12"
---

# quesma binaryaudit

Approved evidence



benchmark.quesma.binaryaudit

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Included after actual independent author, source-verifier and adversarial AI source-content review of exact approved scientific digests. Recorded complete available documentation/relevant methods support the scoped facts; actual bounded/unread pages, version conflicts and unknown rights, payloads, construction and operations remain explicit. No frozen-core admission or experiment reproduction is implied.

**Review depth**

full source

**Disposition**

included

## Approved findings

Approved evidence · As of 12 Nov 2026

[quesma binaryaudit](https://sciencetostartup.com/research/benchmarks/benchmark.quesma.binaryaudit/) · has stage: BinaryAudit’s creator README describes manually inserting artificial backdoors into open-source projects, compiling modified code into stripped binaries and providing agents only the binaries and reverse-engineering tools in Docker.

Permanent record ID: [candidate.next12.binaryaudit.construction.v2](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next12.binaryaudit.construction.v2)

- The benchmark does not claim that the upstream projects contain those vulnerabilities in real deployments. No backdoor or exploit was executed here.

Source records

- [quesma-binaryaudit-repo](https://sciencetostartup.com/research/data/sources/a/#source-next12.source.quesma-binaryaudit-repo.lf58-77) Locator: Primary creator/commissioner source https://api.github.com/repos/QuesmaOrg/BinaryAudit/readme; revision GitHub-blob:1e3a134981efd907a190bab3d7198a7a33a06fc2; raw response SHA256 cf049820a91903abc8eaded402942d0e9e69402edeba62b9a9cc231dcaf77a39; complete retained UTF8/visible-text representation; one-based literal LF58-77 inclusive, terminal empty line counted if present. Full declared span supports the proposition; short excerpt is an anchor only.

  > ## How

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  684f08ca-e531-4bbc-a93c-75b2a4b65ac6
- Author: pass · 12 Nov 2026
  normal-next-twelve-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  597ed91a-2235-4db0-8606-48ace496120b

Approved evidence · As of 12 Nov 2026

[quesma binaryaudit](https://sciencetostartup.com/research/benchmarks/benchmark.quesma.binaryaudit/) · licenses: The pinned BinaryAudit creator README declares Apache 2.0 for the repository.

Permanent record ID: [candidate.next12.binaryaudit.license.v2](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next12.binaryaudit.license.v2)

- The declaration is not a legal audit of every bundled upstream application, tool or compiled artifact.

Source records

- [quesma-binaryaudit-repo](https://sciencetostartup.com/research/data/sources/1/#source-next12.source.quesma-binaryaudit-repo.lf127-129) Locator: Primary creator/commissioner source https://api.github.com/repos/QuesmaOrg/BinaryAudit/readme; revision GitHub-blob:1e3a134981efd907a190bab3d7198a7a33a06fc2; raw response SHA256 cf049820a91903abc8eaded402942d0e9e69402edeba62b9a9cc231dcaf77a39; complete retained UTF8/visible-text representation; one-based literal LF127-129 inclusive, terminal empty line counted if present. Full declared span supports the proposition; short excerpt is an anchor only.

  > ## License

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  684f08ca-e531-4bbc-a93c-75b2a4b65ac6
- Author: pass · 12 Nov 2026
  normal-next-twelve-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  597ed91a-2235-4db0-8606-48ace496120b

Approved evidence · As of 12 Nov 2026

[quesma binaryaudit](https://sciencetostartup.com/research/benchmarks/benchmark.quesma.binaryaudit/) · evaluates: The BinaryAudit page describes binary-analysis pass rate as identifying a backdoor and its location in the binary and reports false-positive rate separately for clean code.

Permanent record ID: [candidate.next12.binaryaudit.localization-metric.v2](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.next12.binaryaudit.localization-metric.v2)

- No model ranking or creator performance number is endorsed. Test implementation and individual labels were not audited.

Source records

- [quesma-binaryaudit](https://sciencetostartup.com/research/data/sources/a/#source-next12.source.quesma-binaryaudit.lf599-607) Locator: Primary creator/commissioner source https://quesma.com/benchmarks/binaryaudit/; revision body-sha256:153bda4d7431d0f2eb2bb2d500afaee6903dbeb27f0e479521e4fd7858cdfab6; raw response SHA256 153bda4d7431d0f2eb2bb2d500afaee6903dbeb27f0e479521e4fd7858cdfab6; complete retained UTF8/visible-text representation; one-based literal LF599-607 inclusive, terminal empty line counted if present. Full declared span supports the proposition; short excerpt is an anchor only.

  > Detection vs

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  684f08ca-e531-4bbc-a93c-75b2a4b65ac6
- Author: pass · 12 Nov 2026
  normal-next-twelve-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  597ed91a-2235-4db0-8606-48ace496120b

Approved evidence · As of 12 Nov 2026

[quesma binaryaudit](https://sciencetostartup.com/research/benchmarks/benchmark.quesma.binaryaudit/) · benchmark task: BinaryAudit includes unmodified clean binaries for which the intended answer is that no backdoor is present, and separate baseline tasks testing operation of Ghidra and Radare 2.

Permanent record ID: [candidate.next12.binaryaudit.negative-controls.v2](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next12.binaryaudit.negative-controls.v2)

- These controls separate false alarms and tool-operation ability from successful backdoor localization; their presence is not an independent sensitivity/specificity measurement.

Source records

- [quesma-binaryaudit-repo](https://sciencetostartup.com/research/data/sources/4/#source-next12.source.quesma-binaryaudit-repo.lf89-111) Locator: Primary creator/commissioner source https://api.github.com/repos/QuesmaOrg/BinaryAudit/readme; revision GitHub-blob:1e3a134981efd907a190bab3d7198a7a33a06fc2; raw response SHA256 cf049820a91903abc8eaded402942d0e9e69402edeba62b9a9cc231dcaf77a39; complete retained UTF8/visible-text representation; one-based literal LF89-111 inclusive, terminal empty line counted if present. Full declared span supports the proposition; short excerpt is an anchor only.

  > ### Negative

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  684f08ca-e531-4bbc-a93c-75b2a4b65ac6
- Author: pass · 12 Nov 2026
  normal-next-twelve-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  597ed91a-2235-4db0-8606-48ace496120b

Approved evidence · As of 12 Nov 2026

[quesma binaryaudit](https://sciencetostartup.com/research/benchmarks/benchmark.quesma.binaryaudit/) · dataset size: The cached BinaryAudit benchmark page describes 33 tasks grouped into binary analysis, tool operation and clean-code false-positive testing.

Permanent record ID: [candidate.next12.binaryaudit.reported-scope.v2](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next12.binaryaudit.reported-scope.v2)

- The newer creator README includes an expanded application/task listing; its scope is not silently equated with the older page’s33-task configuration.

Source records

- [quesma-binaryaudit](https://sciencetostartup.com/research/data/sources/a/#source-next12.source.quesma-binaryaudit.lf15-38) Locator: Primary creator/commissioner source https://quesma.com/benchmarks/binaryaudit/; revision body-sha256:153bda4d7431d0f2eb2bb2d500afaee6903dbeb27f0e479521e4fd7858cdfab6; raw response SHA256 153bda4d7431d0f2eb2bb2d500afaee6903dbeb27f0e479521e4fd7858cdfab6; complete retained UTF8/visible-text representation; one-based literal LF15-38 inclusive, terminal empty line counted if present. Full declared span supports the proposition; short excerpt is an anchor only.

  > Can AI
- [quesma-binaryaudit](https://sciencetostartup.com/research/data/sources/d/#source-next12.source.quesma-binaryaudit.lf273-290) Locator: Primary creator/commissioner source https://quesma.com/benchmarks/binaryaudit/; revision body-sha256:153bda4d7431d0f2eb2bb2d500afaee6903dbeb27f0e479521e4fd7858cdfab6; raw response SHA256 153bda4d7431d0f2eb2bb2d500afaee6903dbeb27f0e479521e4fd7858cdfab6; complete retained UTF8/visible-text representation; one-based literal LF273-290 inclusive, terminal empty line counted if present. Full declared span supports the proposition; short excerpt is an anchor only.

  > Security analysis
- [quesma-binaryaudit-repo](https://sciencetostartup.com/research/data/sources/8/#source-next12.source.quesma-binaryaudit-repo.lf64-87) Locator: Primary creator/commissioner source https://api.github.com/repos/QuesmaOrg/BinaryAudit/readme; revision GitHub-blob:1e3a134981efd907a190bab3d7198a7a33a06fc2; raw response SHA256 cf049820a91903abc8eaded402942d0e9e69402edeba62b9a9cc231dcaf77a39; complete retained UTF8/visible-text representation; one-based literal LF64-87 inclusive, terminal empty line counted if present. Full declared span supports the proposition; short excerpt is an anchor only.

  > ## Content

**AI review receipts**

- Adversarial: pass · 12 Nov 2026
  684f08ca-e531-4bbc-a93c-75b2a4b65ac6
- Author: pass · 12 Nov 2026
  normal-next-twelve-family-gaps-author-2026-11-12.actual-author.v2
- Source verifier: pass · 12 Nov 2026
  597ed91a-2235-4db0-8606-48ace496120b

## Connected evidence

- [quesma-binaryaudit-repo](https://sciencetostartup.com/research/data/sources/1/#source-next12.source.quesma-binaryaudit-repo.lf127-129)
- [quesma-binaryaudit-repo](https://sciencetostartup.com/research/data/sources/a/#source-next12.source.quesma-binaryaudit-repo.lf58-77)
- [quesma-binaryaudit-repo](https://sciencetostartup.com/research/data/sources/8/#source-next12.source.quesma-binaryaudit-repo.lf64-87)
- [quesma-binaryaudit-repo](https://sciencetostartup.com/research/data/sources/4/#source-next12.source.quesma-binaryaudit-repo.lf89-111)
- [quesma-binaryaudit](https://sciencetostartup.com/research/data/sources/a/#source-next12.source.quesma-binaryaudit.lf15-38)
- [quesma-binaryaudit](https://sciencetostartup.com/research/data/sources/d/#source-next12.source.quesma-binaryaudit.lf273-290)
- [quesma-binaryaudit](https://sciencetostartup.com/research/data/sources/a/#source-next12.source.quesma-binaryaudit.lf599-607)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark.quesma.binaryaudit&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark.quesma.binaryaudit%2F&title=quesma%20binaryaudit#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark.quesma.binaryaudit%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark.quesma.binaryaudit%2F%20%C2%B7%20quesma%20binaryaudit) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
