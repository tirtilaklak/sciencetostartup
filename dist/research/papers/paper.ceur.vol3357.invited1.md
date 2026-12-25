---
title: "WSDM Cup 2023 Challenge on Visual Question Answering"
description: "WSDM Cup 2023 Challenge on Visual Question Answering: The dataset contains 45,199 question-image instances: 38,990 training, 1,705 public-test and 4,504…"
canonical: "https://sciencetostartup.com/research/papers/paper.ceur.vol3357.invited1/"
url: "https://sciencetostartup.com/research/papers/paper.ceur.vol3357.invited1/"
last-updated: "2026-11-12"
---

# WSDM Cup 2023 Challenge on Visual Question Answering

Approved evidence



paper.ceur.vol3357.invited1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Distinct primary research work identified by its native CEUR volume/publication key or exact stable creator-hosted primary-work URL. Complete primary text and declared critical visual contexts were actually read separately by author, source verifier and adversarial AI invocations, and every approved assertion binds their exact original reviews. Source-study counts, scoring/participant denominators and methodological examples remain qualified. Historical organizational roles are not current commercial qualification, source delivery is not inferred from affiliation, dataset-family identity is separate, and no experiment replication or comprehensive upstream rights clearance is claimed. This metadata admission is not a frozen-core eligibility decision.

**Review depth**

full source

**Disposition**

included

**ceur**

Vol-3357/invited1

## Approved findings

Approved evidence · As of 12 Nov 2026

[WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/papers/paper.ceur.vol3357.invited1/) · dataset size: The dataset contains 45,199 question-image instances: 38,990 training, 1,705 public-test and 4,504 private-test instances.

Permanent record ID: [candidate.next8.wsdm2023.paper.dataset-splits-and-overlap.v1](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.next8.wsdm2023.paper.dataset-splits-and-overlap.v1)

- About 20% of the challenge bounding boxes had nonempty overlap with original COCO rectangles, and the authors placed all such instances in training.
- The released CSV schema contains image URLs, English questions, image dimensions and bounding-box coordinates.

Source records

- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/7/#source-next8.source.wsdm2023.splits-and-overlap.v1) Locator: Pinned CEUR Vol3357 invited1 primary PDF; complete 1-based Python str.splitlines LF90–121, inclusive. Whole declared context supports the statement and qualifications; excerpt is a short anchor. Exact full PDF/text and actual critical-visual pins are separate.

  > Our dataset had 45,199 instances split among three subsets: train (38,990 instances), public

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  56fcfe92-ee53-44ea-9cae-db264bc51404
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_blind_verifier_primary02_actual_20261112T021547Z

Approved evidence · As of 12 Nov 2026

[WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/papers/paper.ceur.vol3357.invited1/) · evaluates: The evaluation averages intersection over union between each predicted answer box and its ground-truth box; each item IoU is the boxes intersection area divided by their union area.

Permanent record ID: [candidate.next8.wsdm2023.paper.evaluation-metric.v1](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.next8.wsdm2023.paper.evaluation-metric.v1)

Source records

- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.wsdm2023.metric.v1) Locator: Pinned CEUR Vol3357 invited1 primary PDF; complete 1-based Python str.splitlines LF132–147, inclusive. Whole declared context supports the statement and qualifications; excerpt is a short anchor. Exact full PDF/text and actual critical-visual pins are separate.

  > 3. Metrics and Evaluation Methods Since the answers in our task are bounding box coordinates and there is only one bounding box

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  56fcfe92-ee53-44ea-9cae-db264bc51404
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_blind_verifier_primary02_actual_20261112T021547Z

Approved evidence · As of 12 Nov 2026

[WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/papers/paper.ceur.vol3357.invited1/) · evaluates: A separate Toloka annotation round measured non-expert human performance without providing ground truth; the report gives mean IoU of 0.87 ± 0.01 across the three dataset subsets.

Permanent record ID: [candidate.next8.wsdm2023.paper.human-baseline.v2](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.wsdm2023.paper.human-baseline.v2)

- Reported Krippendorff alpha is 0.68 for public test and 0.66 for private test, using 1−IoU as the response-distance metric.

Source records

- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/2/#source-next8.source.wsdm2023.human-baseline.cap-compliant-anchor.v2) Locator: Pinned CEUR Vol3357 invited1 primary PDF; complete 1-based Python str.splitlines LF159–165, inclusive. Whole declared context supports the statement and qualifications; excerpt is a short anchor. Exact full PDF/text and actual critical-visual pins are separate.

  > Crowdsourcing Baseline. We evaluated how well non-expert human annotators can solve our task by running
- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.wsdm2023.metric.v1) Locator: Pinned CEUR Vol3357 invited1 primary PDF; complete 1-based Python str.splitlines LF132–147, inclusive. Whole declared context supports the statement and qualifications; excerpt is a short anchor. Exact full PDF/text and actual critical-visual pins are separate.

  > 3. Metrics and Evaluation Methods Since the answers in our task are bounding box coordinates and there is only one bounding box

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  9bf50150-5ed3-44a3-a860-28740d7eb936
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:first3-four-source-anchor-correction:2026-11-12T03:07:52.195182Z
- Source verifier: pass · 11 Nov 2026
  coverage_next8_first3_anchor_corrections_actual_20261112T031625936861Z_1bce323b

Approved evidence · As of 12 Nov 2026

[WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/papers/paper.ceur.vol3357.invited1/) · human annotation: Toloka workers selected images containing objects they found interesting, composed questions about those objects and then marked the answering objects with bounding boxes to exclude unanswerable questions.

Permanent record ID: [candidate.next8.wsdm2023.paper.human-collection.v1](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.wsdm2023.paper.human-collection.v1)

- The underlying images came from a selected MS COCO subset; the report says the questions and bounding-box annotations were created from scratch on Toloka.

Source records

- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/6/#source-next8.source.wsdm2023.collection.v1) Locator: Pinned CEUR Vol3357 invited1 primary PDF; complete 1-based Python str.splitlines LF75–89, inclusive. Whole declared context supports the statement and qualifications; excerpt is a short anchor. Exact full PDF/text and actual critical-visual pins are separate.

  > 2. Data Description Our dataset is comprised of the images associated with textual questions (Figure 1). One entry
- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/7/#source-next8.source.wsdm2023.splits-and-overlap.v1) Locator: Pinned CEUR Vol3357 invited1 primary PDF; complete 1-based Python str.splitlines LF90–121, inclusive. Whole declared context supports the statement and qualifications; excerpt is a short anchor. Exact full PDF/text and actual critical-visual pins are separate.

  > Our dataset had 45,199 instances split among three subsets: train (38,990 instances), public

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  56fcfe92-ee53-44ea-9cae-db264bc51404
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_blind_verifier_primary02_actual_20261112T021547Z

Approved evidence · As of 12 Nov 2026

[WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/papers/paper.ceur.vol3357.invited1/) · documents: The CodaLab competition froze its dataset before the challenge, used public-test prediction submissions during evaluation and then required container-image solutions for organizer execution on the private test set to determine winners.

Permanent record ID: [candidate.next8.wsdm2023.paper.organizer-reproduction.v2](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.wsdm2023.paper.organizer-reproduction.v2)

- The report counts 48 overall participants, of whom nine submitted code for the reproduction stage.

Source records

- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/0/#source-next8.source.wsdm2023.reproduction.complete-context.v2) Locator: Pinned CEUR Vol3357 invited1 primary PDF; complete 1-based Python str.splitlines LF168–185, inclusive, including the complete sentence reporting48participants and9code submissions for the reproduction stage. Same original captured PDF body/version/time; extended context has a new source ID. Full declared span supports the main statement and qualification; excerpt is a short anchor.

  > 5. Platform and Timeline We hosted our competition on the CodaLab platform: https://codalab.lisn.upsaclay.fr/competitions/

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  1eaec420-a181-4977-8ca3-314a0c0c9946
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:wsdm2023-one-binding-correction:2026-11-12T02:20:59.059310Z
- Source verifier: pass · 11 Nov 2026
  coverage_next8_primary02_one_recheck_20261112T022615Z

Approved evidence · As of 12 Nov 2026

[WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/papers/paper.ceur.vol3357.invited1/) · access terms: The authors report releasing the complete dataset and ground truth after the competition under the same CC BY license as the selected COCO image subset, with Zenodo, Hugging Face, Kaggle and GitHub release links.

Permanent record ID: [candidate.next8.wsdm2023.paper.release-and-license.v2](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.wsdm2023.paper.release-and-license.v2)

- The listed Zenodo dataset identifier is 10.5281/zenodo.7057740, distinct from the identity of this CEUR paper.

Source records

- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.wsdm2023.release.cap-compliant-anchor.v2) Locator: Pinned CEUR Vol3357 invited1 primary PDF; complete 1-based Python str.splitlines LF117–129, inclusive. Whole declared context supports the statement and qualifications; excerpt is a short anchor. Exact full PDF/text and actual critical-visual pins are separate.

  > Since we used images from MS COCO, we have explicitly checked the overlap between rectangles

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  9bf50150-5ed3-44a3-a860-28740d7eb936
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:first3-four-source-anchor-correction:2026-11-12T03:07:52.195182Z
- Source verifier: pass · 11 Nov 2026
  coverage_next8_first3_anchor_corrections_actual_20261112T031625936861Z_1bce323b

Approved evidence · As of 12 Nov 2026

[WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/papers/paper.ceur.vol3357.invited1/) · benchmark task: The Toloka Visual Question Answering Challenge takes an image and an English question and asks for a bounding box around the object answering that question.

Permanent record ID: [candidate.next8.wsdm2023.paper.task-definition.v1](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.wsdm2023.paper.task-definition.v1)

- The task defines each question-image pair as having one correct visual answer.

Source records

- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.wsdm2023.task-definition.v1) Locator: Pinned CEUR Vol3357 invited1 primary PDF; complete 1-based Python str.splitlines LF52–89, inclusive. Whole declared context supports the statement and qualifications; excerpt is a short anchor. Exact full PDF/text and actual critical-visual pins are separate.

  > 1. Introduction Recently featured multi-modal deep learning models like CLIP \[2\] and DALL-E \[3\] demonstrate

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  56fcfe92-ee53-44ea-9cae-db264bc51404
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_blind_verifier_primary02_actual_20261112T021547Z

Approved evidence · As of 12 Nov 2026

[WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/papers/paper.ceur.vol3357.invited1/) · paper method: The winning system used a Uni-Perceiver backbone, ViT-Adapter localization and DINO prediction head with an auxiliary loss and test-time augmentation; Table 3 reports its private-test reproduction score as 76.347 on the displayed IoU ×100 scale.

Permanent record ID: [candidate.next8.wsdm2023.paper.winning-system-and-comparison.v2](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.wsdm2023.paper.winning-system-and-comparison.v2)

- On that same private-test display, the crowd baseline is 87.154 and the YOLOR-plus-CLIP baseline is 21.292.
- Contestants were allowed to use models pretrained on MS COCO and other datasets.

Source records

- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/1/#source-next8.source.wsdm2023.winning-model.cap-compliant-anchor.v2) Locator: Pinned CEUR Vol3357 invited1 primary PDF; complete 1-based Python str.splitlines LF237–240, inclusive. Whole declared context supports the statement and qualifications; excerpt is a short anchor. Exact full PDF/text and actual critical-visual pins are separate.

  > 1st Place. This team created a variant detector using Uni-Perceiver as the multi-modal back- bone
- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/6/#source-next8.source.wsdm2023.private-standings.v1) Locator: Pinned CEUR Vol3357 invited1 primary PDF; complete 1-based Python str.splitlines LF200–224, inclusive. Whole declared context supports the statement and qualifications; excerpt is a short anchor. Exact full PDF/text and actual critical-visual pins are separate.

  > Table 3 Baselines and final team standings on the private test subset, obtained at the reproduction phase of our
- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.wsdm2023.metric.v1) Locator: Pinned CEUR Vol3357 invited1 primary PDF; complete 1-based Python str.splitlines LF132–147, inclusive. Whole declared context supports the statement and qualifications; excerpt is a short anchor. Exact full PDF/text and actual critical-visual pins are separate.

  > 3. Metrics and Evaluation Methods Since the answers in our task are bounding box coordinates and there is only one bounding box

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  9bf50150-5ed3-44a3-a860-28740d7eb936
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:first3-four-source-anchor-correction:2026-11-12T03:07:52.195182Z
- Source verifier: pass · 11 Nov 2026
  coverage_next8_first3_anchor_corrections_actual_20261112T031625936861Z_1bce323b

Approved evidence · As of 12 Nov 2026

[WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/papers/paper.ceur.vol3357.invited1/) · paper method: The starter baseline uses YOLOR to propose candidate rectangles, applies CLIP to compare the question with each bounded image region and selects the highest-similarity candidate.

Permanent record ID: [candidate.next8.wsdm2023.paper.zero-shot-baseline.v1](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.wsdm2023.paper.zero-shot-baseline.v1)

- The paper reports IoU of approximately 0.21 for this zero-shot baseline on both public and private test subsets.

Source records

- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/f/#source-next8.source.wsdm2023.zero-shot.v1) Locator: Pinned CEUR Vol3357 invited1 primary PDF; complete 1-based Python str.splitlines LF150–157, inclusive. Whole declared context supports the statement and qualifications; excerpt is a short anchor. Exact full PDF/text and actual critical-visual pins are separate.

  > 4. Baselines YOLOR + CLIP Baseline. Shortly before starting the challenge, we released a starter kit

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  56fcfe92-ee53-44ea-9cae-db264bc51404
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_blind_verifier_primary02_actual_20261112T021547Z

## Connected evidence

- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/6/#source-next8.source.wsdm2023.collection.v1)
- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/2/#source-next8.source.wsdm2023.human-baseline.cap-compliant-anchor.v2)
- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.wsdm2023.metric.v1)
- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/6/#source-next8.source.wsdm2023.private-standings.v1)
- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.wsdm2023.release.cap-compliant-anchor.v2)
- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/0/#source-next8.source.wsdm2023.reproduction.complete-context.v2)
- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/7/#source-next8.source.wsdm2023.splits-and-overlap.v1)
- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/9/#source-next8.source.wsdm2023.task-definition.v1)
- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/1/#source-next8.source.wsdm2023.winning-model.cap-compliant-anchor.v2)
- [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/data/sources/f/#source-next8.source.wsdm2023.zero-shot.v1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.ceur.vol3357.invited1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.ceur.vol3357.invited1%2F&title=WSDM%20Cup%202023%20Challenge%20on%20Visual%20Question%20Answering#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.ceur.vol3357.invited1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.ceur.vol3357.invited1%2F%20%C2%B7%20WSDM%20Cup%202023%20Challenge%20on%20Visual%20Question%20Answering) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
