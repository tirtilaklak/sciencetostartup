---
title: "AM-DeepSeek-R1-Distilled"
description: "AM-DeepSeek-R1-Distilled: The AM card describes two zstd-compressed JSONL components separated by response source and an additional random 1,000-item…"
canonical: "https://sciencetostartup.com/research/datasets/dataset.am-deepseek-r1-distilled/"
url: "https://sciencetostartup.com/research/datasets/dataset.am-deepseek-r1-distilled/"
last-updated: "2026-11-12"
---

# AM-DeepSeek-R1-Distilled

Approved evidence



dataset.am-deepseek-r1-distilled

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

This existing independently source-qualified family now has separate actual author, source-verifier and adversarial reviews of complete pinned creator-card text and exact substantive provenance, workflow, schema, access/rights declarations and limitations. The inspected README revision is documentation identity, not a verified download/recount or immutable inventory of the dataset payload. Configurations, stages, models and regenerated traces do not add families. No paper/code/media/payload, experimental performance, upstream-rights clearance or operational execution audit is represented. Original unsuccessful hypotheses and real negative reviews remain candidates.

**Review depth**

full source

**Disposition**

included

**family**

dataset.am-deepseek-r1-distilled

## Approved findings

Approved evidence · As of 12 Nov 2026

[AM-DeepSeek-R1-Distilled](https://sciencetostartup.com/research/datasets/dataset.am-deepseek-r1-distilled/) · documents: The AM card describes two zstd-compressed JSONL components separated by response source and an additional random 1,000-item AM-response sample for experimentation.

Permanent record ID: [candidate.distill5.am.compressed-release-components.v1](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.distill5.am.compressed-release-components.v1)

- The header and loading code use am_0.9M_sample_1k, while prose calls the sample file am_0.9M_1k.jsonl; the filename discrepancy is not silently resolved.
- These are configurations/components of the supplied existing family, not new independent units; payload loading, decompression and sampling were not reproduced.

Source records

- [AM-DeepSeek-R1-Distilled-1.4M — configs](https://sciencetostartup.com/research/data/sources/3/#source-distill5.source.am.configs.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF17-92 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > - config_name: am_0.9M_sample_1k
- [AM-DeepSeek-R1-Distilled-1.4M — files](https://sciencetostartup.com/research/data/sources/5/#source-distill5.source.am.files.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF164-172 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > - \*\*\`am_0.9M.jsonl.zst\`\*\*: Responses from the \`am-0309\` source.
- [AM-DeepSeek-R1-Distilled-1.4M — loader](https://sciencetostartup.com/research/data/sources/0/#source-distill5.source.am.loader.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF180-200 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > "test_case": Value("string"),

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  normal-adversary-26-aa63c521-f1ee-4f28-8fc9-2140e98e0e8c
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:five-distillation-normal-author:2026-11-12T06:13:51.768312Z
- Source verifier: pass · 11 Nov 2026
  normal-source-verifier.fivecards-aimmo-v2.20261112T064639244381Z.5871b313

Approved evidence · As of 12 Nov 2026

[AM-DeepSeek-R1-Distilled](https://sciencetostartup.com/research/datasets/dataset.am-deepseek-r1-distilled/) · has stage: The AM card describes LLM scoring of instructions by difficulty and category, label-based filtering and semantic deduplication; its introduction also claims cleaning against test-set contamination.

Permanent record ID: [candidate.distill5.am.instruction-selection.v1](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.distill5.am.instruction-selection.v1)

- This creator-described processing is not an independently established uniqueness or contamination-free guarantee for every record.
- Instruction selection is distinct from model response generation; a dataset-wide human annotation or adjudication process is not established by this card-only read.

Source records

- [AM-DeepSeek-R1-Distilled-1.4M — provenance](https://sciencetostartup.com/research/data/sources/8/#source-distill5.source.am.provenance.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF97-125 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > All responses in the dataset are distilled from the reasoning model (mostly
- [AM-DeepSeek-R1-Distilled-1.4M — limits](https://sciencetostartup.com/research/data/sources/9/#source-distill5.source.am.limits.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF241-253 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Since this dataset was generated by LLM and was not strictly verified,
- [AM-DeepSeek-R1-Distilled-1.4M — fields](https://sciencetostartup.com/research/data/sources/6/#source-distill5.source.am.fields.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF127-138 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > - \*\*\`messages\`\*\*: Array with user - assistant interaction objects, Each having \`role\`、\`content\`

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  normal-adversary-26-aa63c521-f1ee-4f28-8fc9-2140e98e0e8c
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:five-distillation-normal-author:2026-11-12T06:13:51.768312Z
- Source verifier: pass · 11 Nov 2026
  normal-source-verifier.fivecards-aimmo-v2.20261112T064639244381Z.5871b313

Approved evidence · As of 12 Nov 2026

[AM-DeepSeek-R1-Distilled](https://sciencetostartup.com/research/datasets/dataset.am-deepseek-r1-distilled/) · documents: The AM card describes about 1.4 million Chinese-and-English reasoning entries: about 0.5 million reused from open datasets and about 0.9 million DeepSeek-R1-671B response generations attributed to the AM team.

Permanent record ID: [candidate.distill5.am.mixed-response-origins.v1](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.distill5.am.mixed-response-origins.v1)

- These are creator release-scale descriptions, not independently recounted payload totals; the source tables are non-exhaustive.
- The reused and AM-generated components have different response provenance, and the limitations warn of inaccurate attribution caused by nested source relationships.

Source records

- [AM-DeepSeek-R1-Distilled-1.4M — provenance](https://sciencetostartup.com/research/data/sources/8/#source-distill5.source.am.provenance.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF97-125 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > All responses in the dataset are distilled from the reasoning model (mostly
- [AM-DeepSeek-R1-Distilled-1.4M — sources](https://sciencetostartup.com/research/data/sources/e/#source-distill5.source.am.sources.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF204-238 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > - Open-source data: Instructions and reasoning traces from existing datasets.
- [AM-DeepSeek-R1-Distilled-1.4M — limits](https://sciencetostartup.com/research/data/sources/9/#source-distill5.source.am.limits.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF241-253 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Since this dataset was generated by LLM and was not strictly verified,

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  normal-adversary-26-aa63c521-f1ee-4f28-8fc9-2140e98e0e8c
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:five-distillation-normal-author:2026-11-12T06:13:51.768312Z
- Source verifier: pass · 11 Nov 2026
  normal-source-verifier.fivecards-aimmo-v2.20261112T064639244381Z.5871b313

Approved evidence · As of 12 Nov 2026

[AM-DeepSeek-R1-Distilled](https://sciencetostartup.com/research/datasets/dataset.am-deepseek-r1-distilled/) · access terms: The AM card declares CC-BY-NC-4.0 and separately restricts project artifacts to research use, disallowing commercial and potentially harmful uses.

Permanent record ID: [candidate.distill5.am.noncommercial-research-use.v1](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.distill5.am.noncommercial-research-use.v1)

- These are creator declarations, not a legal compatibility decision or blanket permission for all nested upstream data, teacher outputs and linked artifacts.
- Its factuality and nested-source-attribution warnings remain applicable to reuse and provenance checking.

Source records

- [AM-DeepSeek-R1-Distilled-1.4M — license](https://sciencetostartup.com/research/data/sources/2/#source-distill5.source.am.license.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF1-2 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > license: cc-by-nc-4.0
- [AM-DeepSeek-R1-Distilled-1.4M — limits](https://sciencetostartup.com/research/data/sources/9/#source-distill5.source.am.limits.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF241-253 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Since this dataset was generated by LLM and was not strictly verified,
- [AM-DeepSeek-R1-Distilled-1.4M — sources](https://sciencetostartup.com/research/data/sources/e/#source-distill5.source.am.sources.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF204-238 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > - Open-source data: Instructions and reasoning traces from existing datasets.

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  normal-adversary-26-aa63c521-f1ee-4f28-8fc9-2140e98e0e8c
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:five-distillation-normal-author:2026-11-12T06:13:51.768312Z
- Source verifier: pass · 11 Nov 2026
  normal-source-verifier.fivecards-aimmo-v2.20261112T064639244381Z.5871b313

Approved evidence · As of 12 Nov 2026

[AM-DeepSeek-R1-Distilled](https://sciencetostartup.com/research/datasets/dataset.am-deepseek-r1-distilled/) · has stage: AM processing describes rule- and LLM-based reference-answer checks for part of the data, sandbox verification for code with test cases, and reward-model scoring followed by rejection sampling.

Permanent record ID: [candidate.distill5.am.partial-verification-conflict.v1](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.distill5.am.partial-verification-conflict.v1)

- The introduction says all responses underwent rigorous verification, but the limitations say the LLM-generated dataset was not strictly verified and retains factuality shortcomings; both statements remain explicit.
- Reference answers and test cases are documented only for some records; the schema does not establish universal answer-check or executable-test coverage.

Source records

- [AM-DeepSeek-R1-Distilled-1.4M — provenance](https://sciencetostartup.com/research/data/sources/8/#source-distill5.source.am.provenance.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF97-125 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > All responses in the dataset are distilled from the reasoning model (mostly
- [AM-DeepSeek-R1-Distilled-1.4M — limits](https://sciencetostartup.com/research/data/sources/9/#source-distill5.source.am.limits.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF241-253 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Since this dataset was generated by LLM and was not strictly verified,
- [AM-DeepSeek-R1-Distilled-1.4M — fields](https://sciencetostartup.com/research/data/sources/6/#source-distill5.source.am.fields.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF127-138 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > - \*\*\`messages\`\*\*: Array with user - assistant interaction objects, Each having \`role\`、\`content\`
- [AM-DeepSeek-R1-Distilled-1.4M — test schema](https://sciencetostartup.com/research/data/sources/e/#source-distill5.source.am.test-schema.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF17-42 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > - name: test_case

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  normal-adversary-26-aa63c521-f1ee-4f28-8fc9-2140e98e0e8c
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:five-distillation-normal-author:2026-11-12T06:13:51.768312Z
- Source verifier: pass · 11 Nov 2026
  normal-source-verifier.fivecards-aimmo-v2.20261112T064639244381Z.5871b313

Approved evidence · As of 12 Nov 2026

[AM-DeepSeek-R1-Distilled](https://sciencetostartup.com/research/datasets/dataset.am-deepseek-r1-distilled/) · documents: AM records are documented as user/assistant messages with role, content and info; assistant content separates reasoning and answers, and info can retain source, reference answers, test cases and separate reasoning/answer content.

Permanent record ID: [candidate.distill5.am.record-source-and-trace-format.v1](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.distill5.am.record-source-and-trace-format.v1)

- The illustrated user source is natural_reasoning and assistant source am-0309, an example of distinct prompt/response provenance rather than a corpus census.
- The header represents test_case as a struct but the loading example declares a string; this mismatch is retained without claiming executable parser compatibility.
- Reference answers and code test cases apply only to some problems, and nested attribution may be inaccurate.

Source records

- [AM-DeepSeek-R1-Distilled-1.4M — fields](https://sciencetostartup.com/research/data/sources/6/#source-distill5.source.am.fields.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF127-138 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > - \*\*\`messages\`\*\*: Array with user - assistant interaction objects, Each having \`role\`、\`content\`
- [AM-DeepSeek-R1-Distilled-1.4M — example](https://sciencetostartup.com/research/data/sources/a/#source-distill5.source.am.example.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF140-161 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > "source":"natural_reasoning",
- [AM-DeepSeek-R1-Distilled-1.4M — sources](https://sciencetostartup.com/research/data/sources/e/#source-distill5.source.am.sources.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF204-238 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > - Open-source data: Instructions and reasoning traces from existing datasets.
- [AM-DeepSeek-R1-Distilled-1.4M — test schema](https://sciencetostartup.com/research/data/sources/e/#source-distill5.source.am.test-schema.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF17-42 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > - name: test_case
- [AM-DeepSeek-R1-Distilled-1.4M — loader](https://sciencetostartup.com/research/data/sources/0/#source-distill5.source.am.loader.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF180-200 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > "test_case": Value("string"),
- [AM-DeepSeek-R1-Distilled-1.4M — limits](https://sciencetostartup.com/research/data/sources/9/#source-distill5.source.am.limits.v1) Locator: Pinned README.md at Hugging Face revision 53531c06634904118a2dcd83961918c4d69d1cdf; raw response SHA256 bde91302b06cfce799ef2c153ac84a9275daa3a16a42a084ee12fee1f0d239b7; UTF-8 decode then split on literal LF, terminal empty line counted; LF241-253 inclusive. Entire declared span is supporting context; excerpt is a literal anchor.

  > Since this dataset was generated by LLM and was not strictly verified,

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  normal-adversary-26-aa63c521-f1ee-4f28-8fc9-2140e98e0e8c
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:five-distillation-normal-author:2026-11-12T06:13:51.768312Z
- Source verifier: pass · 11 Nov 2026
  normal-source-verifier.fivecards-aimmo-v2.20261112T064639244381Z.5871b313

## Connected evidence

- [AM-DeepSeek-R1-Distilled-1.4M — configs](https://sciencetostartup.com/research/data/sources/3/#source-distill5.source.am.configs.v1)
- [AM-DeepSeek-R1-Distilled-1.4M — example](https://sciencetostartup.com/research/data/sources/a/#source-distill5.source.am.example.v1)
- [AM-DeepSeek-R1-Distilled-1.4M — fields](https://sciencetostartup.com/research/data/sources/6/#source-distill5.source.am.fields.v1)
- [AM-DeepSeek-R1-Distilled-1.4M — files](https://sciencetostartup.com/research/data/sources/5/#source-distill5.source.am.files.v1)
- [AM-DeepSeek-R1-Distilled-1.4M — license](https://sciencetostartup.com/research/data/sources/2/#source-distill5.source.am.license.v1)
- [AM-DeepSeek-R1-Distilled-1.4M — limits](https://sciencetostartup.com/research/data/sources/9/#source-distill5.source.am.limits.v1)
- [AM-DeepSeek-R1-Distilled-1.4M — loader](https://sciencetostartup.com/research/data/sources/0/#source-distill5.source.am.loader.v1)
- [AM-DeepSeek-R1-Distilled-1.4M — provenance](https://sciencetostartup.com/research/data/sources/8/#source-distill5.source.am.provenance.v1)
- [AM-DeepSeek-R1-Distilled-1.4M — sources](https://sciencetostartup.com/research/data/sources/e/#source-distill5.source.am.sources.v1)
- [AM-DeepSeek-R1-Distilled-1.4M — test schema](https://sciencetostartup.com/research/data/sources/e/#source-distill5.source.am.test-schema.v1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=dataset.am-deepseek-r1-distilled&edition=research-2026-11-12.1&record=%2Fresearch%2Fdatasets%2Fdataset.am-deepseek-r1-distilled%2F&title=AM-DeepSeek-R1-Distilled#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20dataset.am-deepseek-r1-distilled%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fdatasets%2Fdataset.am-deepseek-r1-distilled%2F%20%C2%B7%20AM-DeepSeek-R1-Distilled) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
