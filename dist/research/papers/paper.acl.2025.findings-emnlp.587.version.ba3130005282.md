---
title: "How Reliable is Multilingual LLM-as-a-Judge? (ACL-2025.findings-emnlp.587-published)"
description: "This version: Cross-language consistency is measured using Fleiss’ Kappa,treating each language-specific output as a rater’s judgment."
canonical: "https://sciencetostartup.com/research/papers/paper.acl.2025.findings-emnlp.587.version.ba3130005282/"
url: "https://sciencetostartup.com/research/papers/paper.acl.2025.findings-emnlp.587.version.ba3130005282/"
last-updated: "2026-11-10"
---

# How Reliable is Multilingual LLM-as-a-Judge? (ACL-2025.findings-emnlp.587-published)

Approved evidence



paper.acl.2025.findings-emnlp.587.version.ba3130005282

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

The exact inspected paper version has separate author, source-verifier and adversarial AI reviews. Each dossier separately examines methods, main results or worked examples, and limitations, with explicit source spans and unknowns. Full-source depth means that bounded source-content examination, not whole-document, appendix, proof, model-run, corpus, legal or operational verification. Each distinct work contributes at most once; version children and related artifact mentions add no extra paper, dataset or benchmark coverage.

**Review depth**

full source

**Disposition**

included

**acl_version**

ACL-2025.findings-emnlp.587-published; anthology metadata commit ba3130005282c6474307cceec936373fe55d15ff

## Approved findings

Approved evidence · As of 10 Nov 2026

[How Reliable is Multilingual LLM-as-a-Judge? (ACL-2025.findings-emnlp.587-published)](https://sciencetostartup.com/research/papers/paper.acl.2025.findings-emnlp.587.version.ba3130005282/) · paper method: Cross-language consistency is measured using Fleiss’ Kappa,treating each language-specific output as a rater’s judgment.

Permanent record ID: [cohort7.claim.multijudge.agreement](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort7.claim.multijudge.agreement)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- The paper separately considers accuracy/grade because high consistency alone can reflect uniformly incorrect judgments. No kappa-to-accuracy conversion is made.

Source records

- [How Reliable is Multilingual LLM-as-a-Judge?](https://sciencetostartup.com/research/data/sources/5/#source-cohort7.source.multijudge.agreement) Locator: Pinned primary PDF ACL-2025.findings-emnlp.587-published; physical p4 pdftotext-layout lines35-51 (1-based). Literal anchor p4 line41. PDF SHA-256 3c7c41868590e6b1d97123127e362036ae031bd315b0734e665202ee43cad137; extracted-text SHA-256 d064fe5039ad30a55e2b712a90e746198b501fcec99b555e11d6b835d46902a2.

  > Fleiss’ Kappa

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[How Reliable is Multilingual LLM-as-a-Judge? (ACL-2025.findings-emnlp.587-published)](https://sciencetostartup.com/research/papers/paper.acl.2025.findings-emnlp.587.version.ba3130005282/) · paper method: The experiments use datasets with parallel data and treat ground-truth answers as the answers being judged.

Permanent record ID: [cohort7.claim.multijudge.parallel-answers](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort7.claim.multijudge.parallel-answers)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- Tasks include extractive QA,math QA,summarization,dialogue generation and translation; ground-truth substitution maintains alignment rather than sampling erroneous model outputs.

Source records

- [How Reliable is Multilingual LLM-as-a-Judge?](https://sciencetostartup.com/research/data/sources/7/#source-cohort7.source.multijudge.parallel-answers) Locator: Pinned primary PDF ACL-2025.findings-emnlp.587-published; physical p3 pdftotext-layout lines38-62 (1-based). Literal anchor p3 line56. PDF SHA-256 3c7c41868590e6b1d97123127e362036ae031bd315b0734e665202ee43cad137; extracted-text SHA-256 d064fe5039ad30a55e2b712a90e746198b501fcec99b555e11d6b835d46902a2.

  > ground truth

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[How Reliable is Multilingual LLM-as-a-Judge? (ACL-2025.findings-emnlp.587-published)](https://sciencetostartup.com/research/papers/paper.acl.2025.findings-emnlp.587.version.ba3130005282/) · paper method: The experiments use pointwise judgments with both binary Yes/No and1–5 score criteria.

Permanent record ID: [cohort7.claim.multijudge.pointwise](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort7.claim.multijudge.pointwise)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- Not pairwise preference evaluation; choice is motivated by difficulty obtaining parallel multilingual candidate responses.

Source records

- [How Reliable is Multilingual LLM-as-a-Judge?](https://sciencetostartup.com/research/data/sources/8/#source-cohort7.source.multijudge.pointwise) Locator: Pinned primary PDF ACL-2025.findings-emnlp.587-published; physical p3 pdftotext-layout lines24-41 (1-based). Literal anchor p3 line31. PDF SHA-256 3c7c41868590e6b1d97123127e362036ae031bd315b0734e665202ee43cad137; extracted-text SHA-256 d064fe5039ad30a55e2b712a90e746198b501fcec99b555e11d6b835d46902a2.

  > pointwise evaluation

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[How Reliable is Multilingual LLM-as-a-Judge? (ACL-2025.findings-emnlp.587-published)](https://sciencetostartup.com/research/papers/paper.acl.2025.findings-emnlp.587.version.ba3130005282/) · paper method: The main setup uses an English instruction prompt with the target language specified through an eval_language placeholder.

Permanent record ID: [cohort7.claim.multijudge.prompt](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort7.claim.multijudge.prompt)

- **Original author-stage note:** Author-only candidate: separate source-verifier and adversarial source-content reviews remain pending.
- Version-specific primary-source report; experiments, raw datasets, consent forms, labor records and formal derivations were not independently reproduced or audited.
- A controlled prompt choice for these experiments, not proof of an optimal prompt for all multilingual tasks.

Source records

- [How Reliable is Multilingual LLM-as-a-Judge?](https://sciencetostartup.com/research/data/sources/4/#source-cohort7.source.multijudge.prompt) Locator: Pinned primary PDF ACL-2025.findings-emnlp.587-published; physical p4 pdftotext-layout lines26-33 (1-based). Literal anchor p4 line32. PDF SHA-256 3c7c41868590e6b1d97123127e362036ae031bd315b0734e665202ee43cad137; extracted-text SHA-256 d064fe5039ad30a55e2b712a90e746198b501fcec99b555e11d6b835d46902a2.

  > \<eval_language\>

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  caef517f-dba3-4fd4-82a9-a79435b6527b
- Author: pass · 10 Nov 2026
  sts-paper-cohort7-author-0d465585-cb42-42ab-873d-a383b67646be
- Source verifier: pass · 10 Nov 2026
  5c98973d-f1a1-4b8a-991e-279a95e851e1

Approved evidence · As of 10 Nov 2026

[How Reliable is Multilingual LLM-as-a-Judge? (ACL-2025.findings-emnlp.587-published)](https://sciencetostartup.com/research/papers/paper.acl.2025.findings-emnlp.587.version.ba3130005282/) version of [How Reliable is Multilingual LLM-as-a-Judge?](https://sciencetostartup.com/research/papers/paper.acl.2025.findings-emnlp.587/).

Permanent record ID: [identity.claim.paper.acl.2025.findings-emnlp.587](https://sciencetostartup.com/research/data/assertions/0/#assertion-identity.claim.paper.acl.2025.findings-emnlp.587)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [How Reliable is Multilingual LLM-as-a-Judge?](https://sciencetostartup.com/research/data/sources/3/#source-identity.source.paper.acl.2025.findings-emnlp.587) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 1\], \[3, 6\], \[11, 12\], \[55, 65\]\]; excerpt anchor p1 line 1. Raw PDF SHA-256 3c7c41868590e6b1d97123127e362036ae031bd315b0734e665202ee43cad137.

  > How Reliable is Multilingual LLM-as-a-Judge?

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [How Reliable is Multilingual LLM-as-a-Judge?](https://sciencetostartup.com/research/data/sources/5/#source-cohort7.source.multijudge.agreement)
- [How Reliable is Multilingual LLM-as-a-Judge?](https://sciencetostartup.com/research/data/sources/7/#source-cohort7.source.multijudge.parallel-answers)
- [How Reliable is Multilingual LLM-as-a-Judge?](https://sciencetostartup.com/research/data/sources/8/#source-cohort7.source.multijudge.pointwise)
- [How Reliable is Multilingual LLM-as-a-Judge?](https://sciencetostartup.com/research/data/sources/4/#source-cohort7.source.multijudge.prompt)
- [How Reliable is Multilingual LLM-as-a-Judge?](https://sciencetostartup.com/research/data/sources/3/#source-identity.source.paper.acl.2025.findings-emnlp.587)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.acl.2025.findings-emnlp.587.version.ba3130005282&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.acl.2025.findings-emnlp.587.version.ba3130005282%2F&title=How%20Reliable%20is%20Multilingual%20LLM-as-a-Judge%3F%20%28ACL-2025.findings-emnlp.587-published%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.acl.2025.findings-emnlp.587.version.ba3130005282%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.acl.2025.findings-emnlp.587.version.ba3130005282%2F%20%C2%B7%20How%20Reliable%20is%20Multilingual%20LLM-as-a-Judge%3F%20%28ACL-2025.findings-emnlp.587-published%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Domain**

multilingual_evaluation

**Modality**

text

**Origin**

public_primary_source

**Workflow**

research_evaluation, data_documentation
