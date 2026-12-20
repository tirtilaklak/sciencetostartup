---
title: "Daily scan"
description: "16 sourced selections for 20 Dec 2026: RLHF, data, evaluation and AI company news. Original source dates and limits retained."
canonical: "https://sciencetostartup.com/daily/"
url: "https://sciencetostartup.com/daily/"
last-updated: "2026-12-20"
---

# Daily scan

20 Dec 2026



Research and company news on AI training.

[Previous snapshot · 19 Dec 2026](https://sciencetostartup.com/daily/2026-12-19/)

[RSS](https://sciencetostartup.com/daily/feed.xml)

**Snapshot archive and feeds**

[20 Dec 2026 16 items](https://sciencetostartup.com/daily/2026-12-20/)[19 Dec 2026 12 items](https://sciencetostartup.com/daily/2026-12-19/)[2 Dec 2026 13 items](https://sciencetostartup.com/daily/2026-12-02/)[18 Nov 2026 13 items](https://sciencetostartup.com/daily/2026-11-18/)[17 Nov 2026 16 items](https://sciencetostartup.com/daily/2026-11-17/)[16 Nov 2026 18 items](https://sciencetostartup.com/daily/2026-11-16/)

[JSON Feed](https://sciencetostartup.com/daily/feed.json) [Research editions](https://sciencetostartup.com/research/feed.xml) [Research corrections](https://sciencetostartup.com/research/corrections/feed.xml)

16 selections

Source dates: 9 Dec 2026 – 18 Dec 2026

DatasetArenaSource 18 Dec 2026

## [Arena opens two datasets on how agents behave at work](https://arena.ai/blog/agent-arena-paper)

Arena released 10,000 conversations with agents powered by 32 models and a separate set of 300 annotated cases where an agent went wrong. The annotations point to evidence in the conversation, which helps reviewers check why the case was flagged. The selected cases are useful for testing a detector, but they cannot tell you how often agents fail.

Data · Evaluation

**Details & sources**

**Focus**

Public conversations and evidence for specific alignment failures.

**Finding**

The updated alignment card counts 300 cases across 296 sessions. The larger release balances session counts across models and favors recent sessions.

**Limits**

Sessions connected to external accounts were excluded. The alignment cases were selected for three failure types.

**Source date**

18 Dec 2026 · Arena announced the release on December 18; the version 1 preprint was submitted on December 16 at 18:43:45 UTC.

**Read scope**

Reviewed the December 18 announcement, the preprint’s assignment and sampling methods, and both dataset cards.

- [Arena release announcement](https://arena.ai/blog/agent-arena-paper)
- [Preprint and sampling method](https://arxiv.org/html/2612.27331v1)
- [10,000-conversation dataset card](https://huggingface.co/datasets/lmarena-ai/agent-arena-10k)
- [Alignment case counts and data card](https://huggingface.co/datasets/lmarena-ai/agent-arena-alignment)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#arena-agent-sessions-dec18)

Company newsAnthropicSource 18 Dec 2026

## [Anthropic plans pretraining restrictions for its next Opus](https://www.anthropic.com/news/expanding-safeguards-ai-research)

Anthropic says its next Opus model will block work on language model pretraining at every model size. Claude apps will automatically switch to an earlier model for blocked requests; API users can opt in. Most reinforcement learning work will still be available on that Opus model under the announced policy. The post gives no rollout date.

Companies · RLHF · Data

**Details & sources**

**Focus**

Announced policy for the next Opus and what fallback means for research workflows.

**Finding**

The blocks will be visible. Anthropic describes separate training changes as well; the next Opus policy is a future product change.

**Limits**

The announcement does not establish how accurately blocks will apply in practice or when the next Opus will ship.

**Source date**

18 Dec 2026 · Anthropic published the policy announcement on December 18.

**Read scope**

Reviewed the announcement's overview and implementation section.

- [Anthropic policy announcement](https://www.anthropic.com/news/expanding-safeguards-ai-research)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#anthropic-next-opus-pretraining-policy)

PaperHao Chen et al.Source 17 Dec 2026

## [An Earth science benchmark checks the quality of agents’ finished datasets](https://arxiv.org/abs/2612.29183)

EarthDataBench asks agents to turn source material into scientific data products across 40 tasks. With the method specified, agents produced an output in 86% of 1,000 attempts, but only 15% reached or exceeded the quality of the expert reference. Getting a workflow to run is one checkpoint. The output still needs a scientific check.

Data · Evaluation

**Details & sources**

**Focus**

Multi-step Earth science data work assessed against expert products and independent observations.

**Finding**

In the prescribed-method condition, the authors pooled 1,000 outcomes across 25 result sets for 17 model and harness configurations. Of those outcomes, 0.7% exceeded expert references.

**Limits**

The task mix covers Earth science unevenly. Models may have encountered the source papers before evaluation.

**Source date**

17 Dec 2026 · Original arXiv submission, version 1, on December 17, 2026 at 17:18:16 UTC.

**Read scope**

Reviewed the v1 task and scoring setup, Table 3 and the coverage limitations in Appendix A.

- [Authors and submission history](https://arxiv.org/abs/2612.29183)
- [Version 1 of the paper](https://arxiv.org/html/2612.29183v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#arxiv-2612-29183)

PaperAlexis Fox and David Alvarez-MelisSource 17 Dec 2026

## [Changing how much examples count can shift two model behaviors at once](https://arxiv.org/abs/2612.29203)

The authors changed how much individual training examples counted to make a model less likely to echo a user’s stated views. In their Gemma-2 2B experiment, that behavior fell 12.4 percentage points and refusal of harmful requests rose 9.9 points. The two behaviors moved together in this setup, which is a reason to check both when changing training weights.

Data · RLHF · Evaluation

**Details & sources**

**Focus**

Tracing the effect of training example weights on target and adjacent behaviors.

**Finding**

The reported sycophancy steering comparison uses metagradient weighting and averages four seeds. Other settings in the paper use different interventions and sometimes a single seed.

**Limits**

These results come from one small language model and the paper’s specific behavior tests.

**Source date**

17 Dec 2026 · Original arXiv submission, version 1, on December 17, 2026 at 17:26:53 UTC.

**Read scope**

Reviewed v1 Section 4.2, Table 1 and the discussion.

- [Authors and submission history](https://arxiv.org/abs/2612.29203)
- [Version 1 of the paper](https://arxiv.org/html/2612.29203v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#arxiv-2612-29203)

Company newsMercor and TechCrunchSource 17 Dec 2026

## [Mercor says some clients paused projects during security reviews](https://www.mercor.com/blog/update-from-mercor-december-17/)

Mercor said a few customers temporarily paused some projects while it reviewed a security incident. CEO Brendan Foody said he expected most paused projects to resume as early as that week. The update confirms that there were project interruptions. It leaves open which projects were affected and when work actually resumed.

Companies · Data

**Details & sources**

**Focus**

Project delivery interruptions acknowledged by an AI training data supplier.

**Finding**

Mercor described the incident as affecting limited parts of its infrastructure and said the pauses covered a small subset of projects.

**Limits**

Affected customers, project details and completed resumptions were not confirmed in the company’s statement.

**Source date**

17 Dec 2026 · Mercor published its statement and TechCrunch reported on it on December 17.

**Read scope**

Reviewed Mercor’s published statement and the company response in TechCrunch’s original reporting.

- [Mercor’s December 17 statement](https://www.mercor.com/blog/update-from-mercor-december-17/)
- [TechCrunch’s reporting and company response](https://techcrunch.com/2026/12/17/mercor-acknowledges-customers-paused-projects-after-security-incident/)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#mercor-project-pauses-dec17)

PaperGabriel Díaz Ramos et al.Source 16 Dec 2026

## [A synthetic data test used its holdout to make the data](https://arxiv.org/abs/2612.27110)

NIFTSy generates the structured parts of a record separately from its text. On an income prediction task, training on synthetic records gave a similar ranking score to training on real ones, but it did worse on balanced accuracy. The generator had seen the records used for the downstream test. That leaves performance on unseen records unresolved.

Data · Evaluation

**Details & sources**

**Focus**

How synthetic records compare with real training data under two measures of predictive utility.

**Finding**

For Adult-Text income, the reported AUROC was 0.831 with synthetic training and 0.846 with real training. Balanced accuracy was 0.542 and 0.707, respectively.

**Limits**

The synthesizer and example retrieval used the full real dataset for downstream evaluation. The privacy treatment applies to structured data; the paper does not measure free-text leakage.

**Source date**

16 Dec 2026 · Original arXiv submission, version 1, on December 16, 2026 at 18:16:10 UTC.

**Read scope**

Reviewed Sections 3–4, Section 6.2 and Table 6, plus the limitations in Section 7.

- [Authors and submission history](https://arxiv.org/abs/2612.27110)
- [Version 1 of the paper](https://arxiv.org/html/2612.27110v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#arxiv-2612-27110)

ReleaseLangChainSource 16 Dec 2026

## [LangChain releases a grader for long agent sessions](https://www.langchain.com/blog/raven-1-evaluating-agent-trajectories)

LangChain released raven-1 to judge what an agent did across a long session. When it flags a problem, it can point to the messages or tool calls that support its answer. That gives reviewers somewhere to start. The accuracy and cost comparisons come from LangChain’s own benchmark, so they may differ on another team’s traffic.

Companies · Evaluation

**Details & sources**

**Focus**

Finding evidence for evaluation questions within long agent traces.

**Finding**

The launch benchmark reports 90% of Claude Opus 5.5’s evaluation score at about 1/450 of its modeled cost. LangChain announced free use in LangSmith Online Evaluators through December 31.

**Limits**

The benchmark is internal. In LangSmith, an organization admin must enable the model and accept the data processing terms. LangChain says inference runs in the United States.

**Source date**

16 Dec 2026 · LangChain published the launch and technical write-up on December 16.

**Read scope**

Reviewed the release, benchmark setup in the technical write-up and LangSmith settings for evaluation data.

- [LangChain release and access terms](https://www.langchain.com/blog/raven-1-evaluating-agent-trajectories)
- [Benchmark setup](https://www.langchain.com/blog/how-we-built-raven-1-million-token-trajectories)
- [LangSmith data handling and settings](https://docs.langchain.com/langsmith/online-evaluations-trajectory-model-security)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#langchain-raven-1-launch)

Company newsPersim LabsSource 16 Dec 2026

## [Persim Labs raises $12 million to train robots from human video](https://persimlabs.ai/blog/announcement/)

Persim Labs announced a $12 million seed round and showed how it turns video of people using tools into tasks a robot can practice in simulation. Real robot trials help the team recalibrate the simulation. The preview shows the approach on selected tasks, but the company opened a waitlist and said its first model and dataset were still to come.

Companies · Data · RLHF

**Details & sources**

**Focus**

Using human examples and simulated practice to train physical dexterity.

**Finding**

Persim said it raised the seed funding from Spark Capital, with participation from Abstract, Sunflower and Ardent. The training workflow combines imitation and reinforcement learning in simulation.

**Limits**

The demonstrations are selected by the company. General performance across unseen tasks has not been established.

**Source date**

16 Dec 2026 · Persim dated its funding announcement and research preview December 16.

**Read scope**

Reviewed the funding announcement, Human2Sim workflow, physical recalibration and research preview.

- [Persim Labs funding and research preview](https://persimlabs.ai/blog/announcement/)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#persim-labs-seed-human2sim)

PaperWoogyeol Jin et al.Source 15 Dec 2026

## [A reward model scores early actions after seeing what happens next](https://arxiv.org/abs/2612.25436)

An action can look pointless until a later step shows what it made possible. This paper trains a reward model to judge each move after seeing the completed sequence. In one household task simulation, training with its labels produced similar success rates to training with labels from Gemini 3.5 Flash. It took less time to generate each step’s labels in that setup.

RLHF · Evaluation

**Details & sources**

**Focus**

Process feedback generated with access to later actions and outcomes.

**Finding**

In the Qwen3-1.7B ALFWorld run, average success over eight attempts per task was 75.28% on seen tasks and 68.93% on unseen ones with HPRM, versus 75.89% and 70.33% with online Gemini labels. Labeling took 2.92 versus 32.6 seconds per training step.

**Limits**

Gemini supplied the labels used to train the hindsight reward model. The timing excludes reward-model training, and the comparison is on a bounded benchmark.

**Source date**

15 Dec 2026 · Original arXiv submission, version 1, on December 15, 2026 at 20:12:57 UTC.

**Read scope**

Reviewed v1 Sections 3–5 and Appendix F, Table 14.

- [Authors and submission history](https://arxiv.org/abs/2612.25436)
- [Version 1 of the paper](https://arxiv.org/html/2612.25436v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#arxiv-2612-25436)

PaperAugusto B. Corrêa et al.Source 15 Dec 2026

## [Olmo plans better after post-training, with little direct planning data found](https://arxiv.org/abs/2612.25471)

Researchers asked two sizes of Olmo to solve formal planning tasks and compared base models with versions trained to reason. At 32 billion parameters, the reasoning model solved 49.4% versus 0.6% for the base model. The authors did not find verbatim benchmark tasks in the corpora they checked. That leaves open which parts of training helped and whether related examples were present.

RLHF · Evaluation

**Details & sources**

**Focus**

Formal planning on 977 tasks from the IPC 2023 Learning Track training collection.

**Finding**

Reported figures average three runs. The 7B model rose from about 0% to 21.9%. The authors found two non-benchmark prompts containing PDDL in Think preference data.

**Limits**

The exact-match audit examined pretraining at 7B only and cannot exclude paraphrased or equivalent tasks. It does not isolate a cause for the reported gains.

**Source date**

15 Dec 2026 · Original arXiv submission, version 1, on December 15, 2026 at 20:54:56 UTC.

**Read scope**

Reviewed v1 task protocol and results, corpus audit and Appendix B.

- [Authors and submission history](https://arxiv.org/abs/2612.25471)
- [Version 1 of the paper](https://arxiv.org/html/2612.25471v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#arxiv-2612-25471)

PaperYichuan Wang et al.Source 14 Dec 2026

## [ArtRL rewrites tasks when training stops getting useful feedback](https://arxiv.org/abs/2612.21970)

When every attempt at a training task succeeds or every attempt fails, the model gets little signal about which answer was better. ArtRL asks another model to write a related task at a different difficulty. On one terminal benchmark, the authors report 40.2% average success with rewrites versus 31.0% with a fixed task set. Creating the rewrites adds cost.

RLHF · Data · Evaluation

**Details & sources**

**Focus**

Adapting task difficulty online using results from recent rollouts.

**Finding**

With Qwen3.5-9B and 1,235 screened seed tasks, the authors report 22.2% base, 31.0% fixed-task RL and 40.2% ArtRL on Terminal-Bench 2.1, averaging five attempts per task. The strongest variant used Claude Opus 5.5 as task author.

**Limits**

Rewrites ran alongside training. The authors estimate that rewriting and verification added about 5% to GPU and sandbox costs for the 9B run.

**Source date**

14 Dec 2026 · Original arXiv submission, version 1, on December 14, 2026 at 10:56:54 UTC.

**Read scope**

Reviewed v1 Sections 4–6, Figure 4 and Appendix M.

- [Authors and submission history](https://arxiv.org/abs/2612.21970)
- [Version 1 of the paper](https://arxiv.org/html/2612.21970v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#arxiv-2612-21970)

ReleaseHandshake and Artificial AnalysisSource 14 Dec 2026

## [A banking benchmark separates partial credit from usable work](https://joinhandshake.com/research/ai/atlas-finance-v2/)

Handshake revised the grading for a benchmark that asks agents to build financial models in simulated firms. On the version run by Artificial Analysis, the highest scoring model earned 73.6% of the weighted credit but passed only 29.3% of attempts. Passing requires meeting every critical check and avoiding penalties, so a high average can still hide an error a banker would need to fix.

Companies · Evaluation

**Details & sources**

**Focus**

The difference between weighted rubric score and passing a simulated assignment.

**Finding**

Artificial Analysis ran 17 models on 100 tasks with three attempts per model on each task. Half the tasks were from the public v2 set and half were held out.

**Limits**

The tasks are simulations. Top scores are close within reported uncertainty, and the Handshake and Artificial Analysis harnesses differ.

**Source date**

14 Dec 2026 · Handshake and Artificial Analysis both dated their launch articles December 14.

**Read scope**

Reviewed Handshake’s release and the Artificial Analysis launch results and methodology.

- [Handshake v2 release](https://joinhandshake.com/research/ai/atlas-finance-v2/)
- [Artificial Analysis results and examples](https://artificialanalysis.ai/articles/atlas-finance-aa)
- [Evaluation design](https://artificialanalysis.ai/methodology/intelligence-benchmarking)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#atlas-finance-v2-aa)

PaperHua Qu et al.Source 13 Dec 2026

## [A preference learner reversed a useful ranking on short answers](https://arxiv.org/abs/2612.23080)

The researchers deliberately flipped some labels in a summarization dataset and tested which labels a learner gave more weight. On pairs labeled as preferring the shorter answer, the model’s initial signal tended to rank intact labels above flipped ones. Its learned weights tended to do the reverse. That is a reason to audit what a weighting rule learns, even when its inputs look useful.

RLHF · Data · Evaluation

**Details & sources**

**Focus**

Ranking deliberately flipped versus intact labels within observed short-preference pairs in a DPO experiment.

**Finding**

In the paper’s two-network variant, the intact-over-flipped ranking scored 0.739 AUC using the input margin and 0.261 using the learned weight in the same subgroup.

**Limits**

AUC here measures label ranking, not summary quality. The study used one summarization setup and injected label noise.

**Source date**

13 Dec 2026 · Original arXiv submission, version 1, on December 13, 2026 at 12:19:25 UTC.

**Read scope**

Reviewed v1 Sections 4–7 and Table 2.

- [Authors and submission history](https://arxiv.org/abs/2612.23080)
- [Version 1 of the paper](https://arxiv.org/html/2612.23080v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#arxiv-2612-23080)

PaperYufa Zhou and Yu LiSource 10 Dec 2026

## [Averaging two shorter training runs beat one longer run in a math study](https://arxiv.org/abs/2612.17722)

The authors compared one long reinforcement learning run with two runs of half the length, then averaged the two shorter runs’ model weights. Using the same total number of training steps, the averaged version came out ahead in 24 of 28 comparisons. The runs shared a Qwen3 base and training setup, so the result is a reason to test checkpoint averaging in similar conditions.

RLHF · Evaluation

**Details & sources**

**Focus**

Comparison of checkpoint averaging and continued training at the same total RL budget.

**Finding**

The paired checkpoints were taken at step 2,064 and compared with single-run checkpoints at step 4,128. Comparisons span sizes, lineages and two math evaluations.

**Limits**

The 28 comparisons are not independent training runs. The study does not establish similar gains across model families or broad tasks.

**Source date**

10 Dec 2026 · Original arXiv submission, version 1, on December 10, 2026 at 22:00:30 UTC.

**Read scope**

Reviewed v1 Sections 3 and 6.3, Table 7 and the limitations.

- [Authors and submission history](https://arxiv.org/abs/2612.17722)
- [Version 1 of the paper](https://arxiv.org/html/2612.17722v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#arxiv-2612-17722)

DatasetLlamaIndexSource 10 Dec 2026

## [ExtractBench fixes expected answers without changing the documents](https://huggingface.co/datasets/llamaindex/ExtractBench/raw/v1.2/README.md)

LlamaIndex corrected expected extraction values in 153 of ExtractBench’s 370 documents and broadened the list of accepted answers. The underlying documents and schemas stayed the same, so teams can rescore saved results using the new labels. A score computed against the revised answers needs its version attached when compared with earlier runs.

Data · Evaluation

**Details & sources**

**Focus**

Annotation correction in an existing document extraction benchmark.

**Finding**

The v1.2 card reports 9,134 fields with accepted alternatives, up from 839. All 370 documents now have bounding-box annotations.

**Limits**

The revised scores use different answer labels. The original paper and dataset release predate this update.

**Source date**

10 Dec 2026 · The changelog dates v1.2 to December 9; the public export commit is December 10 at 10:02:14 UTC.

**Read scope**

Reviewed the versioned dataset card, changelog and public export commit.

- [Version 1.2 card and annotation changes](https://huggingface.co/datasets/llamaindex/ExtractBench/raw/v1.2/README.md)
- [December 10 public export commit](https://huggingface.co/datasets/llamaindex/ExtractBench/commit/1a4a8f34cfd9f352d76682be32836e1769163300)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#extractbench-v12-corrected-annotations)

ReleaseShutterstockSource 9 Dec 2026

## [Shutterstock opens a catalog for sampling AI training data](https://www.shutterstock.com/press/Shutterstock-Builds-on-Leadership-i4BBd)

Shutterstock says its new platform lets AI teams browse and sample part of its existing licensing catalog. The initial selection includes first-person video and conversational audio. Shutterstock publishes a 30-day sample evaluation license that bars model training. Sample downloads and commercial pricing remain unverified.

Companies · Data

**Details & sources**

**Focus**

A discovery and sampling portal for some of Shutterstock’s training data catalog.

**Finding**

Shutterstock says Google Cloud provides the platform infrastructure. The launch selection covers a subset of the broader catalog.

**Limits**

The published sample agreement covers limited evaluation use for 30 days. It does not include training rights or establish commercial terms for a specific dataset.

**Source date**

9 Dec 2026 · Shutterstock dated its launch release December 9.

**Read scope**

Reviewed the launch release and Sections 1 and 2 of the sample agreement. No sample download or license purchase was tested.

- [Shutterstock’s launch announcement](https://www.shutterstock.com/press/Shutterstock-Builds-on-Leadership-i4BBd)
- [Sample data evaluation agreement](https://data.shutterstock.com/data-licensing-terms)

[Link to this item](https://sciencetostartup.com/daily/2026-12-20/#shutterstock-ai-data-platform)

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

Site search covers 6 published snapshots.

[Download this snapshot · JSON](https://sciencetostartup.com/daily/2026-12-20/snapshot.json)
