---
title: "MedXpertQA"
description: "MedXpertQA: The pinned creator README reports that official model releases from Google DeepMind, Meta Superintelligence Labs, ByteDance Seed and Alibaba…"
canonical: "https://sciencetostartup.com/research/benchmarks/benchmark.medxpertqa/"
url: "https://sciencetostartup.com/research/benchmarks/benchmark.medxpertqa/"
last-updated: "2026-11-12"
---

# MedXpertQA

Approved evidence



benchmark.medxpertqa

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Distinct primary paper work or creator-defined benchmark family. Actual full primary-text and declared selected-visual/creator-document scopes have exact author, separate source-verifier and adversarial AI source-content reviews for every approved assertion. Initial first-peer-submitted drafts and the six original revise decisions remain preserved. Paper methods, current release versions, component tasks, and altered evaluation protocols are distinguished; no clinical accuracy, full payload recount, experiment reproduction, complete upstream rights clearance, worker employer/pay or supplier contribution is inferred beyond the cited explicit source statements. This metadata admission is not a frozen-core denominator decision.

**Review depth**

full source

**Disposition**

included

## Approved findings

Approved evidence · As of 12 Nov 2026

[MedXpertQA](https://sciencetostartup.com/research/benchmarks/benchmark.medxpertqa/) · documents: The pinned creator README reports that official model releases from Google DeepMind, Meta Superintelligence Labs, ByteDance Seed and Alibaba Qwen include MedXpertQA evaluations.

Permanent record ID: [candidate.normal18.medxpertqa.family.creator-reported-evaluation-adoption](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.medxpertqa.family.creator-reported-evaluation-adoption)

- **Original author-stage note:** Actual new author-only source-content proposal. Distinct source-verifier/adversarial exact-digest reviews and coordinator admission are pending. No replication, independently adjudicated rights, commercial supplier credit, or deep credit is implied.
- This is a bounded creator-reported adoption statement; linked model releases were not independently read for this packet. Evaluation settings and subsets may differ. It does not establish a commercial customer contract, paid annotation service, partnership or annotation-labor contribution by those organizations.

Source records

- [MedXpertQA immutable creator readme](https://sciencetostartup.com/research/data/sources/b/#source-normal18.source.medxpertqa.family.creator-reported-evaluation-adoption.0) Locator: Pinned MedXpertQA immutable creator readme; 1-based Python str.splitlines lines64-75 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > ## 🌍Benchmark Adoption The following official model releases, model cards, and technical reports report evaluation results on \*\*MedXpertQA\*\*: ### Foundation Models | Organization | Model
- [MedXpertQA immutable creator readme](https://sciencetostartup.com/research/data/sources/d/#source-normal18.source.medxpertqa.family.creator-reported-evaluation-adoption.1) Locator: Pinned MedXpertQA immutable creator readme; 1-based Python str.splitlines lines91-96 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > \*Evaluation settings and evaluated subsets may differ across reports. Please refer to each source for details. The second table includes both medical-specialized systems and other

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  adversarial-nextfive-exact59-c1cb2a05-48d1-45c1-9c4b-73b549d47762
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:normal18-author:2026-11-11T23:58:19.535811+00:00
- Source verifier: pass · 11 Nov 2026
  /root/coverage_nine_primary_blind_verifier:next-five:2026-11-12T01:11:28.119419+00:00

Approved evidence · As of 12 Nov 2026

[MedXpertQA](https://sciencetostartup.com/research/benchmarks/benchmark.medxpertqa/) · documents: The v1 evaluation generally uses zero-shot chain-of-thought with model-specific exceptions; o1 is evaluated on a ten-percent sample of Reasoning and Understanding questions in each subset with seed 42, rather than the full benchmark.

Permanent record ID: [candidate.normal18.medxpertqa.family.evaluation-comparability.binding-correction-v1](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.medxpertqa.family.evaluation-comparability.binding-correction-v1)

- **Original author-stage note:** Actual new author-only source-content proposal. Distinct source-verifier/adversarial exact-digest reviews and coordinator admission are pending. No replication, independently adjudicated rights, commercial supplier credit, or deep credit is implied.
- Text and MM differ in number of choices and filtering severity, and the paper says their raw performances should not be directly compared.
- The pinned creator README warns that the general utils.py answer-cleaning function is unsuitable for QVQ and DeepSeek-R1 and recommends its eval.ipynb script for these models.
- No code run or clinical assessment was reproduced by this author.

Source records

- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/c/#source-normal18.source.medxpertqa.family.evaluation-comparability.0) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines410-451 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > Specialties on the full MedXpertQA due to time constraints. Instead, PubMedQA (Jin et al., 2019) 1, 000 328.41 × × for both MedXpertQA Text and
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/9/#source-normal18.source.medxpertqa.family.evaluation-comparability.1) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines779-784 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > B.2. Evaluation Settings For both o1 and DeepSeek-R1, we follow the corresponding recommended prompting guidelines to remove the system prompt. For DeepSeek-R1, we also include
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/4/#source-normal18.source.medxpertqa.family.evaluation-comparability.2) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines478-483 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > DeepSeek-R1 37.88 37.35 37.76 Additionally, while models generally exhibit superior per- QwQ-32B-Preview 18.70 15.79 18.00 formance on MedXpertQA MM , this can be attributed Vanilla
- [MedXpertQA immutable creator readme](https://sciencetostartup.com/research/data/sources/b/#source-normal18.source.medxpertqa.family.evaluation-comparability.readme-cleaning.binding-context-v1) Locator: Pinned MedXpertQA immutable creator readme; 1-based Python str.splitlines lines129-132 inclusive. Whole declared span is the support context; excerpt is a concise anchor. Original capture body/revision/time and actual reread scope are pinned separately.

  > We

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  f545a35e-9a3e-42a5-9bf8-ec8378f7b600
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next-five-six-corrections:2026-11-12T01:25:13.564164+00:00
- Source verifier: pass · 11 Nov 2026
  /root/coverage_nine_primary_blind_verifier:six-corrections:2026-11-12T01:33:54.861894Z

Approved evidence · As of 12 Nov 2026

[MedXpertQA](https://sciencetostartup.com/research/benchmarks/benchmark.medxpertqa/) · documents: The v1 paper states that medical experts holding a physician's license review original and augmented questions and options for missing information, factual errors and contextual validity; its guidelines require reviewers to record and mark an invalid original question and take no further review steps for that question.

Permanent record ID: [candidate.normal18.medxpertqa.family.licensed-physician-review.binding-correction-v1](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.medxpertqa.family.licensed-physician-review.binding-correction-v1)

- **Original author-stage note:** Actual new author-only source-content proposal. Distinct source-verifier/adversarial exact-digest reviews and coordinator admission are pending. No replication, independently adjudicated rights, commercial supplier credit, or deep credit is implied.
- Table 6 reports counts by corrected error category from expert review of augmented questions and options.
- Reviewer headcount, independence, specialties, payment and employer or contract relationships have not been established by this author from the captured scopes. The author does not infer a unique-question error rate, independently verified correction rate or perfect clinical gold labels from the category counts.

Source records

- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/5/#source-normal18.source.medxpertqa.family.licensed-physician-review.0) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines325-333 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > where N is the number of options, yi is the label for option Expert Review Finally, medical experts with a physician’s i (0 or 1),
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/c/#source-normal18.source.medxpertqa.family.licensed-physician-review.1) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines1191-1253 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > F. Expert Review Guideline G UIDELINES FOR E XPERT R EVIEW OF AUGMENTED Q UESTIONS . \*\*Intended Audience:\*\* Human medical expert reviewers \*\*Objective:\*\* Conduct a
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/c/#source-normal18.source.medxpertqa.family.licensed-physician-review.2) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines1284-1340 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > G UIDELINES FOR E XPERT R EVIEW OF AUGMENTED O PTIONS . \*\*Intended Audience:\*\* Human medical expert reviewers \*\*Objective:\*\* Conduct a comprehensive review and proofreading
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/5/#source-normal18.source.medxpertqa.family.licensed-physician-review.table6.binding-context-v1) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines828-849 inclusive. Whole declared span is the support context; excerpt is a concise anchor. Original capture body/revision/time and actual reread scope are pinned separately.

  > D.

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  f545a35e-9a3e-42a5-9bf8-ec8378f7b600
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next-five-six-corrections:2026-11-12T01:25:13.564164+00:00
- Source verifier: pass · 11 Nov 2026
  /root/coverage_nine_primary_blind_verifier:six-corrections:2026-11-12T01:33:54.861894Z

Approved evidence · As of 12 Nov 2026

[MedXpertQA](https://sciencetostartup.com/research/benchmarks/benchmark.medxpertqa/) · documents: The v1 paper uses GPT-4o to label medical task/subtask and Reasoning versus Understanding, and an LLM to assign a question’s most relevant body system.

Permanent record ID: [candidate.normal18.medxpertqa.family.model-derived-attribute-labels](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.medxpertqa.family.model-derived-attribute-labels)

- **Original author-stage note:** Actual new author-only source-content proposal. Distinct source-verifier/adversarial exact-digest reviews and coordinator admission are pending. No replication, independently adjudicated rights, commercial supplier credit, or deep credit is implied.
- The doctor role described in the labeling prompts is a model instruction, not evidence that a physician manually supplied every attribute label. Reasoning/Understanding are source-derived task labels, not a validated separation of human cognitive processes.

Source records

- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/8/#source-normal18.source.medxpertqa.family.model-derived-attribute-labels.0) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines213-219 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > developments in general-purpose benchmarks, such as Om- Medical Coverage MedXpertQA collects questions of niMedVQA (Hu et al., 2024) and GMAI-MMBench (Chen 17/25 member board exams
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/0/#source-normal18.source.medxpertqa.family.model-derived-attribute-labels.1) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines289-299 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > Task Diversity To guide the construction of Step 1: AI Expert Filtering. We employ 8 models, di- MedXpertQA and enable in-depth analysis, we use vided
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/2/#source-normal18.source.medxpertqa.family.model-derived-attribute-labels.2) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines353-372 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > lier question pairs, we compare their difficulty annotations Medicine tightly interweaves professional knowledge with and remove the easier question. complex reasoning. Clinical reasoning is multifacto-
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/b/#source-normal18.source.medxpertqa.family.model-derived-attribute-labels.3) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines1469-1499 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > P ROMPT FOR R EASONING AND U NDERSTANDING A NNOTATION . You are an experienced medical doctor and independent practitioner. Your task will be to

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  adversarial-nextfive-exact59-c1cb2a05-48d1-45c1-9c4b-73b549d47762
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:normal18-author:2026-11-11T23:58:19.535811+00:00
- Source verifier: pass · 11 Nov 2026
  /root/coverage_nine_primary_blind_verifier:next-five:2026-11-12T01:11:28.119419+00:00

Approved evidence · As of 12 Nov 2026

[MedXpertQA](https://sciencetostartup.com/research/benchmarks/benchmark.medxpertqa/) · documents: The immutable creator dataset card declares MIT and exposes Text/MM development and test configurations with question, options, label and image-reference fields; the primary paper withholds per-question source provenance and asks readers not to share benchmark examples online.

Permanent record ID: [candidate.normal18.medxpertqa.family.release-rights-and-leakage-request.binding-correction-v1](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.medxpertqa.family.release-rights-and-leakage-request.binding-correction-v1)

- **Original author-stage note:** Actual new author-only source-content proposal. Distinct source-verifier/adversarial exact-digest reviews and coordinator admission are pending. No replication, independently adjudicated rights, commercial supplier credit, or deep credit is implied.
- The captured repository MIT license states its grant for software and associated documentation.
- The dataset-card declaration does not independently establish upstream examination-question or clinical-image rights; the author has not adjudicated those grants. No benchmark examples, labels or medical images are reproduced in this candidate wording, and no JSONL or image payload was downloaded in this author work.

Source records

- [MedXpertQA immutable creator card](https://sciencetostartup.com/research/data/sources/2/#source-normal18.source.medxpertqa.family.release-rights-and-leakage-request.0) Locator: Pinned MedXpertQA immutable creator card; 1-based Python str.splitlines lines1-29 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > --- language: - en license: mit size_categories: - 1K\<n\<10K task_categories: - table-question-answering - question-answering - text-generation tags: - medical - question-answering - multimodal - reasoning
- [MedXpertQA immutable creator card](https://sciencetostartup.com/research/data/sources/b/#source-normal18.source.medxpertqa.family.release-rights-and-leakage-request.1) Locator: Pinned MedXpertQA immutable creator card; 1-based Python str.splitlines lines53-66 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > ## Dataset Structure \<!-- This section provides a description of the dataset fields, and additional information about the dataset structure such as criteria used to
- [MedXpertQA immutable creator card](https://sciencetostartup.com/research/data/sources/a/#source-normal18.source.medxpertqa.family.release-rights-and-leakage-request.2) Locator: Pinned MedXpertQA immutable creator card; 1-based Python str.splitlines lines88-90 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > ## Dataset Splits Each subset (Text and MM) contains \`dev.jsonl\` (development set) and \`test.jsonl\` (test set).
- [MedXpertQA immutable creator readme](https://sciencetostartup.com/research/data/sources/7/#source-normal18.source.medxpertqa.family.release-rights-and-leakage-request.3) Locator: Pinned MedXpertQA immutable creator readme; 1-based Python str.splitlines lines155-157 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > ## ⚖️License This project is licensed under the \[MIT License\](https://github.com/TsinghuaC3I/MedXpertQA/blob/main/LICENSE).
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/8/#source-normal18.source.medxpertqa.family.release-rights-and-leakage-request.4) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines764-768 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > A. Leakage Prevention Statement We have strictly adhered to the terms of use, copyright, and licensing regulations of each data source. To mitigate the potential
- [MedXpertQA immutable creator license](https://sciencetostartup.com/research/data/sources/d/#source-normal18.source.medxpertqa.family.release-rights-and-leakage-request.license-scope.binding-context-v1) Locator: Pinned MedXpertQA immutable creator license; 1-based Python str.splitlines lines1-21 inclusive. Whole declared span is the support context; excerpt is a concise anchor. Original capture body/revision/time and actual reread scope are pinned separately.

  > MIT

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  f545a35e-9a3e-42a5-9bf8-ec8378f7b600
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next-five-six-corrections:2026-11-12T01:25:13.564164+00:00
- Source verifier: pass · 11 Nov 2026
  /root/coverage_nine_primary_blind_verifier:six-corrections:2026-11-12T01:33:54.861894Z

Approved evidence · As of 12 Nov 2026

[MedXpertQA](https://sciencetostartup.com/research/benchmarks/benchmark.medxpertqa/) · documents: The v1 paper reports 4,460 questions across Text and MM, including 2,005 multimodal questions and 2,839 images; each subset includes five development questions, with comparison tables reporting 2,450 Text and 2,000 MM test questions.

Permanent record ID: [candidate.normal18.medxpertqa.family.units-and-subsets](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.medxpertqa.family.units-and-subsets)

- **Original author-stage note:** Actual new author-only source-content proposal. Distinct source-verifier/adversarial exact-digest reviews and coordinator admission are pending. No replication, independently adjudicated rights, commercial supplier credit, or deep credit is implied.
- The total implies 2,455 Text questions including development; table test counts are not the full subset totals. These are question/image units, not reviewer counts. Coverage is source-reported 17 specialties and 11 body systems; payload rows and images were not recounted.

Source records

- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/f/#source-normal18.source.medxpertqa.family.units-and-subsets.0) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines188-219 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > 3. MedXpertQA • After rigorous filtering and data augmentation, MedX- pertQA demonstrates exceptional difficulty and ro- 3.1. Overview bustness. We further implement data synthesis to
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/5/#source-normal18.source.medxpertqa.family.units-and-subsets.1) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines386-417 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > # Avg # Image Clinical Benchmark # Size # Images # Rate Annotation Specialties Lens Types Scenarios VQA-RAD (Lau et al., 2018) 451 204 0.45

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  adversarial-nextfive-exact59-c1cb2a05-48d1-45c1-9c4b-73b549d47762
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:normal18-author:2026-11-11T23:58:19.535811+00:00
- Source verifier: pass · 11 Nov 2026
  /root/coverage_nine_primary_blind_verifier:next-five:2026-11-12T01:11:28.119419+00:00

Approved evidence · As of 12 Nov 2026

[MedXpertQA: Benchmarking Expert-Level Medical Reasoning and Understanding](https://sciencetostartup.com/research/papers/paper.arxiv.2501.18362/) documents [MedXpertQA](https://sciencetostartup.com/research/benchmarks/benchmark.medxpertqa/).

Permanent record ID: [candidate.normal18.medxpertqa.paper.documents-family.binding-correction-v1](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.medxpertqa.paper.documents-family.binding-correction-v1)

- **Original author-stage note:** Actual new author-only source-content proposal. Distinct source-verifier/adversarial exact-digest reviews and coordinator admission are pending. No replication, independently adjudicated rights, commercial supplier credit, or deep credit is implied.
- The primary paper explicitly links the creator repository; the pinned README links the same arXiv work and dataset, and the dataset card identifies the Text/MM release.
- The subsets remain configuration relationships, pending identity adjudication rather than automatically separate benchmark families.

Source records

- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/c/#source-normal18.source.medxpertqa.paper.documents-family.0) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines188-219 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > 3. MedXpertQA • After rigorous filtering and data augmentation, MedX- pertQA demonstrates exceptional difficulty and ro- 3.1. Overview bustness. We further implement data synthesis to
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/f/#source-normal18.source.medxpertqa.paper.documents-family.1) Locator: Pinned MedXpertQA primary manuscript v1; 1-based Python str.splitlines lines5-7 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > Yuxin Zuo \* 1 Shang Qu \* 1 2 Yifei Li 1 Zhangren Chen 1 Xuekai Zhu 1 Ermo Hua 1 Kaiyan Zhang 1 Ning
- [MedXpertQA immutable creator card](https://sciencetostartup.com/research/data/sources/4/#source-normal18.source.medxpertqa.paper.documents-family.2) Locator: Pinned MedXpertQA immutable creator card; 1-based Python str.splitlines lines38-51 inclusive. Entire span supports the statement and qualifiers; concise excerpt is only an anchor. Exact body/text pins and actual read/visual limits remain in the source-only capsule.

  > ## Dataset Description \*\*MedXpertQA\*\* comprises 4,460 questions spanning diverse medical specialties, tasks, body systems, and image types. It includes two subsets: - \*\*MedXpertQA Text:\*\* Focuses
- [MedXpertQA immutable creator readme](https://sciencetostartup.com/research/data/sources/3/#source-normal18.source.medxpertqa.paper.documents-family.readme-identity.binding-context-v1) Locator: Pinned MedXpertQA immutable creator readme; 1-based Python str.splitlines lines1-6 inclusive. Whole declared span is the support context; excerpt is a concise anchor. Original capture body/revision/time and actual reread scope are pinned separately.

  > \<div

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  f545a35e-9a3e-42a5-9bf8-ec8378f7b600
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next-five-six-corrections:2026-11-12T01:25:13.564164+00:00
- Source verifier: pass · 11 Nov 2026
  /root/coverage_nine_primary_blind_verifier:six-corrections:2026-11-12T01:33:54.861894Z

## Connected evidence

- [MedXpertQA immutable creator readme](https://sciencetostartup.com/research/data/sources/b/#source-normal18.source.medxpertqa.family.creator-reported-evaluation-adoption.0)
- [MedXpertQA immutable creator readme](https://sciencetostartup.com/research/data/sources/d/#source-normal18.source.medxpertqa.family.creator-reported-evaluation-adoption.1)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/c/#source-normal18.source.medxpertqa.family.evaluation-comparability.0)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/9/#source-normal18.source.medxpertqa.family.evaluation-comparability.1)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/4/#source-normal18.source.medxpertqa.family.evaluation-comparability.2)
- [MedXpertQA immutable creator readme](https://sciencetostartup.com/research/data/sources/b/#source-normal18.source.medxpertqa.family.evaluation-comparability.readme-cleaning.binding-context-v1)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/5/#source-normal18.source.medxpertqa.family.licensed-physician-review.0)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/c/#source-normal18.source.medxpertqa.family.licensed-physician-review.1)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/c/#source-normal18.source.medxpertqa.family.licensed-physician-review.2)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/5/#source-normal18.source.medxpertqa.family.licensed-physician-review.table6.binding-context-v1)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/8/#source-normal18.source.medxpertqa.family.model-derived-attribute-labels.0)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/0/#source-normal18.source.medxpertqa.family.model-derived-attribute-labels.1)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/2/#source-normal18.source.medxpertqa.family.model-derived-attribute-labels.2)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/b/#source-normal18.source.medxpertqa.family.model-derived-attribute-labels.3)
- [MedXpertQA immutable creator card](https://sciencetostartup.com/research/data/sources/2/#source-normal18.source.medxpertqa.family.release-rights-and-leakage-request.0)
- [MedXpertQA immutable creator card](https://sciencetostartup.com/research/data/sources/b/#source-normal18.source.medxpertqa.family.release-rights-and-leakage-request.1)
- [MedXpertQA immutable creator card](https://sciencetostartup.com/research/data/sources/a/#source-normal18.source.medxpertqa.family.release-rights-and-leakage-request.2)
- [MedXpertQA immutable creator readme](https://sciencetostartup.com/research/data/sources/7/#source-normal18.source.medxpertqa.family.release-rights-and-leakage-request.3)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/8/#source-normal18.source.medxpertqa.family.release-rights-and-leakage-request.4)
- [MedXpertQA immutable creator license](https://sciencetostartup.com/research/data/sources/d/#source-normal18.source.medxpertqa.family.release-rights-and-leakage-request.license-scope.binding-context-v1)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/f/#source-normal18.source.medxpertqa.family.units-and-subsets.0)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/5/#source-normal18.source.medxpertqa.family.units-and-subsets.1)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/c/#source-normal18.source.medxpertqa.paper.documents-family.0)
- [MedXpertQA primary manuscript v1](https://sciencetostartup.com/research/data/sources/f/#source-normal18.source.medxpertqa.paper.documents-family.1)
- [MedXpertQA immutable creator card](https://sciencetostartup.com/research/data/sources/4/#source-normal18.source.medxpertqa.paper.documents-family.2)
- [MedXpertQA immutable creator readme](https://sciencetostartup.com/research/data/sources/3/#source-normal18.source.medxpertqa.paper.documents-family.readme-identity.binding-context-v1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=benchmark.medxpertqa&edition=research-2026-11-12.1&record=%2Fresearch%2Fbenchmarks%2Fbenchmark.medxpertqa%2F&title=MedXpertQA#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20benchmark.medxpertqa%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fbenchmarks%2Fbenchmark.medxpertqa%2F%20%C2%B7%20MedXpertQA) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
