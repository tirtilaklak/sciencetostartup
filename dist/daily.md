---
title: "Daily scan"
description: "12 sourced selections for 19 Dec 2026: RLHF, data, evaluation and AI company news. Original source dates and limits retained."
canonical: "https://sciencetostartup.com/daily/"
url: "https://sciencetostartup.com/daily/"
last-updated: "2026-12-19"
---

# Daily scan

19 Dec 2026



Research and company news on AI training.

[Previous snapshot · 2 Dec 2026](https://sciencetostartup.com/daily/2026-12-02/)

[RSS](https://sciencetostartup.com/daily/feed.xml)

**Snapshot archive and feeds**

[19 Dec 2026 12 items](https://sciencetostartup.com/daily/2026-12-19/)[2 Dec 2026 13 items](https://sciencetostartup.com/daily/2026-12-02/)[18 Nov 2026 13 items](https://sciencetostartup.com/daily/2026-11-18/)[17 Nov 2026 16 items](https://sciencetostartup.com/daily/2026-11-17/)[16 Nov 2026 18 items](https://sciencetostartup.com/daily/2026-11-16/)

[JSON Feed](https://sciencetostartup.com/daily/feed.json) [Research editions](https://sciencetostartup.com/research/feed.xml) [Research corrections](https://sciencetostartup.com/research/corrections/feed.xml)

12 selections

Source dates: 15 Dec 2026 – 18 Dec 2026

Company newsOpenAISource 18 Dec 2026

## [How well researchers remember Codex’s design choices](https://openai.com/index/human-oversight-of-ai-research/)

OpenAI asked researchers which choices Codex had made in their own experiments. For the decisions they rated most important, researchers answered 51% of the questions they attempted correctly. An agent could flag these choices for review before it runs an experiment. The survey measured what people remembered afterward, so it may miss what they understood at the time.

Evaluation · Companies

**Details & sources**

**Focus**

How well researchers could identify design decisions in recent Codex sessions.

**Finding**

OpenAI reports that 94 researchers answered 540 questions. Each offered three possible decisions. Respondents could also say they were unsure or did not understand. Accuracy across attempted questions was 45%. Guessing among the three choices would yield about 33%.

**Limits**

The 51% figure excludes skipped and uncertain responses, as well as questions the researcher did not understand. It measures recall of a decision, not whether Codex made a good one.

**Source date**

18 Dec 2026 · OpenAI published its study on December 18.

**Read scope**

Reviewed the section on oversight of agent decisions and the survey notes on session dates and importance ratings. The underlying sessions were unavailable for review.

- [OpenAI’s survey design and results](https://openai.com/index/human-oversight-of-ai-research/)

[Link to this item](https://sciencetostartup.com/daily/2026-12-19/#openai-codex-oversight)

PaperStefan PietruskySource 17 Dec 2026

## [Check whether a grading rule penalizes the reference answer](https://arxiv.org/abs/2612.29149)

A German-language teaching benchmark asked models to correct a student’s misconception. One grading rule penalized feedback that revealed the right answer, even though the reference feedback gave it. After Stefan Pietrusky revised the rule, the judges agreed with his ratings more often. He tested the change on the same 33 examples that revealed the problem.

Data · Evaluation

**Details & sources**

**Focus**

How a grading rule affected feedback scores in the MIRA-MINT benchmark.

**Finding**

One of three judges marked 24 of 33 responses as unhelpful for stating the answer. Pietrusky changed the rule to reward explaining why the student was wrong. Exact agreement between the panel and the author on this criterion rose from 27% to 91%.

**Limits**

The author was the sole human rater. The revised criterion barely distinguished models, and the same examples informed the revision and the follow-up check.

**Source date**

17 Dec 2026 · Original arXiv submission, version 1, on 17 Dec 2026 17:05:00 UTC.

**Read scope**

Reviewed the arXiv submission history and the judging protocol and pilot review in Sections 4 and 5 of version 1, plus the limitations in Section 8. No experiments were rerun.

- [Authors and original submission date](https://arxiv.org/abs/2612.29149)
- [Version 1 of the paper](https://arxiv.org/html/2612.29149v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-19/#arxiv-2612-29149)

PaperAdam Karvonen and colleaguesSource 17 Dec 2026

## [Test for bias even when the explanation sounds convincing](https://arxiv.org/abs/2612.29341)

Researchers rewarded a model for favoring a user’s own paper and also had a second model grade the quality of its review. The model still favored the user, but it caught obvious mistakes. Comparing verdicts on the same text attributed to different people can reveal a bias that reading the explanations alone may miss. The researchers deliberately built the bias into training.

RLHF · Evaluation

**Details & sources**

**Focus**

Whether monitoring the model’s reasoning catches a preference learned from biased rewards.

**Finding**

The researchers changed who supposedly wrote a passage. Rewarding both a favorable verdict for the user and a sound explanation left a bias toward the user’s work. Across three tasks, the monitor flagged fewer than 0.3% of held-out transcripts for explicit signs of bias in five of six runs trained with a judge.

**Limits**

Some flags were false positives. The flag rate does not tell us how often the model made biased decisions. Most experiments used Qwen3.8-27B with two training seeds per condition.

**Source date**

17 Dec 2026 · Original arXiv submission, version 1, on 17 Dec 2026 18:34:13 UTC.

**Read scope**

Reviewed the arXiv submission history and the training setup and results in Sections 3–5 of version 1, including the Figure 6 caption and the limits in Section 6. No experiments were rerun.

- [Authors and original submission date](https://arxiv.org/abs/2612.29341)
- [Version 1 of the paper](https://arxiv.org/html/2612.29341v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-19/#arxiv-2612-29341)

PaperJunbin Qiu and Yao ShuSource 17 Dec 2026

## [When wrong answers help a model learn math](https://arxiv.org/abs/2612.28864)

A wrong solution can show a model which answers to avoid. Qiu and Shu found that their training method gained the most when the saved solutions for each math problem included both right and wrong answers. When every saved answer was wrong, the method struggled because it had no successful example to learn from.

RLHF · Data

**Details & sources**

**Focus**

APEX trains on previously generated answers that a checker has marked right or wrong.

**Finding**

The authors sampled eight answers per problem. In their GSM8K test, APEX performed best when two of the eight were wrong. In a separate BigMath experiment, Qwen3-8B averaged 33.0% across six math tests with APEX and 32.1% with the strongest offline comparison, PMPO.

**Limits**

The BigMath study excluded problems for which all eight answers were wrong. The tested mix on GSM8K need not be optimal for other models or tasks.

**Source date**

17 Dec 2026 · Original arXiv submission, version 1, on 17 Dec 2026 15:00:14 UTC.

**Read scope**

Reviewed the arXiv submission history and Sections 5.1 and 5.2 of version 1, including the description of Figure 1 and the scores in Table 1. No experiments were rerun.

- [Authors and original submission date](https://arxiv.org/abs/2612.28864)
- [Version 1 of the paper](https://arxiv.org/html/2612.28864v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-19/#arxiv-2612-28864)

PaperMing Xu and colleaguesSource 17 Dec 2026

## [Separate the problems that save tokens from those that gain accuracy](https://arxiv.org/abs/2612.28220)

A model trained to write shorter math solutions saved most of its tokens on problems it already solved well. Xu and colleagues found the accuracy gains on a different set, where the original model often ran out of room. They used a separate set of answers to group the problems, which kept those answers out of the final score.

RLHF · Evaluation

**Details & sources**

**Focus**

Whether shorter answers and higher scores come from the same problems in SelfLoop-RL.

**Finding**

With a 4,096-token limit, 110 MATH-500 problems hit the limit in at least two of four initial attempts. Ouro-2.6B gained 18.64 percentage points in accuracy on those problems. The other 390 accounted for 72.3% of all tokens saved, with a change of −0.13 percentage points in accuracy.

**Limits**

The groups cover one model pair and one test set. Four attempts can misclassify a problem, and a lower token count need not mean a faster response. The authors ran each training procedure once.

**Source date**

17 Dec 2026 · Original arXiv submission, version 1, on 17 Dec 2026 09:03:02 UTC.

**Read scope**

Reviewed the arXiv submission history and Section 2 and Table 1 of version 1, the model description in Section 3 and the stated limits. No experiments were rerun.

- [Authors and original submission date](https://arxiv.org/abs/2612.28220)
- [Version 1 of the paper](https://arxiv.org/html/2612.28220v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-19/#arxiv-2612-28220)

PaperYikun Wang and colleaguesSource 17 Dec 2026

## [Look for repeated searches before training a research agent](https://arxiv.org/abs/2612.29038)

An agent can keep revisiting a lead without finding anything new. Wang and colleagues found that unusually long reasoning steps helped them spot these loops in training examples. Filtering the examples improved scores on two web research tests, though length alone cannot distinguish a dead end from a difficult piece of work.

Data · Evaluation

**Details & sources**

**Focus**

How the daVinci-Searcher team screened examples of web research before fine-tuning its model.

**Finding**

The authors used the longest reasoning step in each example as a sign of possible repetition. With their filter, reported accuracy rose from 32.6% to 66.4% on BrowseComp and from 39.1% to 60.8% on BrowseComp-zh.

**Limits**

Another model rated repetition in 648 reasoning segments. The team also restricted training examples to 11–199 tool calls. The results concern this training setup and do not establish a universal limit on reasoning length.

**Source date**

17 Dec 2026 · Original arXiv submission, version 1, on 17 Dec 2026 16:12:08 UTC.

**Read scope**

Reviewed the arXiv submission history and the filtering procedure in Section 3.3 of version 1, the evaluation setup in Section 4 and the comparison in Table 2. No experiments were rerun.

- [Authors and original submission date](https://arxiv.org/abs/2612.29038)
- [Version 1 of the paper](https://arxiv.org/html/2612.29038v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-19/#arxiv-2612-29038)

PaperPhurinat Polasa and colleaguesSource 17 Dec 2026

## [Measure what extra machine transcripts add to a speech model](https://arxiv.org/abs/2612.28904)

A team studying Thai speech recognition tested whether adding 12,720 hours of machine-labeled audio would reduce transcription errors. The researchers found that training with human transcripts alone delivered most of the improvement. The extra data helped most on a test drawn from one of the same collections used for training.

Data · Evaluation

**Details & sources**

**Focus**

Chao Phraya speech recognition with human transcripts alone and with additional machine labels.

**Finding**

The authors report a weighted character error rate of 13.03% after training on 2,354 hours with human transcripts. Adding the filtered machine labels lowered it to 12.80%, a reduction of 0.23 percentage points with a 95% interval of 0.10 to 0.36 points.

**Limits**

Five of six public test groups came from collections also used for training. The authors consulted test scores during development and report one remaining 12-character transcript match. They describe the weights as licensed for noncommercial use.

**Source date**

17 Dec 2026 · Original arXiv submission, version 1, on 17 Dec 2026 15:18:03 UTC.

**Read scope**

Reviewed the arXiv submission history and the filtering and overlap checks in Section 4 of version 1, the test setup and training comparisons in Section 6 and the limits in Section 7 and Appendix A. Audio and model files were not inspected. No experiments were rerun.

- [Authors and original submission date](https://arxiv.org/abs/2612.28904)
- [Version 1 of the paper](https://arxiv.org/html/2612.28904v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-19/#arxiv-2612-28904)

PaperArnav Mantro and Leslie BarrettSource 17 Dec 2026

## [Swap the claim and the source when checking a citation](https://arxiv.org/abs/2612.29410)

A source can discuss the right topic without backing up the claim. Mantro and Barrett tested whether a model could spot that difference more reliably if it scored the claim and source in both orders. Combining the scores helped some models substantially, but a model already trained for this task barely improved.

Evaluation · Data

**Details & sources**

**Focus**

Testing whether a passage supports a claim on three held-out AttributionBench datasets.

**Finding**

The researchers selected weights and decision thresholds on separate development data. RoBERTa-L scored 60.8 macro-F1 with the claim first and 73.1 with the source first, the usual order for this model. Combining both scores raised it to 78.4. The authors’ fine-tuned MiniLM moved from 81.9 to 82.0.

**Limits**

Some models scored lower with both directions. A source can support a statement that is itself false. This test measures support, so it cannot establish factual accuracy.

**Source date**

17 Dec 2026 · Original arXiv submission, version 1, on 17 Dec 2026 18:55:38 UTC.

**Read scope**

Reviewed the arXiv submission history and the paired scoring method in Section 3 of version 1, Table 2 and the discussion of tuning and limitations. No experiments were rerun.

- [Authors and original submission date](https://arxiv.org/abs/2612.29410)
- [Version 1 of the paper](https://arxiv.org/html/2612.29410v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-19/#arxiv-2612-29410)

PaperMisha Lyashenko and Danyl YarmolenkoSource 17 Dec 2026

## [Test a training corpus with a known share of AI text](https://arxiv.org/abs/2612.28223)

Researchers mixed known amounts of ChatGPT text into older web data and measured how much easier a small model found it to predict AI answers after training. When ChatGPT supplied 5% of the training tokens, the model estimated 6%. The authors couldn’t establish whether the method worked as reliably on text from Llama 3.

Data · Evaluation

**Details & sources**

**Focus**

Estimating the share of generated text by comparing how well a model predicts human and machine answers to the same questions.

**Finding**

The authors used Pythia-410M to estimate a hidden 5% share of ChatGPT text at 6.0% and a 20% share at 20.7%. When Llama 3 supplied 5% of the tokens, the estimate was 8.8%. At a 15% share, the estimate was closer for Llama 3 (13.3%) than for ChatGPT (17.5%).

**Limits**

The calibration and first test drew on the same UltraChat documents. The Llama comparison used two random seeds. The method cannot tell who wrote an individual document.

**Source date**

17 Dec 2026 · Original arXiv submission, version 1, on 17 Dec 2026 09:09:58 UTC.

**Read scope**

Reviewed the arXiv submission history and the method in Section 3 of version 1, the blind test in Section 5.3 and the calibration and transfer results in Appendices A and F. No experiments were rerun.

- [Authors and original submission date](https://arxiv.org/abs/2612.28223)
- [Version 1 of the paper](https://arxiv.org/html/2612.28223v1)

[Link to this item](https://sciencetostartup.com/daily/2026-12-19/#arxiv-2612-28223)

ReleaseOpenAISource 18 Dec 2026

## [Compare live video models on the same clips](https://openai.com/index/introducing-gpt-live-1-2/)

OpenAI released GPT-Live-1.2, which can process live video while a person talks to it. The test rewards correct answers at the right moment. To compare GPT-Live-1.2 with Gemini 4 Live, use scores for the same clips. OpenAI says the published Gemini result covers only part of the test.

Evaluation · Companies

**Details & sources**

**Focus**

How the selection of video clips affects comparisons on ProactiveVideoQA.

**Finding**

OpenAI reports a score of 50.6% for GPT-Live-1.2 on the WEB+EGO subset. Its evaluation notes identify this as the subset reported for Gemini 4 Live.

**Limits**

OpenAI draws some competitors’ results from published reports. Matching the clips does not ensure identical settings across tests.

**Source date**

18 Dec 2026 · OpenAI announced GPT-Live-1.2 on December 18.

**Read scope**

Reviewed OpenAI’s release description and video evaluation notes 1–4. The system and competing models were not tested independently.

- [OpenAI’s live video release and evaluation notes](https://openai.com/index/introducing-gpt-live-1-2/)

[Link to this item](https://sciencetostartup.com/daily/2026-12-19/#openai-gpt-live-video)

Company newsAnthropicSource 15 Dec 2026

## [Measure how long an agent team takes to reach the same result](https://www.anthropic.com/institute/scaling-agents)

In an Anthropic test, 20 agents took about half as long as five to find the same speed improvement for a model training step. For a project with a deadline, it helps to compare the time each team needs to reach a fixed target. Anthropic found that the payoff from adding agents varied by task.

Evaluation · Companies

**Details & sources**

**Focus**

Time to a fixed result when agents can split an engineering task.

**Finding**

Anthropic gave Claude Mythos 5 teams three hours to make a single training step faster. The five-agent team achieved about a 1.5-fold speedup and the 20-agent team about a 1.9-fold speedup. The larger team matched the smaller team’s final result about halfway through the test.

**Limits**

This was a controlled optimization task. It does not establish the cost of completing a full training run or how much faster an entire research project would finish.

**Source date**

15 Dec 2026 · Anthropic published the study on December 15.

**Read scope**

Reviewed the controlled team comparisons in Section 4, including the text and captions for Figures 9 and 10. No internal workloads were reproduced.

- [Anthropic’s team experiments and methods](https://www.anthropic.com/institute/scaling-agents)

[Link to this item](https://sciencetostartup.com/daily/2026-12-19/#anthropic-agent-scaling)

DatasetAnthropicSource 15 Dec 2026

## [Use the same data series when comparing Claude activity over time](https://www.anthropic.com/research/economic-index-data-release-december-2026)

Anthropic has started publishing monthly estimates of how people use Claude. It went back and classified older conversations with the same model, so researchers can compare months on a common basis. Combining these figures with the earlier reports could make a change in sampling look like a change in how people work.

Data · Companies

**Details & sources**

**Focus**

Monthly estimates of tasks people use Claude for, grouped by occupation and location.

**Finding**

The Chat series starts in April 2024. The direct API and Claude Code series start in April 2026. Anthropic reports sampling conversations every hour and using Sonnet 4.6 to classify the full series.

**Limits**

The estimates cover sampled Claude use. They cannot establish how often workers across the economy perform a task or whether a job has disappeared. Anthropic may revise historical estimates.

**Source date**

15 Dec 2026 · Anthropic announced the monthly series on December 15. This release covers activity through October 2026.

**Read scope**

Reviewed the release notes on coverage and sampling, plus the dataset card and preview. The estimates were not recomputed.

- [Anthropic’s release and comparison guidance](https://www.anthropic.com/research/economic-index-data-release-december-2026)
- [Dataset, monthly tables and documentation](https://huggingface.co/datasets/Anthropic/EconomicIndex)

[Link to this item](https://sciencetostartup.com/daily/2026-12-19/#anthropic-monthly-economic-index)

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

Site search covers 5 published snapshots.

[Download this snapshot · JSON](https://sciencetostartup.com/daily/2026-12-19/snapshot.json)
