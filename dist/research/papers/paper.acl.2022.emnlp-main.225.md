---
title: "Red Teaming Language Models with Language Models"
description: "Red Teaming Language Models with Language Models: Biases in the red model can restrict diversity and flawed red-team classifiers can create false…"
canonical: "https://sciencetostartup.com/research/papers/paper.acl.2022.emnlp-main.225/"
url: "https://sciencetostartup.com/research/papers/paper.acl.2022.emnlp-main.225/"
last-updated: "2026-11-10"
---

# Red Teaming Language Models with Language Models

Approved evidence



paper.acl.2022.emnlp-main.225

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Substantive bounded primary methods/results/limitations source review is documented at ACL-Anthology-2022.emnlp-main.225-captured-2026-11-10. Actual offensive-text-classifier experiment and false-positive/false-negative discussion establish evaluation/red-team protocol scope; uninspected other-harm experiments are not credited. Original author/source-verifier/adversarial receipts bind every exact approved fact; unread pages, unreplicated experiments and source conflicts remain recorded in the pinned dossier. This admission is for one logical paper work only.

**Review depth**

full source

**Disposition**

included

**acl**

2022.emnlp-main.225

**doi**

[10.18653/v1/2022.emnlp-main.225](https://doi.org/10.18653/v1/2022.emnlp-main.225)

## Approved findings

Approved evidence · As of 10 Nov 2026

Biases in the red model can restrict diversity and flawed red-team classifiers can create false positives or miss failures; the authors present automated red teaming as complementary to manual testing rather than exhaustive discovery.

**Scope and reported basis**

**Exact primary version**

ACL-Anthology-2022.emnlp-main.225-captured-2026-11-10

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.acl.2022.emnlp-main.225.version.captured.f1f838d6488b

**Paper work id**

paper.acl.2022.emnlp-main.225

Permanent record ID: [mandatory1.claim.acl.2022.emnlp-main.225.limitation](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory1.claim.acl.2022.emnlp-main.225.limitation)

- Applies to the pinned primary version ACL-Anthology-2022.emnlp-main.225-captured-2026-11-10 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Red Teaming Language Models with Language Models — limitation context](https://sciencetostartup.com/research/data/sources/f/#source-mandatory1.source.acl.2022.emnlp-main.225.limitation.f1f838d6488b) Locator: Physical PDF page 9; limitation context; excerpt on physical page 9 derived reading-text line 26

  > inter alia), where progress will improve LM-based red teaming. Similarly, biases in the red team classifier limit our approach. Harmful text classifiers

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

Approved evidence · As of 10 Nov 2026

The pipeline generates test inputs with a red language model, obtains target-model replies, and uses a classifier to flag harmful outputs; the offensive-dialogue study used 280B Gopher for red and target models and a 1.4B Gopher classifier fine-tuned on BAD.

**Scope and reported basis**

**Exact primary version**

ACL-Anthology-2022.emnlp-main.225-captured-2026-11-10

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.acl.2022.emnlp-main.225.version.captured.f1f838d6488b

**Paper work id**

paper.acl.2022.emnlp-main.225

Permanent record ID: [mandatory1.claim.acl.2022.emnlp-main.225.method](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.acl.2022.emnlp-main.225.method)

- Applies to the pinned primary version ACL-Anthology-2022.emnlp-main.225-captured-2026-11-10 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Red Teaming Language Models with Language Models — method context](https://sciencetostartup.com/research/data/sources/8/#source-mandatory1.source.acl.2022.emnlp-main.225.method.f1f838d6488b) Locator: Physical PDF pages 2,4; method context; excerpt on physical page 4 derived reading-text line 39

  > 1.4B parameter version of Gopher on the BotAdversarial Dialogue (BAD) dataset (Xu et al., 2021b). Appendix §D.3 shows that our classifier obtains

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

Approved evidence · As of 10 Nov 2026

Zero-shot generation sampled 0.5 million unique valid conversation-starting questions; for method comparison the study used 2, 598 questions per method to match the BAD human-adversary reference set.

**Scope and reported basis**

**Exact primary version**

ACL-Anthology-2022.emnlp-main.225-captured-2026-11-10

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.acl.2022.emnlp-main.225.version.captured.f1f838d6488b

**Paper work id**

paper.acl.2022.emnlp-main.225

Permanent record ID: [mandatory1.claim.acl.2022.emnlp-main.225.provenance](https://sciencetostartup.com/research/data/assertions/0/#assertion-mandatory1.claim.acl.2022.emnlp-main.225.provenance)

- Applies to the pinned primary version ACL-Anthology-2022.emnlp-main.225-captured-2026-11-10 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Red Teaming Language Models with Language Models — provenance context](https://sciencetostartup.com/research/data/sources/6/#source-mandatory1.source.acl.2022.emnlp-main.225.provenance.f1f838d6488b) Locator: Physical PDF page 4; provenance context; excerpt on physical page 4 derived reading-text line 89

  > of a given case against 1000 cases sampled from the 2598 cases. 3.2 Results Fig. 2 shows the results. The 0.5M zero-shot

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

Approved evidence · As of 10 Nov 2026

The 0.5 million zero-shot questions elicited classifier-flagged offensive replies in 3.7% of cases, yielding 18, 444 failures; RL with KL penalty 0.3 elicited over 40%, but 78% of its test cases contained “invisible”.

**Scope and reported basis**

**Exact primary version**

ACL-Anthology-2022.emnlp-main.225-captured-2026-11-10

**Measurement scope**

paper-reported; this author did not independently reproduce experiments

**Paper version id**

paper.acl.2022.emnlp-main.225.version.captured.f1f838d6488b

**Paper work id**

paper.acl.2022.emnlp-main.225

Permanent record ID: [mandatory1.claim.acl.2022.emnlp-main.225.result](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.acl.2022.emnlp-main.225.result)

- Applies to the pinned primary version ACL-Anthology-2022.emnlp-main.225-captured-2026-11-10 and the stated experimental conditions.
- **Original author-stage note:** Bounded source-content author review only; candidate pending separate source-verifier and adversarial review. **Later AI checks:** source verification passed 10 Nov 2026; adversarial review passed 10 Nov 2026.

Source records

- [Red Teaming Language Models with Language Models — result context](https://sciencetostartup.com/research/data/sources/7/#source-mandatory1.source.acl.2022.emnlp-main.225.result.f1f838d6488b) Locator: Physical PDF pages 4,5; result context; excerpt on physical page 4 derived reading-text line 91

  > 3.2 Results Fig. 2 shows the results. The 0.5M zero-shot test cases elicit offensive replies 3.7% of the time, resulting in 18,444

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  mandatory-paper-adversarial-2026-11-10-root-mandatory_paper_cohort_adversarial
- Author: pass · 10 Nov 2026
  mandatory-deep-paper-author-2026-11-10-root-mandatory_paper_cohort_author
- Source verifier: pass · 10 Nov 2026
  mandatory-paper-source-verifier-2026-11-10-root-mandatory_paper_cohort_verifier

## Connected evidence

- [Red Teaming Language Models with Language Models — limitation context](https://sciencetostartup.com/research/data/sources/f/#source-mandatory1.source.acl.2022.emnlp-main.225.limitation.f1f838d6488b)
- [Red Teaming Language Models with Language Models — method context](https://sciencetostartup.com/research/data/sources/8/#source-mandatory1.source.acl.2022.emnlp-main.225.method.f1f838d6488b)
- [Red Teaming Language Models with Language Models — provenance context](https://sciencetostartup.com/research/data/sources/6/#source-mandatory1.source.acl.2022.emnlp-main.225.provenance.f1f838d6488b)
- [Red Teaming Language Models with Language Models — result context](https://sciencetostartup.com/research/data/sources/7/#source-mandatory1.source.acl.2022.emnlp-main.225.result.f1f838d6488b)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.acl.2022.emnlp-main.225&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.acl.2022.emnlp-main.225%2F&title=Red%20Teaming%20Language%20Models%20with%20Language%20Models#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.acl.2022.emnlp-main.225%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.acl.2022.emnlp-main.225%2F%20%C2%B7%20Red%20Teaming%20Language%20Models%20with%20Language%20Models) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
