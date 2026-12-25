---
title: "Deduplicating Training Data Makes Language Models Better"
description: "Deduplicating Training Data Makes Language Models Better: The analysis did not distinguish harmful from innocuous or desirable memorization…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2107.06499/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2107.06499/"
last-updated: "2026-11-10"
---

# Deduplicating Training Data Makes Language Models Better

Approved evidence



paper.arxiv.2107.06499

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Substantive bounded primary methods/results/limitations source review is documented at 2107.06499v2. Exact/near duplicate filtering and memorization/attribution caveats establish deduplication workflow; lexical memorization is not a privacy-harm rate. Explicitv2header matches source version. Original author/source-verifier/adversarial receipts bind every exact approved fact; unread pages, unreplicated experiments and source conflicts remain recorded in the pinned dossier. This admission is for one logical paper work only.

**Review depth**

full source

**Disposition**

included

**arxiv**

[2107.06499](https://arxiv.org/abs/2107.06499)

## Approved findings

Approved evidence · As of 10 Nov 2026

The analysis did not distinguish harmful from innocuous or desirable memorization and did not evaluate negative effects of deduplication, including loss of attribution or tasks requiring memorization; deduplication alone cannot remove all privacy-sensitive data.

**Scope and reported basis**

**Exact primary version**

2107.06499v2

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2107.06499v2

**Paper work id**

paper.arxiv.2107.06499

Permanent record ID: [mandatory1.claim.arxiv.2107.06499.limitation](https://sciencetostartup.com/research/data/assertions/0/#assertion-mandatory1.claim.arxiv.2107.06499.limitation)

- Applies to the pinned primary version 2107.06499v2 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Deduplicating Training Data Makes Language Models Better — limitation context](https://sciencetostartup.com/research/data/sources/d/#source-mandatory1.source.arxiv.2107.06499.limitation.dcfa46d7aced) Locator: Physical PDF page 8; limitation context; excerpt on physical page 8 derived reading-text line 16

  > which could result in models that learn the content without its attached attribution. Deduplication is also not sufficient to remove privacy-sensitive data

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

Approved evidence · As of 10 Nov 2026

ExactSubstr uses suffix arrays to remove repeated substrings with a 50-BPE-token threshold; NearDup uses MinHash on 5-grams plus edit similarity greater than 0.8 to identify near-duplicate documents.

**Scope and reported basis**

**Exact primary version**

2107.06499v2

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2107.06499v2

**Paper work id**

paper.arxiv.2107.06499

Permanent record ID: [mandatory1.claim.arxiv.2107.06499.method](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory1.claim.arxiv.2107.06499.method)

- Applies to the pinned primary version 2107.06499v2 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Deduplicating Training Data Makes Language Models Better — method context](https://sciencetostartup.com/research/data/sources/5/#source-mandatory1.source.arxiv.2107.06499.method.dcfa46d7aced) Locator: Physical PDF pages 3,4; method context; excerpt on physical page 4 derived reading-text line 65

  > we identify two documents as duplicates if they are matched by the MinHash algorithm and their edit similarity is greater than 0.8.

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

Approved evidence · As of 10 Nov 2026

The duplication analysis uses the English part of Wiki-40B, LM1B, C4 and RealNews; these corpora had differing prior deduplication procedures, so prior cleaning did not ensure equivalent duplication rates.

**Scope and reported basis**

**Exact primary version**

2107.06499v2

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2107.06499v2

**Paper work id**

paper.arxiv.2107.06499

Permanent record ID: [mandatory1.claim.arxiv.2107.06499.provenance](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory1.claim.arxiv.2107.06499.provenance)

- Applies to the pinned primary version 2107.06499v2 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Deduplicating Training Data Makes Language Models Better — provenance context](https://sciencetostartup.com/research/data/sources/1/#source-mandatory1.source.arxiv.2107.06499.provenance.dcfa46d7aced) Locator: Physical PDF page 3; provenance context; excerpt on physical page 3 derived reading-text line 60

  > restricts itself to English datasets, we expect that non-English datasets suffer from similar issues and could likewise benefit from de-duplication. Wikipedia (Wiki-40B)

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

Approved evidence · As of 10 Nov 2026

For unprompted top-k sampling with k 50, the authors generated 100, 000 sequences up to 512 tokens and marked tokens within 50-token verbatim training matches as memorized; original-C4 models emitted over 1% memorized tokens, about ten times the deduplicated-model rate.

**Scope and reported basis**

**Exact primary version**

2107.06499v2

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.arxiv.2107.06499v2

**Paper work id**

paper.arxiv.2107.06499

Permanent record ID: [mandatory1.claim.arxiv.2107.06499.result](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.arxiv.2107.06499.result)

- Applies to the pinned primary version 2107.06499v2 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Deduplicating Training Data Makes Language Models Better — result context](https://sciencetostartup.com/research/data/sources/a/#source-mandatory1.source.arxiv.2107.06499.result.dcfa46d7aced) Locator: Physical PDF page 7; result context; excerpt on physical page 7 derived reading-text line 124

  > prompt sequence. We generate 100,000 samples, each up to 512 tokens in length (examples provided in the Appendix). For each generated token,

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

## Connected evidence

- [Deduplicating Training Data Makes Language Models Better — limitation context](https://sciencetostartup.com/research/data/sources/d/#source-mandatory1.source.arxiv.2107.06499.limitation.dcfa46d7aced)
- [Deduplicating Training Data Makes Language Models Better — method context](https://sciencetostartup.com/research/data/sources/5/#source-mandatory1.source.arxiv.2107.06499.method.dcfa46d7aced)
- [Deduplicating Training Data Makes Language Models Better — provenance context](https://sciencetostartup.com/research/data/sources/1/#source-mandatory1.source.arxiv.2107.06499.provenance.dcfa46d7aced)
- [Deduplicating Training Data Makes Language Models Better — result context](https://sciencetostartup.com/research/data/sources/a/#source-mandatory1.source.arxiv.2107.06499.result.dcfa46d7aced)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2107.06499&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2107.06499%2F&title=Deduplicating%20Training%20Data%20Makes%20Language%20Models%20Better#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2107.06499%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2107.06499%2F%20%C2%B7%20Deduplicating%20Training%20Data%20Makes%20Language%20Models%20Better) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
