---
title: "FineWeb"
description: "FineWeb: The paper-described FineWeb release is produced from 96 Common Crawl snapshots and contains about 15 trillion GPT-2-tokenized tokens."
canonical: "https://sciencetostartup.com/research/datasets/dataset.fineweb/"
url: "https://sciencetostartup.com/research/datasets/dataset.fineweb/"
last-updated: "2026-11-10"
---

# FineWeb

Approved evidence



dataset.fineweb

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Reviewed within the pinned creator paper, with separate AI source and adversarial review of collection, filtering and generated-label scope. Access/rights beyond inspected documentation remain unknown.

**Review depth**

full source

**Disposition**

included

## Approved findings

Approved evidence · As of 10 Nov 2026

[FineWeb as described in 2406.17557v2](https://sciencetostartup.com/research/datasets/dataset.fineweb.paper-2406.17557v2/) · derived from: The paper-described FineWeb release is produced from 96 Common Crawl snapshots and contains about 15 trillion GPT-2-tokenized tokens.

Permanent record ID: [candidate.paperfull.fineweb.crawl-release-lineage](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.paperfull.fineweb.crawl-release-lineage)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- This is the release described by the pinned 2024 paper, not a current mutable Hub snapshot. Common Crawl sourcing does not establish a commercial supplier contract.

Source records

- [The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://sciencetostartup.com/research/data/sources/8/#source-source.pdf.arxiv.2406.17557v2.crawl-release-lineage) Locator: PDF p. 7; 3.7 The final FineWeb dataset, first paragraph

  > 96 Common Crawl snapshots

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

Approved evidence · As of 10 Nov 2026

[FineWeb as described in 2406.17557v2](https://sciencetostartup.com/research/datasets/dataset.fineweb.paper-2406.17557v2/) · paper method: The FineWeb datasheet states that the released dataset still includes significant numbers of documents that may be toxic or harmful.

Permanent record ID: [candidate.paperfull.fineweb.harmful-content-remains](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.paperfull.fineweb.harmful-content-remains)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- URL filtering and limited regex treatment of email/public IP addresses do not guarantee safety, absence of bias or full de-identification. This is a scoped author-reported limitation.

Source records

- [The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://sciencetostartup.com/research/data/sources/7/#source-source.pdf.arxiv.2406.17557v2.harmful-content-remains) Locator: PDF p. 19; A FineWeb Datasheet / Biases

  > toxic or contain harmful content

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

Approved evidence · As of 10 Nov 2026

[FineWeb as described in 2406.17557v2](https://sciencetostartup.com/research/datasets/dataset.fineweb.paper-2406.17557v2/) · filtered: The final FineWeb pipeline uses individual per-crawl MinHash deduplication.

Permanent record ID: [candidate.paperfull.fineweb.per-crawl-deduplication](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.paperfull.fineweb.per-crawl-deduplication)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- Section 3.4 (p.5) compares this with global MinHash. The paper’s empirical choice is scoped to its data/training/evaluation setup and does not prove global deduplication is universally worse.

Source records

- [The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://sciencetostartup.com/research/data/sources/d/#source-source.pdf.arxiv.2406.17557v2.per-crawl-deduplication) Locator: PDF p. 7; 3.7 The final FineWeb dataset, first paragraph

  > individual per-crawl MinHash

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

Approved evidence · As of 10 Nov 2026

[FineWeb-Edu as described in 2406.17557v2](https://sciencetostartup.com/research/datasets/dataset.fineweb-edu.paper-2406.17557v2/) · paper method: The FineWeb-Edu classifier is trained on 410,000 model-scored pages, with 50,000 held out for validation against the synthetic scores.

Permanent record ID: [candidate.paperfull.fineweb.synthetic-classifier-groundtruth](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.paperfull.fineweb.synthetic-classifier-groundtruth)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- A linear regressor uses frozen Snowflake-arctic-embed-m representations; score threshold 3 is selected. The reported F1 validates agreement with Llama annotations, not agreement with independent human educators.

Source records

- [The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://sciencetostartup.com/research/data/sources/b/#source-source.pdf.arxiv.2406.17557v2.synthetic-classifier-groundtruth) Locator: PDF p. 8; 4 FineWeb-Edu, third paragraph

  > 410,000

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

Approved evidence · As of 10 Nov 2026

[FineWeb-Edu as described in 2406.17557v2](https://sciencetostartup.com/research/datasets/dataset.fineweb-edu.paper-2406.17557v2/) · paper method: Llama-3-70B-Instruct assigns educational-quality scores from zero to five to 460,000 sampled webpages used to develop FineWeb-Edu filtering.

Permanent record ID: [candidate.paperfull.fineweb.synthetic-educational-labels](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.paperfull.fineweb.synthetic-educational-labels)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- These are synthetic model annotations. The educational rubric emphasizes primary/grade-school content; no human labelling vendor is established by this step.

Source records

- [The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://sciencetostartup.com/research/data/sources/2/#source-source.pdf.arxiv.2406.17557v2.synthetic-educational-labels) Locator: PDF p. 8; 4 FineWeb-Edu, second paragraph

  > Llama-3-70B-Instruct

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

Approved evidence · As of 10 Nov 2026

[The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://sciencetostartup.com/research/papers/paper.arxiv.2406.17557/) documents [FineWeb](https://sciencetostartup.com/research/datasets/dataset.fineweb/).

Permanent record ID: [claim.fineweb.crawl-lineage](https://sciencetostartup.com/research/data/assertions/3/#assertion-claim.fineweb.crawl-lineage)

- Author-reported method or dataset description from the version-specific abstract; not an independent replication.

Source records

- [The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://sciencetostartup.com/research/data/sources/2/#source-source.arxiv.2406.17557v2) Locator: Abstract, FineWeb description

  > a 15-trillion token dataset derived from 96 Common Crawl snapshots

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/adversarial_evidence:2026-11-09
- Author: pass · 9 Nov 2026
  codex-research-evidence-author-2026-11-09
- Source verifier: pass · 9 Nov 2026
  /root/source_verifier:2026-11-09

## Connected evidence

- [The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://sciencetostartup.com/research/data/sources/2/#source-source.arxiv.2406.17557v2)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=dataset.fineweb&edition=research-2026-11-12.1&record=%2Fresearch%2Fdatasets%2Fdataset.fineweb%2F&title=FineWeb#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20dataset.fineweb%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fdatasets%2Fdataset.fineweb%2F%20%C2%B7%20FineWeb) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Modality**

text
