---
title: "The Flan Collection"
description: "The Flan Collection: The expanded Flan Collection combines prior instruction-task collections with prompt variants, input inversions and mixture…"
canonical: "https://sciencetostartup.com/research/datasets/dataset.flan-collection/"
url: "https://sciencetostartup.com/research/datasets/dataset.flan-collection/"
last-updated: "2026-11-10"
---

# The Flan Collection

Approved evidence



dataset.flan-collection

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Actual complete primary creation-method/results/limits and pinned creator code/docs reads establish one derived FLANCollection dataset family. It reuses FLAN2021,P3/SNIand other tasks while adding named templates,input inversions,prompt-format variants,newdialog/reasoningdata and an explicit weighted mixture; distinct family identity does not imply disjoint original examples or fresh independent human annotation. The earlier author strict-independence hold is retained historically and corrected explicitly: frozenBrequires distinct source-backed family identity, not example-disjointness. No duplicate FLAN2021/2022family or submixture/constituent credits are proposed. Preserve experimental-versus-release template revisions, code/paper task-count differences and absent legally constrained program-synthesis/Taskmaster portions. Original exact qualified family subjectfacts retain actual3rolecurrentdigestproof; no fact wording, newscientific passes, data-generation/recount/modelrun or rights/contamination guarantees. Full_source means the available primary collection protocol/evaluation/version/limits documentation read here, not all upstream corpus review.

**Review depth**

full source

**Disposition**

included

**family**

dataset.flan-collection

## Approved findings

Approved evidence · As of 10 Nov 2026

[The Flan Collection](https://sciencetostartup.com/research/datasets/dataset.flan-collection/) · documents: The expanded Flan Collection combines prior instruction-task collections with prompt variants, input inversions and mixture weighting; the released example defines five principal submixtures.

Permanent record ID: [candidate.mandatory19.dataset.flan-collection.composite-family-identity](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.mandatory19.dataset.flan-collection.composite-family-identity)

- **Original author-stage note:** Source-version-bound creator disclosure; private author-only candidate, with no approved scientific independence, new family coverage or supplier-relationship credit. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.
- Original Flan-2021, the expanded collection, task sources, templates and code are distinct levels. Strict independence from constituent families remains unresolved in the preserved baseline, so no additive family credit is claimed.

Source records

- [The Flan Collection primary paper context: composite-family-identity](https://sciencetostartup.com/research/data/sources/f/#source-mandatory19.source.dataset.flan-collection.composite-family-identity.0) Locator: secondary-95c70490e7722372.txt:L208-L234; PDF extracted page range 4-4; full paragraph/table context pinned in extraction-manifest.v1.json

  > et al., 2022; Glaese et al., 2022; Bai et al., 2022a; Nakano et al., 2021). (See Ouyang et al. (2022)’s
- [The Flan Collection primary repository context: composite-family-identity](https://sciencetostartup.com/research/data/sources/c/#source-mandatory19.source.dataset.flan-collection.composite-family-identity.1) Locator: secondary-38944ced587387aa.txt:L27-L77; full paragraph/table context pinned in extraction-manifest.v1.json

  > ##### See 3 Examples of Mixtures or Submixtures you can try

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  /root/mandatory_family_cohort_adversarial:2026-11-10
- Author: pass · 10 Nov 2026
  /root/mandatory_supplier_cohort_author:mandatory-family19:2026-11-10
- Source verifier: pass · 10 Nov 2026
  mandatory_family_cohort_verifier-20261110-fresh-role

Approved evidence · As of 10 Nov 2026

[The Flan Collection](https://sciencetostartup.com/research/datasets/dataset.flan-collection/) · documents: The paper studies mixed prompt formats, task scaling, input inversion and source balancing using T5-XL and held-in, CoT and held-out MMLU/BBH evaluations.

Permanent record ID: [candidate.mandatory19.dataset.flan-collection.method-and-heldout-setup](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.mandatory19.dataset.flan-collection.method-and-heldout-setup)

- **Original author-stage note:** Source-version-bound creator disclosure; private author-only candidate, with no approved scientific independence, new family coverage or supplier-relationship credit. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.
- The paper warns that task definitions/counts vary and task quality/diversity matters. Held-out removal within this mixture is not a general pretraining-contamination audit.

Source records

- [The Flan Collection primary paper context: method-and-heldout-setup](https://sciencetostartup.com/research/data/sources/4/#source-mandatory19.source.dataset.flan-collection.method-and-heldout-setup.0) Locator: secondary-95c70490e7722372.txt:L208-L258; PDF extracted page range 4-5; full paragraph/table context pinned in extraction-manifest.v1.json

  > 2 Note that each work defines datasets, tasks, and task categories differently. For simplicity, we use their own definitions in
- [The Flan Collection primary paper context: method-and-heldout-setup](https://sciencetostartup.com/research/data/sources/d/#source-mandatory19.source.dataset.flan-collection.method-and-heldout-setup.1) Locator: secondary-95c70490e7722372.txt:L362-L415; PDF extracted page range 6-7; full paragraph/table context pinned in extraction-manifest.v1.json

  > 10          50   100   200   400   800 1600                           10          50   100   200   400   800 1600
- [The Flan Collection primary paper context: method-and-heldout-setup](https://sciencetostartup.com/research/data/sources/b/#source-mandatory19.source.dataset.flan-collection.method-and-heldout-setup.2) Locator: secondary-95c70490e7722372.txt:L1090-L1139; PDF extracted page range 20-21; full paragraph/table context pinned in extraction-manifest.v1.json

  > RTE                AUC-ROC        X                 X                                 (Bentivogli et al., 2009)

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  /root/mandatory_family_cohort_adversarial:2026-11-10
- Author: pass · 10 Nov 2026
  /root/mandatory_supplier_cohort_author:mandatory-family19:2026-11-10
- Source verifier: pass · 10 Nov 2026
  mandatory_family_cohort_verifier-20261110-fresh-role

Approved evidence · As of 10 Nov 2026

[The Flan Collection](https://sciencetostartup.com/research/datasets/dataset.flan-collection/) · documents: The v2 README explicitly omits several tasks for legal constraints and excludes the Program Synthesis submixture, while the paper’s described recipe includes program-synthesis data.

Permanent record ID: [candidate.mandatory19.dataset.flan-collection.public-recipe-versus-paper](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.mandatory19.dataset.flan-collection.public-recipe-versus-paper)

- **Original author-stage note:** Source-version-bound creator disclosure; private author-only candidate, with no approved scientific independence, new family coverage or supplier-relationship credit. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.
- The public scripts and paper training mixture are not asserted to be identical. The pinned code’s task filters and defaults are source-specific configuration, not a recounted released corpus.

Source records

- [The Flan Collection primary repository context: public-recipe-versus-paper](https://sciencetostartup.com/research/data/sources/2/#source-mandatory19.source.dataset.flan-collection.public-recipe-versus-paper.0) Locator: dataset_flan-collection-bc1037acf7fe.txt:L1-L47; full paragraph/table context pinned in extraction-manifest.v1.json

  > The Flan Collection of datasets and data augmentation methods for instruction tuning is generated using the code in this repository.
- [The Flan Collection primary repository context: public-recipe-versus-paper](https://sciencetostartup.com/research/data/sources/4/#source-mandatory19.source.dataset.flan-collection.public-recipe-versus-paper.1) Locator: secondary-574689abe15abbc2.txt:L27-L67; full paragraph/table context pinned in extraction-manifest.v1.json

  > lambda x: (constants_t0.T0_TASK_PREFIX not in x) or ('_score_eval' in x)
- [The Flan Collection primary paper context: public-recipe-versus-paper](https://sciencetostartup.com/research/data/sources/9/#source-mandatory19.source.dataset.flan-collection.public-recipe-versus-paper.2) Locator: secondary-95c70490e7722372.txt:L208-L234; PDF extracted page range 4-4; full paragraph/table context pinned in extraction-manifest.v1.json

  > et al., 2022; Glaese et al., 2022; Bai et al., 2022a; Nakano et al., 2021). (See Ouyang et al. (2022)’s

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  /root/mandatory_family_cohort_adversarial:2026-11-10
- Author: pass · 10 Nov 2026
  /root/mandatory_supplier_cohort_author:mandatory-family19:2026-11-10
- Source verifier: pass · 10 Nov 2026
  mandatory_family_cohort_verifier-20261110-fresh-role

Approved evidence · As of 10 Nov 2026

[The Flan Collection](https://sciencetostartup.com/research/datasets/dataset.flan-collection/) · access terms: The pinned release is a composite instruction-tuning recipe over upstream task datasets, with code under an Apache-2.0 header.

Permanent record ID: [candidate.mandatory19.dataset.flan-collection.source-and-license-boundary](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.mandatory19.dataset.flan-collection.source-and-license-boundary)

- **Original author-stage note:** Source-version-bound creator disclosure; private author-only candidate, with no approved scientific independence, new family coverage or supplier-relationship credit. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.
- It is not a newly collected uniform human-feedback corpus. Code licensing does not establish blanket rights to every constituent dataset or make constituent records independent.

Source records

- [The Flan Collection primary repository context: source-and-license-boundary](https://sciencetostartup.com/research/data/sources/2/#source-mandatory19.source.dataset.flan-collection.source-and-license-boundary.0) Locator: dataset_flan-collection-bc1037acf7fe.txt:L1-L47; full paragraph/table context pinned in extraction-manifest.v1.json

  > The Flan Collection of datasets and data augmentation methods for instruction tuning is generated using the code in this repository.
- [The Flan Collection primary repository context: source-and-license-boundary](https://sciencetostartup.com/research/data/sources/9/#source-mandatory19.source.dataset.flan-collection.source-and-license-boundary.1) Locator: secondary-574689abe15abbc2.txt:L1-L15; full paragraph/table context pinned in extraction-manifest.v1.json

  > # WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  /root/mandatory_family_cohort_adversarial:2026-11-10
- Author: pass · 10 Nov 2026
  /root/mandatory_supplier_cohort_author:mandatory-family19:2026-11-10
- Source verifier: pass · 10 Nov 2026
  mandatory_family_cohort_verifier-20261110-fresh-role

Approved evidence · As of 10 Nov 2026

[The Flan Collection documentation snapshot google-research/FLAN @ e9e4ec6e2701](https://sciencetostartup.com/research/datasets/dataset-release.flan-collection.e9e4ec6e2701/) · derived from: FLAN v2 compiles Flan 2021, P3, Super-NaturalInstructions and additional datasets into mixed zero-shot, few-shot and chain-of-thought templates.

Permanent record ID: [cohort4.dataset.claim.flan-collection.composite](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort4.dataset.claim.flan-collection.composite)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Collection overlap with component families is explicit; no disjoint-row claim.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [The Flan Collection — flan/v2/README.md](https://sciencetostartup.com/research/data/sources/3/#source-cohort4.dataset.source.flan-collection.composite) Locator: raw UTF-8 text; lines 5-5 inclusive; flan/v2/README.md

  > formats them into a mix

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[The Flan Collection documentation snapshot google-research/FLAN @ e9e4ec6e2701](https://sciencetostartup.com/research/datasets/dataset-release.flan-collection.e9e4ec6e2701/) · documents: FLAN downloadable submixtures can be filtered by template_type or task_name and combined at specified mixture rates.

Permanent record ID: [cohort4.dataset.claim.flan-collection.fields](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort4.dataset.claim.flan-collection.fields)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Those fields describe mixture construction rather than human-review labels.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [The Flan Collection — flan/v2/README.md](https://sciencetostartup.com/research/data/sources/9/#source-cohort4.dataset.source.flan-collection.fields) Locator: raw UTF-8 text; lines 19-19 inclusive; flan/v2/README.md

  > template_type

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[The Flan Collection documentation snapshot google-research/FLAN @ e9e4ec6e2701](https://sciencetostartup.com/research/datasets/dataset-release.flan-collection.e9e4ec6e2701/) · licenses: The FLAN root README licenses repository code through LICENSE.

Permanent record ID: [cohort4.dataset.claim.flan-collection.license-scope](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort4.dataset.claim.flan-collection.license-scope)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. The captured license is Apache-2.0, but this code-specific declaration does not establish uniform source-dataset rights.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [The Flan Collection — README.md](https://sciencetostartup.com/research/data/sources/6/#source-cohort4.dataset.source.flan-collection.license-scope) Locator: raw UTF-8 text; lines 21-21 inclusive; README.md

  > The code in this repository is licensed

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[The Flan Collection documentation snapshot google-research/FLAN @ e9e4ec6e2701](https://sciencetostartup.com/research/datasets/dataset-release.flan-collection.e9e4ec6e2701/) · documents: FLAN v2 names flan, t0, niv2, cot and dialog submixtures with prompt varieties controlling shots and answer options.

Permanent record ID: [cohort4.dataset.claim.flan-collection.mixtures](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort4.dataset.claim.flan-collection.mixtures)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. Submixtures and template configurations do not create additional families.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [The Flan Collection — flan/v2/README.md](https://sciencetostartup.com/research/data/sources/5/#source-cohort4.dataset.source.flan-collection.mixtures) Locator: raw UTF-8 text; lines 8-9 inclusive; flan/v2/README.md

  > several sub-mixtures

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

Approved evidence · As of 10 Nov 2026

[The Flan Collection documentation snapshot google-research/FLAN @ e9e4ec6e2701](https://sciencetostartup.com/research/datasets/dataset-release.flan-collection.e9e4ec6e2701/) · access terms: FLAN v2 says legal constraints excluded Dr Repair, DeepMind Code Contests and Task Master from generation scripts, leaving no program-synthesis submixture.

Permanent record ID: [cohort4.dataset.claim.flan-collection.release-gap](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort4.dataset.claim.flan-collection.release-gap)

- Pinned creator documentation statement; source commit identifies documentation, not verified corpus bytes. The available generator is not identical to all data used in Flan-T5/Flan-PaLM experiments.
- This assertion originated as an author proposal; review receipts determine its evidentiary disposition.

Source records

- [The Flan Collection — flan/v2/README.md](https://sciencetostartup.com/research/data/sources/7/#source-cohort4.dataset.source.flan-collection.release-gap) Locator: raw UTF-8 text; lines 31-31 inclusive; flan/v2/README.md

  > could not be included

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  dataset-cohort4-adversarial-2a85f65a-8a0f-428a-9f10-db057c876969
- Author: pass · 10 Nov 2026
  /root/dataset_cohort4_author:eccfea62-6c6d-48f8-a4aa-e13d7730c0cd
- Source verifier: pass · 10 Nov 2026
  /root/dataset_cohort4_verifier:15dca195-9b61-4924-9bd9-cc3c98dc8464

## Connected evidence

- [The Flan Collection primary paper context: composite-family-identity](https://sciencetostartup.com/research/data/sources/f/#source-mandatory19.source.dataset.flan-collection.composite-family-identity.0)
- [The Flan Collection primary repository context: composite-family-identity](https://sciencetostartup.com/research/data/sources/c/#source-mandatory19.source.dataset.flan-collection.composite-family-identity.1)
- [The Flan Collection primary paper context: method-and-heldout-setup](https://sciencetostartup.com/research/data/sources/4/#source-mandatory19.source.dataset.flan-collection.method-and-heldout-setup.0)
- [The Flan Collection primary paper context: method-and-heldout-setup](https://sciencetostartup.com/research/data/sources/d/#source-mandatory19.source.dataset.flan-collection.method-and-heldout-setup.1)
- [The Flan Collection primary paper context: method-and-heldout-setup](https://sciencetostartup.com/research/data/sources/b/#source-mandatory19.source.dataset.flan-collection.method-and-heldout-setup.2)
- [The Flan Collection primary repository context: public-recipe-versus-paper](https://sciencetostartup.com/research/data/sources/2/#source-mandatory19.source.dataset.flan-collection.public-recipe-versus-paper.0)
- [The Flan Collection primary repository context: public-recipe-versus-paper](https://sciencetostartup.com/research/data/sources/4/#source-mandatory19.source.dataset.flan-collection.public-recipe-versus-paper.1)
- [The Flan Collection primary paper context: public-recipe-versus-paper](https://sciencetostartup.com/research/data/sources/9/#source-mandatory19.source.dataset.flan-collection.public-recipe-versus-paper.2)
- [The Flan Collection primary repository context: source-and-license-boundary](https://sciencetostartup.com/research/data/sources/2/#source-mandatory19.source.dataset.flan-collection.source-and-license-boundary.0)
- [The Flan Collection primary repository context: source-and-license-boundary](https://sciencetostartup.com/research/data/sources/9/#source-mandatory19.source.dataset.flan-collection.source-and-license-boundary.1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=dataset.flan-collection&edition=research-2026-11-12.1&record=%2Fresearch%2Fdatasets%2Fdataset.flan-collection%2F&title=The%20Flan%20Collection#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20dataset.flan-collection%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fdatasets%2Fdataset.flan-collection%2F%20%C2%B7%20The%20Flan%20Collection) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

multitask instruction tuning

**Labels**

task targets, template types, task names

**Modality**

text

**Origin**

upstream task datasets, instruction templates, composite mixture
