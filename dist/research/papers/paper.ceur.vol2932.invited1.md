---
title: "VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions"
description: "ROVER aligns submitted word sequences and votes at each token, allowing an output different from every worker submission; RASA and HRRASA instead choose…"
canonical: "https://sciencetostartup.com/research/papers/paper.ceur.vol2932.invited1/"
url: "https://sciencetostartup.com/research/papers/paper.ceur.vol2932.invited1/"
last-updated: "2026-11-12"
---

# VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions

Approved evidence



paper.ceur.vol2932.invited1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Distinct primary research work identified by its native CEUR volume/publication key or exact stable creator-hosted primary-work URL. Complete primary text and declared critical visual contexts were actually read separately by author, source verifier and adversarial AI invocations, and every approved assertion binds their exact original reviews. Source-study counts, scoring/participant denominators and methodological examples remain qualified. Historical organizational roles are not current commercial qualification, source delivery is not inferred from affiliation, dataset-family identity is separate, and no experiment replication or comprehensive upstream rights clearance is claimed. This metadata admission is not a frozen-core eligibility decision.

**Review depth**

full source

**Disposition**

included

**ceur**

Vol-2932/invited1

## Approved findings

Approved evidence · As of 12 Nov 2026

[VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/papers/paper.ceur.vol2932.invited1/) · paper method: ROVER aligns submitted word sequences and votes at each token, allowing an output different from every worker submission; RASA and HRRASA instead choose one submitted transcription.

Permanent record ID: [candidate.next8.vldb2021.paper.aggregation-baselines.v2](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.vldb2021.paper.aggregation-baselines.v2)

- The report gives private-test AWAcc of 92.25% for ROVER and 91.04% for each of RASA and HRRASA.
- HRRASA additionally uses local reliability represented by GLEU distance to other responses for the recording.

Source records

- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/1/#source-next8.source.vldb2021.baselines.v1) Locator: Pinned CEUR Vol2932 invited1 PDF; complete 1-based Python str.splitlines LF139–163, inclusive. Full declared span supports statement/qualifications; excerpt is a short anchor. Exact PDF/text SHA and actual full-read/critical-visual scopes are separately pinned.

  > 4.1. Baselines We offered two kinds non-trivial baselines in our shared task, ROVER and RASA & HRRASA.

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  6a455f4f-a841-4db8-be32-f7d9fd0b8fbb
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_blind_verifier_primary01_actual_20261112T021100Z

Approved evidence · As of 12 Nov 2026

[VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/papers/paper.ceur.vol2932.invited1/) · paper method: The shared-task dataset was constructed from normalized English Wikipedia and BookCorpus sentences, synthesized as audio with Yandex SpeechKit and transcribed on Toloka by at least five different workers per recording.

Permanent record ID: [candidate.next8.vldb2021.paper.data-construction.v2](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.vldb2021.paper.data-construction.v2)

Source records

- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/0/#source-next8.source.vldb2021.construction.v1) Locator: Pinned CEUR Vol2932 invited1 PDF; complete 1-based Python str.splitlines LF82–104, inclusive. Full declared span supports statement/qualifications; excerpt is a short anchor. Exact PDF/text SHA and actual full-read/critical-visual scopes are separately pinned.

  > 2. Dataset and Evaluation Criterion We used the Vox DIY approach to produce an English language dataset for our shared task

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  6a455f4f-a841-4db8-be32-f7d9fd0b8fbb
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_blind_verifier_primary01_actual_20261112T021100Z

Approved evidence · As of 12 Nov 2026

[VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/papers/paper.ceur.vol2932.invited1/) · dataset size: Table 1 lists 9,700 training recordings with 67,900 transcriptions and 4,502 test recordings with 31,514 transcriptions; the test set is split into 1,500 public and 3,002 private recordings.

Permanent record ID: [candidate.next8.vldb2021.paper.dataset-splits.v2](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.vldb2021.paper.dataset-splits.v2)

- Section 2 separately reports 99,414 transcriptions for 9,700 recordings; that prose recording total differs from the train-plus-test counts in Table 1 and is retained as an unresolved source inconsistency.

Source records

- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/7/#source-next8.source.vldb2021.split-counts.v1) Locator: Pinned CEUR Vol2932 invited1 PDF; complete 1-based Python str.splitlines LF57–90, inclusive. Full declared span supports statement/qualifications; excerpt is a short anchor. Exact PDF/text SHA and actual full-read/critical-visual scopes are separately pinned.

  > Table 1 Shared Task Dataset Overview

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  6a455f4f-a841-4db8-be32-f7d9fd0b8fbb
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_blind_verifier_primary01_actual_20261112T021100Z

Approved evidence · As of 12 Nov 2026

[VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/papers/paper.ceur.vol2932.invited1/) · evaluates: The competition scores mean per-recording word accuracy, AWAcc = mean(max(0, 1−WER(r))) × 100%, using JiWER for each recording; live competition scores use the public test subset and final standings use the private subset.

Permanent record ID: [candidate.next8.vldb2021.paper.evaluation-design.v3](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.vldb2021.paper.evaluation-design.v3)

- The practice phase provides training ground truth, while the evaluation phase hides test ground truth.
- The score averages clipped per-recording accuracies rather than applying one corpus-level word-error rate.

Source records

- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.vldb2021.metric-and-contest.cap-compliant-anchor.v2) Locator: Pinned CEUR Vol2932 invited1 PDF; complete 1-based Python str.splitlines LF91–131, inclusive. Full declared span supports statement/qualifications; excerpt is a short anchor. Exact PDF/text SHA and actual full-read/critical-visual scopes are separately pinned.

  > Since our dataset includes the ground truth transcription for each recording, we decided to apply

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  9bf50150-5ed3-44a3-a860-28740d7eb936
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:first3-four-source-anchor-correction:2026-11-12T03:07:52.195182Z
- Source verifier: pass · 11 Nov 2026
  coverage_next8_first3_anchor_corrections_actual_20261112T031625936861Z_1bce323b

Approved evidence · As of 12 Nov 2026

[VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/papers/paper.ceur.vol2932.invited1/) · documents: The authors report releasing the raw texts, baseline methods and scoring program, and link the Toloka/VLDB2021_Crowd_Science_Challenge repository.

Permanent record ID: [candidate.next8.vldb2021.paper.release-scope.v2](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.vldb2021.paper.release-scope.v2)

- The release statement describes its license as permissive.

Source records

- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/0/#source-next8.source.vldb2021.release.v1) Locator: Pinned CEUR Vol2932 invited1 PDF; complete 1-based Python str.splitlines LF214–240, inclusive. Full declared span supports statement/qualifications; excerpt is a short anchor. Exact PDF/text SHA and actual full-read/critical-visual scopes are separately pinned.

  > 5. Conclusion For us, the key takeaway from the organized shared task was the possibility to treat the

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  6a455f4f-a841-4db8-be32-f7d9fd0b8fbb
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_blind_verifier_primary01_actual_20261112T021100Z

Approved evidence · As of 12 Nov 2026

[VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/papers/paper.ceur.vol2932.invited1/) · documents: The report identifies Toloka as the platform used to collect the shared-task transcriptions and thanks the Toloka team for providing the crowdsourcing budget.

Permanent record ID: [candidate.next8.vldb2021.paper.toloka-role.v2](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.next8.vldb2021.paper.toloka-role.v2)

Source records

- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/0/#source-next8.source.vldb2021.construction.v1) Locator: Pinned CEUR Vol2932 invited1 PDF; complete 1-based Python str.splitlines LF82–104, inclusive. Full declared span supports statement/qualifications; excerpt is a short anchor. Exact PDF/text SHA and actual full-read/critical-visual scopes are separately pinned.

  > 2. Dataset and Evaluation Criterion We used the Vox DIY approach to produce an English language dataset for our shared task
- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.vldb2021.budget-role.v1) Locator: Pinned CEUR Vol2932 invited1 PDF; complete 1-based Python str.splitlines LF227–231, inclusive. Full declared span supports statement/qualifications; excerpt is a short anchor. Exact PDF/text SHA and actual full-read/critical-visual scopes are separately pinned.

  > Acknowledgments We would like to thank all the shared task participants for advancing the state-of-the-art in this

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  6a455f4f-a841-4db8-be32-f7d9fd0b8fbb
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:next8-normal-author:2026-11-12T02:01:49.331477+00:00
- Source verifier: pass · 11 Nov 2026
  coverage_next8_blind_verifier_primary01_actual_20261112T021100Z

Approved evidence · As of 12 Nov 2026

[VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/papers/paper.ceur.vol2932.invited1/) · paper method: The winning system fine-tuned a BART summarization model on the shared-task data, shuffled input transcriptions for augmentation and normalized British word forms to American forms; it achieved reported private-test AWAcc of 95.73%.

Permanent record ID: [candidate.next8.vldb2021.paper.winning-method.v3](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.vldb2021.paper.winning-method.v3)

- The comparison is within this 2021 shared task: Table 2 gives private-test ROVER AWAcc of 92.25%, and the public/private scores use distinct subsets.

Source records

- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/1/#source-next8.source.vldb2021.winning-system.v1) Locator: Pinned CEUR Vol2932 invited1 PDF; complete 1-based Python str.splitlines LF165–192, inclusive. Full declared span supports statement/qualifications; excerpt is a short anchor. Exact PDF/text SHA and actual full-read/critical-visual scopes are separately pinned.

  > 4.2. Winning Systems Out of the 18 participants of our competition, only 8 of them have beaten our ROVER baseline.
- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.vldb2021.standings.v1) Locator: Pinned CEUR Vol2932 invited1 PDF; complete 1-based Python str.splitlines LF298–325, inclusive. Full declared span supports statement/qualifications; excerpt is a short anchor. Exact PDF/text SHA and actual full-read/critical-visual scopes are separately pinned.

  > A. Competition Results Table 2 shows the competition results.
- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.vldb2021.metric-and-contest.cap-compliant-anchor.v2) Locator: Pinned CEUR Vol2932 invited1 PDF; complete 1-based Python str.splitlines LF91–131, inclusive. Full declared span supports statement/qualifications; excerpt is a short anchor. Exact PDF/text SHA and actual full-read/critical-visual scopes are separately pinned.

  > Since our dataset includes the ground truth transcription for each recording, we decided to apply

**AI review receipts**

- Adversarial: pass · 11 Nov 2026
  9bf50150-5ed3-44a3-a860-28740d7eb936
- Author: pass · 11 Nov 2026
  /root/coverage_union_closure_owner:first3-four-source-anchor-correction:2026-11-12T03:07:52.195182Z
- Source verifier: pass · 11 Nov 2026
  coverage_next8_first3_anchor_corrections_actual_20261112T031625936861Z_1bce323b

## Connected evidence

- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/1/#source-next8.source.vldb2021.baselines.v1)
- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/5/#source-next8.source.vldb2021.budget-role.v1)
- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/0/#source-next8.source.vldb2021.construction.v1)
- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/b/#source-next8.source.vldb2021.metric-and-contest.cap-compliant-anchor.v2)
- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/0/#source-next8.source.vldb2021.release.v1)
- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/7/#source-next8.source.vldb2021.split-counts.v1)
- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/4/#source-next8.source.vldb2021.standings.v1)
- [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions](https://sciencetostartup.com/research/data/sources/1/#source-next8.source.vldb2021.winning-system.v1)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.ceur.vol2932.invited1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.ceur.vol2932.invited1%2F&title=VLDB%202021%20Crowd%20Science%20Challenge%20on%20Aggregating%20Crowdsourced%20Audio%20Transcriptions#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.ceur.vol2932.invited1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.ceur.vol2932.invited1%2F%20%C2%B7%20VLDB%202021%20Crowd%20Science%20Challenge%20on%20Aggregating%20Crowdsourced%20Audio%20Transcriptions) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.
