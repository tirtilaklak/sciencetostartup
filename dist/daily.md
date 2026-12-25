---
title: "Daily scan"
description: "Research and company news on AI training, linked to the original sources. The latest Daily scan is dated 21 Dec 2026."
canonical: "https://sciencetostartup.com/daily/"
url: "https://sciencetostartup.com/daily/"
last-updated: "2026-12-21"
---

# Daily scan

21 Dec 2026



Research and company news on AI training.

The next scan date isn’t set. New scans are on hold until we fix our publishing tool.

[Previous snapshot · 20 Dec 2026](https://sciencetostartup.com/daily/2026-12-20/)

[RSS](https://sciencetostartup.com/daily/feed.xml)

**Snapshot archive and feeds**

[21 Dec 2026 12 items](https://sciencetostartup.com/daily/2026-12-21/)[20 Dec 2026 16 items](https://sciencetostartup.com/daily/2026-12-20/)[19 Dec 2026 12 items](https://sciencetostartup.com/daily/2026-12-19/)[2 Dec 2026 13 items](https://sciencetostartup.com/daily/2026-12-02/)[18 Nov 2026 13 items](https://sciencetostartup.com/daily/2026-11-18/)[17 Nov 2026 16 items](https://sciencetostartup.com/daily/2026-11-17/)[16 Nov 2026 18 items](https://sciencetostartup.com/daily/2026-11-16/)

[JSON Feed](https://sciencetostartup.com/daily/feed.json) [Research editions](https://sciencetostartup.com/research/feed.xml) [Research corrections](https://sciencetostartup.com/research/corrections/feed.xml)

12 selections

Source dates: 11 Dec 2026 – 18 Dec 2026

PaperChen Yang et al.Source 18 Dec 2026

## [LCPO checks a change in reward scores that pairwise rankings can miss](https://arxiv.org/abs/2612.30352)

Preference training usually asks whether a model favors the chosen answer over the rejected one. LCPO adds a penalty when the two reward scores fall too far relative to the gap between them. It improved judged performance in the authors’ experiments, but the penalty introduces an assumption about reward levels that preference labels alone cannot establish.

RLHF · Evaluation

**Details & sources**

**Focus**

A constraint on joint implicit-reward drift.

**Finding**

The primary three-seed Qwen2.5-7B setup reports AlpacaEval length-controlled win rates of 41.9±0.3% for LCPO, 34.5±0.4% for DPO and 38.9±0.5% for DPOP.

**Limits**

Results use model judges and separately tuned hyperparameters. The study does not report a replication with human preference judgments.

**Source date**

18 Dec 2026 · Original arXiv v1 submitted December 18, 2026 at 09:14:52 UTC.

**Read scope**

Reviewed v1 method, main results, Table 8, training and cross-judge checks, and calibration interpretation.

- [Authors and version history](https://arxiv.org/abs/2612.30352)
- [Version 1](https://arxiv.org/html/2612.30352v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-21/#arxiv-2612-30352)

PaperMinming Ye et al.Source 18 Dec 2026

## [KKT-DPO varies the reference penalty by prompt](https://arxiv.org/abs/2612.30260)

KKT-DPO estimates a separate regularization setting for each prompt instead of applying one setting everywhere. The authors report higher preference benchmark scores, but they first generate a pool of reference answers to estimate those settings. That preparation cost was larger than the training run in their measured setup, so training time alone understates the work involved.

RLHF · Evaluation

**Details & sources**

**Focus**

Prompt-specific regularization estimated using reference-model samples.

**Finding**

On Mistral-7B-Instruct-v0.2, length-controlled AlpacaEval win rate was 34.17% versus 25.48% for DPO. Measured training used 47.056 versus 39.672 GPU-hours, plus 160 GPU-hours for reference generation.

**Limits**

Reference generation can be reused in principle; the measured setup generated it afresh. Coefficients rely on approximate assumptions and a tuned DPO anchor.

**Source date**

18 Dec 2026 · Original arXiv v1 submitted December 18, 2026 at 08:03:15 UTC.

**Read scope**

Reviewed v1 Sections 3–5, Table 1 and Appendices E–H, including cost.

- [Authors and version history](https://arxiv.org/abs/2612.30260)
- [Version 1](https://arxiv.org/html/2612.30260v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-21/#arxiv-2612-30260)

PaperBao Duong et al.Source 13 Dec 2026

## [JEPO learns which supplied answer to rank first](https://arxiv.org/abs/2612.21055)

JEPO applies preference training to a model that compares answer embeddings instead of writing an answer. Average ordering accuracy rose from 58.5% to 66.6% across the authors’ three evaluation sources. That result supports ranking supplied candidates in this setup. It does not show that the system can generate better text or preserve every visual grounding behavior.

RLHF · Evaluation

**Details & sources**

**Focus**

Preference optimization for a reduced-scale joint embedding model.

**Finding**

The predictor uses fixed candidate-text embeddings and a contrastive anchor. Five preference-training seeds share one supervised reference model.

**Limits**

The original checkpoint and mixtures were unavailable, so the authors built their own smaller reproduction. A separate supervised replicate collapsed.

**Source date**

13 Dec 2026 · Original arXiv v1 submitted December 13, 2026 at 18:39:42 UTC.

**Read scope**

Reviewed v1 Sections 2–3, Table 1, Section 5 and Appendix A.

- [Authors and version history](https://arxiv.org/abs/2612.21055)
- [Version 1](https://arxiv.org/html/2612.21055v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-21/#arxiv-2612-21055)

PaperGuangming Lu et al.Source 18 Dec 2026

## [Teacher support helps on math problems a small model never initially solved](https://arxiv.org/abs/2612.30147)

Credit-Guided Scaffolding gives a small model teacher guidance on difficult math problems, then trains it with reinforcement learning. It reached 15.37% accuracy on a set where the base model had failed every initial attempt. Teacher training followed by ordinary reinforcement learning reached 14.21%. The study did not establish that the small remaining advantage came from scaffolding itself.

RLHF · Evaluation

**Details & sources**

**Focus**

Teacher guidance and credit assignment in a zero-success initial problem set.

**Finding**

The evaluation uses 1,386 MATH problems selected by zero successes in 16 base-model attempts. Outcome-only GRPO scored 3.17%; the stronger teacher SFT-plus-GRPO baseline scored 14.21%. McNemar p=0.051 for the 15.37% comparison.

**Limits**

One benchmark and student–teacher pair; no general gain across seeds or model families is established.

**Source date**

18 Dec 2026 · Original arXiv v1 submitted December 18, 2026 at 06:38:15 UTC.

**Read scope**

Reviewed v1 method, experimental setup, Tables 1–2 and limitations.

- [Authors and version history](https://arxiv.org/abs/2612.30147)
- [Version 1](https://arxiv.org/html/2612.30147v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-21/#arxiv-2612-30147)

PaperMaxim Filimonov et al.Source 18 Dec 2026

## [A labeler can change accuracy when more texts go into each request](https://arxiv.org/abs/2612.30774)

AnnotateLLM tests how language models label batches of text. On one question classification dataset, GPT-OSS-20B fell from 77% accuracy at ten texts per request to 6% at a thousand. Another tested model stayed near the same accuracy. Batch size therefore needs checking for the chosen model and task; this experiment does not establish one safe limit for every labeler.

Data · Evaluation

**Details & sources**

**Focus**

Model-specific batching behavior in a text annotation tool.

**Finding**

Each of six public datasets supplied 1,000 random texts. GPT-6 Luna scored 85%, 88% and 86% at batches 10, 100 and 1,000 on TREC-QC.

**Limits**

The comparison lacks repeated-run uncertainty. Local browser storage does not prevent input texts being sent to external inference services.

**Source date**

18 Dec 2026 · Original arXiv v1 submitted December 18, 2026 at 13:41:40 UTC.

**Read scope**

Reviewed v1 history, batching method and Table 4.

- [Authors and version history](https://arxiv.org/abs/2612.30774)
- [Version 1](https://arxiv.org/html/2612.30774v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-21/#arxiv-2612-30774)

PaperYong GuoSource 18 Dec 2026

## [More retrieved context did not consistently help text classifiers](https://arxiv.org/abs/2612.30587)

Yong Guo tested whether retrieved examples help models classify new text when the examples’ labels are hidden. Most measured differences were negative, although one small model benefited on some tasks. This gives teams a reason to test added context before adopting it. The results do not establish that model size caused the differences or that models recovered hidden labels.

Data · Evaluation

**Details & sources**

**Focus**

Effects of retrieved unlabeled examples under the original prompt.

**Finding**

Of 81 correlated metric comparisons, 31 differences were positive and 50 negative. Twenty-one bootstrap intervals were wholly positive, all for the small model.

**Limits**

Comparisons share datasets and metrics. Models differ in more than size; the proposed implicit-label interpretation is correlational.

**Source date**

18 Dec 2026 · Original arXiv v1 submitted December 18, 2026 at 12:03:10 UTC.

**Read scope**

Reviewed v1 history, original-prompt experiment, retrieval setup, uncertainty and interpretation.

- [Authors and version history](https://arxiv.org/abs/2612.30587)
- [Version 1](https://arxiv.org/html/2612.30587v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-21/#arxiv-2612-30587)

PaperMehmet Murat HuyutSource 18 Dec 2026

## [Paired agent traces test whether a judge notices a changed fault](https://arxiv.org/abs/2612.30344)

This benchmark pairs traces from the same user question but changes where the fault is injected. A pair counts as correct only if the judge locates both injected faults, but the reported pair scores do not establish reasoning across the conversation. Thinking-enabled Gemma did better on the reported pairs, but it also received a much larger output budget. The study does not separate those two changes.

Data · Evaluation

**Details & sources**

**Focus**

Matched evaluation pairs and injected-fault classification.

**Finding**

The 339 pairs reuse 469 traces from 155 queries. Direct Gemma scored 73.8% individually and 56.6% on both traces; the thinking setup scored 78.5% and 66.1%.

**Limits**

Pairs are selected rather than a representative error sample. Labels identify injected faults and do not establish the first natural failure in a session.

**Source date**

18 Dec 2026 · Original arXiv v1 submitted December 18, 2026 at 09:10:41 UTC.

**Read scope**

Reviewed v1 Sections 3–7, Tables 1–4, data construction and output budgets.

- [Authors and version history](https://arxiv.org/abs/2612.30344)
- [Version 1](https://arxiv.org/html/2612.30344v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-21/#arxiv-2612-30344)

PaperRuihua Luo et al.Source 18 Dec 2026

## [Paper2ALE turns research methods into tasks that experts still audit](https://arxiv.org/abs/2612.31191)

Paper2ALE builds executable evaluation tasks from numerical optimization papers and checks the outputs against source evidence. Experts accepted 18 of 24 tasks directly, compared with 13 from an independent best-of-three approach. Four more tasks passed after small repairs. Most of the extra direct passes came from one paper, so the result leaves open how well the approach transfers to other fields.

Data · Evaluation

**Details & sources**

**Focus**

Source-grounded task construction followed by expert audit.

**Finding**

The final 22 tasks came from nine papers. The best evaluated agent passed 10 of 22 tasks in one rollout per task.

**Limits**

Task packages first appeared before the December 18 preprint. Experiments used Chinese prompts; English translations were not separately evaluated. Harnesses differ, and archive contents were not inspected.

**Source date**

18 Dec 2026 · Original arXiv v1 submitted December 18, 2026 at 17:23:03 UTC.

**Read scope**

Reviewed v1 Sections 5–6, the expert audit and original repository release metadata.

- [Authors and version history](https://arxiv.org/abs/2612.31191)
- [Version 1](https://arxiv.org/html/2612.31191v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-21/#arxiv-2612-31191)

Company newsManifest and Laude VenturesSource 15 Dec 2026

## [Manifest launches a shared home for Harbor evaluations](https://www.manifest.sh/)

Manifest announced $60 million in seed funding and made Harbor Hub generally available. The product brings evaluation tasks and experiment records into one place, with a server for running agent trials. The announcements describe what the service offers. They do not establish how much it will improve another team’s results, and spending routed through the Harbor framework is not Manifest revenue.

Companies · Data · Evaluation

**Details & sources**

**Focus**

A commercial service around Harbor evaluation workflows.

**Finding**

Company and investor describe a rollout server, task and dataset registry, and shared experiment records.

**Limits**

No signed-in run was tested. Adoption and performance figures remain attributed claims.

**Source date**

15 Dec 2026 · Laude’s dated launch article and Manifest’s announcement establish December 15.

**Read scope**

Reviewed the company announcement, dated lead-investor release and public product description.

- [Manifest announcement](https://www.manifest.sh/)
- [Dated lead-investor launch article](https://laude.vc/news/manifest-the-company-for-eval-driven-development)

[Link to this item](https://sciencetostartup.com/daily/2026-12-21/#manifest-harbor-hub-launch)

Company newsDelightful AISource 11 Dec 2026

## [Delightful AI launches a scientific expert network after a seed round](https://delightfullabs.ai/blog/delightful-ai-emerges)

Delightful AI announced $12.5 million in seed funding and a paid network of scientists and clinicians. It says it turns unpublished records into simulated research tasks, with experts helping write graders and evaluate model decisions. The announcement describes a source of specialist training work, but it does not provide benchmark evidence that the approach improves model performance.

Companies · Data · Evaluation

**Details & sources**

**Focus**

Specialist data and evaluation services for science and medicine.

**Finding**

The company reports partnerships with more than 50 scientific and healthcare organizations.

**Limits**

Partnership counts and customer relationships are company claims. No personal eligibility or available paid assignment was verified.

**Source date**

11 Dec 2026 · The company dated the announcement December 11.

**Read scope**

Reviewed the dated launch and service description.

- [Funding and expert-network announcement](https://delightfullabs.ai/blog/delightful-ai-emerges)

[Link to this item](https://sciencetostartup.com/daily/2026-12-21/#delightful-scientific-expert-network)

ReleaseThunder ComputeSource 11 Dec 2026

## [Thunder adds a way to hold CPU type fixed during evaluations](https://www.thundercompute.com/blog)

Thunder’s Sandbox SDK v1 lets users request a fixed CPU type alongside their GPUs. That can address a source of timing variation when evaluating code or kernel performance. The release also adds snapshots of checkpoint files. Access remains a private beta, and the announcement does not establish an independent speed or reliability improvement.

Companies · Data · Evaluation

**Details & sources**

**Focus**

Hardware control and recovery features for agent evaluation environments.

**Finding**

Thunder says a customer used CPU pinning to reduce benchmark timing noise. Snapshots preserve files for restart; the release does not promise a live process snapshot.

**Limits**

Customer evidence is attributed. The SDK and sandbox service were not run.

**Source date**

11 Dec 2026 · The official blog index dates SDK v1 December 11; the article itself has no visible date.

**Read scope**

Reviewed the dated official index and release sections on timing, recovery and access.

- [Dated official index](https://www.thundercompute.com/blog)
- [SDK v1 release](https://www.thundercompute.com/blog/thunder-sandbox-sdk-v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-21/#thunder-sandbox-sdk-v1)

ReleaseKORA BenchSource 14 Dec 2026

## [KORA v3 tests simulated child conversations and checks its judges](https://korabench.ai/insights)

KORA v3 tests how models respond to simulated conversations with children. It launched with 45 models and added one the next day. Experts also checked a sample of the automated judges’ decisions. Short, English-language API conversations do not establish how safe a deployed product is for real children.

Companies · Evaluation

**Details & sources**

**Focus**

Simulation-based child-safety evaluation with expert calibration.

**Finding**

The launch cohort had 175,495 conversations; the December 15 cohort had 46 models and 179,394 conversations. The methodology reports 78% binary judge–expert agreement versus 79% expert–expert agreement.

**Limits**

The scenarios use a US context and do not measure observed child harm. Cohorts and judged scores must remain dated.

**Source date**

14 Dec 2026 · KORA’s changelog records the December 14 launch and a December 15 model addition.

**Read scope**

Reviewed release changelog, validation and scope limitations; the captured insights HTML was bounded and not a complete full-page capture.

- [Release and cohort changelog](https://korabench.ai/insights)
- [Judging method and limits](https://korabench.ai/methodology)

[Link to this item](https://sciencetostartup.com/daily/2026-12-21/#kora-v3-child-safety-evaluation)

**Dates, sources & background**

**Snapshot**

Selection date in Pacific time

**Source date**

Original publication or release date, including arXiv submissions. We label later updates.

**Coverage**

We attribute results to their authors and flag readings based on abstracts or announcements. The list includes no independent replication.

**Background**

Story summaries paraphrase the sources. Wikipedia excerpts below are verbatim.

### RLHF

> In machine learning, reinforcement learning from human feedback (RLHF) is a technique to align an intelligent agent with human preferences.

[Wikipedia · Reinforcement learning from human feedback](https://en.wikipedia.org/w/index.php?oldid=1382030889) · [Authors & history](https://en.wikipedia.org/w/index.php?title=Reinforcement_learning_from_human_feedback&action=history) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · Verbatim excerpt

### Synthetic data

> Synthetic data are artificially generated data not produced by real-world events.

[Wikipedia · Synthetic data](https://en.wikipedia.org/w/index.php?oldid=1377697117) · [Authors & history](https://en.wikipedia.org/w/index.php?title=Synthetic_data&action=history) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · Verbatim excerpt

[Wikipedia revision & download records](https://sciencetostartup.com/daily/wikipedia-context.json)

Site search covers 7 published snapshots.

[Download this snapshot · JSON](https://sciencetostartup.com/daily/2026-12-21/snapshot.json)
