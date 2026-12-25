---
title: "Light-R1 training data family"
description: "Light-R1 training data family: Light claims exact- or N-gram-based decontamination and names AIME24/25, MATH-500 and GPQA Diamond as target reasoning…"
canonical: "https://sciencetostartup.com/research/datasets/dataset.light-r1/"
url: "https://sciencetostartup.com/research/datasets/dataset.light-r1/"
last-updated: "2026-11-12"
---

# Light-R1 training data family

Approved evidence



dataset.light-r1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

This existing independently source-qualified family now has separate actual author, source-verifier and adversarial reviews of complete pinned creator-card text and exact substantive provenance, workflow, schema, access/rights declarations and limitations. The inspected README revision is documentation identity, not a verified download/recount or immutable inventory of the dataset payload. Configurations, stages, models and regenerated traces do not add families. No paper/code/media/payload, experimental performance, upstream-rights clearance or operational execution audit is represented. Original unsuccessful hypotheses and real negative reviews remain candidates.

**Review depth**

full source

**Disposition**

included

**family**

dataset.light-r1

## Approved findings

Approved evidence · As of 12 Nov 2026

[Light-R1 training data family](https://sciencetostartup.com/research/datasets/dataset.light-r1/) · has stage: Light claims exact- or N-gram-based decontamination and names AIME24/25, MATH-500 and GPQA Diamond as target reasoning benchmarks.

Permanent record ID: [candidate.distill5.light.decontamination-procedure-and-warning.v1](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.distill5.light.decontamination-procedure-and-warning.v1)

- The same discussion warns that MATH-500 is compromised by identical or numerically altered questions in public data; this is not silently converted into an exact contamination count for Light's released payload.
- Creator filtering does not establish an independently contamination-free corpus, particularly for upstream pretraining sources.

Source records

- [Light-R1-SFTData — source stage](https://sciencetostartup.com/research/data/sources/4/#source-distill5.source.light.source-stage.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF80-90 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Training questions are collected from public math datasets including \[OpenR1-Math-220k\](open-r1/OpenR1-Math-220k), \[OpenThoughts-114k\](https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k), \[LIMO\](https://huggingface.co/datasets/GAIR/LIMO),
- [Light-R1-SFTData — decontamination](https://sciencetostartup.com/research/data/sources/0/#source-distill5.source.light.decontamination.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF107-114 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > MATH-500 is somewhat compromised with tens of questions that are identical or

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  normal-adversary-26-aa63c521-f1ee-4f28-8fc9-2140e98e0e8c
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:five-distillation-normal-author:2026-11-12T06:13:51.768312Z
- Source verifier: pass · 11 Nov 2026
  normal-source-verifier.fivecards-aimmo-v2.20261112T064639244381Z.5871b313

Approved evidence · As of 12 Nov 2026

[Light-R1 training data family](https://sciencetostartup.com/research/datasets/dataset.light-r1/) · has stage: After SFT stage2, Light describes sampling stage2-model responses, separating correct and incorrect outputs, and constructing DPO pairs using verification results and DeepSeek-R1 responses before model merging.

Permanent record ID: [candidate.distill5.light.dpo-and-merge-workflow.v1](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.distill5.light.dpo-and-merge-workflow.v1)

- The card describes DPO or NCA with sequence parallelism and a merge of stage2 plus two DPO versions; one DPO-data version skips special tokens in rejected responses.
- These are creator-described operations, not an inspected payload, executed training recipe or independent human preference-labeling study.

Source records

- [Light-R1-SFTData — dpo merge](https://sciencetostartup.com/research/data/sources/a/#source-distill5.source.light.dpo-merge.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF87-103 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Then we sampled Light-R1-SFT-stage2's responses after SFT stage2, filtered correct and incorrect

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  normal-adversary-26-aa63c521-f1ee-4f28-8fc9-2140e98e0e8c
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:five-distillation-normal-author:2026-11-12T06:13:51.768312Z
- Source verifier: pass · 11 Nov 2026
  normal-source-verifier.fivecards-aimmo-v2.20261112T064639244381Z.5871b313

Approved evidence · As of 12 Nov 2026

[Light-R1 training data family](https://sciencetostartup.com/research/datasets/dataset.light-r1/) · access terms: The Light card declares Apache-2.0 for released project materials and points to separate SFT, DPO, model, training-code and evaluation-code artifacts.

Permanent record ID: [candidate.distill5.light.license-and-release-artifact-scope.v1](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.distill5.light.license-and-release-artifact-scope.v1)

- This declaration is not an independent rights determination for upstream public math data, teacher outputs, model weights or linked software.
- The linked stages, DPO material and trained/merged models retain distinct roles within the supplied family scope; payloads and external terms were not opened or independently licensed by this read.

Source records

- [Light-R1-SFTData — rights](https://sciencetostartup.com/research/data/sources/3/#source-distill5.source.light.rights.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF117-125 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > All released materials of this project follow the open-source license Apache 2.0.
- [Light-R1-SFTData — evaluation](https://sciencetostartup.com/research/data/sources/0/#source-distill5.source.light.evaluation.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF45-55 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > - all our reported scores are averaged over 64 runs; public models'
- [Light-R1-SFTData — source stage](https://sciencetostartup.com/research/data/sources/4/#source-distill5.source.light.source-stage.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF80-90 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Training questions are collected from public math datasets including \[OpenR1-Math-220k\](open-r1/OpenR1-Math-220k), \[OpenThoughts-114k\](https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k), \[LIMO\](https://huggingface.co/datasets/GAIR/LIMO),
- [Light-R1-SFTData — base release](https://sciencetostartup.com/research/data/sources/7/#source-distill5.source.light.base-release.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF7-39 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Here are the two-stage SFT data we used to train \[Light-R1-32B\](https://huggingface.co/qihoo360/Light-R1-32B).
- [Light-R1-SFTData — dpo merge](https://sciencetostartup.com/research/data/sources/a/#source-distill5.source.light.dpo-merge.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF87-103 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Then we sampled Light-R1-SFT-stage2's responses after SFT stage2, filtered correct and incorrect

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  normal-adversary-26-aa63c521-f1ee-4f28-8fc9-2140e98e0e8c
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:five-distillation-normal-author:2026-11-12T06:13:51.768312Z
- Source verifier: pass · 11 Nov 2026
  normal-source-verifier.fivecards-aimmo-v2.20261112T064639244381Z.5871b313

Approved evidence · As of 12 Nov 2026

[Light-R1 training data family](https://sciencetostartup.com/research/datasets/dataset.light-r1/) · has stage: Light-R1 describes public math questions with DeepSeek-R1 responses, a 76k first SFT set selected by verification and DeepScaleR-1.5B-Preview difficulty sampling, and a harder 3k second set mostly filtered from the first.

Permanent record ID: [candidate.distill5.light.math-lineage-and-two-stage-curriculum.v1](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.distill5.light.math-lineage-and-two-stage-curriculum.v1)

- The model starts from Qwen2.5-32B-Instruct; from scratch is explicitly limited to a model without long chain-of-thought capability, not raw-data pretraining.
- stage1-76k.json and stage2-3k.json are release descriptions, not independently recounted or proven-disjoint corpora, and remain stages of the existing family.
- Named question sources include OpenR1-Math, OpenThoughts, LIMO, OpenMathInstruct-2, s1K-1.1, Omni-MATH, hendrycks_math and AIME up to 2023.

Source records

- [Light-R1-SFTData — source stage](https://sciencetostartup.com/research/data/sources/4/#source-distill5.source.light.source-stage.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF80-90 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Training questions are collected from public math datasets including \[OpenR1-Math-220k\](open-r1/OpenR1-Math-220k), \[OpenThoughts-114k\](https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k), \[LIMO\](https://huggingface.co/datasets/GAIR/LIMO),
- [Light-R1-SFTData — base release](https://sciencetostartup.com/research/data/sources/7/#source-distill5.source.light.base-release.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF7-39 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Here are the two-stage SFT data we used to train \[Light-R1-32B\](https://huggingface.co/qihoo360/Light-R1-32B).
- [Light-R1-SFTData — rights](https://sciencetostartup.com/research/data/sources/3/#source-distill5.source.light.rights.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF117-125 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > All released materials of this project follow the open-source license Apache 2.0.

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  normal-adversary-26-aa63c521-f1ee-4f28-8fc9-2140e98e0e8c
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:five-distillation-normal-author:2026-11-12T06:13:51.768312Z
- Source verifier: pass · 11 Nov 2026
  normal-source-verifier.fivecards-aimmo-v2.20261112T064639244381Z.5871b313

Approved evidence · As of 12 Nov 2026

[Light-R1 training data family](https://sciencetostartup.com/research/datasets/dataset.light-r1/) · documents: The Light card reports final AIME24/AIME25 values of 76.6 and 64.6, states 64-run score averaging, and estimates training at under six hours on twelve H800s, around $1,000.

Permanent record ID: [candidate.distill5.light.reported-results-estimates-and-domain-limits.v1](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.distill5.light.reported-results-estimates-and-domain-limits.v1)

- These are creator-reported scores and cost/time estimates; public-model results may come from existing evaluations, and no experiment, accounting or significance study was reproduced here.
- A separate stage2-data adaptation statement uses 0.779/0.675 beside 72.6/54.9 for a stated DeepSeek-distill model; its mixed notation is retained rather than substituted for final Light scores.
- The card describes math-specialized thinking with a forced think marker and some GPQA forgetting; these math results do not independently establish general-domain gains.

Source records

- [Light-R1-SFTData — base release](https://sciencetostartup.com/research/data/sources/7/#source-distill5.source.light.base-release.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF7-39 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Here are the two-stage SFT data we used to train \[Light-R1-32B\](https://huggingface.co/qihoo360/Light-R1-32B).
- [Light-R1-SFTData — evaluation](https://sciencetostartup.com/research/data/sources/0/#source-distill5.source.light.evaluation.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF45-55 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > - all our reported scores are averaged over 64 runs; public models'
- [Light-R1-SFTData — results](https://sciencetostartup.com/research/data/sources/b/#source-distill5.source.light.results.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF69-78 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > |  | AIME24 pass@1 (64 average) | AIME25 | GPQA Diamond |
- [Light-R1-SFTData — dpo merge](https://sciencetostartup.com/research/data/sources/a/#source-distill5.source.light.dpo-merge.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF87-103 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Then we sampled Light-R1-SFT-stage2's responses after SFT stage2, filtered correct and incorrect
- [Light-R1-SFTData — source stage](https://sciencetostartup.com/research/data/sources/4/#source-distill5.source.light.source-stage.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF80-90 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Training questions are collected from public math datasets including \[OpenR1-Math-220k\](open-r1/OpenR1-Math-220k), \[OpenThoughts-114k\](https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k), \[LIMO\](https://huggingface.co/datasets/GAIR/LIMO),
- [Light-R1-SFTData — inference](https://sciencetostartup.com/research/data/sources/3/#source-distill5.source.light.inference.v1) Locator: Pinned README.md at Hugging Face revision f939e79f82f0c7c14cbb871ee0b75f8f7226ad73; raw response SHA256 429cdbc8f91fdc59f029609babba5fbac849966796c9c662538d3b3228f195fa; UTF-8 decode then split on literal LF, terminal empty line counted; LF59-66 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Light-R1-32B does not always think as its thinking capabilities are trained only

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  normal-adversary-26-aa63c521-f1ee-4f28-8fc9-2140e98e0e8c
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:five-distillation-normal-author:2026-11-12T06:13:51.768312Z
- Source verifier: pass · 11 Nov 2026
  normal-source-verifier.fivecards-aimmo-v2.20261112T064639244381Z.5871b313

## Connected evidence

- [Light-R1-SFTData — base release](https://sciencetostartup.com/research/data/sources/7/#source-distill5.source.light.base-release.v1)
- [Light-R1-SFTData — decontamination](https://sciencetostartup.com/research/data/sources/0/#source-distill5.source.light.decontamination.v1)
- [Light-R1-SFTData — dpo merge](https://sciencetostartup.com/research/data/sources/a/#source-distill5.source.light.dpo-merge.v1)
- [Light-R1-SFTData — evaluation](https://sciencetostartup.com/research/data/sources/0/#source-distill5.source.light.evaluation.v1)
- [Light-R1-SFTData — inference](https://sciencetostartup.com/research/data/sources/3/#source-distill5.source.light.inference.v1)
- [Light-R1-SFTData — results](https://sciencetostartup.com/research/data/sources/b/#source-distill5.source.light.results.v1)
- [Light-R1-SFTData — rights](https://sciencetostartup.com/research/data/sources/3/#source-distill5.source.light.rights.v1)
- [Light-R1-SFTData — source stage](https://sciencetostartup.com/research/data/sources/4/#source-distill5.source.light.source-stage.v1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=dataset.light-r1&edition=research-2026-11-12.1&record=%2Fresearch%2Fdatasets%2Fdataset.light-r1%2F&title=Light-R1%20training%20data%20family#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20dataset.light-r1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fdatasets%2Fdataset.light-r1%2F%20%C2%B7%20Light-R1%20training%20data%20family) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
