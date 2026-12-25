---
title: "Training language models to follow instructions with human feedback"
description: "Training language models to follow instructions with human feedback: Reward-model data collection presents human labelers with 4 to 9 model responses…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2203.02155/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2203.02155/"
last-updated: "2026-11-10"
---

# Training language models to follow instructions with human feedback

Approved evidence



paper.arxiv.2203.02155

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Substantive methods, results and limitations in the pinned full paper received separate author, source-verifier and adversarial reads. Only individually passing assertions are imported; quarantined conclusions remain excluded.

**Review depth**

full source

**Disposition**

included

**arxiv**

[2203.02155](https://arxiv.org/abs/2203.02155)

**doi**

[10.48550/arXiv.2203.02155](https://doi.org/10.48550/arXiv.2203.02155)

## Approved findings

Approved evidence · As of 10 Nov 2026

[Training language models to follow instructions with human feedback (arXiv 2203.02155v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2203.02155v1/) · human annotation: Reward-model data collection presents human labelers with 4 to 9 model responses to rank for a prompt.

Permanent record ID: [candidate.paperfull.instructgpt.human-ranking-sets](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.paperfull.instructgpt.human-ranking-sets)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- Pairwise comparisons derived from a single ranked set are correlated; they are not independent human judgements for each pair.

Source records

- [Training language models to follow instructions with human feedback](https://sciencetostartup.com/research/data/sources/5/#source-source.pdf.arxiv.2203.02155v1.human-ranking-sets) Locator: PDF p. 8; 3.5 Models / Reward modeling, second paragraph

  > responses to rank

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

Approved evidence · As of 10 Nov 2026

[Training language models to follow instructions with human feedback (arXiv 2203.02155v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2203.02155v1/) · paper method: The paper’s prompt dataset primarily uses prompts submitted to early InstructGPT through the OpenAI API Playground.

Permanent record ID: [candidate.paperfull.instructgpt.playground-prompts](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.paperfull.instructgpt.playground-prompts)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- The authors explicitly exclude production API customer data; labeler-written prompts bootstrap collection. This is the paper-described 2022 workflow.

Source records

- [Training language models to follow instructions with human feedback](https://sciencetostartup.com/research/data/sources/7/#source-source.pdf.arxiv.2203.02155v1.playground-prompts) Locator: PDF p. 6; 3.2 Dataset, first paragraph

  > Playground interface

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

Approved evidence · As of 10 Nov 2026

[Training language models to follow instructions with human feedback (arXiv 2203.02155v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2203.02155v1/) · paper method: Most comparisons in this workflow are labelled by one contractor for cost reasons.

Permanent record ID: [candidate.paperfull.instructgpt.single-contractor-comparisons](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.paperfull.instructgpt.single-contractor-comparisons)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- The authors identify repeated labelling as a possible improvement for detecting disagreements; this statement does not apply to every evaluation or all future InstructGPT collection.

Source records

- [Training language models to follow instructions with human feedback](https://sciencetostartup.com/research/data/sources/3/#source-source.pdf.arxiv.2203.02155v1.single-contractor-comparisons) Locator: PDF p. 19; 5.3 Limitations / Methodology, second paragraph

  > only labeled by 1 contractor

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

Approved evidence · As of 10 Nov 2026

[Training language models to follow instructions with human feedback (arXiv 2203.02155v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2203.02155v1/) · paper method: The PPO prompt dataset is used as RLHF input without per-prompt human labels.

Permanent record ID: [candidate.paperfull.instructgpt.unlabelled-ppo-inputs](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.paperfull.instructgpt.unlabelled-ppo-inputs)

- **Original author-stage note:** Author-reported, version-specific full-source finding; not independently replicated or approved. **Later AI checks:** source verification passed 9 Nov 2026; adversarial review passed 9 Nov 2026.
- This concerns PPO input prompts. Human demonstrations and rankings are separate SFT and reward-model stages; the learned reward supplies PPO feedback.

Source records

- [Training language models to follow instructions with human feedback](https://sciencetostartup.com/research/data/sources/e/#source-source.pdf.arxiv.2203.02155v1.unlabelled-ppo-inputs) Locator: PDF p. 7; 3.2 Dataset, paragraph beginning From these prompts

  > without any human labels

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  sts-paper-adversarial-96df2810-c3a2-4408-afbf-d8a7d5619708
- Author: pass · 9 Nov 2026
  sts-paper-author-bf07d28d-6b70-4a23-9e47-91dc79e7f5a7
- Source verifier: pass · 9 Nov 2026
  sts-paper-source-verifier-ea56cf14-3454-4faa-8702-323166305b44

Approved evidence · As of 10 Nov 2026

[Training language models to follow instructions with human feedback](https://sciencetostartup.com/research/papers/paper.arxiv.2203.02155/) · paper method: The authors describe collecting human rankings of model outputs as part of their instruction-following training method.

Permanent record ID: [claim.instructgpt.human-rankings](https://sciencetostartup.com/research/data/assertions/0/#assertion-claim.instructgpt.human-rankings)

- Author-reported method or dataset description from the version-specific abstract; not an independent replication.

Source records

- [Training language models to follow instructions with human feedback](https://sciencetostartup.com/research/data/sources/4/#source-source.arxiv.2203.02155v1) Locator: Abstract, human ranking stage

  > We then collect a dataset of rankings of model outputs

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/adversarial_evidence:2026-11-09
- Author: pass · 9 Nov 2026
  codex-research-evidence-author-2026-11-09
- Source verifier: pass · 9 Nov 2026
  /root/source_verifier:2026-11-09

## Connected evidence

- [Training language models to follow instructions with human feedback](https://sciencetostartup.com/research/data/sources/4/#source-source.arxiv.2203.02155v1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2203.02155&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2203.02155%2F&title=Training%20language%20models%20to%20follow%20instructions%20with%20human%20feedback#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2203.02155%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2203.02155%2F%20%C2%B7%20Training%20language%20models%20to%20follow%20instructions%20with%20human%20feedback) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Modality**

text
