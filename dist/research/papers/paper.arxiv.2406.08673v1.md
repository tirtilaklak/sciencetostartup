---
title: "HelpSteer2: Open-source dataset for training top-performing reward models (2406.08673v1)"
description: "HelpSteer2 (2406.08673v1): Each HelpSteer2 response initially receives three annotator ratings; if their helpfulness range exceeds two points, two more…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.2406.08673v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.2406.08673v1/"
last-updated: "2026-11-10"
---

# HelpSteer2: Open-source dataset for training top-performing reward models (2406.08673v1)

Approved evidence



paper.arxiv.2406.08673v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Scoped methods, data-collection or experiment claims were read from the exact pinned preprint version by separate author, source-verifier and adversarial AI invocations. The full cited contexts, including conditions and model/table identities, are bound to approved observations; actual partial/full/unread scopes are retained in review records. This is not a complete-paper, latest-version, corpus, proof, labor, supplier-performance or experiment-reproduction audit. Work and version remain distinct and contribute at most one reviewed paper work.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[2406.08673v1](https://arxiv.org/abs/2406.08673v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[HelpSteer2: Open-source dataset for training top-performing reward models (2406.08673v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2406.08673v1/) · paper method: Each HelpSteer2 response initially receives three annotator ratings; if their helpfulness range exceeds two points, two more annotators are recruited. The source reports a mean of 3.41 annotators per sample and approximately 1,000 US-based annotators engaged through Scale AI.

Permanent record ID: [cohort9.claim.helpsteer2.adaptive-redundancy](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort9.claim.helpsteer2.adaptive-redundancy)

Source records

- [HelpSteer2: Open-source dataset for training top-performing reward models](https://sciencetostartup.com/research/data/sources/c/#source-cohort9.source.helpsteer2.adaptive-redundancy) Locator: Exact pinned primary 2406.08673v1; 2.1 Response Annotation; physical p3 pdftotext-layout lines 21–44 (1-based). Literal anchor p3 line 32. PDF SHA-256 9c7754b5d099528a25e99c68c240474da68a1f4b287f753fdcc19139b691c943; text SHA-256 38e05e7130ad278ac25152807ca7aa174d9ebcf55dafdf0a6ab1abf7b626ad39.

  > 3.41 annotators

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

Approved evidence · As of 10 Nov 2026

[HelpSteer2: Open-source dataset for training top-performing reward models (2406.08673v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2406.08673v1/) · paper method: The workflow retains the three most-agreeing ratings from up to five, adds QA and removes responses whose helpfulness spread remains above two points. Approximately half of all collected annotations were excluded overall, leaving 21,362 responses to 10,681 prompts; helpfulness quadratic-weighted Cohen κ rises from 0.465 initially to 0.791 after postprocessing.

Permanent record ID: [cohort9.claim.helpsteer2.agreement-selection](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort9.claim.helpsteer2.agreement-selection)

- This is a multistage collection/filtering comparison, not a randomized estimate of any individual QA step; disagreement can reflect preference.

Source records

- [HelpSteer2: Open-source dataset for training top-performing reward models](https://sciencetostartup.com/research/data/sources/f/#source-cohort9.source.helpsteer2.agreement-selection) Locator: Exact pinned primary 2406.08673v1; 2.1 Postprocessing; physical p4 pdftotext-layout lines 1–24; physical p3 pdftotext-layout lines 46–52 (1-based). Literal anchor p4 line 10. PDF SHA-256 9c7754b5d099528a25e99c68c240474da68a1f4b287f753fdcc19139b691c943; text SHA-256 38e05e7130ad278ac25152807ca7aa174d9ebcf55dafdf0a6ab1abf7b626ad39.

  > most in agreement

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

Approved evidence · As of 10 Nov 2026

[HelpSteer2: Open-source dataset for training top-performing reward models (2406.08673v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2406.08673v1/) · paper method: With two-epoch regression reward-model training on HelpSteer2, global batch size 128, validation-loss checkpoint selection and model-specific learning-rate search, the paper reports RewardBench overall accuracy 88.8% for Llama 3 70B and 92.0% for Nemotron-4 340B; overall is the mean of four categories over 2,985 tasks and excludes optional Prior Sets.

Permanent record ID: [cohort9.claim.helpsteer2.rewardbench](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort9.claim.helpsteer2.rewardbench)

- This selected-version benchmark result is not reproduced here and is not a claim of current leaderboard rank.
- Reported training uses AdamW and MSE loss with ten warmup steps; selected constant learning rates are 2e-6 for 70B and 7e-7 for 340B, searched over {1,2,3,4,5}e-6 and {1,3,5,7,9}e-7 respectively.

Source records

- [HelpSteer2: Open-source dataset for training top-performing reward models](https://sciencetostartup.com/research/data/sources/d/#source-cohort9.source.helpsteer2.rewardbench) Locator: Exact pinned primary 2406.08673v1; 3 Reward Model; physical p5 pdftotext-layout lines 17–37; physical p6 pdftotext-layout lines 1–9 (1-based). Literal anchor p6 line 4. PDF SHA-256 9c7754b5d099528a25e99c68c240474da68a1f4b287f753fdcc19139b691c943; text SHA-256 38e05e7130ad278ac25152807ca7aa174d9ebcf55dafdf0a6ab1abf7b626ad39.

  > 88.8% Overall

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

Approved evidence · As of 10 Nov 2026

[HelpSteer2: Open-source dataset for training top-performing reward models (2406.08673v1)](https://sciencetostartup.com/research/papers/paper.arxiv.2406.08673v1/) · paper method: The limitations identify English-only and exclusively US-based annotation, possible cultural bias, uneven attribute combinations, compute-dependent tuning and uncertain transfer of conclusions from large language models to smaller models.

Permanent record ID: [cohort9.claim.helpsteer2.scope-limit](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort9.claim.helpsteer2.scope-limit)

Source records

- [HelpSteer2: Open-source dataset for training top-performing reward models](https://sciencetostartup.com/research/data/sources/c/#source-cohort9.source.helpsteer2.scope-limit) Locator: Exact pinned primary 2406.08673v1; Appendix A Limitations; physical p18 pdftotext-layout lines 3–16 (1-based). Literal anchor p18 line 4. PDF SHA-256 9c7754b5d099528a25e99c68c240474da68a1f4b287f753fdcc19139b691c943; text SHA-256 38e05e7130ad278ac25152807ca7aa174d9ebcf55dafdf0a6ab1abf7b626ad39.

  > English only

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  sts-paper-cohort9-adversarial-36b868b0-eac4-4282-a8d1-fcd67714feac
- Author: pass · 10 Nov 2026
  sts-paper-cohort9-author-b90dc664-68a1-4b3b-b450-822274885fad
- Source verifier: pass · 10 Nov 2026
  sts-paper-cohort9-source-verifier-9045aac8-34cf-4787-93a5-c13e34185b56

## Connected evidence

- [HelpSteer2: Open-source dataset for training top-performing reward models](https://sciencetostartup.com/research/data/sources/c/#source-cohort9.source.helpsteer2.adaptive-redundancy)
- [HelpSteer2: Open-source dataset for training top-performing reward models](https://sciencetostartup.com/research/data/sources/f/#source-cohort9.source.helpsteer2.agreement-selection)
- [HelpSteer2: Open-source dataset for training top-performing reward models](https://sciencetostartup.com/research/data/sources/d/#source-cohort9.source.helpsteer2.rewardbench)
- [HelpSteer2: Open-source dataset for training top-performing reward models](https://sciencetostartup.com/research/data/sources/c/#source-cohort9.source.helpsteer2.scope-limit)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.2406.08673v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.2406.08673v1%2F&title=HelpSteer2%3A%20Open-source%20dataset%20for%20training%20top-performing%20reward%20models%20%282406.08673v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.2406.08673v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.2406.08673v1%2F%20%C2%B7%20HelpSteer2%3A%20Open-source%20dataset%20for%20training%20top-performing%20reward%20models%20%282406.08673v1%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

human_feedback

**Modality**

text

**Origin**

public_primary_source

**Workflow**

annotation, quality_assurance, research_evaluation
