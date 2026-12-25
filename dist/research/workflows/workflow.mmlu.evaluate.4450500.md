---
title: "MMLU evaluate.py workflow at creator repository commit 4450500"
description: "MMLU evaluate.py workflow at creator repository commit 4450500: At creator repository commit 4450500f923c49f1fb1dd3d99108a0bd9717b660, evaluate.py…"
canonical: "https://sciencetostartup.com/research/workflows/workflow.mmlu.evaluate.4450500/"
url: "https://sciencetostartup.com/research/workflows/workflow.mmlu.evaluate.4450500/"
last-updated: "2026-11-10"
---

# MMLU evaluate.py workflow at creator repository commit 4450500

Approved evidence



workflow.mmlu.evaluate.4450500

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Source-version metadata and scoped assertions; only the unchanged assertions with three separate passing AI reviews are approved.

**Review depth**

full source

**Disposition**

included

**artifact**

https://raw.githubusercontent.com/hendrycks/test/4450500f923c49f1fb1dd3d99108a0bd9717b660/evaluate.py

**repository_commit**

4450500f923c49f1fb1dd3d99108a0bd9717b660

## Approved findings

Approved evidence · As of 10 Nov 2026

[MMLU evaluate.py workflow at creator repository commit 4450500](https://sciencetostartup.com/research/workflows/workflow.mmlu.evaluate.4450500/) · benchmark task: At creator repository commit 4450500f923c49f1fb1dd3d99108a0bd9717b660, evaluate.py defaults to five requested demonstrations per subject, chooses the highest A-D token log probability, and computes sample-weighted aggregate accuracy.

Permanent record ID: [next.claim.mmlu.evaluation](https://sciencetostartup.com/research/data/assertions/0/#assertion-next.claim.mmlu.evaluation)

- Code inspection only; no paid API requests or benchmark execution.
- **Original author-stage note:** Author-only candidate; no independent source-verifier or adversarial approval exists in this batch.
- The code reduces the demonstration count when context cropping requires it. It reads local dev/test CSV files; no execution or byte-level association with the HF distribution at c30699e8356da336a370243923dbaf21066bb9fe has been established.

Source records

- [MMLU creator repository evaluate.py](https://sciencetostartup.com/research/data/sources/5/#source-next.revised.source.artifact.gh.mmlu.evaluate.py.L49-61) Locator: eval / requested demonstrations and context cropping; raw UTF-8 LF lines 49-61 inclusive

  > k = args.ntrain
- [MMLU creator repository evaluate.py](https://sciencetostartup.com/research/data/sources/3/#source-next.revised.source.artifact.gh.mmlu.evaluate.py.L81-99) Locator: eval / candidate log probabilities, A-D prediction and correctness; raw UTF-8 LF lines 81-99 inclusive

  > np.argmax(lprobs)
- [MMLU creator repository evaluate.py](https://sciencetostartup.com/research/data/sources/1/#source-next.revised.source.artifact.gh.mmlu.evaluate.py.L121-138) Locator: Local dev/test CSV inputs, sample-weighted aggregate and command-line default; raw UTF-8 LF lines 121-138 inclusive

  > default=5

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  /root/next_dataset_adversarial:independent-source-first-adversarial:2026-11-10T05:40:46Z
- Author: pass · 9 Nov 2026
  /root/next_dataset_batch:author-revision-2:2026-11-10T05:31:52Z
- Source verifier: pass · 9 Nov 2026
  /root/next_dataset_verifier:targeted-reverification-2:2026-11-10T05:37:03Z

## Connected evidence

- [MMLU creator repository evaluate.py](https://sciencetostartup.com/research/data/sources/1/#source-next.revised.source.artifact.gh.mmlu.evaluate.py.L121-138)
- [MMLU creator repository evaluate.py](https://sciencetostartup.com/research/data/sources/5/#source-next.revised.source.artifact.gh.mmlu.evaluate.py.L49-61)
- [MMLU creator repository evaluate.py](https://sciencetostartup.com/research/data/sources/3/#source-next.revised.source.artifact.gh.mmlu.evaluate.py.L81-99)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=workflow.mmlu.evaluate.4450500&edition=research-2026-11-12.1&record=%2Fresearch%2Fworkflows%2Fworkflow.mmlu.evaluate.4450500%2F&title=MMLU%20evaluate.py%20workflow%20at%20creator%20repository%20commit%204450500#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20workflow.mmlu.evaluate.4450500%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fworkflows%2Fworkflow.mmlu.evaluate.4450500%2F%20%C2%B7%20MMLU%20evaluate.py%20workflow%20at%20creator%20repository%20commit%204450500) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
