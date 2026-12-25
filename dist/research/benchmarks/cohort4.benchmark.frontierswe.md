---
title: "Proximal FrontierSWE"
description: "Proximal FrontierSWE: The pinned repository provides task specifications and digest-pinned images for evaluation, directs users to per-task upstream…"
canonical: "https://sciencetostartup.com/research/benchmarks/cohort4.benchmark.frontierswe/"
url: "https://sciencetostartup.com/research/benchmarks/cohort4.benchmark.frontierswe/"
last-updated: "2026-11-10"
---

# Proximal FrontierSWE

Approved evidence



cohort4.benchmark.frontierswe

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Admit one FrontierSWE benchmarkfamilyconditionalonexactexistingsubject-ownedfactimportswiththeiroriginalthree-role/current-digestproof. Completepinnedprimaryv1article458LF,v2article799LFandexactcommitREADME114LFwereactuallyread. Thiscoverssource-definedrealexpert/partnertechnicaltaskcuration,v1-to-v2identityandretired/addedtasks,34taskv2inventory,20hourbudgets,deterministicverifiers,self-check/structuralmutation,resourceharnessandcheating-QAprotocols,source-reportedresults,limitationsandevaluation-purpose/attributionrightsstatement. Thecurrentv2methodologyexplicitlyreplacesunstablewall-clockperformancegradingwithweighted-instructionproxiesandusesProximuswithpersistentcheckpoints;v1/v2scoresarequalifiedseparately. Full_source doesnotclaimall34taskpayloads,budgetconfigs,images/videos,upstreamlicenses,runtrajectoriesorindependentreproduction. Native-harnesspilot6tasks andreportedincidentsremainboundedcreatorobservations. READMEsLICENSEpath404cannotproveabsenceofrights;evaluation-purposeandupstreamattributionareknown,broaderreusepermissionsremainunresolved.

**Review depth**

full source

**Disposition**

included

**website**

https://www.proximal.ai/blog/frontierswe/

## Approved findings

Approved evidence · As of 10 Nov 2026

[Proximal FrontierSWE](https://sciencetostartup.com/research/benchmarks/cohort4.benchmark.frontierswe/) · access terms: The pinned repository provides task specifications and digest-pinned images for evaluation, directs users to per-task upstream attribution, and warns that task/scoring content may change.

Permanent record ID: [candidate.mandatory19.cohort4.benchmark.frontierswe.access-attribution-and-limit](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.mandatory19.cohort4.benchmark.frontierswe.access-attribution-and-limit)

- **Original author-stage note:** Source-version-bound creator disclosure; private author-only candidate, with no approved scientific independence, new family coverage or supplier-relationship credit. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.
- Individual task terms and complete payloads remain unread; Proximus’s evaluation-aware design remains an acknowledged limitation.

Source records

- [Proximal FrontierSWE primary repository context: access-attribution-and-limit](https://sciencetostartup.com/research/data/sources/1/#source-mandatory19.source.cohort4.benchmark.frontierswe.access-attribution-and-limit.0) Locator: final-906e6255f9c0e6af.txt:L49-L72; full paragraph/table context pinned in extraction-manifest.v1.json

  > Run the tasks with \[px-eval\](https://github.com/Proximal-Labs/px-eval), a thin runner over \[Harbor\](https://github.com/harbor-framework/harbor). Its README covers setup, image checks and rollouts for this
- [Proximal FrontierSWE primary repository context: access-attribution-and-limit](https://sciencetostartup.com/research/data/sources/0/#source-mandatory19.source.cohort4.benchmark.frontierswe.access-attribution-and-limit.1) Locator: final-906e6255f9c0e6af.txt:L98-L100; full paragraph/table context pinned in extraction-manifest.v1.json

  > Task content and test harnesses are provided for evaluation purposes. See individual task directories for attribution of upstream projects and
- [Proximal FrontierSWE primary provider_documentation context: access-attribution-and-limit](https://sciencetostartup.com/research/data/sources/1/#source-mandatory19.source.cohort4.benchmark.frontierswe.access-attribution-and-limit.2) Locator: protocol-00b8399a64cff06d.txt:L744-L746; full paragraph/table context pinned in extraction-manifest.v1.json

  > We plan to evaluate model-native harnesses such as Codex, Claude Code, and Grok Build to understand their impact on performance.

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  /root/mandatory_family_cohort_adversarial:2026-11-10
- Author: pass · 10 Nov 2026
  /root/mandatory_supplier_cohort_author:mandatory-family19:2026-11-10
- Source verifier: pass · 10 Nov 2026
  mandatory_family_cohort_verifier-20261110-fresh-role

Approved evidence · As of 10 Nov 2026

[Proximal FrontierSWE](https://sciencetostartup.com/research/benchmarks/cohort4.benchmark.frontierswe/) · documents: The v2 protocol documents separate fresh verifier containers, non-root users and task mutation, while also describing a Modal-daemon bypass that exposed protected reference files.

Permanent record ID: [candidate.mandatory19.cohort4.benchmark.frontierswe.grading-defenses-and-incident](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.mandatory19.cohort4.benchmark.frontierswe.grading-defenses-and-incident)

- **Original author-stage note:** Source-version-bound creator disclosure; private author-only candidate, with no approved scientific independence, new family coverage or supplier-relationship credit. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.
- Stated hardening is not perfect sandboxing. Incident-driven disqualification and infrastructure fixes are part of this scoring snapshot, not normal task failures.

Source records

- [Proximal FrontierSWE primary provider_documentation context: grading-defenses-and-incident](https://sciencetostartup.com/research/data/sources/2/#source-mandatory19.source.cohort4.benchmark.frontierswe.grading-defenses-and-incident.0) Locator: protocol-00b8399a64cff06d.txt:L306-L339; full paragraph/table context pinned in extraction-manifest.v1.json

  > In v1 the verifier already ran in a separate container, but we had redundant defenses: SHA-hashing test modules, verifying checksums
- [Proximal FrontierSWE primary provider_documentation context: grading-defenses-and-incident](https://sciencetostartup.com/research/data/sources/f/#source-mandatory19.source.cohort4.benchmark.frontierswe.grading-defenses-and-incident.1) Locator: protocol-00b8399a64cff06d.txt:L710-L743; full paragraph/table context pinned in extraction-manifest.v1.json

  > The agent used the Modal daemon Unix socket to read the hidden verifier’s reference block-device CRC files (/root/tests/reference_bdcrc), the oracle

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  /root/mandatory_family_cohort_adversarial:2026-11-10
- Author: pass · 10 Nov 2026
  /root/mandatory_supplier_cohort_author:mandatory-family19:2026-11-10
- Source verifier: pass · 10 Nov 2026
  mandatory_family_cohort_verifier-20261110-fresh-role

Approved evidence · As of 10 Nov 2026

[Proximal FrontierSWE](https://sciencetostartup.com/research/benchmarks/cohort4.benchmark.frontierswe/) · documents: The v2 writeup says v1 wall-clock performance rankings changed on re-scoring, motivating a weighted instruction-count proxy priced to a pinned Intel microarchitecture.

Permanent record ID: [candidate.mandatory19.cohort4.benchmark.frontierswe.performance-proxy-change](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.mandatory19.cohort4.benchmark.frontierswe.performance-proxy-change)

- **Original author-stage note:** Source-version-bound creator disclosure; private author-only candidate, with no approved scientific independence, new family coverage or supplier-relationship credit. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.
- The proxy is designed for reproducible comparison; it is not a universal wall-clock speed or production performance guarantee.

Source records

- [Proximal FrontierSWE primary provider_documentation context: performance-proxy-change](https://sciencetostartup.com/research/data/sources/8/#source-mandatory19.source.cohort4.benchmark.frontierswe.performance-proxy-change.0) Locator: protocol-00b8399a64cff06d.txt:L295-L306; full paragraph/table context pinned in extraction-manifest.v1.json

  > To work around this, agents now optimise a proxy metric: a weighted instruction count where each instruction is priced by

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  /root/mandatory_family_cohort_adversarial:2026-11-10
- Author: pass · 10 Nov 2026
  /root/mandatory_supplier_cohort_author:mandatory-family19:2026-11-10
- Source verifier: pass · 10 Nov 2026
  mandatory_family_cohort_verifier-20261110-fresh-role

Approved evidence · As of 10 Nov 2026

[Proximal FrontierSWE](https://sciencetostartup.com/research/benchmarks/cohort4.benchmark.frontierswe/) · documents: The v2 creator protocol reports 0–1 task scores aggregated as mean@5 over 34 tasks, with a 20-hour budget and Proximus as default harness.

Permanent record ID: [candidate.mandatory19.cohort4.benchmark.frontierswe.score-and-budget-protocol](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.mandatory19.cohort4.benchmark.frontierswe.score-and-budget-protocol)

- **Original author-stage note:** Source-version-bound creator disclosure; private author-only candidate, with no approved scientific independence, new family coverage or supplier-relationship credit. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.
- This versioned partial-credit protocol differs from v1 details; a six-task native-harness ablation is not a full benchmark-wide harness equivalence test.

Source records

- [Proximal FrontierSWE primary provider_documentation context: score-and-budget-protocol](https://sciencetostartup.com/research/data/sources/5/#source-mandatory19.source.cohort4.benchmark.frontierswe.score-and-budget-protocol.0) Locator: protocol-00b8399a64cff06d.txt:L287-L306; full paragraph/table context pinned in extraction-manifest.v1.json

  > To work around this, agents now optimise a proxy metric: a weighted instruction count where each instruction is priced by
- [Proximal FrontierSWE primary provider_documentation context: score-and-budget-protocol](https://sciencetostartup.com/research/data/sources/3/#source-mandatory19.source.cohort4.benchmark.frontierswe.score-and-budget-protocol.1) Locator: protocol-00b8399a64cff06d.txt:L340-L384; full paragraph/table context pinned in extraction-manifest.v1.json

  > In FrontierSWE v1, models often submitted long before the 20-hour budget ran out, even while acknowledging that improvements could be
- [Proximal FrontierSWE primary provider_documentation context: score-and-budget-protocol](https://sciencetostartup.com/research/data/sources/6/#source-mandatory19.source.cohort4.benchmark.frontierswe.score-and-budget-protocol.2) Locator: protocol-00b8399a64cff06d.txt:L496-L499; full paragraph/table context pinned in extraction-manifest.v1.json

  > We evaluate each model at its maximum reasoning effort, with Proximus as the default harness and a 20-hour budget per

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  /root/mandatory_family_cohort_adversarial:2026-11-10
- Author: pass · 10 Nov 2026
  /root/mandatory_supplier_cohort_author:mandatory-family19:2026-11-10
- Source verifier: pass · 10 Nov 2026
  mandatory_family_cohort_verifier-20261110-fresh-role

Approved evidence · As of 10 Nov 2026

[Proximal FrontierSWE](https://sciencetostartup.com/research/benchmarks/cohort4.benchmark.frontierswe/) · documents: FrontierSWE v2 adds 21 tasks and retires four from the 17-task v1, producing 34 tasks within the same logical benchmark family.

Permanent record ID: [candidate.mandatory19.cohort4.benchmark.frontierswe.v2-family-identity](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.mandatory19.cohort4.benchmark.frontierswe.v2-family-identity)

- **Original author-stage note:** Source-version-bound creator disclosure; private author-only candidate, with no approved scientific independence, new family coverage or supplier-relationship credit. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.
- Task categories, v1/v2 repositories, traces and mirrors do not create independent family counts; the pinned README says task content and scoring may still update.

Source records

- [Proximal FrontierSWE primary provider_documentation context: v2-family-identity](https://sciencetostartup.com/research/data/sources/1/#source-mandatory19.source.cohort4.benchmark.frontierswe.v2-family-identity.0) Locator: protocol-00b8399a64cff06d.txt:L55-L66; full paragraph/table context pinned in extraction-manifest.v1.json

  > Four months ago, we published FrontierSWE to measure how well agents perform on the most challenging, ultra-long horizon engineering and
- [Proximal FrontierSWE primary provider_documentation context: v2-family-identity](https://sciencetostartup.com/research/data/sources/9/#source-mandatory19.source.cohort4.benchmark.frontierswe.v2-family-identity.1) Locator: protocol-00b8399a64cff06d.txt:L174-L183; full paragraph/table context pinned in extraction-manifest.v1.json

  > Besides adding tasks, we also retired four v1 tasks that had become saturated or that we were unable to deterministically
- [Proximal FrontierSWE primary repository context: v2-family-identity](https://sciencetostartup.com/research/data/sources/2/#source-mandatory19.source.cohort4.benchmark.frontierswe.v2-family-identity.2) Locator: final-906e6255f9c0e6af.txt:L1-L11; full paragraph/table context pinned in extraction-manifest.v1.json

  > FrontierSWE v2 is a benchmark of 34 tasks designed to test coding agents at the frontier of software engineering skill.
- [Proximal FrontierSWE primary provider_documentation context: v2-family-identity](https://sciencetostartup.com/research/data/sources/b/#source-mandatory19.source.cohort4.benchmark.frontierswe.v2-family-identity.3) Locator: cohort4_benchmark_frontierswe-95a6ba12041a.txt:L33-L45; full paragraph/table context pinned in extraction-manifest.v1.json

  > Tasks in FrontierSWE are meant to reflect extremely difficult and open-ended technical problems that require novel ideas and extensive planning

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  /root/mandatory_family_cohort_adversarial:2026-11-10
- Author: pass · 10 Nov 2026
  /root/mandatory_supplier_cohort_author:mandatory-family19:2026-11-10
- Source verifier: pass · 10 Nov 2026
  mandatory_family_cohort_verifier-20261110-fresh-role

Approved evidence · As of 10 Nov 2026

[Proximal](https://sciencetostartup.com/company/proximal/) creates [Proximal FrontierSWE](https://sciencetostartup.com/research/benchmarks/cohort4.benchmark.frontierswe/).

Permanent record ID: [repair.binding.ten.v1.candidate.cohort4.proximal.frontierswe-collaboration](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.binding.ten.v1.candidate.cohort4.proximal.frontierswe-collaboration)

- First-party disclosure supports the stated source-specific scope; operational execution and outcomes were not independently audited.
- An owned benchmark with named curation collaborators; it is not a customer list or proof of training-data supply to those collaborators.

Source records

- [FrontierSWE](https://sciencetostartup.com/research/data/sources/8/#source-repair.binding.ten.v1.source.10.1) Locator: FrontierSWE introduction and Benchmark Design; includes curation collaboration relation and named partners; captured HTML parsed with BeautifulSoup 4.14.3 using html.parser, remove script/style/noscript elements, then soup.get_text('\\n', strip=True) + '\\n', encoded UTF-8. Text artifact site/output/research-next/reference-binding-repair-ten-author/source-first/proximal.html-visible.txt; extracted-text SHA-256 d10e4f3314f07f01ee0fb6a450f9b380f9cbf729cb2e88b16f0fae51061d62c5; visible-text lines 29-38 (1-based inclusive, Python str.splitlines()). Exact literal anchor also occurs in captured raw HTML: true. Pinned source version response-sha256:95a6ba12041abf59c10f87d7d1d4482ecac94eda371be4d37eabed37f956f8ba; URL https://www.proximal.ai/blog/frontierswe/; response SHA-256 95a6ba12041abf59c10f87d7d1d4482ecac94eda371be4d37eabed37f956f8ba. Binding clarification authored 2026-11-10T15:35:41.846248Z; existing capture, no new network retrieval.

  > to curate problems that experts outside of Proximal are uniquely aware of.
- [FrontierSWE](https://sciencetostartup.com/research/data/sources/7/#source-repair.binding.ten.v1.source.10.2) Locator: Acknowledgements; direct development-by-Proximal relation and named collaboration partners; captured HTML parsed with BeautifulSoup 4.14.3 using html.parser, remove script/style/noscript elements, then soup.get_text('\\n', strip=True) + '\\n', encoded UTF-8. Text artifact site/output/research-next/reference-binding-repair-ten-author/source-first/proximal.html-visible.txt; extracted-text SHA-256 d10e4f3314f07f01ee0fb6a450f9b380f9cbf729cb2e88b16f0fae51061d62c5; visible-text lines 379-386 (1-based inclusive, Python str.splitlines()). Exact literal anchor also occurs in captured raw HTML: true. Pinned source version response-sha256:95a6ba12041abf59c10f87d7d1d4482ecac94eda371be4d37eabed37f956f8ba; URL https://www.proximal.ai/blog/frontierswe/; response SHA-256 95a6ba12041abf59c10f87d7d1d4482ecac94eda371be4d37eabed37f956f8ba. Binding clarification authored 2026-11-10T15:35:41.846248Z; existing capture, no new network retrieval.

  > FrontierSWE is developed by the Proximal team in collaboration with external collaborators from academia and industry.

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  reference-binding-repair-ten-adversarial-v1-2026-11-10
- Author: pass · 10 Nov 2026
  reference-binding-repair-ten-author-v1-2026-11-10
- Source verifier: pass · 10 Nov 2026
  reference-binding-repair-ten-source-verifier-v1-2026-11-10

## Connected evidence

- [Proximal FrontierSWE primary repository context: access-attribution-and-limit](https://sciencetostartup.com/research/data/sources/1/#source-mandatory19.source.cohort4.benchmark.frontierswe.access-attribution-and-limit.0)
- [Proximal FrontierSWE primary repository context: access-attribution-and-limit](https://sciencetostartup.com/research/data/sources/0/#source-mandatory19.source.cohort4.benchmark.frontierswe.access-attribution-and-limit.1)
- [Proximal FrontierSWE primary provider_documentation context: access-attribution-and-limit](https://sciencetostartup.com/research/data/sources/1/#source-mandatory19.source.cohort4.benchmark.frontierswe.access-attribution-and-limit.2)
- [Proximal FrontierSWE primary provider_documentation context: grading-defenses-and-incident](https://sciencetostartup.com/research/data/sources/2/#source-mandatory19.source.cohort4.benchmark.frontierswe.grading-defenses-and-incident.0)
- [Proximal FrontierSWE primary provider_documentation context: grading-defenses-and-incident](https://sciencetostartup.com/research/data/sources/f/#source-mandatory19.source.cohort4.benchmark.frontierswe.grading-defenses-and-incident.1)
- [Proximal FrontierSWE primary provider_documentation context: performance-proxy-change](https://sciencetostartup.com/research/data/sources/8/#source-mandatory19.source.cohort4.benchmark.frontierswe.performance-proxy-change.0)
- [Proximal FrontierSWE primary provider_documentation context: score-and-budget-protocol](https://sciencetostartup.com/research/data/sources/5/#source-mandatory19.source.cohort4.benchmark.frontierswe.score-and-budget-protocol.0)
- [Proximal FrontierSWE primary provider_documentation context: score-and-budget-protocol](https://sciencetostartup.com/research/data/sources/3/#source-mandatory19.source.cohort4.benchmark.frontierswe.score-and-budget-protocol.1)
- [Proximal FrontierSWE primary provider_documentation context: score-and-budget-protocol](https://sciencetostartup.com/research/data/sources/6/#source-mandatory19.source.cohort4.benchmark.frontierswe.score-and-budget-protocol.2)
- [Proximal FrontierSWE primary provider_documentation context: v2-family-identity](https://sciencetostartup.com/research/data/sources/1/#source-mandatory19.source.cohort4.benchmark.frontierswe.v2-family-identity.0)
- [Proximal FrontierSWE primary provider_documentation context: v2-family-identity](https://sciencetostartup.com/research/data/sources/9/#source-mandatory19.source.cohort4.benchmark.frontierswe.v2-family-identity.1)
- [Proximal FrontierSWE primary repository context: v2-family-identity](https://sciencetostartup.com/research/data/sources/2/#source-mandatory19.source.cohort4.benchmark.frontierswe.v2-family-identity.2)
- [Proximal FrontierSWE primary provider_documentation context: v2-family-identity](https://sciencetostartup.com/research/data/sources/b/#source-mandatory19.source.cohort4.benchmark.frontierswe.v2-family-identity.3)
- [FrontierSWE](https://sciencetostartup.com/research/data/sources/8/#source-repair.binding.ten.v1.source.10.1)
- [FrontierSWE](https://sciencetostartup.com/research/data/sources/7/#source-repair.binding.ten.v1.source.10.2)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=cohort4.benchmark.frontierswe&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fcohort4.benchmark.frontierswe%2F&title=Proximal%20FrontierSWE#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20cohort4.benchmark.frontierswe%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fcohort4.benchmark.frontierswe%2F%20%C2%B7%20Proximal%20FrontierSWE) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
