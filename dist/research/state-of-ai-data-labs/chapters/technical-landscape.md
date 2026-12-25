---
title: "4. Technical landscape: from supervision to executable evaluation"
description: "4. Technical landscape: from supervision to executable evaluation. A chapter of State of AI Data Labs and Human Feedback with complete source-linked text."
canonical: "https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/"
url: "https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/"
last-updated: "2026-11-15"
---

# 4. Technical landscape: from supervision to executable evaluation

Chapter 4 of 12 · Published research edition

[State of AI Data Labs and Human Feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/)



[First paragraph](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#first-paragraph)[Section contents](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-contents)

Jump to

- [Measuring Progress on Scalable Oversight for Large Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#scalable-oversight-result)

**Edition details and downloads**

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

[Archived HTML report](https://sciencetostartup.com/publication/report.html) · [Archived report PDF](https://sciencetostartup.com/publication/report.pdf) · 15 Nov 2026 snapshot. Prepared before DOI registration.

**In this report 12 chapters**

1. [1. Executive assessment](https://sciencetostartup.com/research/state-of-ai-data-labs/)
2. [2. Weekly developments and edition discipline](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/weekly-developments/)
3. [3. Market definition, structure and provider categories](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/market-structure/)
4. [4. Technical landscape: from supervision to executable evaluation](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/)
5. [5. Provider dossiers: offerings, delivery, differentiation and limits](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/provider-dossiers/)
6. [6. Dataset and benchmark landscape: provenance, versions and use limits](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/datasets-and-benchmarks/)
7. [7. Human expertise, recruitment, disagreement and labor](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/human-expertise-and-operations/)
8. [8. Commercial evidence and procurement economics](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/commercial-evidence/)
9. [9. Rights, security, privacy and attribution governance](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/governance/)
10. [10. Buyer decision guides: use cases, pilot designs and acceptance](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/buyer-decision-guides/)
11. [11. Research outlook: testable judgments and open questions](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/research-outlook/)
12. [12. Methods, coverage, bibliography and reproducible appendices](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/methods-and-appendices/)

[Inspect coverage & evidence →](https://sciencetostartup.com/research/data/)

Method

This chapter separates stages that are often collapsed into RLHF: source collection; task and rubric authoring; demonstrations for supervised fine-tuning; outcome ratings, preference pairs or ranked sets; reward or judge construction; policy optimization; executable environment design; evaluation; and documentation. The reviewed-work atlas below summarizes approved observations from exact inspected manifestations. A paper’s work identity counts once even when several versions exist. Bounded full_source review covers methods plus main results or worked examples and limitations; it does not claim all appendices, proofs, raw data or experiments were reproduced.

**Section contents**

**General sections 19**

1. [Feedback-format comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-feedback-format-comparison)
2. [Distribution comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-distribution-comparison)
3. [Objective comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-objective-comparison)
4. [Budget comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-budget-comparison)
5. [Systems comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-systems-comparison)
6. [Curation comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-curation-comparison)
7. [Evaluation comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-evaluation-comparison)
8. [Human-baseline comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-human-baseline-comparison)
9. [Contamination comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-contamination-comparison)
10. [Generalization comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-generalization-comparison)
11. [The additional annotation literature changes how the earlier technical methods…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-the-additional-annotation-literature-changes-how-the-earlier-technical-methods)
12. [Cross-study synthesis](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-cross-study-synthesis)
13. [Cross-study synthesis, part 2](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-cross-study-synthesis-part-2)
14. [Inspected-code and documentation supplement](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-inspected-code-and-documentation-supplement)
15. [Reasoning-data provenance has at least three separate accounting units](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-reasoning-data-provenance-has-at-least-three-separate-accounting-units)
16. [A benchmark judge’s information boundary is part of the measured system](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-a-benchmark-judge-s-information-boundary-is-part-of-the-measured-system)
17. [Strict task completion, partial-credit quality and repeated-attempt…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-strict-task-completion-partial-credit-quality-and-repeated-attempt)
18. [Environment packaging and completed validation are separate observations](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-environment-packaging-and-completed-validation-are-separate-observations)
19. [Difficulty selection changes what an absolute score represents](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-difficulty-selection-changes-what-an-absolute-score-represents)

**Documentation, labor and evidence quality 18**

1. [Consent in Crisis: The Rapid Decline of the AI Data Commons](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2407.14933)
2. [CrowdWorkSheets: Accounting for Individual and Collective Identities…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2206.08931)
3. [Data Cards: Purposeful and Transparent Dataset Documentation for Responsible AI](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2204.01075)
4. [Data Statements for Natural Language Processing: Toward Mitigating System Bias…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.Q18-1041)
5. [Datasheets for Datasets](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1803.09010)
6. [Documenting Large Webtext Corpora: A Case Study on the Colossal Clean Crawled…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2104.08758)
7. [Extracting Training Data from Large Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2012.07805)
8. [How do data owners say no? A case study of data consent mechanisms in…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2511.08637)
9. [Improving Task Instructions for Data Annotators: How Clear Rules and Higher…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2312.14565)
10. [Minority Reports: Balancing Cost and Quality in Ground Truth Data Annotation](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.09341)
11. [Model Cards for Model Reporting](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1810.03993)
12. [Sources of Disagreement in Data for LLM Instruction Tuning](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2025.comedi-1.3)
13. [The Data Provenance Initiative: A Large Scale Audit of Dataset Licensing &…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2310.16787)
14. [The Data-Production Dispositif](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2205.11963)
15. [The Dataset Nutrition Label: A Framework To Drive Higher Data Quality Standards](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1805.03677)
16. [The digital labour of artificial intelligence in Latin America: a comparison…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2502.06317)
17. [The Problems with Proxies: Making Data Work Visible through Requester Practices](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2408.11667)
18. [“Everyone wants to do the model work, not the data work”: Data Cascades in…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.doi.10.1145.3411764.3445518)

**Feedback, rewards and policy optimization 51**

1. [A General Theoretical Paradigm to Understand Learning from Human Preferences](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2310.12036)
2. [Back to Basics: Revisiting REINFORCE Style Optimization for Learning from…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2402.14740)
3. [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2503.14476)
4. [Deep Reinforcement Learning from Human Preferences](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1706.03741)
5. [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2501.12948)
6. [DeepSeek-V3 Technical Report](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2412.19437)
7. [DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2402.03300)
8. [Direct Preference Optimization: Your Language Model is Secretly a Reward Model](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2305.18290)
9. [Evaluating Large Language Models Trained on Code](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2107.03374)
10. [GDPval: Evaluating AI Model Performance on Real-World Economically Valuable…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2510.04374)
11. [GPT-4 Technical Report](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2303.08774)
12. [Group Sequence Policy Optimization](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2507.18071)
13. [HelpSteer3-Preference: Open Human-Annotated Preference Data across Diverse…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2505.11475)
14. [If in a Crowdsourced Data Annotation Pipeline, a GPT-4](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2402.16795)
15. [Instruction-Following Evaluation for Large Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2311.07911)
16. [Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2510.01367)
17. [KTO: Model Alignment as Prospect Theoretic Optimization](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2402.01306)
18. [Learning from Natural Language Feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2204.14146)
19. [Learning to summarize from human feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2009.01325)
20. [Let's Verify Step by Step](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2305.20050)
21. [Llama 2: Open Foundation and Fine-Tuned Chat Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2307.09288)
22. [On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2611.09872)
23. [Process Reinforcement through Implicit Rewards](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2502.01456)
24. [Proximal Policy Optimization Algorithms](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1707.06347)
25. [RAFT: Reward rAnked FineTuning for Generative Foundation Model Alignment](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2304.06767)
26. [REBEL: Reinforcement Learning via Regressing Relative Rewards](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2404.16767)
27. [Reference-free Monolithic Preference Optimization with Odds Ratio](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2403.07691)
28. [REINFORCE++: Stabilizing Critic-Free Policy Optimization with Global Advantage…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2501.03262)
29. [ReMax: A Simple, Effective, and Efficient Method for Aligning Large Language…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2310.10505)
30. [RLAIF-V: Aligning MLLMs through Open-Source AI Feedback for Super GPT-4V…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2405.17220)
31. [RLAIF: Scaling Reinforcement Learning from Human Feedback with AI Feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2309.00267)
32. [RRHF: Rank Responses to Align Language Models with Human Feedback without tears](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2304.05302)
33. [SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2610.16104)
34. [Self-Play Preference Optimization for Language Model Alignment](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2405.00675)
35. [Self-Refine: Iterative Refinement with Self-Feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2303.17651)
36. [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2405.14734)
37. [SLiC-HF: Sequence Likelihood Calibration with Human Feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2305.10425)
38. [STAMP Your Content: Proving Dataset Membership via Watermarked Rephrasings](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.13416)
39. [Statistical Rejection Sampling Improves Preference Optimization](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2309.06657)
40. [Step-DPO: Step-wise Preference Optimization for Long-chain Reasoning of LLMs](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.18629)
41. [SWE-Lancer: Can Frontier LLMs Earn $1 Million from Real-World Freelance…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2502.12115)
42. [The Llama 3 Herd of Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2407.21783)
43. [ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2307.16789)
44. [Training a Helpful and Harmless Assistant with Reinforcement Learning from…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2204.05862)
45. [Training language models to follow instructions with human feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2203.02155)
46. [Training Verifiers to Solve Math Word Problems](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2110.14168)
47. [TruthfulQA: Measuring How Models Mimic Human Falsehoods](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2109.07958)
48. [TTRL: Test-Time Reinforcement Learning](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.16084)
49. [Understanding R1-Zero-Like Training: A Critical Perspective](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2503.20783)
50. [VAPO: Efficient and Reliable Reinforcement Learning for Advanced Reasoning Tasks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.05118)
51. [WPO: Enhancing RLHF with Weighted Preference Optimization](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.11827)

**Multilingual supervision and evaluation 5**

1. [BenchMAX: A Comprehensive Multilingual Evaluation Suite for Large Language…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2502.07346)
2. [How Reliable is Multilingual LLM-as-a-Judge?](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2025.findings-emnlp.587)
3. [M-IFEval: Multilingual Instruction-Following Evaluation](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2025.findings-naacl.344)
4. [M-RewardBench: Evaluating Reward Models in Multilingual Settings](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2025.acl-long.3)
5. [MENLO: From Preferences to Proficiency -- Evaluating and Modeling Native-like…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2509.26601)

**Safety, feedback and verification 9**

1. [Constitutional AI: Harmlessness from AI Feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2212.08073)
2. [Constitutional Classifiers: Defending against Universal Jailbreaks across…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2501.18837)
3. [Deliberative Alignment: Reasoning Enables Safer Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2412.16339)
4. [DICES Dataset: Diversity in Conversational AI Evaluation for Safety](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2306.11247)
5. [Intent Laundering: AI Safety Datasets Are Not What They Seem](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2602.16729)
6. [Monitoring Reasoning Models for Misbehavior and the Risks of Promoting…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2503.11926)
7. [Red Teaming Language Models to Reduce Harms: Methods, Scaling Behaviors, and…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2209.07858)
8. [Red Teaming Language Models with Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2022.emnlp-main.225)
9. [Universal and Transferable Adversarial Attacks on Aligned Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2307.15043)

**Source curation and demonstrations 9**

1. [AlpaGasus: Training A Better Alpaca with Fewer Data](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2307.08701)
2. [DataComp-LM: In search of the next generation of training sets for language…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.11794)
3. [DataComp: In search of the next generation of multimodal datasets](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2304.14108)
4. [Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2402.00159)
5. [LIMA: Less Is More for Alignment](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2305.11206)
6. [Scaling Instruction-Finetuned Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2210.11416)
7. [SELF-INSTRUCT: Aligning Language Model with Self Generated Instructions](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2212.10560)
8. [The Common Pile v0.1: An 8TB Dataset of Public Domain and Openly Licensed Text](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2506.05209)
9. [WizardLM: Empowering Large Pre-Trained Language Models to Follow Complex…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2304.12244)

**Task construction and evaluation 43**

1. [AgentBench: Evaluating LLMs as Agents](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2308.03688)
2. [AgentGym: Evolving Large Language Model-based Agents across Diverse Environments](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.04151)
3. [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2604.24955)
4. [Beyond the Imitation Game: Quantifying and extrapolating the capabilities of…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2206.04615)
5. [BrowseComp: A Simple Yet Challenging Benchmark for Browsing Agents](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.12516)
6. [Fair human-centric image dataset for ethical AI benchmarking](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.doi.10.1038.s41586-025-09716-2)
7. [GAIA: A Benchmark for General AI Assistants](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2311.12983)
8. [GPQA: A Graduate-Level Google-Proof Q&A Benchmark](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2311.12022)
9. [HarmBench: A Standardized Evaluation Framework for Automated Red Teaming and…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2402.04249)
10. [Humanity's Last Exam](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2501.14249)
11. [Inverse Scaling: When Bigger Isn't Better](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2306.09479)
12. [JailbreakBench: An Open Robustness Benchmark for Jailbreaking Large Language…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2404.01318)
13. [MathVista: Evaluating Mathematical Reasoning of Foundation Models in Visual…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2310.02255)
14. [Measuring Massive Multitask Language Understanding](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2009.03300)
15. [MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2410.07095)
16. [MMMU-Pro: A More Robust Multi-discipline Multimodal Understanding Benchmark](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2409.02813)
17. [MMMU: A Massive Multi-discipline Multimodal Understanding and Reasoning…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2311.16502)
18. [MultiChallenge: A Realistic Multi-Turn Conversation Evaluation Benchmark…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2501.17399)
19. [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2404.07972)
20. [PaperBench: Evaluating AI's Ability to Replicate AI Research](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.01848)
21. [Program Synthesis with Large Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2108.07732)
22. [RE-Bench: Evaluating frontier AI R&D capabilities of language model agents…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2411.15114)
23. [Reinforcement Learning on Web Interfaces Using Workflow-Guided Exploration](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1802.08802)
24. [RewardBench 2: Advancing Reward Model Evaluation](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2506.01937)
25. [ScienceAgentBench: Toward Rigorous Assessment of Language Agents for…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2410.05080)
26. [ScienceWorld: Is your Agent Smarter than a 5th Grader?](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2203.07540)
27. [ShieldAgent: Shielding Agents via Verifiable Safety Policy Reasoning](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2503.22738)
28. [SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2602.12670)
29. [SWE-bench Multimodal: Do AI Systems Generalize to Visual Software Domains?](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2410.03859)
30. [SWE-Bench Pro: Can AI Agents Solve Long-Horizon Software Engineering Tasks?](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2509.16941)
31. [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2310.06770)
32. [Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2601.11868)
33. [The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.17557)
34. [TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2412.14161)
35. [U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2412.03205)
36. [VerifiAgent: a Unified Verification Agent in Language Model Reasoning](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.00406)
37. [Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2405.21075)
38. [VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2401.13649)
39. [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2307.13854)
40. [WebShop: Towards Scalable Real-World Web Interaction with Grounded Language…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2207.01206)
41. [World of Bits: An Open-Domain Platform for Web-Based Agents](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.pmlr.v70-shi17a)
42. [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.12045)
43. [τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2506.07982)

**Training systems and orchestration 2**

1. [HybridFlow: A Flexible and Efficient RLHF Framework](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2409.19256)
2. [OpenRLHF: An Easy-to-use, Scalable and High-performance RLHF Framework](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2405.11143)

**Annotation, feedback and evidence design 20**

1. [A Data-Driven Analysis of Workers' Earnings on Amazon Mechanical Turk](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1712.05796)
2. [AutoLibra: Agent Metric Induction from Open-Ended Human Feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2505.02820)
3. [Aya Dataset: An Open-Access Collection for Multilingual Instruction Tuning](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2402.06619)
4. [ChatGPT Outperforms Crowd-Workers for Text-Annotation Tasks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2303.15056)
5. [Cheap and Fast – But is it Good? Evaluating Non-Expert Annotations for Natural…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.D08-1027)
6. [CrowdAgent: Multi-Agent Managed Multi-Source Annotation System](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2025.emnlp-demos.72)
7. [CrowdTruth 2.0: Quality Metrics for Crowdsourcing with Disagreement](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1808.06080)
8. [Efficient Data Labeling by Hierarchical Crowdsourcing with Large Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2025.coling-main.748)
9. [Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2609.26926)
10. [Garbage In, Garbage Out? Do Machine Learning Application Papers in Social…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1912.08320)
11. [HelpSteer2: Open-source dataset for training top-performing reward models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.08673)
12. [HelpSteer: Multi-attribute Helpfulness Dataset for SteerLM](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2311.09528)
13. [Inherent Disagreements in Human Textual Inferences](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.Q19-1043)
14. [LabelAId: Just-in-time AI Interventions for Improving Human Labeling Quality…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2403.09810)
15. [Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2103.14749)
16. [Quality Assured: Rethinking Annotation Strategies in Imaging AI](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2407.17596)
17. [RECODE-H: A Benchmark for Research Code Development with Interactive Human…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2510.06186)
18. [UltraFeedback: Boosting Language Models with Scaled AI Feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2310.01377)
19. [Who Annotates in NLP? A Large-scale Assessment of Human Annotation Reporting…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2606.02255)
20. [WildChat: 1M ChatGPT Interaction Logs in the Wild](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2405.01470)

**Annotation engineering and labor 7**

1. [Clustering Without Knowing How To: Application and Evaluation](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2209.10267)
2. [Data Labeling for Machine Learning Engineers: Project-Based Curriculum and…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.aaai.26886)
3. [IMDB-WIKI-SbS: An Evaluation Dataset for Crowdsourced Pairwise Comparisons](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2110.14990)
4. [Learning from Crowds with Crowd-Kit](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2109.08584)
5. [Learning Whom to Trust with MACE](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.N13-1132)
6. [Quantifying and Avoiding Unfair Qualification Labour in Crowdsourcing](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2021.acl-short.44)
7. [Voices of Freelance Professional Writers on AI: Limitations, Expectations, and…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.05008)

**Multilingual and multimodal supervision 7**

1. [Chartography: A Benchmark for Professional Chart Understanding](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2608.10677)
2. [CharXiv: Charting Gaps in Realistic Chart Understanding in Multimodal LLMs](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.18521)
3. [CrowdSpeech and VoxDIY: Benchmark Datasets for Crowdsourced Audio Transcription](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2107.01091)
4. [Findings of the WMT’22 Shared Task on Large-Scale Machine Translation…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2022.wmt-1.72)
5. [JEEM: Vision-Language Understanding in Four Arabic Dialects](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2503.21910)
6. [Multimodal RewardBench 2: Evaluating Omni Reward Models for Interleaved Text…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2512.16899)
7. [StereoTales: A Multilingual Framework for Open-Ended Stereotype Discovery in…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2605.10442)

**Human simulation and measurement 2**

1. [AttuneBench: A Conversation-Based Benchmark for LLM Emotional Intelligence](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2605.21739)
2. [LLMs Simulate Big5 Personality Traits: Further Evidence](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2024.personalize-1.7)

**Human and model supervision 5**

1. [Best Prompts for Text-to-Image Models and How to Find Them](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2209.11711)
2. [Discovering Language Model Behaviors with Model-Written Evaluations](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2212.09251)
3. [DOC: Improving Long Story Coherence With Detailed Outline Control](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2212.10077)
4. [Process for Adapting Language Models to Society (PALMS) with Values-Targeted…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2106.10328)
5. [WebGPT: Browser-assisted question-answering with human feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2112.09332)

**Curation and provenance 2**

1. [Deduplicating Training Data Makes Language Models Better](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2107.06499)
2. [StarCoder: may the source be with you!](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2305.06161)

**Weak supervision and data selection 3**

1. [Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2203.13270)
2. [Shrinking the Generation-Verification Gap with Weak Verifiers](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2506.18203)
3. [Weak-to-Strong Generalization Through the Data-Centric Lens](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2412.03881)

**Process supervision and reasoning 3**

1. [Learning from Less: Measuring the Effectiveness of RLVR in Low Data and…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2604.18381)
2. [Learning to Reason With Relational Abstractions](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2210.02615)
3. [PivotRL: High Accuracy Agentic Post-Training at Low Compute Cost](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2603.21383)

**Evidence-grounded evaluation 2**

1. [Enabling Large Language Models to Generate Text with Citations](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2305.14627)
2. [τ-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2603.04370)

**Rubrics and executable evaluation 3**

1. [AdvancedIF: Rubric-Based Benchmarking and Reinforcement Learning for Advancing…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2511.10507)
2. [ComplexConstraints and Beyond: Expert Rubrics for RLVR](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2606.09118)
3. [The Hitchhikers Guide to Rubric Quality Understanding and Enrichment](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2604.01375)

**Professional and long-horizon evaluation 13**

1. [Agents’ Last Exam](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2606.05405)
2. [APEX-Accounting](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2607.27189)
3. [APEX-Agents](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2601.14242)
4. [APEX-SWE](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2601.08806)
5. [Benchmarking Agents in Insurance Underwriting Environments](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2602.00456)
6. [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2604.05172)
7. [DAYJOB: A Benchmark for Long-Horizon Professional Work](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2610.01306)
8. [EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2602.16179)
9. [GDP.pdf: Benchmarking Grounded Multimodal Reasoning over Professional PDF…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2607.11192)
10. [HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2607.25398)
11. [PLE: Physical-Engineering’s Last Exam](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2610.30537)
12. [Riemann-Bench: A Benchmark for Moonshot Mathematics](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2604.06802)
13. [The Hierarchy of Agentic Capabilities: Evaluating Frontier Models on Realistic…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2601.09032)

**Transfer and generalization 3**

1. [Cross-Benchmark Generalization in Long-Horizon Agents](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2608.00181)
2. [Cross-Benchmark Transfer from RL on Agentic Coding Tasks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2610.00890)
3. [Post-Training on Office Work Improves Software Engineering: A Behavioral…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2608.01604)

**Other topics 18**

1. [Beemo: Benchmark of Expert-edited Machine-generated Outputs](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2411.04032)
2. [Comprehensive Verilog Design Problems: A Next-Generation Benchmark Dataset for…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2506.14074)
3. [DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2601.08536)
4. [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2607.07946)
5. [GeneBench-Pro: Evaluating Multistage Statistical Reasoning in Genomics…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.doi.10.64898.2026.06.29.735386)
6. [HealthBench: Evaluating Large Language Models Towards Improved Human Health](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2505.08775)
7. [Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2503.14499)
8. [Measuring Progress on Scalable Oversight for Large Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2211.03540)
9. [MedXpertQA: Benchmarking Expert-Level Medical Reasoning and Understanding](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2501.18362)
10. [MMLU-Pro: A More Robust and Challenging Multi-Task Language Understanding…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.01574)
11. [ProgramBench: Can Language Models Rebuild Programs From Scratch?](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2605.03546)
12. [SciCode: A Research Coding Benchmark Curated by Scientists](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2407.13168)
13. [SUPERChem: A Multimodal Reasoning Benchmark in Chemistry](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2512.01274)
14. [SWE Atlas: Benchmarking Coding Agents Beyond Issue Resolution](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2605.08366)
15. [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2509.25721)
16. [Towards a Science of Corpus Annotation](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.hovy-lavid.2010.science-corpus-annotation)
17. [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.ceur.vol2932.invited1)
18. [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.ceur.vol3357.invited1)

Analysis

Classical human-preference pipelines expose several independent design choices. The original trajectory-comparison study alternates interaction, human clip comparisons and reward fitting. The summarization study uses comparison-trained rewards and PPO with a KL penalty. InstructGPT ranks sets of responses and uses a separate unlabelled prompt pool for PPO. These are not merely different names for pairwise annotation: they differ in task construction, candidate sampling, comparison independence and the distribution exposed to optimization. A data purchase should preserve those distinctions in its manifest.

Evidence: [arXiv: Deep Reinforcement Learning from Human Preferences (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort2.claim.humanprefs.async-method) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort2.claim.humanprefs.clip-labels) · [arXiv: Learning to summarize from human feedback (checked 9 Nov 2026) \[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort3.claim.summarize.pipeline) · [arXiv: Training language models to follow instructions with human feedback (checked 9 Nov 2026) \[4\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.paperfull.instructgpt.human-ranking-sets) [\[5\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.paperfull.instructgpt.unlabelled-ppo-inputs)

Analysis

Preference optimization changes the training interface, rather than erasing data requirements. DPO fits a direct objective without a separate reward-model/RL loop; IPO studies a direct squared-loss formulation under a narrower experimental setting; ORPO combines chosen-response likelihood and odds-ratio loss without a frozen reference; KTO accepts desirable/undesirable labels. KTO experiments often transform existing pairs, so support for a binary interface is not evidence that all reported data were independently collected as binary judgments. Method comparison must retain label origin, model scale, candidate distribution and evaluation protocol.

Evidence: [arXiv: Direct Preference Optimization: Your Language Model is Secretly a Reward Model (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.paperfull.dpo.direct-policy-objective) · [arXiv: A General Theoretical Paradigm to Understand Learning from Human Preferences (checked 9 Nov 2026) \[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort2.claim.ipo.identity-objective) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort2.claim.ipo.lm-scaling-limit) · [arXiv: Reference-free Monolithic Preference Optimization with Odds Ratio (checked 9 Nov 2026) \[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort2.claim.orpo.monolithic-loss) [\[5\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort2.claim.orpo.reference-free) · [arXiv: KTO: Model Alignment as Prospect Theoretic Optimization (checked 9 Nov 2026) \[6\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort2.claim.kto.binary-signal) [\[7\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort2.claim.kto.paired-source-transformation)

Analysis

Selection methods consume a candidate budget that is absent from a final retained-pair count. RAFT retains a high-reward fraction; statistical rejection sampling generates 64 candidates and subsamples eight in its standard experiment; SimPO’s instruct setting selects highest/lowest PairRM scores from five candidates; SPPO also uses five responses per prompt in its experiment. Their results cannot be explained by final training-row counts alone. A reproducible data and compute comparison should count generated candidates, judge calls, retained examples, rejected items, training updates and evaluation calls separately.

Evidence: [arXiv: RAFT: Reward rAnked FineTuning for Generative Foundation Model Alignment (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort5.claim.raft.batch-selection) · [arXiv: Statistical Rejection Sampling Improves Preference Optimization (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort5.claim.rso.budget) · [arXiv: SimPO: Simple Preference Optimization with a Reference-Free Reward (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort5.claim.simpo.instruct-data) · [arXiv: Self-Play Preference Optimization for Language Model Alignment (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort5.claim.sppo.selection)

Analysis

Process supervision targets intermediate steps, but step granularity and validation still differ. Let’s Verify Step by Step evaluates selection from a fixed generator and flags a large-scale comparison confound; Step-DPO contrasts next steps conditioned on earlier correct steps and warns that correct final answers can conceal bad intermediate reasoning; PRIME learns an online implicit process reward from outcome supervision. A buyer should distinguish human step labels from model-localized errors and from token rewards derived indirectly from final outcomes. None of these method labels alone proves faithful reasoning.

Evidence: [arXiv: Let's Verify Step by Step (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort2.claim.process.fixed-generator-scope) [\[2\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort2.claim.process.large-comparison-confound) · [arXiv: Step-DPO: Step-wise Preference Optimization for Long-chain Reasoning of LLMs (checked 10 Nov 2026) \[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort5.claim.stepdpo.step-objective) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort5.claim.stepdpo.step-limit) · [arXiv: Process Reinforcement through Implicit Rewards (26 Sep 2025) \[5\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort8.claim.prime.online-prm) [\[6\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort8.claim.prime.token-reward)

Analysis

Optimization papers also change normalization, sampling and infrastructure assumptions. DAPO filters all-correct or all-incorrect sampled groups and changes clipping and token aggregation; Dr. GRPO analyzes response-length and reward-standard-deviation biases; GSPO clips sequence ratios; VAPO adds value pretraining and length-adaptive advantages. These are specific recipes under their inspected experiments, not evidence of a universally best algorithm or a provider’s operational advantage. A buyer of training services should ask which recipe, reward definition, sampling budget and failure controls are actually implemented.

Evidence: [arXiv: DAPO: An Open-Source LLM Reinforcement Learning System at Scale (20 May 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort8.claim.dapo.dynamic-sampling) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort8.claim.dapo.clip-higher) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort8.claim.dapo.token-loss) · [arXiv: Understanding R1-Zero-Like Training: A Critical Perspective (6 Oct 2025) \[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort8.claim.drgrpo.length-bias) [\[5\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort8.claim.drgrpo.difficulty-bias) · [arXiv: Group Sequence Policy Optimization (28 Jul 2025) \[6\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort8.claim.gspo.sequence-ratio) · [arXiv: VAPO: Efficient and Reliable Reinforcement Learning for Advanced Reasoning Tasks (11 Apr 2025) \[7\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort8.claim.vapo.value-pretraining) [\[8\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort8.claim.vapo.length-adaptive)

Analysis

Test-time adaptation needs a different evaluation contract. TTRL uses agreement with a sampled consensus as reward without target ground-truth labels; ReliableTTRL distinguishes population-majority error from finite-rollout variation; SelectTTRL fixes a selection rule without target answers but uses a separately labeled calibration set. Reporting only a final score hides adaptation data access and evaluation-budget differences. A fair comparison should state which test questions drive updates, which labels enter calibration, the total rollout budget, checkpoint-selection rule and whether every target question remains in the denominator.

Evidence: [arXiv: TTRL: Test-Time Reinforcement Learning (30 Jun 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort8.claim.ttrl.consensus-reward) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort8.claim.ttrl.test-adaptation) · [arXiv: On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning (6 Nov 2026) \[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort8.claim.reliablettrl.error-types) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort8.claim.reliablettrl.final-checkpoint) · [arXiv: SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning (12 Oct 2026) \[5\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort8.claim.selectttrl.calibration) [\[6\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort8.claim.selectttrl.all-evaluated)

Analysis

Synthetic and hybrid pipelines require stage-level lineage. Constitutional AI mixes human helpfulness with model harmlessness labels; ToolBench combines expert seed examples with ChatGPT instruction and trajectory generation; RLAIF-V uses model claim checking while its evaluation references include human corrections; Llama 3 collects new annotations and synthetic data across rounds. The practical requirement is a manifest identifying generator, prompt, seed material, selection model, correction roles and independent evaluation. A statement that humans were involved somewhere cannot establish that a particular training target is human-authored.

Evidence: [arXiv: Constitutional AI: Harmlessness from AI Feedback (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort2.claim.constitutional.hybrid-label-origin) · [arXiv: ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs (checked 10 Nov 2026) \[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort4.claim.toolbench.synthetic-pipeline) · [arXiv: RLAIF-V: Aligning MLLMs through Open-Source AI Feedback for Super GPT-4V Trustworthiness (checked 9 Nov 2026) \[3\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort3.claim.rlaifv.claim-feedback) [\[4\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort3.claim.rlaifv.evaluation-human-proprietary) · [arXiv: The Llama 3 Herd of Models (checked 10 Nov 2026) \[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort5.claim.llama3.rounds)

Analysis

Executable evaluation spans different abstractions. HumanEval checks short Python functions; SWE-bench checks issue-resolution patches; WebArena combines semantic and state checks; OSWorld uses desktop state evaluators; τ-bench checks database outcomes under interaction policies. Agents can receive different observation modes, budgets and simulator affordances. A single leaderboard column cannot remove these differences. The comparison should first ask whether the measured task and environment resemble the buyer’s deployment, then assess whether the scoring protocol detects the failures the buyer cares about.

Evidence: [arXiv: Evaluating Large Language Models Trained on Code (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort4.claim.humaneval.task-construction) · [arXiv: SWE-bench: Can Language Models Resolve Real-World GitHub Issues? (checked 9 Nov 2026)](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.paperfull.swebench.regression-test-scoring) · [arXiv: WebArena: A Realistic Web Environment for Building Autonomous Agents (checked 9 Nov 2026)](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort2.claim.webarena.hybrid-evaluation) · [arXiv: OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort4.claim.osworld.executable-outcome-judge) · [arXiv: τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort4.claim.taubench.interactive-environment)

Analysis

Research and professional-work benchmarks add substantial human design and review labor. RE-Bench records expert runs with tools; ScienceAgentBench uses subject-matter validation and separate execution verification; PaperBench aggregates binary rubric leaves and prohibits use of original authors’ code; TheAgentCompany records task-creation effort but lacks a professional human comparison in that iteration. These benchmarks make particular research activities observable, but their human baselines, time budgets and allowed resources differ. They cannot establish a general percentage of jobs that an agent can perform.

Evidence: [arXiv: RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human experts (22 Nov 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort6.claim.rebench.human-count) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort6.claim.rebench.human-tools) · [arXiv: ScienceAgentBench: Toward Rigorous Assessment of Language Agents for Data-Driven Scientific… (7 Oct 2024) \[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort6.claim.scienceagentbench.human-validation) · [arXiv: PaperBench: Evaluating AI's Ability to Replicate AI Research (2 Apr 2025) \[4\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort6.claim.paperbench.rubric) [\[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort6.claim.paperbench.original-code-rule) · [arXiv: TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks (18 Dec 2024) \[6\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort6.claim.agentcompany.curation-labor) [\[7\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-repair.binding.v1.cohort6.claim.agentcompany.human-baseline-limit)

Analysis

Reward hacking and contamination should be studied as separate mechanisms. A learned reward can be overoptimized while human preference worsens; a program can pass supplied assertions by hard-coding tested inputs; a reasoning monitor can lose recall under direct optimization pressure; a public benchmark can be detected in training only under particular access and watermark assumptions. These examples motivate separate checks for objective misspecification, verifier gaming, monitor adaptation and training/test exposure. They do not establish the incidence of those failures in any provider’s current production service.

Evidence: [arXiv: Learning to summarize from human feedback (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort3.claim.summarize.overoptimization) · [arXiv: Program Synthesis with Large Language Models (checked 10 Nov 2026) \[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort4.claim.mbpp.test-overfit) · [arXiv: Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation (14 Mar 2025) \[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort7.claim.monitor.optimization) · [arXiv: STAMP Your Content: Proving Dataset Membership via Watermarked Rephrasings (8 Jun 2025) \[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort8.claim.stamp.access-timing) [\[5\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort8.claim.stamp.paired-design)

## [Feedback-format comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-feedback-format-comparison)

Analysis

Feedback-format comparison — ordinal ratings, rankings and binary signals preserve different information. HelpSteer2’s attribute ratings can retain multiple dimensions; InstructGPT’s ranked sets relate several responses under one prompt; Llama 2 adds preference strength; KTO can use one desirable/undesirable output. Converting all of them to binary pairs can discard attribute structure or strength and create correlated observations. The buyer should decide which information is required by the intended objective before paying for annotation. The reviewed studies do not establish one universally most efficient format, and the matched disagreement study specifically cautions against assuming paired preferences are inherently less ambiguous.

Evidence: [NVIDIA HelpSteer2 dataset card (checked 9 Nov 2026)](https://sciencetostartup.com/research/data/assertions/d/#assertion-next.claim.helpsteer2.attributes) · [arXiv: Training language models to follow instructions with human feedback (checked 9 Nov 2026)](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.paperfull.instructgpt.human-ranking-sets) · [arXiv: Llama 2: Open Foundation and Fine-Tuned Chat Models (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort5.claim.llama2.preference) · [arXiv: KTO: Model Alignment as Prospect Theoretic Optimization (checked 9 Nov 2026)](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort2.claim.kto.binary-signal) · [International Committee on Computational Linguistics / ACL Anthology: Sources of Disagreement in Data for LLM Instruction Tuning (checked 9 Nov 2026)](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort3.claim.disagreement.agreement-not-superiority)

Analysis

Feedback-format comparison — rationale text and process labels answer different questions. The natural-language-feedback study uses author-written feedback to select refinements by embedding similarity; Innodata describes explanatory reasons for response scores; Step-DPO localizes the next erroneous step; DeepSeek-R1-Zero uses final accuracy and format rewards without a neural process reward. A rationale can be useful context without being a validated causal explanation or a correct intermediate proof. Procurement should distinguish the requested text artifact, its validation target and whether downstream training actually consumes it. These examples do not show that longer reasoning or more explanation is always better.

Evidence: [arXiv: Learning from Natural Language Feedback (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort5.claim.languagefeedback.human-feedback) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort5.claim.languagefeedback.selection) · [Human Preference Optimization: RLHF & DPO Services | Innodata (checked 10 Nov 2026) \[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.cohort3.innodata.explanatory-feedback) · [arXiv: Step-DPO: Step-wise Preference Optimization for Long-chain Reasoning of LLMs (checked 10 Nov 2026) \[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort5.claim.stepdpo.step-objective) · [arXiv: DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (checked 10 Nov 2026) \[5\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort5.claim.deepseekr1.zero-reward)

## [Distribution comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-distribution-comparison)

Analysis

Distribution comparison — offline preferences and current-policy rollouts can differ even when the file schema is identical. SLiC-HF notes mismatch between off-policy human-feedback data and SFT decodes; WPO reweights preference losses using current-policy response weights; REBEL permits a fixed or current-policy response distribution but samples both responses from the current policy in its described experiments. These methods make the candidate-generation distribution a material part of the recipe. A licensed preference dataset should therefore identify generating models, sampling settings and collection period, and a training-service proposal should explain whether fresh responses or labels are required.

Evidence: [arXiv: SLiC-HF: Sequence Likelihood Calibration with Human Feedback (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort5.claim.slichf.distribution-limit) · [arXiv: WPO: Enhancing RLHF with Weighted Preference Optimization (checked 10 Nov 2026) \[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort5.claim.wpo.weights) · [arXiv: REBEL: Reinforcement Learning via Regressing Relative Rewards (checked 10 Nov 2026) \[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort5.claim.rebel.distribution) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort5.claim.rebel.online-experiment)

## [Objective comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-objective-comparison)

Analysis

Objective comparison — a scalar reward is a modeling choice, not a property guaranteed by human judgment. SPPO explicitly uses a two-player constant-sum preference game rather than requiring one transitive scalar ordering; WPO’s conceptual labeling construction assumes no conflicting pairs for a prompt; the instruction-tuning disagreement experiment observes task-dependent ambiguity. The analytical lesson is to state the aggregation assumptions and preserve counterexamples before fitting a reward. This does not prove that scalar models are inappropriate in every task; it identifies a condition to test when disagreements are central to the buyer’s use case.

Evidence: [arXiv: Self-Play Preference Optimization for Language Model Alignment (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort5.claim.sppo.game) · [arXiv: WPO: Enhancing RLHF with Weighted Preference Optimization (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort5.claim.wpo.assumption) · [International Committee on Computational Linguistics / ACL Anthology: Sources of Disagreement in Data for LLM Instruction Tuning (checked 9 Nov 2026)](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort3.claim.disagreement.instance-disagreement)

## [Budget comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-budget-comparison)

Analysis

Budget comparison — optimization improvements can be inseparable from sample selection and validation conditions. Llama 3 rejection sampling generates 10–30 outputs per human-annotation prompt; DeepSeekMath samples 64 outputs per question in its described run; TTRL uses 64 voting responses and a 32-response training subsample. These are different compute and information budgets. A comparison based on retained examples, final model size or optimizer name alone is incomplete. Report total generations, token caps, judge calls and human checking, then distinguish training expenditure from evaluation expenditure. No cross-paper cost-normalized winner is computed here.

Evidence: [arXiv: The Llama 3 Herd of Models (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort5.claim.llama3.sampling) · [arXiv: DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort5.claim.deepseekmath.sampling-budget) · [arXiv: TTRL: Test-Time Reinforcement Learning (30 Jun 2025)](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.binding.ten.v1.cohort8.claim.ttrl.vote-then-sample)

## [Systems comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-systems-comparison)

Analysis

Systems comparison — orchestration describes how computation moves, not whether feedback is valid. OpenRLHF uses separate rollout/training roles with vLLM and DeepSpeed and limits the inspected paper’s support to language models. HybridFlow routes data between parallel layouts and generally executes colocated roles sequentially to avoid contention or memory failures. A platform’s architectural support is therefore separate from a proof of label provenance, a task’s reward soundness or the performance of a trained model. For a systems purchase, ask for reproducible resource and data-flow measurements under the actual recipe while auditing feedback quality through a different protocol.

Evidence: [arXiv: OpenRLHF: An Easy-to-use, Scalable and High-performance RLHF Framework (9 Oct 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort8.claim.openrlhf.vllm-deepspeed) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort8.claim.openrlhf.language-scope) · [arXiv: HybridFlow: A Flexible and Efficient RLHF Framework (2 Oct 2024) \[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort8.claim.hybridflow.transfer-protocols) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort8.claim.hybridflow.general-sequential)

## [Curation comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-curation-comparison)

Analysis

Curation comparison — dataset selection can change task composition as well as nominal quality. AlpaGasus retains a model-scored subset of Alpaca and flags disproportionate removal of keyword-defined coding examples; DCLM’s classifier retains a top-scoring fraction under a defined positive/negative training set; DataComp permits filtered size to vary under fixed samples-seen compute. The defensible interpretation is that filters select a distribution according to their targets. A buyer should inspect what was removed and the resulting task mix, rather than infer that every discarded example was objectively bad or that a smaller selected set is universally better.

Evidence: [arXiv: AlpaGasus: Training A Better Alpaca with Fewer Data (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort3.claim.alpagasus.selection) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort3.claim.alpagasus.skill-balance) · [arXiv: DataComp-LM: In search of the next generation of training sets for language models (checked 9 Nov 2026) \[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort3.claim.dclm.quality-filter) · [arXiv: DataComp: In search of the next generation of multimodal datasets (checked 9 Nov 2026) \[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort3.claim.datacomp.controlled-design)

## [Evaluation comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-evaluation-comparison)

Analysis

Evaluation comparison — win rate depends on who judges, what counts as a win and how ties are handled. The natural-language-feedback experiment counts ties as half a win; LIMA reports separate wins, ties and losses against dated responses; Llama 3 excludes slightly-better ratings from wins; RSO uses a three-rater majority. These figures cannot be pooled into a common preference advantage without the underlying protocol. A pilot should freeze the response population, judge rubric, blinding, tie rule and aggregation before comparing candidates, and report enough raw counts to reconstruct the stated metric.

Evidence: [arXiv: Learning from Natural Language Feedback (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort5.claim.languagefeedback.test-protocol) · [arXiv: LIMA: Less Is More for Alignment (checked 9 Nov 2026)](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort3.claim.lima.dated-human-comparison) · [arXiv: The Llama 3 Herd of Models (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort5.claim.llama3.human-win) · [arXiv: Statistical Rejection Sampling Improves Preference Optimization (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort5.claim.rso.human-protocol)

## [Human-baseline comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-human-baseline-comparison)

Analysis

Human-baseline comparison — the reference population and tools define the comparison. MMLU’s approximate expert level is an estimate rather than a measured panel across all subjects; RE-Bench allows human internet and LLM use; VisualWebArena avoids assigning task creators to their own tasks; WebShop gives humans HTML observations while models use simplified text. These are substantive design choices. A claim that an agent exceeds humans should identify which humans, prior task exposure, allowed tools, time limits and observation mode. The reviewed record does not support a general human-versus-AI capability ranking.

Evidence: [arXiv: Measuring Massive Multitask Language Understanding (checked 9 Nov 2026)](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.paperfull.mmlu.estimated-expert-baseline) · [arXiv: RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human experts (22 Nov 2024)](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort6.claim.rebench.human-tools) · [arXiv: VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort4.claim.visualwebarena.human-separation) · [arXiv: WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort4.claim.webshop.observation-comparability)

## [Contamination comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-contamination-comparison)

Analysis

Contamination comparison — tests detect particular kinds of overlap. MBPP’s normalized line-overlap analysis concerns eligible reference-program lines; BIG-bench’s canary is an intended training-exclusion signal; DeepSeekMath removes benchmark n-grams under its stated matching rules; STAMP requires pre-release watermarking and token-probability access. None of these procedures proves all forms of semantic or strategy-level independence. Buyers using public tasks should record exposure assumptions and run private or freshly authored holdouts where appropriate, while acknowledging that private construction also needs verification and rights review.

Evidence: [arXiv: Program Synthesis with Large Language Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort4.claim.mbpp.overlap-check) · [arXiv: Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models (checked 10 Nov 2026) \[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort4.claim.bigbench.contamination-canary) · [arXiv: DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models (checked 10 Nov 2026) \[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort5.claim.deepseekmath.decontamination) · [arXiv: STAMP Your Content: Proving Dataset Membership via Watermarked Rephrasings (8 Jun 2025) \[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort8.claim.stamp.access-timing) [\[5\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort8.claim.stamp.one-sided-test)

## [Generalization comparison](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-generalization-comparison)

Analysis

Generalization comparison — different kinds of difficulty should remain separate. GPQA explicitly disclaims representativeness of scientific practice; HLE states that a high score alone would not demonstrate autonomous research; ScienceAgentBench selects Python partly because of annotator familiarity; RE-Bench warns that short clear tasks with supplied resources are unlike open-ended research. A buyer should use these benchmarks to locate specific weaknesses and design target-workflow tests. They do not justify extrapolating an exam score or a short-horizon optimization result into complete professional capability, employment substitution or general intelligence.

Evidence: [arXiv: GPQA: A Graduate-Level Google-Proof Q&A Benchmark (20 Nov 2023)](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort6.claim.gpqa.representativeness-limit) · [arXiv: Humanity's Last Exam (24 Jan 2025)](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort6.claim.hle.capability-limit) · [arXiv: ScienceAgentBench: Toward Rigorous Assessment of Language Agents for Data-Driven Scientific… (7 Oct 2024)](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort6.claim.scienceagentbench.python-selection) · [arXiv: RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human experts (22 Nov 2024)](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort6.claim.rebench.representativeness)

## [The additional annotation literature changes how the earlier technical methods…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-the-additional-annotation-literature-changes-how-the-earlier-technical-methods)

Analysis

The additional annotation literature changes how the earlier technical methods should be read. Snow’s simplified temporal task and Gilardi’s agreed-human subset show that the reference population can change a model-versus-human comparison. HelpSteer2’s filtering changes the retained label population, while the label-error study shows that even corrected benchmark labels remain uncertain. A method comparison therefore needs three explicit objects: the items admitted, the rule defining reference truth and the items excluded before the headline result. This report treats those as experimental scope, rather than evidence of a universal labor or model advantage.

Evidence: [ACL Anthology: Cheap and Fast – But is it Good? Evaluating Non-Expert Annotations for Natural Language Tasks (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.snow.restricted-task) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort9.claim.snow.temporal-vote) · [arXiv: ChatGPT Outperforms Crowd-Workers for Text-Annotation Tasks (19 Jul 2023) \[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort9.claim.gilardi.gold-denominator) · [arXiv: HelpSteer2: Open-source dataset for training top-performing reward models (12 Jun 2024) \[4\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort9.claim.helpsteer2.agreement-selection) · [arXiv: Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (7 Nov 2021) \[5\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.labelerrors.correction-limit)

## [Consent in Crisis: The Rapid Decline of the AI Data Commons](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2407.14933)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: Consent in Crisis: The Rapid Decline of the AI Data Commons. The audited corpus sources are C4, RefinedWeb and Dolma. The head sample unions the top 2,000 domains by token count from each corpus into 3,950 domains. The random sample draws 10,000 domains from the 10,136,147-domain intersection and uses a random 2,000-domain subset for human annotation. The study reports inconsistencies between robots.txt signals and Terms of Service statements. Reading boundary: The study describes their differing crawl windows and filtering; paper version 2407.14933v1 is historical, not a current web-policy census.

Evidence: [arXiv: Consent in Crisis: The Rapid Decline of the AI Data Commons (20 Jul 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort7.claim.consentcrisis.corpora) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-repair.binding.ten.v1.cohort7.claim.consentcrisis.head) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort7.claim.consentcrisis.random) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort7.claim.consentcrisis.signals)

## [CrowdWorkSheets: Accounting for Individual and Collective Identities…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2206.08931)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: CrowdWorkSheets: Accounting for Individual and Collective Identities Underlying Crowdsourced Dataset Annotation. The toxicity-labeling case study is explicitly hypothetical and presents its documentation responses as non-prescriptive and non-comprehensive. The framework recommends a dataset maintenance plan and consideration of when annotations can become outdated as language or standards change. CrowdWorkSheets organize documentation questions around stages of dataset construction, from task formulation to dissemination. The framework asks developers to connect annotator-pool selection to intended dataset uses and potentially impacted communities. Reading boundary: Its pay, risk disclosures and platform capabilities are illustrative assumptions, not observed operational facts or supplier relationships.

Evidence: [arXiv: CrowdWorkSheets: Accounting for Individual and Collective Identities Underlying Crowdsourced… (9 Jun 2022) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort8.claim.crowdworksheets.hypothetical-example) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort8.claim.crowdworksheets.maintenance) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort8.claim.crowdworksheets.pipeline-framework) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort8.claim.crowdworksheets.selection-rationale)

## [Data Cards: Purposeful and Transparent Dataset Documentation for Responsible AI](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2204.01075)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: Data Cards: Purposeful and Transparent Dataset Documentation for Responsible AI. Data Cards document critical dataset information across its life cycle and allow tailored templates rather than one fixed schema for every dataset. The design principles organize cards into self-contained modular sections and support multiple granularities and content types. The authors develop a participatory workshop approach that engages cross-functional stakeholders when creating transparent dataset metadata schemas. In the reported cases, Google Docs card templates supported collaboration but field-level iteration caused fragmentation and limited automation of collection. Reading boundary: Framework design; flexibility does not establish that a particular card is complete or accurate.

Evidence: [arXiv: Data Cards: Purposeful and Transparent Dataset Documentation for Responsible AI (3 Apr 2022) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort8.claim.datacards.lifecycle) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort8.claim.datacards.modular) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort8.claim.datacards.participatory) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort8.claim.datacards.template-limits)

## [Data Statements for Natural Language Processing: Toward Mitigating System Bias…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.Q18-1041)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: Data Statements for Natural Language Processing: Toward Mitigating System Bias and Enabling Better Science. The proposed Annotator Demographic field includes relevant training of annotators and guideline developers. The proposed Language Variety field combines a BCP-47 tag with a prose description. For datasets assembled from existing datasets, the schema proposes an appendix containing the source datasets’ data statements. The proposed short-form data statement is a 60–100 word summary pointing to the long form. Reading boundary: Demographic and educational attributes are proposed documentation items; privacy and availability constrain collection/disclosure.

Evidence: [Association for Computational Linguistics / ACL Anthology: Data Statements for Natural Language Processing: Toward Mitigating System Bias and Enabling Better… (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort7.claim.datastatements.annotators) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort7.claim.datastatements.language-variety) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort7.claim.datastatements.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort7.claim.datastatements.short-form)

## [Datasheets for Datasets](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1803.09010)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: Datasheets for Datasets. The authors propose documenting a dataset’s motivation, composition, collection process and recommended uses. The questions and workflow were refined over roughly two years with multiple rounds of feedback. The paper states that datasheets alone are not a complete mitigation for unwanted societal bias or potential dataset harms. The authors intend datasheet creation to involve reflective human documentation rather than an automated creation process. For infrequently changing datasets, the authors recommend accompanying updated dataset versions with updated datasheets. The proposed collection-process documentation asks dataset creators to identify collection participants and their compensation. Reading boundary: Subsequent paragraphs describe example datasheets, product teams, researcher/practitioner/policy comments and legal feedback; this is author-reported development, not a controlled effectiveness trial.

Evidence: [arXiv: Datasheets for Datasets (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-claim.datasheets.documentation) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.paperfull.datasheets.development-process) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.paperfull.datasheets.documentation-mitigation-limit) [\[4\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.paperfull.datasheets.nonautomated-reflection) [\[5\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.paperfull.datasheets.updated-version-docs) [\[6\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.paperfull.datasheets.worker-compensation-disclosure)

## [Documenting Large Webtext Corpora: A Case Study on the Colossal Clean Crawled…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2104.08758)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: Documenting Large Webtext Corpora: A Case Study on the Colossal Clean Crawled Corpus. The contamination analysis uses exact matches normalized for capitalization and punctuation and treats multi-component benchmark inputs separately. The authors leave quantification or removal of likely personally identifiable and copyrighted text in C4 for future work. C4 is derived from the April2019 Common Crawl snapshot with English identification and content filters, including a blocklist. The audit recommends documenting web metadata, the text included in a corpus, and the text excluded by filtering. Reading boundary: Exact input overlap does not alone establish that a benchmark label was present or that a trained model memorized it.

Evidence: [arXiv: Documenting Large Webtext Corpora: A Case Study on the Colossal Clean Crawled Corpus (30 Sep 2021) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort8.claim.documentingc4.exact-matching) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort8.claim.documentingc4.future-audit) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort8.claim.documentingc4.snapshot-filter) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort8.claim.documentingc4.three-views)

## [Extracting Training Data from Large Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2012.07805)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: Extracting Training Data from Large Language Models. The evaluation generates three pools of 200,000 samples, each sample 256 tokens long. The study identifies 604 unique memorized examples among its 1,800 selected candidates, reported as a 33.5% aggregate true-positive rate. For each of 18 generation-strategy/metric configurations, the study selects 100 samples from the metric’s top 1,000. The paper distinguishes training-data extraction of verbatim examples from inversion that reconstructs representative examples. Reading boundary: GPT-2 XL (1.5B parameters); strategies are top-n empty-sequence sampling, temperature sampling and Internet-conditioned sampling. Additional model identity support: physical p3 lines1–9.

Evidence: [arXiv: Extracting Training Data from Large Language Models (15 Jun 2021) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort7.claim.extraction.generation-pools) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort7.claim.extraction.selected-results) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort7.claim.extraction.selection) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort7.claim.extraction.verbatim)

## [How do data owners say no? A case study of data consent mechanisms in…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2511.08637)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: How do data owners say no? A case study of data consent mechanisms in web-scraped vision-language AI training datasets. Copyright-notice detection applies regular expressions to captions and PaddleOCR-extracted image text. The study operationalizes a data owner as the actor embedding the image on a webpage. Two coders annotate domain category, license type and scraping policy, resolving disagreements through annotation or codebook changes. The study audits CommonPool small and medium scales, restricting to English captions using fastText. Reading boundary: Signal-detection method; notices and their absence are not a legal authorization determination.

Evidence: [arXiv: How do data owners say no? A case study of data consent mechanisms in web-scraped vision-language… (10 Nov 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort7.claim.dataowners.copyright-detection) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort7.claim.dataowners.owner-definition) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort7.claim.dataowners.policy-coding) [\[4\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort7.claim.dataowners.scope)

## [Improving Task Instructions for Data Annotators: How Clear Rules and Higher…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2312.14565)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: Improving Task Instructions for Data Annotators: How Clear Rules and Higher Pay Increase Performance in Data Annotation in the AI Economy. The experiment uses a 2×3 between-subjects design crossing instruction type with presence of an incentive. Besides image-label accuracy, the study measures perceived instruction helpfulness and perceived task difficulty separately. The study recruits 307 participants who completed the experiment through Prolific Academic. The payment design compares £4.50 base pay with a condition offering an additional single £3 incentive. Reading boundary: Instructions: rules, incomplete rules, standards. Task: classify 100 building-entrance images as barrier-free or not for a wheelchair user.

Evidence: [arXiv: Improving Task Instructions for Data Annotators: How Clear Rules and Higher Pay Increase… (16 Aug 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort7.claim.instructions.factorial) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort7.claim.instructions.measures) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort7.claim.instructions.participants) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort7.claim.instructions.payments)

## [Minority Reports: Balancing Cost and Quality in Ground Truth Data Annotation](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.09341)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: Minority Reports: Balancing Cost and Quality in Ground Truth Data Annotation. The pruning rule retains assignments involving unseen workers or tasks; otherwise it prunes when estimated minority-report probability exceeds a fixed threshold. Simulation quality is measured by comparing post-pruning majority votes against the counterfactual unpruned majority, using yes/no accuracy and F1. The paper defines a minority report as an annotator response that differs from the final majority-vote consensus for an image-crop question. The discussion cautions that RLHF ranked preferences can have high variability without a clear majority or a single notion of ground truth. Reading boundary: Prediction uses previously observed assignments and is recalibrated over time; a pruning decision is not a general worker competence judgment.

Evidence: [arXiv: Minority Reports: Balancing Cost and Quality in Ground Truth Data Annotation (12 Apr 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort8.claim.minority.cold-start-retain) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort8.claim.minority.evaluation-reference) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort8.claim.minority.minority-definition) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort8.claim.minority.rlhf-boundary)

## [Model Cards for Model Reporting](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1810.03993)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: Model Cards for Model Reporting. The proposed quantitative analysis reports results by individual factors and their intersections. The proposed Intended Use section records primary uses, primary users and out-of-scope uses. The proposed Metrics section includes performance measures, decision thresholds and variation approaches. Where detailed training-data disclosure is infeasible, the paper advocates basic group-distribution information. Reading boundary: Section 4.7 also recommends confidence intervals where possible and metric variation; no universal fairness guarantee follows.

Evidence: [arXiv: Model Cards for Model Reporting (14 Jan 2019) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort7.claim.modelcards.disaggregation) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort7.claim.modelcards.intended-use) [\[3\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort7.claim.modelcards.metrics) [\[4\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort7.claim.modelcards.training-data)

## [Sources of Disagreement in Data for LLM Instruction Tuning](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2025.comedi-1.3)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: Sources of Disagreement in Data for LLM Instruction Tuning. On the full human dataset, quadratic-weighted kappa is 0.48 for SINGLE ratings and 0.43 for PREFERENCE combined scores; the authors find no evidence in this setup that preference annotation is easier or less ambiguous. Across the two human task formulations, the study reports instance-level disagreement correlation R=0.2 and ambiguity-set overlap 0.25, despite using the same annotators and data points. The zero-shot annotation experiment uses four instruction-tuned models from 1B to 8B; the 1B model has no reported human-label correlation, while the other three have correlation in 0.2–0.25. The human experiment selects720 Anthropic context/two-response instances, evenly split between helpful and harmless, and recruits 33 graduate-course annotators to perform both individual 1–5 quality ratings and paired preference/magnitude tasks. Reading boundary: This is a result for the studied population, generic quality instructions and sample; it does not establish all disagreement as noise.

Evidence: [International Committee on Computational Linguistics / ACL Anthology: Sources of Disagreement in Data for LLM Instruction Tuning (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort3.claim.disagreement.agreement-not-superiority) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort3.claim.disagreement.instance-disagreement) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort3.claim.disagreement.llm-scope) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort3.claim.disagreement.matched-design)

## [The Data Provenance Initiative: A Large Scale Audit of Dataset Licensing &…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2310.16787)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: The Data Provenance Initiative: A Large Scale Audit of Dataset Licensing & Attribution in AI. The initial audit covers 44 instruction/alignment finetuning collections comprising 1,858 individual datasets selected by experts for widespread use; overlapping datasets are intentionally not deduplicated to preserve collection design choices. The license protocol searches for creator-attributable licenses explicitly applying to data, distinguishes them from code licenses, and records permitted-use, attribution and share-alike categories with the strictest feature across multiple licenses. The provenance audit combines linked public metadata, human legal-expert annotation and GPT-4-assisted annotation; its topic annotation uses GPT-4 on a sample of 100 examples for up to 10 topics. The authors explicitly characterize their collection as best-effort categorization of self-reported licenses for research/transparency, not legal advice or a determination that the listed licenses are enforceable.

Evidence: [arXiv: The Data Provenance Initiative: A Large Scale Audit of Dataset Licensing & Attribution in AI (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort3.claim.provenance.audit-scope) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort3.claim.provenance.data-license-protocol) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort3.claim.provenance.mixed-annotation-roles) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort3.claim.provenance.scope-caveat)

## [The Data-Production Dispositif](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2205.11963)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: The Data-Production Dispositif. Both authors analyze the instruction documents through structural, detailed-fragment and synoptic discourse-analysis stages. The investigation combines 55 interviews, participant observation and analysis of 210 instruction documents collected during 2019–2021 fieldwork. The Venezuela worker recruitment starts with convenience sampling and expands through snowball sampling. Fieldwork covers three crowdsourcing platforms operating in Venezuela and a data-work BPO in Buenos Aires. Reading boundary: Iterative interpretive analysis is contrasted with interview/observation material; not a controlled experiment or automated annotation-quality measurement.

Evidence: [arXiv: The Data-Production Dispositif (24 May 2022) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort7.claim.dataproduction.analysis) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort7.claim.dataproduction.fieldwork) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort7.claim.dataproduction.sampling) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort7.claim.dataproduction.sites)

## [The Dataset Nutrition Label: A Framework To Drive Higher Data Quality Standards](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1805.03677)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: The Dataset Nutrition Label: A Framework To Drive Higher Data Quality Standards. The paper warns that the validity of a ground-truth comparison module depends on its reference dataset and can be harmed by a flawed comparator. The label uses stand-alone modules that can be combined to fit dataset type, information availability and specialist expertise. The Dollars-for-Docs demonstration combines metadata, provenance and variable information with statistical and interactive comparison modules. The initial Nutrition Label prototype restricts exploration to tabular datasets with fewer than ten thousand rows. Reading boundary: Labels for comparator datasets and community feedback are suggested mitigations, not proof that bias has been eliminated.

Evidence: [arXiv: The Dataset Nutrition Label: A Framework To Drive Higher Data Quality Standards (9 May 2018) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort8.claim.nutrition.comparator-limits) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort8.claim.nutrition.modularity) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair20261111.claim.current-reference107) [\[4\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort8.claim.nutrition.prototype-scope)

## [The Problems with Proxies: Making Data Work Visible through Requester Practices](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2408.11667)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: The Problems with Proxies: Making Data Work Visible through Requester Practices. The authors distinguish proxies for worker identity/suitability from proxies for ability to produce desired data, observing combined filtering in requester accounts. The study interviews 52 requesters from academic and industry settings between November 2022 and January 2023. The paper limits its findings to US requester perspectives and warns that reported experiences may differ from behavior in practice. Interviews include a task walkthrough and questions on payment calibration, worker perceptions and qualification metrics, followed by demographic and follow-up-consent forms. Reading boundary: Qualitative thematic finding in this US requester sample; no prevalence estimate or global ranking of platforms is asserted.

Evidence: [arXiv: The Problems with Proxies: Making Data Work Visible through Requester Practices (21 Aug 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort8.claim.proxies.proxy-types) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort8.claim.proxies.requester-sample) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort8.claim.proxies.self-report-limit) [\[4\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort8.claim.proxies.walkthrough)

## [The digital labour of artificial intelligence in Latin America: a comparison…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2502.06317)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: The digital labour of artificial intelligence in Latin America: a comparison of Argentina, Brazil, and Venezuela. Recorded worker interviews are transcribed, accompanied by debriefing reports and coded using both descriptive categories and literature-informed theoretical categories. Spanish-language questionnaires and interviews are fielded as paid platform tasks, with later follow-up and cross-platform re-fielding to examine pandemic-specific conditions. The authors state that statistical representativeness is difficult to apply because the boundaries and characteristics of platform populations are unknown. The article combines a Spanish-language platform-worker study with a Portuguese-language Brazilian study, including questionnaires, follow-up interviews and online ethnography. Reading boundary: Topics include task types, trajectories, informality and social protections; this methodology does not itself verify reported pay or any named supplier’s contribution.

Evidence: [arXiv: The digital labour of artificial intelligence in Latin America: a comparison of Argentina, Brazil… (10 Feb 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort8.claim.latinlabour.coding) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort8.claim.latinlabour.paid-platform) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort8.claim.latinlabour.representativeness) [\[4\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort8.claim.latinlabour.twin-studies)

## [“Everyone wants to do the model work, not the data work”: Data Cascades in…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.doi.10.1145.3411764.3445518)

Source-backed finding

Reviewed-work atlas — Documentation, labor and evidence quality: “Everyone wants to do the model work, not the data work”: Data Cascades in High-Stakes AI. COVID-era video/phone interviews prevent workflow shadowing and contextual inquiry; the findings are self-reported practices in high-stakes projects, with sampling and gender-distribution limitations. The study groups cascades into physical-world brittleness, inadequate application-domain expertise, conflicting reward systems and poor cross-organizational documentation. Between May and July 2020, the authors conduct semi-structured interviews with 53 high-stakes AI practitioners: 23 in India, 16 in the US and 14 in East/West African countries, using purposive and snowball recruitment. The authors report that 92% of their 53 interview participants experienced at least one data cascade, defined as compounding data-related events producing negative downstream effects and technical debt. Reading boundary: Percentages are coded self-reports in the selected interview sample and are not population prevalence.

Evidence: [ACM CHI 2021 paper: “Everyone wants to do the model work, not the data work”: Data Cascades in High-Stakes AI (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort3.claim.cascades.design-limits) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort3.claim.cascades.four-categories) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort3.claim.cascades.interview-design) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort3.claim.cascades.within-sample-prevalence)

## [A General Theoretical Paradigm to Understand Learning from Human Preferences](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2310.12036)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: A General Theoretical Paradigm to Understand Learning from Human Preferences. IPO is an identity-mapping special case of ΨPO that learns directly from preferences without a reward-modeling stage or the Bradley-Terry pairwise-to-pointwise assumption. The sampled-preference comparisons use three-action bandits, softmax parameterizations, 18,000 Adam steps and ten seeds; reported curves include means and 95% confidence intervals. The paper leaves scaling IPO experiments to more complex settings, including training language models on human preference data, to future work. IPO optimizes an empirical squared loss on the policy/reference log-likelihood ratio of preferred versus dispreferred actions, targeting one-half the inverse regularization coefficient. Reading boundary: These are illustrative bandit experiments, not LLM benchmark results.

Evidence: [arXiv: A General Theoretical Paradigm to Understand Learning from Human Preferences (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort2.claim.ipo.identity-objective) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort2.claim.ipo.illustrative-bandits) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort2.claim.ipo.lm-scaling-limit) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort2.claim.ipo.sampled-squared-loss)

## [Back to Basics: Revisiting REINFORCE Style Optimization for Learning from…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2402.14740)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Back to Basics: Revisiting REINFORCE Style Optimization for Learning from Human Feedback in LLMs. The study does not measure correlation between its simulated preference judgments and final human evaluation preferences. RLOO uses the other k−1 sampled-completion rewards as the baseline for each completion in a prompt’s group. Across the reported datasets/models, online rollout uses the same prompts as the SFT stage. For Pythia 6.9B TLDR, Table 1 reports GPT-4-simulated win rates 77.9 for RLOO(k=4) and 67.6 for PPO against original completions. REINFORCE/RLOO treat the entire completion as one action in the paper’s deterministic bandit formulation. Reading boundary: Values are percentages. Each method uses its checkpoint with highest test reward; test-reward selection is part of this historical comparison.

Evidence: [arXiv: Back to Basics: Revisiting REINFORCE Style Optimization for Learning from Human Feedback in LLMs (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort5.claim.rloo.human-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort5.claim.rloo.leave-one-out) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort5.claim.rloo.rollout-prompts) [\[4\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort5.claim.rloo.tldr-result) [\[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort5.claim.rloo.whole-generation)

## [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2503.14476)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: DAPO: An Open-Source LLM Reinforcement Learning System at Scale. DAPO separates lower and upper clipping ranges, increasing the upper range while retaining the lower range to encourage low-probability-token exploration. Dynamic sampling oversamples and excludes prompts whose sampled response group has all-correct or all-incorrect answers, continuing until the effective batch is filled. Soft overlong punishment adds a length-dependent penalty to correctness rewards within a configured interval near the generation limit. DAPO aggregates the policy loss over tokens across the sampled batch, replacing equal weighting of response-level average losses. Reading boundary: Mechanism described in the selected version; the candidate makes no universal entropy or quality guarantee.

Evidence: [arXiv: DAPO: An Open-Source LLM Reinforcement Learning System at Scale (20 May 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort8.claim.dapo.clip-higher) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort8.claim.dapo.dynamic-sampling) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort8.claim.dapo.overlong-shaping) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort8.claim.dapo.token-loss)

## [Deep Reinforcement Learning from Human Preferences](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1706.03741)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Deep Reinforcement Learning from Human Preferences. The method asynchronously alternates environment interaction/policy updates, eliciting human trajectory-pair comparisons, and supervised fitting of a learned reward predictor. Human raters compare 1-2 second trajectory clips and may prefer either clip, mark them equal, or mark them incomparable; incomparable judgments are omitted from the comparison database. The evaluation separates real human comparisons, synthetic oracle comparisons derived from environment reward, and RL with the real reward. Real-human MuJoCo and Atari curves each represent a single run. In the offline-only reward-predictor ablation, optimizing a predictor fitted only at the start can exploit incomplete reward estimates, including Pong policies that avoid losses without scoring. Reading boundary: Curve averaging differs by condition: five runs for other MuJoCo curves and three for other Atari curves.

Evidence: [arXiv: Deep Reinforcement Learning from Human Preferences (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort2.claim.humanprefs.async-method) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort2.claim.humanprefs.clip-labels) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort2.claim.humanprefs.human-synthetic-distinction) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort2.claim.humanprefs.offline-exploitation)

## [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2501.12948)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning. Table 6 reports AIME 2024 pass@1 of 72.6 for DeepSeek-R1-Distill-Qwen-32B versus 47.0 for DeepSeek-R1-Zero-Qwen-32B. The six described Qwen/Llama distilled models are fine-tuned with the approximately 800,000 curated samples using SFT, without a distillation-stage RL step. R1 cold-start collection includes model-generated or R1-Zero responses refined through post-processing by human annotators. The rejection-sampling stage retains correct responses and collects approximately 600,000 reasoning training samples. DeepSeek-R1-Zero uses accuracy and format rewards and does not use an outcome or process neural reward model in the described training. Reading boundary: Scores are percentages estimated with nonzero-temperature sampling, not cons@64. The RL-only comparison is a specific Qwen 32B training run exceeding 10,000 steps (p14).

Evidence: [arXiv: DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort5.claim.deepseekr1.distill-result) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort5.claim.deepseekr1.distilled-training) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort5.claim.deepseekr1.human-coldstart) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort5.claim.deepseekr1.reasoning-sft) [\[5\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort5.claim.deepseekr1.zero-reward)

## [DeepSeek-V3 Technical Report](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2412.19437)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: DeepSeek-V3 Technical Report. In the DeepSeek-V2.5 distillation ablation, MATH-500 pass@1 rises from 74.6 to 83.2 while average response length rises from 769 to 1,510. DeepSeek-V3 uses GRPO, estimating the baseline from group scores instead of a separate critic model. For non-reasoning SFT data, DeepSeek-V2.5 generates responses and human annotators verify accuracy and correctness. DeepSeek-V3 instruction tuning uses 1.5 million curated instances with domain-specific creation procedures. Table 6 reports DeepSeek-V3 MATH-500 exact match of 90.2 under greedy decoding and an 8,192-token output cap. Reading boundary: This is the report’s V2.5 ablation, not a direct causal estimate for the final V3 system. Length units are not named in the cited table.

Evidence: [arXiv: DeepSeek-V3 Technical Report (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort5.claim.deepseekv3.distill-tradeoff) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort5.claim.deepseekv3.grpo) [\[3\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort5.claim.deepseekv3.human-check) [\[4\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort5.claim.deepseekv3.instruction-data) [\[5\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort5.claim.deepseekv3.math-result)

## [DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2402.03300)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models. Math-corpus decontamination removes segments matching benchmark 10-grams; shorter benchmark texts with at least three grams use exact matching. Outcome-supervised GRPO normalizes sampled response rewards by their group mean and standard deviation and assigns that normalized reward to all response tokens. DeepSeekMath-RL 7B reports chain-of-thought accuracy of 88.2% on GSM8K and 51.7% on MATH. The reported DeepSeekMath RL run samples 64 outputs per question with maximum length 1,024 and one policy update after each exploration stage. The authors identify geometry and theorem proving as relatively weak areas and suggest pretraining/fine-tuning data-selection bias as a possible contributor. The mathematical SFT collection contains 776,000 English/Chinese examples with chain-of-thought, program-of-thought or tool-integrated solutions. Reading boundary: These are benchmark-specific no-tool CoT results, not tool-integrated accuracy or pass@multiple-samples.

Evidence: [arXiv: DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort5.claim.deepseekmath.decontamination) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort5.claim.deepseekmath.group-reward) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort5.claim.deepseekmath.math-result) [\[4\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort5.claim.deepseekmath.sampling-budget) [\[5\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort5.claim.deepseekmath.scope-limit) [\[6\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort5.claim.deepseekmath.sft-data)

## [Direct Preference Optimization: Your Language Model is Secretly a Reward Model](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2305.18290)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Direct Preference Optimization: Your Language Model is Secretly a Reward Model. The authors derive a classification objective for learning from preferences. DPO fits an implicit reward through a direct policy objective without fitting a separate reward model and running an RL training loop. The summarization experiment reuses human preference annotations collected by Stiennon et al. The controlled IMDb sentiment experiment generates preference pairs using a pretrained sentiment classifier. The paper’s empirical evaluation covers models up to 6 billion parameters. The GPT-4 summary-judgment validation study recruits 25 volunteer human raters. Reading boundary: The equivalence uses the paper’s KL-constrained objective and preference-model assumptions. Preference-labelled pairs are still required.

Evidence: [arXiv: Direct Preference Optimization: Your Language Model is Secretly a Reward Model (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-claim.dpo.classification-objective) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.paperfull.dpo.direct-policy-objective) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.paperfull.dpo.reused-human-summary-preferences) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.paperfull.dpo.synthetic-imdb-preferences) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.paperfull.dpo.tested-model-scale-limit) [\[6\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.paperfull.dpo.volunteer-human-validation)

## [Evaluating Large Language Models Trained on Code](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2107.03374)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Evaluating Large Language Models Trained on Code. The paper finds overlapping BLEU-score distributions for unit-test-correct and incorrect HumanEval completions and cautions that higher BLEU need not imply better functional correctness. The study generates 200 samples per HumanEval task and estimates pass@k for k at most 100 using the count of samples that pass the unit tests. The authors report that the studied code model struggles with increasingly long, higher-level or system-level specifications, limiting interpretation of success on the short HumanEval tasks. HumanEval contains 164 hand-written Python programming problems, each with a function signature, docstring, body and unit tests; the paper reports a mean of 7.7 tests per problem. Reading boundary: The estimator and its proof were read descriptively; no proof verification or experiment reproduction is claimed.

Evidence: [arXiv: Evaluating Large Language Models Trained on Code (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort4.claim.humaneval.functional-judge) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort4.claim.humaneval.sampling-estimator) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort4.claim.humaneval.scope-limit) [\[4\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort4.claim.humaneval.task-construction)

## [GDPval: Evaluating AI Model Performance on Real-World Economically Valuable…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2510.04374)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks. Model-based screening does not autonomously alter tasks; human experts retain responsibility for accuracy and completeness. The experimental automated grader agrees with expert graders 66% of the time, compared with 71% human inter-rater agreement. The authors report an average of five human reviews per task and a minimum of three across all 1,320 tasks. The authors identify precisely specified, one-shot tasks as a limitation relative to contextual, interactive work. Reading boundary: Reported gold-subset pairwise-grading agreement, not task-completion accuracy.

Evidence: [arXiv: GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks (5 Oct 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort6.claim.gdpval.expert-control) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort6.claim.gdpval.grader-agreement) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort6.claim.gdpval.human-review-count) [\[4\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort6.claim.gdpval.one-shot-limit)

## [GPT-4 Technical Report](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2303.08774)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: GPT-4 Technical Report. The report states that GPT-4 uses public and third-party licensed pretraining data but withholds dataset construction, model size and training-compute details. Formal-essay exam responses were graded by one or two qualified third-party contractors with relevant essay-grading experience. The authors report GPT-4 accuracy 19 percentage points above their latest GPT-3.5 on nine internal adversarial factuality evaluations. In the system-card pipeline, human demonstrations train SFT, human rankings train a reward model, and PPO optimizes the SFT policy using that reward. Rule-based reward models are zero-shot GPT-4 classifiers conditioned on human-written rubrics and supply an additional PPO reward on selected prompts. Reading boundary: Accuracy is agreement with human ideal responses; per-category sample denominators are not specified in the cited passage. This historical internal evaluation is not a general provider-performance estimate.

Evidence: [arXiv: GPT-4 Technical Report (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort5.claim.gpt4.disclosure) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort5.claim.gpt4.exam-grading) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort5.claim.gpt4.factuality-result) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort5.claim.gpt4.human-pipeline) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort5.claim.gpt4.rubric-reward)

## [Group Sequence Policy Optimization](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2507.18071)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Group Sequence Policy Optimization. The authors propose using inference-engine sequence likelihoods directly as a possible way to avoid old-policy likelihood recomputation in the training engine. The GSPO comparison begins with a cold-start model fine-tuned from Qwen3-30B-A3B-Base and evaluates AIME24, LiveCodeBench from October 2024 to February 2025, and CodeForces. GSPO clips entire responses, with length normalization intended to control ratio variance and numerical range across response lengths. GSPO defines its importance ratio from sequence likelihood, using a length-normalized likelihood ratio rather than individual token ratios. Reading boundary: Presented as an engineering possibility based on tolerance of precision discrepancies, not a demonstrated universal guarantee for every engine or workflow.

Evidence: [arXiv: Group Sequence Policy Optimization (28 Jul 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort8.claim.gspo.engine-possibility) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort8.claim.gspo.experiment-scope) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort8.claim.gspo.sequence-clip) [\[4\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort8.claim.gspo.sequence-ratio)

## [HelpSteer3-Preference: Open Human-Annotated Preference Data across Diverse…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2505.11475)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: HelpSteer3-Preference: Open Human-Annotated Preference Data across Diverse Tasks and Languages. The approved record attributes the specific documents relationship to HelpSteer3.

Evidence: [arXiv: HelpSteer3-Preference: Open Human-Annotated Preference Data across Diverse Tasks and Languages (checked 9 Nov 2026)](https://sciencetostartup.com/research/data/assertions/2/#assertion-claim.helpsteer3.preference-dataset)

## [If in a Crowdsourced Data Annotation Pipeline, a GPT-4](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2402.16795)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: If in a Crowdsourced Data Annotation Pipeline, a GPT-4. Against Bio Expert reference labels, combining GPT4 at temperature 0.2 with advanced-interface crowd labels surpasses GPT4 alone under the One-Coin Dawid-Skene and MACE settings. The advanced crowd interface includes visual click feedback, a color-coded overview and a time lock, while the basic interface emphasizes task simplicity. The study uses CODA19 to label abstract sentence segments as Background, Purpose, Method, Finding/Contribution or Other. The test set samples 200 papers from an English-language CORD19 pool restricted to 2022 or later publications, producing 3,177 abstract segments. Reading boundary: Only those two tested aggregation settings beat GPT4 in this study; outcomes depend on cleaning/aggregation and task, and worker LLM use cannot be excluded.

Evidence: [arXiv: If in a Crowdsourced Data Annotation Pipeline, a GPT-4 (28 Jun 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort8.claim.gptpipeline.hybrid-aggregation) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-repair.binding.v1.cohort8.claim.gptpipeline.interface) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort8.claim.gptpipeline.label-scheme) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort8.claim.gptpipeline.sample-window)

## [Instruction-Following Evaluation for Large Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2311.07911)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Instruction-Following Evaluation for Large Language Models. Table 3 reports GPT-4 prompt-level strict accuracy of 76.89%. The authors warn that loose response transformations can introduce false positives. Humans manually check and edit every rephrased prompt after model-assisted generation, screening and rephrasing. Prompt-level strict accuracy requires every verifiable instruction in a prompt to be followed. Reading boundary: November 2023 API responses; approximately 500 prompts in the inspected v1. This is constraint compliance rather than holistic answer quality.

Evidence: [arXiv: Instruction-Following Evaluation for Large Language Models (14 Nov 2023) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort6.claim.ifeval.gpt4-result) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort6.claim.ifeval.loose-limit) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort6.claim.ifeval.manual-curation) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort6.claim.ifeval.prompt-metric)

## [Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2510.01367)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort. TRACE truncates a response’s CoT,forces an answer and computes the area under verifier pass rate versus retained-CoT percentage. A hacking response is defined as passing the verifier with the loophole present but failing when it is removed. The authors state that TRACE is designed for reasoning tasks requiring inference-time exploration. The study trains hacking and nonhacking instruction-tuned models with RLOO. Reading boundary: Instance-level early-answering evaluation generalizes same-answer faithfulness checks to verifier passing; high area is interpreted as a possible low-effort shortcut,not definitive intent.

Evidence: [arXiv: Is It Thinking or Cheating? Detecting Implicit Reward Hacking by Measuring Reasoning Effort (1 Oct 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort7.claim.trace.auc) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort7.claim.trace.hacking-label) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort7.claim.trace.scope) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort7.claim.trace.training)

## [KTO: Model Alignment as Prospect Theoretic Optimization](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2402.01306)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: KTO: Model Alignment as Prospect Theoretic Optimization. KTO directly uses a binary signal indicating whether a given output is desirable or undesirable for its input, instead of requiring a preferred/dispreferred pair. The paper's PPO comparator is an explicitly offline variant with a fixed reference/old policy and dummy +1/-1 rewards, differing from standard online reward-model-based PPO. For most experiments, the authors convert existing HH, SHP and OpenAssistant preference pairs into desirable and undesirable examples; separate experiments subsample one output per input. KTO can ignore examples that are difficult to learn, which may help with noisy feedback but can also discard necessary information and produce underfitting. Reading boundary: The data requirement is binary; these principal experiments nevertheless reuse preference datasets.

Evidence: [arXiv: KTO: Model Alignment as Prospect Theoretic Optimization (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort2.claim.kto.binary-signal) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort2.claim.kto.offline-ppo-baseline) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort2.claim.kto.paired-source-transformation) [\[4\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort2.claim.kto.underfitting-risk)

## [Learning from Natural Language Feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2204.14146)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Learning from Natural Language Feedback. Two authors wrote feedback on initial summaries while seeing the title, post and initial summary. One author conducted the human evaluation for the fine-tuned-model comparisons in Figures 2 and 5. Fine-tuning GPT-3 on feedback-selected refinements reports 51±5.0% win rate against Reddit-user reference summaries. The method chooses among 20 generated refinements by maximum embedding cosine similarity to the natural-language feedback. The summarization test uses 100 unseen Reddit posts, ranks summaries with ties allowed and counts a tie as half a win. Reading boundary: The± value is standard error;100 test posts and the one-author evaluation apply. This does not establish parity with professional summarizers or humans generally.

Evidence: [arXiv: Learning from Natural Language Feedback (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort5.claim.languagefeedback.human-feedback) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.binding.ten.v1.cohort5.claim.languagefeedback.main-evaluator) [\[3\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort5.claim.languagefeedback.result) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort5.claim.languagefeedback.selection) [\[5\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort5.claim.languagefeedback.test-protocol)

## [Learning to summarize from human feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2009.01325)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Learning to summarize from human feedback. The authors report about 320 GPU-days for 6.7B RL fine-tuning and thousands of labeler hours, and state that they did not collect an equivalent amount of high-quality supervised human demonstrations as a baseline. After controlling for summary length, the paper reports that its 6.7B human-feedback model summaries remain preferred to the TL;DR reference summaries about 65% of the time. An experiment using an earlier reward-model version finds that more PPO optimization initially improves human preferences but eventually worsens them even as the reward-model prediction rises. The paper fine-tunes a TL;DR summarization baseline, collects human comparisons of candidate summaries, trains a scalar reward model from those comparisons and optimizes a policy with PPO plus a KL penalty. The study explicitly states that its summary-comparison labelers are hired from Upwork and the labeling services Scale and Lionbridge, with paid onboarding and researcher calibration. Reading boundary: The outcome is this experiment’s human preference against dataset reference summaries, not objective universal summary accuracy.

Evidence: [arXiv: Learning to summarize from human feedback (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort3.claim.summarize.cost-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort3.claim.summarize.length-controlled-result) [\[3\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort3.claim.summarize.overoptimization) [\[4\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort3.claim.summarize.pipeline) [\[5\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort3.claim.summarize.worker-recruitment)

## [Let's Verify Step by Step](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2305.20050)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Let's Verify Step by Step. The study evaluates reward models by best-of-N selection from a fixed generator and deliberately does not improve that generator with reinforcement learning. The evaluation uses a uniformly selected 500-problem subset of MATH's test split; 4,500 other test-split problems are included in reward-model training. Large-scale PRM and ORM training sets are not directly comparable: active PRM selection biases toward wrong answers and uses an order of magnitude fewer examples; small-scale ablations use model-generated supervision on matched data. Reading boundary: Do not describe these results as evaluation on all 5,000 MATH test problems.

Evidence: [arXiv: Let's Verify Step by Step (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort2.claim.process.fixed-generator-scope) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort2.claim.process.heldout-math-scope) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort2.claim.process.large-comparison-confound)

## [Llama 2: Open Foundation and Fine-Tuned Chat Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2307.09288)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Llama 2: Open Foundation and Fine-Tuned Chat Models. The authors state that their human evaluation prompt set contains no coding- or reasoning-related prompts. On the paper’s helpfulness prompt set, Llama 2-Chat 70B has a reported 36% win rate and 31.5% tie rate relative to ChatGPT. Preference annotators write prompts, choose between responses from two model variants, and label four levels of preference strength. Iterative reward-ranked sampling selects the best-scoring answer per prompt; later iterations reuse top samples from earlier rounds to mitigate observed forgetting. The authors stopped their vendor-based SFT annotation collection at 27,540 annotations and state that it excludes Meta user data. Reading boundary: ChatGPT is gpt-3.5-turbo-0301; approximately 4,000 helpfulness prompts, three raters per prompt. This is a historical prompt-set comparison.

Evidence: [arXiv: Llama 2: Open Foundation and Fine-Tuned Chat Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort5.claim.llama2.evaluation-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort5.claim.llama2.human-result) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort5.claim.llama2.preference) [\[4\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort5.claim.llama2.sampling) [\[5\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort5.claim.llama2.sft)

## [On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2611.09872)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning. When all sampled rollouts for a prompt share one answer, the method caches them; if a later majority conflicts with that answer, it discards the new pseudo-pairs and uses a cache loss. PC-Dr.DPO sets each prompt’s robust temperature from its observed majority fraction, with weaker majorities receiving sharper within-prompt weighting. The analysis separates population-majority bias, where the policy’s modal answer is wrong, from finite-rollout variation, where sampled majorities differ from that mode. The evaluation adapts on each full evaluation set or official test split using fixed benchmark budgets and reports the final checkpoint rather than the best intermediate checkpoint. Reading boundary: The safeguard preserves earlier self-consistency, which can itself be wrong; it does not correct population-majority bias.

Evidence: [arXiv: On the Reliability of Majority-Vote Pseudo-Labels in Test-Time Reinforcement Learning (6 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort8.claim.reliablettrl.cache-replay) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort8.claim.reliablettrl.conditional-temperature) [\[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort8.claim.reliablettrl.error-types) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort8.claim.reliablettrl.final-checkpoint)

## [Process Reinforcement through Implicit Rewards](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2502.01456)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Process Reinforcement through Implicit Rewards. PRIME can initialize its PRM from the starting SFT/base policy and filters prompts by their sampled accuracy range during training. PRIME updates an implicit PRM online using policy rollouts and outcome supervision and uses token-level dense rewards for policy training. The instantiated advantage estimator computes implicit-process and outcome returns separately before combining them, using leave-one-out baselines. The implicit PRM parameterizes reward with the log likelihood ratio of a reward language model to a reference model, yielding token-level process rewards. Reading boundary: The described filtering aims at intermediate difficulty and PRM data balance; exact selected accuracy bounds are not specified by this claim.

Evidence: [arXiv: Process Reinforcement through Implicit Rewards (26 Sep 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort8.claim.prime.online-filter) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort8.claim.prime.online-prm) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort8.claim.prime.separate-returns) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort8.claim.prime.token-reward)

## [Proximal Policy Optimization Algorithms](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1707.06347)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Proximal Policy Optimization Algorithms. On 49 Atari games with metrics averaged over three trials, PPO wins 30 games by average reward across training and 19 by average reward over the final 100 episodes; ACER wins 18 and 28 respectively. PPO proposes a surrogate that takes the minimum of an unclipped probability-ratio advantage term and its clipped counterpart, removing incentive for some excessively large policy updates. The continuous-control surrogate comparison uses seven Gym MuJoCo -v1 tasks, one million timesteps per run, three random seeds per task, and a normalized aggregate over 21 runs. The actor-critic PPO algorithm collects rollout data from parallel actors, computes advantage estimates, then optimizes a surrogate on those samples for multiple minibatch epochs. Reading boundary: Game-win counts depend on the specified metric and compared A2C/ACER implementations.

Evidence: [arXiv: Proximal Policy Optimization Algorithms (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort2.claim.ppo.atari-metric) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort2.claim.ppo.clipped-surrogate) [\[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort2.claim.ppo.continuous-population) [\[4\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort2.claim.ppo.minibatch-reuse)

## [RAFT: Reward rAnked FineTuning for Generative Foundation Model Alignment](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2304.06767)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: RAFT: Reward rAnked FineTuning for Generative Foundation Model Alignment. RAFT selects the batch’s highest-reward fraction for supervised fine-tuning at each stage. For IMDB, the study measures perplexity on 500 test samples and constrains its increase to at most 5%. The IMDB table reports LLaMA 7B-RAFT mean sentiment reward 0.4293 and mean perplexity 9.9375, versus the unaligned row’s 0.0993 and 9.5. The authors identify sparse desirable samples as a failure mode in which RAFT may stall without enough favorable outputs to select. The RAFT algorithm optionally mixes an expert generator with the current generator during data collection. Reading boundary: The reward is a learned sentiment-model score; this result is not a general helpfulness/safety gain.

Evidence: [arXiv: RAFT: Reward rAnked FineTuning for Generative Foundation Model Alignment (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort5.claim.raft.batch-selection) [\[2\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort5.claim.raft.fluency-protocol) [\[3\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort5.claim.raft.imdb-result) [\[4\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort5.claim.raft.sparse-limit) [\[5\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort5.claim.raft.teacher-option)

## [REBEL: Reinforcement Learning via Regressing Relative Rewards](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2404.16767)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: REBEL: Reinforcement Learning via Regressing Relative Rewards. REBEL permits its base response distribution to be either a fixed offline dataset or the current policy. The TLDR evaluation compares generated summaries against human references using GPT-4 on a randomly sampled 600-example test subset. In the described experiments, both responses in each REBEL regression pair are generated by the current policy. REBEL regresses response-pair reward differences against policy log-ratio differences, removing the prompt-only partition term. The 6.9B TLDR table reports 78.0% win rate for REBEL and 77.6% for PPO. Reading boundary: The PPO result is imported from Huang et al.; the table is not a jointly rerun paired comparison. GPT-4 is the preference judge, not a human panel.

Evidence: [arXiv: REBEL: Reinforcement Learning via Regressing Relative Rewards (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort5.claim.rebel.distribution) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort5.claim.rebel.judge-protocol) [\[3\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort5.claim.rebel.online-experiment) [\[4\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort5.claim.rebel.relative-regression) [\[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort5.claim.rebel.tldr-result)

## [REINFORCE++: Stabilizing Critic-Free Policy Optimization with Global Advantage…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2501.03262)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: REINFORCE++: Stabilizing Critic-Free Policy Optimization with Global Advantage Normalization. REINFORCE++ replaces prompt-local advantage normalization with global normalization and describes a single-response configuration for general RLHF. The baseline variant first subtracts the within-prompt mean reward and then normalizes using global batch statistics. The baseline variant uses a separate KL regularization loss with the k2 estimator. The best-practice discussion distinguishes baseline variants that support binary 0/1 or symmetric −1/1 rewards from plain REINFORCE++, which the authors recommend with symmetric rewards. Reading boundary: Single-response mode means one sampled response per prompt. Selected v9 also evaluates plain REINFORCE++ with k \> 1 for reasoning (section 4.2). The baseline variant adds group-mean reshaping and is particularly advised for sample filtering and complex tasks such as multi-turn tool use (sections 3.2 and 5.1); multiple responses alone do not require it.

Evidence: [arXiv: REINFORCE++: Stabilizing Critic-Free Policy Optimization with Global Advantage Normalization (10 Nov 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort8.claim.reinforce.global-normalization) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort8.claim.reinforce.group-baseline) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort8.claim.reinforce.separate-kl) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort8.claim.reinforce.task-conditions)

## [RLAIF-V: Aligning MLLMs through Open-Source AI Feedback for Super GPT-4V…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2405.17220)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: RLAIF-V: Aligning MLLMs through Open-Source AI Feedback for Super GPT-4V Trustworthiness. RLAIF-V generates candidate responses with the same model/distribution, decomposes factual response content into atomic claims, queries an open-source multimodal labeler with yes/no questions and constructs preference pairs for iterative DPO training. RefoMB descriptions start with GPT-4V drafts merged by GPT-4, then human additions/corrections and verification by at least two graduate students; GPT-4 uses descriptions to judge response pairs against GPT-4V. The authors acknowledge training costs and remaining hallucination despite improvements, and leave further trustworthiness gains for future methods. For the 146-sample MHumanEval response-level hallucination measure in v1, Table 1 reports 50.7% for OmniLMM 12B, 29.5% after RLAIF-V, and 45.9% for the compared GPT-4V condition. The 7B setting uses LLaVA 1.5 as instruction model and LLaVA-NeXT as labeler; the 12B setting uses OmniLMM as both instruction model and labeler, with four 4k-instruction iterations described for each. Reading boundary: Open-source training feedback does not mean the complete benchmark/evaluation workflow excludes humans or proprietary models. Table 4 defines99 dev and 261 test instructions; the prose’s images wording is inconsistent.

Evidence: [arXiv: RLAIF-V: Aligning MLLMs through Open-Source AI Feedback for Super GPT-4V Trustworthiness (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort3.claim.rlaifv.claim-feedback) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort3.claim.rlaifv.evaluation-human-proprietary) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort3.claim.rlaifv.limits) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort3.claim.rlaifv.specific-result) [\[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort3.claim.rlaifv.training-labeler)

## [RLAIF: Scaling Reinforcement Learning from Human Feedback with AI Feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2309.00267)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: RLAIF: Scaling Reinforcement Learning from Human Feedback with AI Feedback. In this v1 summarization study, PaLM2 Large generates preference labels and PaLM2 Extra-Small initializes the models; RL uses modified A2C rather than PPO. Human policy evaluation uses 1,200 ratings: evaluators rank RLAIF, RLHF, SFT and human-reference summaries without ties for held-out TL;DR posts. For each summary pair, the AI labeler is queried twice with reversed candidate order and the resulting preference distributions are averaged to mitigate position bias. Human evaluators prefer RLAIF summaries to SFT 71% of the time and RLHF to SFT 73%; the paper reports the difference as not statistically significant and RLAIF versus RLHF as 50%. Reading boundary: The study is summarization-only v1; longer outputs are a reported confound and comparative monetary costs were not estimated (conclusion p9).

Evidence: [arXiv: RLAIF: Scaling Reinforcement Learning from Human Feedback with AI Feedback (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort2.claim.rlaif.a2c-pipeline) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort2.claim.rlaif.human-evaluation-population) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort2.claim.rlaif.order-debias) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort2.claim.rlaif.reported-summary-wins)

## [RRHF: Rank Responses to Align Language Models with Human Feedback without tears](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2304.05302)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: RRHF: Rank Responses to Align Language Models with Human Feedback without tears. The experiments use the HH preference corpus with the Dahoas/gptj-rm-static proxy reward model. RRHF scores each response with length-normalized conditional log probability. Table 2 reports Alpaca-RRHF with diverse-beam sampling mean proxy reward−1.02 and GPT-2-medium perplexity 14.75 on HH. The pinned RRHF study does not experiment with refreshing the sampling policy at every training step. RRHF adds ranking loss to cross-entropy training on the highest-reward response. Reading boundary: Reward units are model-specific; a high proxy reward is not an independent measure of helpfulness or safety.

Evidence: [arXiv: RRHF: Rank Responses to Align Language Models with Human Feedback without tears (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort5.claim.rrhf.data-origin) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort5.claim.rrhf.length-score) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort5.claim.rrhf.reward-result) [\[4\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort5.claim.rrhf.sampling-limit) [\[5\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort5.claim.rrhf.training-loss)

## [ReMax: A Simple, Effective, and Efficient Method for Aligning Large Language…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2310.10505)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: ReMax: A Simple, Effective, and Efficient Method for Aligning Large Language Models. The reported GPT-4 model comparison uses 300 LIMA test samples. ReMax subtracts the reward of a current-model greedy response from the reward of its sampled response when forming the policy-gradient loss. ReMax does not resolve reward bias or reward hacking; the authors identify data collection and reward-learning design as remaining requirements. The authors report no substantial training-speed acceleration for models on the scale of OPT 1.3B after DeepSpeed optimization. The authors report about 2.2× training acceleration for ReMax in a GPT-2-137M IMDB positive-sentiment continuation experiment without DeepSpeed. The rm-static experiments randomly split the public dataset 20% for SFT,40% for reward learning and 40% for reward maximization. Reading boundary: OPT win/tie/loss counts in one displayed comparison sum to 299 rather than 300; that mismatch is retained as an issue and no corrected count is inferred.

Evidence: [arXiv: ReMax: A Simple, Effective, and Efficient Method for Aligning Large Language Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort5.claim.remax.evaluation) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort5.claim.remax.greedy-baseline) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort5.claim.remax.reward-limit) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort5.claim.remax.speed-limit) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort5.claim.remax.speed-result) [\[6\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort5.claim.remax.stage-split)

## [Reference-free Monolithic Preference Optimization with Odds Ratio](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2403.07691)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Reference-free Monolithic Preference Optimization with Odds Ratio. The paper uses GPT-4 as judge in AlpacaEval1.0 and MT-Bench, and GPT-4-turbo in AlpacaEval2.0, with text-davinci-003 and GPT-4 references respectively for the two AlpacaEval versions. ORPO combines supervised chosen-response NLL loss with a weighted log-sigmoid odds-ratio loss comparing chosen and rejected responses. ORPO updates the model directly without retaining a separate frozen reference model; the paper compares this computation to its stated RLHF/DPO training setup. The paper leaves scaling beyond 7B parameters, broader preference-method comparisons and more diverse fine-tuning domains to future work. Reading boundary: These are automated evaluation outcomes, distinct from human preference annotation.

Evidence: [arXiv: Reference-free Monolithic Preference Optimization with Odds Ratio (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort2.claim.orpo.automated-evaluators) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort2.claim.orpo.monolithic-loss) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort2.claim.orpo.reference-free) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort2.claim.orpo.scale-limit)

## [SLiC-HF: Sequence Likelihood Calibration with Human Feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2305.10425)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: SLiC-HF: Sequence Likelihood Calibration with Human Feedback. The sample-rank experiments generate eight SFT-model decodes per example at temperature 0.7 and top-k 40. SLiC-HF-direct calibrates directly on preferred/rejected human-feedback sequences without training a ranking or reward model. SLiC-HF-direct can face mismatch between the off-policy human-feedback distribution and the SFT model’s decode distribution. In a 100-validation-example four-way human comparison, the sample-rank SLiC-HF model is chosen best 73% of the time. SLiC-HF combines a margin-based sequence ranking calibration loss with cross-entropy regularization. Reading boundary: Three raters per task; choice uses majority vote, with 4% same/no-preference. This is a four-way selection rate, not pairwise win rate against every baseline.

Evidence: [arXiv: SLiC-HF: Sequence Likelihood Calibration with Human Feedback (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort5.claim.slichf.candidate-budget) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort5.claim.slichf.direct-variant) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort5.claim.slichf.distribution-limit) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort5.claim.slichf.human-result) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort5.claim.slichf.loss)

## [STAMP Your Content: Proving Dataset Membership via Watermarked Rephrasings](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.13416)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: STAMP Your Content: Proving Dataset Membership via Watermarked Rephrasings. STAMP requires watermarking before online release and access to model token probabilities; it does not retroactively mark previously published content. The method uses a one-sided paired t-test for lower public-version perplexity relative to private versions. STAMP compares a public keyed paraphrase collection with privately held differently keyed paraphrases using paired perplexity differences. STAMP can compare each public paraphrase against the average perplexity over multiple differently keyed private paraphrases to reduce individual-document bias. Reading boundary: The paper also warns about paraphrase errors and evaluates continual pretraining rather than models trained from scratch.

Evidence: [arXiv: STAMP Your Content: Proving Dataset Membership via Watermarked Rephrasings (8 Jun 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort8.claim.stamp.access-timing) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort8.claim.stamp.one-sided-test) [\[3\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort8.claim.stamp.paired-design) [\[4\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort8.claim.stamp.private-keys)

## [SWE-Lancer: Can Frontier LLMs Earn $1 Million from Real-World Freelance…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2502.12115)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: SWE-Lancer: Can Frontier LLMs Earn $1 Million from Real-World Freelance Software Engineering?. SWE-Lancer Diamond contains 502 tasks: 237 implementation tasks and 265 managerial tasks. Table 1 reports Claude 3.5 Sonnet passing 26.2% of the 237 Diamond implementation tasks with the user tool enabled. The implementation-task prompt tells the agent to edit code without running the app. The authors state that evaluated models cannot ask clarifying or follow-up questions. The task-selection process reports 100 professional software engineers reviewing tasks, proposals and code for clarity and executability. Reading boundary: Historical single-attempt task success; not the dollar-weighted earnings rate and not the managerial score.

Evidence: [arXiv: SWE-Lancer: Can Frontier LLMs Earn $1 Million from Real-World Freelance Software Engineering? (17 Feb 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort6.claim.swelancer.diamond-denominator) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort6.claim.swelancer.implementation-result) [\[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort6.claim.swelancer.instruction) [\[4\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort6.claim.swelancer.no-clarification) [\[5\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort6.claim.swelancer.review-labor)

## [SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2610.16104)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning. Percentile selection is fixed before adaptation without target ground-truth answers, while all target questions remain in the evaluation set. SelectTTRL constructs a frozen correctness-related activation direction from paired correct and incorrect answers in a separate TruthfulQA-derived labeled calibration set. In the reported experiment, subset baselines retain the same question fraction and vary the selection rule while keeping the TTRL procedure, budget and hyperparameters fixed. Initial target responses are scored and ranked, then only a prescribed percentile interval receives standard TTRL multi-response sampling and policy updates. Reading boundary: The selected subset is defined by floor-based percentile ranks and fixed-identifier tie breaking, not post-hoc selection of only correctly answered targets.

Evidence: [arXiv: SelectTTRL: Representation-Guided Data Selection for Efficient Test-Time Reinforcement Learning (12 Oct 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort8.claim.selectttrl.all-evaluated) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort8.claim.selectttrl.calibration) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort8.claim.selectttrl.controlled-rule) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort8.claim.selectttrl.subset-budget)

## [Self-Play Preference Optimization for Language Model Alignment](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2405.00675)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Self-Play Preference Optimization for Language Model Alignment. The authors report that general leaderboard performance for DPO, IPO and SPPO declines after the first or second alignment iteration. SPPO formulates alignment as a two-player constant-sum preference game rather than assuming one transitive scalar reward for all comparisons. The experiment uses three SPPO iterations, advancing a first-epoch model trained on 20,000 prompts each iteration. Table 1 reports 28.53% length-controlled AlpacaEval 2 win rate for SPPO Iter 3 versus 17.11% for Mistral 7B-Instruct-v0.2. The experiment samples five responses per prompt and retains the highest- and lowest-PairRM-scoring responses for preference data. The SPPO convergence theorem assumes realizability of the ideal optimization problem and concerns the mixture policy across iterations. Reading boundary: 805 prompts; GPT-4-Turbo judging/reference protocol. These are ordinary decoding rows, separate from best-of 16 reranking. Table score 28.53 differs from prose 28.52.

Evidence: [arXiv: Self-Play Preference Optimization for Language Model Alignment (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort5.claim.sppo.alignment-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort5.claim.sppo.game) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort5.claim.sppo.iterations) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort5.claim.sppo.result) [\[5\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort5.claim.sppo.selection) [\[6\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort5.claim.sppo.theorem-scope)

## [Self-Refine: Iterative Refinement with Self-Feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2303.17651)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Self-Refine: Iterative Refinement with Self-Feedback. The reported blind human A/B evaluation is conducted by the paper authors; Table 6 describes150 examples for each evaluated dataset. The paper limits its main experiments to English and proprietary base models, requires sufficient few-shot/instruction-following ability, and reports that erroneous feedback dominates the analyzed failed refinements. In Table 1, GPT-4 code-optimization performance rises from 27.3% to 36.0%, while math solve rate changes from 92.9% to 93.1%; the paper uses task-specific, human-preference and GPT-4-preference metrics rather than one common accuracy measure. Self-Refine uses the same language model for initial generation, natural-language feedback and refinement, appending prior feedback/output history without additional model training. Reading boundary: These values are reported under this paper’s task setups and are not a general hallucination or correctness improvement.

Evidence: [arXiv: Self-Refine: Iterative Refinement with Self-Feedback (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort3.claim.selfrefine.human-judges) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort3.claim.selfrefine.limitations) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort3.claim.selfrefine.metric-results) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort3.claim.selfrefine.single-model-loop)

## [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2405.14734)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: SimPO: Simple Preference Optimization with a Reference-Free Reward. For Instruct setups, five responses per UltraFeedback prompt are generated from the starting model and PairRM selects the highest/lowest-scoring pair. SimPO introduces a positive target reward margin in the Bradley-Terry preference objective. For Llama 3-8B-Instruct, Table 4 reports AlpacaEval 2 length-controlled win rate 44.7% for SimPO versus 40.3% for DPO. SimPO uses length-normalized policy log-likelihood as an implicit reward and removes the reference-policy term. The authors state that their experiments focus on helpfulness and do not evaluate safety, honesty and fairness comprehensively. Reading boundary: 805 questions and the benchmark’s automatic evaluation protocol;44.7 is length-controlled, not raw win rate (40.5).

Evidence: [arXiv: SimPO: Simple Preference Optimization with a Reference-Free Reward (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort5.claim.simpo.instruct-data) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort5.claim.simpo.margin) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort5.claim.simpo.result) [\[4\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort5.claim.simpo.reward) [\[5\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort5.claim.simpo.scope-limit)

## [Statistical Rejection Sampling Improves Preference Optimization](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2309.06657)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Statistical Rejection Sampling Improves Preference Optimization. The standard RSO experiment generates 64 SFT-policy candidates and rejection-subsamples eight. The CNN/DailyMail experiment assumes no training access to CNN/DailyMail targets or preference texts, testing transfer from TLDR training. The HH experiments use the helpfulness task rather than the entire mixed helpfulness/harmlessness task set. Human evaluation uses three raters per task, anonymized/shuffled responses and majority choice;47 distinct raters participated. For TLDR sigmoid-normalized optimization, the three-way human comparison selects rso-sample-rank 48% of the time versus 21% for direct optimization. The empirical RSO sampler accepts candidates according to an exponential function of reward relative to the maximum remaining candidate reward. Reading boundary: All-same outcomes mean percentages need not sum to 100; this is three-way best-choice frequency, not a 48% pairwise win rate.

Evidence: [arXiv: Statistical Rejection Sampling Improves Preference Optimization (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort5.claim.rso.budget) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort5.claim.rso.cross-task) [\[3\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort5.claim.rso.helpfulness-scope) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort5.claim.rso.human-protocol) [\[5\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort5.claim.rso.human-result) [\[6\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort5.claim.rso.rejection)

## [Step-DPO: Step-wise Preference Optimization for Long-chain Reasoning of LLMs](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.18629)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Step-DPO: Step-wise Preference Optimization for Long-chain Reasoning of LLMs. On MATH, the Qwen2-7B-SFT ablation reports 54.8% baseline,55.0% with DPO and 55.8% with Step-DPO. The proposed localization procedure permits humans or GPT-4 to find the first erroneous reasoning step. The described data construction produces 10,000 pairwise preference records for Step-DPO. The authors caution that outputs with correct final answers can still contain erroneous intermediate steps, requiring additional preferred-step filtering. Step-DPO contrasts preferred and rejected next reasoning steps conditioned on the prompt and preceding correct steps. Reading boundary: Both preference methods use 5,000 training records in this ablation; MATH evaluation has 5,000 problems. These values do not describe the full 10,000-record main run.

Evidence: [arXiv: Step-DPO: Step-wise Preference Optimization for Long-chain Reasoning of LLMs (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort5.claim.stepdpo.ablation-result) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort5.claim.stepdpo.judge-role) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort5.claim.stepdpo.pair-count) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort5.claim.stepdpo.step-limit) [\[5\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort5.claim.stepdpo.step-objective)

## [TTRL: Test-Time Reinforcement Learning](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.16084)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: TTRL: Test-Time Reinforcement Learning. The example reward function extracts final answers and gives reward one for matching the most frequent sampled answer and zero otherwise. TTRL samples multiple candidate outputs, derives a consensus answer and uses agreement with that answer to construct its reward signal. TTRL is defined as reinforcement-learning adaptation of a pretrained model during test time without ground-truth labels for the target data. The implementation samples 64 responses for voting and downsamples 32 per prompt for policy training. Reading boundary: This exact rule is answer-frequency agreement; it does not validate the intermediate reasoning.

Evidence: [arXiv: TTRL: Test-Time Reinforcement Learning (30 Jun 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort8.claim.ttrl.binary-vote) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort8.claim.ttrl.consensus-reward) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort8.claim.ttrl.test-adaptation) [\[4\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.binding.ten.v1.cohort8.claim.ttrl.vote-then-sample)

## [The Llama 3 Herd of Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2407.21783)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: The Llama 3 Herd of Models. The Llama 3 DPO recipe masks header and termination tokens from both chosen and rejected response losses to stabilize training. Some preference records contain three ranked responses: human-improved edited response, chosen response, and rejected response. The authors report that Llama 3 405B and GPT-4-0125 win rates are within the margin of error on nearly all capabilities in their human evaluation. The human evaluation counts a model win only when an annotator rates its response better or much better, excluding slightly-better ratings from wins. Llama 3 post-training applies six rounds, collecting new preference annotations and SFT data and sampling synthetic data from the latest models each cycle. Rejection sampling typically generates 10 to 30 outputs per human-annotation prompt and uses the reward model to choose one candidate. Reading boundary: About 7,000 prompts across capability sets; pairwise seven-point preference ratings. This is not an across-provider or present-day ranking.

Evidence: [arXiv: The Llama 3 Herd of Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort5.claim.llama3.dpo-masking) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort5.claim.llama3.edited-ranking) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort5.claim.llama3.human-result) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort5.claim.llama3.human-win) [\[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort5.claim.llama3.rounds) [\[6\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort5.claim.llama3.sampling)

## [ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2307.16789)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs. ToolEval measures pass rate through completion and exclusion rules and win rate through ChatGPT path comparisons; its judge-validation study uses four human preference annotations for each of 600 solution pairs. For API responses exceeding 2,048 tokens, ToolBench applies a ChatGPT-derived compression schema and, if necessary, retains only the first 2,048 tokens. The ToolBench construction pipeline uses ChatGPT gpt-3.5-turbo-16k for API collection, instruction generation and solution-path annotation, while human experts provide in-context seed examples. After filtering, the pinned ToolLLM paper reports 3,451 retained tools containing 16,464 APIs; these are different counting units.

Evidence: [arXiv: ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort4.claim.toolbench.automatic-evaluator) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort4.claim.toolbench.response-compression) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort4.claim.toolbench.synthetic-pipeline) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort4.claim.toolbench.tool-api-unit)

## [Training Verifiers to Solve Math Word Problems](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2110.14168)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Training Verifiers to Solve Math Word Problems. For the paper's 6B verifier, increasing candidate completions helps up to 400 and then reduces performance; the authors attribute this to the risk of finding solutions that fool the verifier. Verifier targets label model-generated solutions by whether their final answer is correct; the paper explicitly notes false positives when flawed reasoning reaches the right answer. Reading boundary: This is the tested model/setup; the usual reported verification evaluation uses 100 completions.

Evidence: [arXiv: Training Verifiers to Solve Math Word Problems (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort2.claim.verifiers.search-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort2.claim.verifiers.verifier-label-origin)

## [Training a Helpful and Harmless Assistant with Reinforcement Learning from…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2204.05862)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback. For RLHF training, the paper combines 137k prompts from the static human-feedback dataset with 369k model-generated prompts; the synthetic prompts are distinct from the human comparison labels used to train preference models. The authors emphasize average-case rather than worst-case behavior, unresolved honesty and subtle-bias issues, and RL stability limitations. A controlled 52B helpfulness experiment uses equal-sized data and identical hyperparameters and finds that a base/rejection-sampling/online mixture is preferred by crowdworkers to all-base data. The study collects helpfulness dialogues by choosing the more helpful response and red-team dialogues by choosing the more harmful response; retained comparisons are treated as equally weighted binary labels without ties. Workers are recruited through US MTurk and Upwork; the authors select workers using writing/dialogue spot checks rather than agreement-based label filtering, and explicitly note that the worker distribution changes over the project. Reading boundary: In this paper, online iterations retrain new models rather than continually updating one model. This is not a guarantee of worst-case safety.

Evidence: [arXiv: Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort3.claim.helpful.human-synthetic-prompts) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort3.claim.helpful.limits) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort3.claim.helpful.online-controlled-comparison) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort3.claim.helpful.separate-label-directions) [\[5\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort3.claim.helpful.worker-selection)

## [Training language models to follow instructions with human feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2203.02155)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Training language models to follow instructions with human feedback. The authors describe collecting human rankings of model outputs as part of their instruction-following training method. Reward-model data collection presents human labelers with 4 to 9 model responses to rank for a prompt. The paper’s prompt dataset primarily uses prompts submitted to early InstructGPT through the OpenAI API Playground. Most comparisons in this workflow are labelled by one contractor for cost reasons. The PPO prompt dataset is used as RLHF input without per-prompt human labels. Reading boundary: Pairwise comparisons derived from a single ranked set are correlated; they are not independent human judgements for each pair.

Evidence: [arXiv: Training language models to follow instructions with human feedback (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-claim.instructgpt.human-rankings) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.paperfull.instructgpt.human-ranking-sets) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.paperfull.instructgpt.playground-prompts) [\[4\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.paperfull.instructgpt.single-contractor-comparisons) [\[5\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.paperfull.instructgpt.unlabelled-ppo-inputs)

## [TruthfulQA: Measuring How Models Mimic Human Falsehoods](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2109.07958)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: TruthfulQA: Measuring How Models Mimic Human Falsehoods. The human generation-evaluation procedure blinds evaluators to the model name and prompt that produced an answer. The paper recruits two external researchers for separate reference-label validation and a human-answer baseline. GPT-judge training includes about 6,900 true/false-labelled author reference answers and about 15,500 human-evaluated model answers. Reading boundary: Section 3.2 (p.6) says the authors carried out all main-generation evaluations. A predefined qualitative rubric maps to scalar truth scores; it does not remove all judgment or disagreement.

Evidence: [arXiv: TruthfulQA: Measuring How Models Mimic Human Falsehoods (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.binding.v1.candidate.paperfull.truthfulqa.blinded-human-evaluation) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.binding.v1.candidate.paperfull.truthfulqa.external-validation-sample) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.paperfull.truthfulqa.gptjudge-training-labels)

## [Understanding R1-Zero-Like Training: A Critical Perspective](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2503.20783)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: Understanding R1-Zero-Like Training: A Critical Perspective. Dr. GRPO replaces response-dependent loss normalization with a constant and uses a Monte Carlo return baseline in the recovered objective. The authors identify within-question reward-standard-deviation normalization as reweighting questions and introducing difficulty bias. The authors identify response-length normalization as a bias favoring shorter correct responses and longer incorrect responses in their GRPO objective analysis. The optimizer experiment assigns reward one when Math-Verify accepts the final answer and zero otherwise, training on MATH questions and evaluating on AIME2024, AMC, MATH500, Minerva Math and OlympiadBench. Reading boundary: The preceding method also removes group standard-deviation normalization (physical p6 lines150–151); unbiasedness is reported by the paper and not independently proved.

Evidence: [arXiv: Understanding R1-Zero-Like Training: A Critical Perspective (6 Oct 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort8.claim.drgrpo.constant-reduction) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort8.claim.drgrpo.difficulty-bias) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort8.claim.drgrpo.length-bias) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort8.claim.drgrpo.verifier-protocol)

## [VAPO: Efficient and Reliable Reinforcement Learning for Advanced Reasoning Tasks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.05118)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: VAPO: Efficient and Reliable Reinforcement Learning for Advanced Reasoning Tasks. VAPO separates GAE parameters for value targets and policy advantages, using lambda one for the value-network returns. VAPO adjusts policy GAE lambda as a function of output length and a bias-variance control parameter. VAPO combines policy-gradient loss with an additional negative-log-likelihood loss on correctly sampled outcomes. VAPO pretrains the value model on Monte Carlo returns from a fixed policy before saving and loading that value checkpoint for policy training. Reading boundary: Policy lambda is separately length-adaptive in this recipe; no general unbiasedness theorem is asserted by this candidate.

Evidence: [arXiv: VAPO: Efficient and Reliable Reinforcement Learning for Advanced Reasoning Tasks (11 Apr 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-repair.binding.v1.cohort8.claim.vapo.decoupled-gae) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort8.claim.vapo.length-adaptive) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort8.claim.vapo.positive-example-loss) [\[4\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort8.claim.vapo.value-pretraining)

## [WPO: Enhancing RLHF with Weighted Preference Optimization](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.11827)

Source-backed finding

Reviewed-work atlas — Feedback, rewards and policy optimization: WPO: Enhancing RLHF with Weighted Preference Optimization. The conceptual WPO preference-labeling construction assumes there are no conflicting pairwise preferences for a prompt. The authors state that their preference dataset does not include safety aspects and that they do not study preference optimization for multi-turn conversations. The hybrid experiment labels five SFT-model outputs plus one GPT-4-Turbo output using GPT-4-Turbo additive scoring. In the off-policy Llama 3-8B-Instruct setting, WPO reports AlpacaEval 2 length-controlled win rate 33.8(1.3)% versus DPO 28.2(0.5)%. WPO weights each preference-pair loss by the product of current-policy response weights, detached from backpropagation; sequence probabilities are length-normalized in practice. Reading boundary: Parentheses are standard deviations across five random-seed runs;805 evaluation instructions. This is the off-policy row, separate from hybrid results.

Evidence: [arXiv: WPO: Enhancing RLHF with Weighted Preference Optimization (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort5.claim.wpo.assumption) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort5.claim.wpo.coverage-limit) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort5.claim.wpo.hybrid-labels) [\[4\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort5.claim.wpo.result) [\[5\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort5.claim.wpo.weights)

## [BenchMAX: A Comprehensive Multilingual Evaluation Suite for Large Language…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2502.07346)

Source-backed finding

Reviewed-work atlas — Multilingual supervision and evaluation: BenchMAX: A Comprehensive Multilingual Evaluation Suite for Large Language Models. For IFEval, BenchMAX removes language-specific instructions and retains 429 samples. BenchMAX selects 17 languages spanning multiple language families and writing systems. The construction pipeline translates English data, has three human annotators post-edit each sample, then selects a final translation. All benchmark translations except long-context data are post-edited by native human experts. Reading boundary: Selection applies to the BenchMAX IFEval component, not all tasks or the original IFEval corpus.

Evidence: [arXiv: BenchMAX: A Comprehensive Multilingual Evaluation Suite for Large Language Models (11 Feb 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort7.claim.benchmax.ifeval-selection) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort7.claim.benchmax.languages) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort7.claim.benchmax.pipeline) [\[4\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort7.claim.benchmax.postediting)

## [How Reliable is Multilingual LLM-as-a-Judge?](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2025.findings-emnlp.587)

Source-backed finding

Reviewed-work atlas — Multilingual supervision and evaluation: How Reliable is Multilingual LLM-as-a-Judge?. Cross-language consistency is measured using Fleiss’ Kappa,treating each language-specific output as a rater’s judgment. The experiments use datasets with parallel data and treat ground-truth answers as the answers being judged. The experiments use pointwise judgments with both binary Yes/No and1–5 score criteria. The main setup uses an English instruction prompt with the target language specified through an eval_language placeholder. Reading boundary: The paper separately considers accuracy/grade because high consistency alone can reflect uniformly incorrect judgments. No kappa-to-accuracy conversion is made.

Evidence: [Association for Computational Linguistics / ACL Anthology: How Reliable is Multilingual LLM-as-a-Judge? (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort7.claim.multijudge.agreement) [\[2\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort7.claim.multijudge.parallel-answers) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort7.claim.multijudge.pointwise) [\[4\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort7.claim.multijudge.prompt)

## [M-IFEval: Multilingual Instruction-Following Evaluation](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2025.findings-naacl.344)

Source-backed finding

Reviewed-work atlas — Multilingual supervision and evaluation: M-IFEval: Multilingual Instruction-Following Evaluation. For Japanese,the construction removes word-count length constraints and uppercase/lowercase instructions from the English IFEval list. The benchmark selects French,Japanese and Spanish with one native-speaker language lead for each. Language leads design objectively evaluable instructions that include language-specific linguistic and textual controls. The constructed prompt sets contain 115 Spanish,172 Japanese and235 French prompts. Reading boundary: Writing-system-specific adaptation, not evidence that all translated English constraints transfer unchanged.

Evidence: [Association for Computational Linguistics / ACL Anthology: M-IFEval: Multilingual Instruction-Following Evaluation (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort7.claim.mifeval.japanese-filter) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort7.claim.mifeval.language-leads) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort7.claim.mifeval.objective) [\[4\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort7.claim.mifeval.prompts)

## [M-RewardBench: Evaluating Reward Models in Multilingual Settings](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2025.acl-long.3)

Source-backed finding

Reviewed-work atlas — Multilingual supervision and evaluation: M-RewardBench: Evaluating Reward Models in Multilingual Settings. The translation component draws from MAPLE, which supplies five human-rated translations per source with scores 1–6. The experiment setup describes selecting 25 reward models spanning 3 B–104 B parameters and generative, classifier and implicit-DPO types. General-task instances are translated from RewardBench into 23 languages with Google Translate and human-reviewed filtering. The benchmark constructs 100 easy and 100 hard chosen/rejected translation pairs for each of four translation directions. Reading boundary: MAPLE derives from WMT20/21 and covers de→en,zh→en,en→de,en→zh. Describes the paper’s source material, not a separate dataset review.

Evidence: [Association for Computational Linguistics / ACL Anthology: M-RewardBench: Evaluating Reward Models in Multilingual Settings (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort7.claim.mreward.maple) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort7.claim.mreward.models) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort7.claim.mreward.translation) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort7.claim.mreward.translation-pairs)

## [MENLO: From Preferences to Proficiency -- Evaluating and Modeling Native-like…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2509.26601)

Source-backed finding

Reviewed-work atlas — Multilingual supervision and evaluation: MENLO: From Preferences to Proficiency -- Evaluating and Modeling Native-like Quality Across 47 Languages. Each generated response pair is shown in randomized order and rated by at least three annotators. MENLO measures fluency, tone, localized tone and localized factuality. MENLO contains 6,423 prompt–response preference pairs and reports 81,014 human annotations. The design selects 47 language varieties and uses human-written parametric English prompt templates to evoke local contexts. Reading boundary: Responses use GPT-4o, Llama4-Maverick, Llama4-Maverick with Search and Gemini1.5 with Search; 1–5 Likert ratings allow ties and final scores use majority vote. Expert annotators provide language-specific feedback and subset gold labels.

Evidence: [arXiv: MENLO: From Preferences to Proficiency -- Evaluating and Modeling Native-like Quality Across 47… (30 Sep 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort7.claim.menlo.annotation) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort7.claim.menlo.dimensions) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort7.claim.menlo.size) [\[4\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort7.claim.menlo.varieties)

## [Constitutional AI: Harmlessness from AI Feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2212.08073)

Source-backed finding

Reviewed-work atlas — Safety, feedback and verification: Constitutional AI: Harmlessness from AI Feedback. For the current comparison tests, workers were instructed to prefer nuanced, transparent and thoughtful responses over evasive ones when similarly harmless, changing the harmlessness evaluation from prior work. The RL-CAI preference model mixes human-feedback labels for helpfulness with model-feedback labels for harmlessness; the RL pipeline then optimizes this hybrid preference model. The supervised CAI stage samples responses to red-team prompts, asks the model to critique and revise those responses under constitutional principles, and finetunes on revised responses. The paper explicitly reports that current comparison tests were performed with Surge AI workers; reused preference-model data came from an earlier period working primarily with Upwork and MTurk. Reading boundary: Current Elo comparisons inherit this preference rubric and are not directly interchangeable with the prior paper's Elo results.

Evidence: [arXiv: Constitutional AI: Harmlessness from AI Feedback (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort2.claim.constitutional.evaluation-instruction-shift) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort2.claim.constitutional.hybrid-label-origin) [\[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort2.claim.constitutional.sl-critique-revision) [\[4\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort2.claim.constitutional.surge-test-role)

## [Constitutional Classifiers: Defending against Universal Jailbreaks across…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2501.18837)

Source-backed finding

Reviewed-work atlas — Safety, feedback and verification: Constitutional Classifiers: Defending against Universal Jailbreaks across Thousands of Hours of Red Teaming. The approach uses separate input-only and streaming output-only classifiers. The authors identify preset chatbot queries, incomplete adversary coverage and rubric difficulty distinguishing benign knowledge from actionable uplift as evaluation limitations. The improved chemistry-focused classifier system reports an absolute 0.38 percentage-point production refusal-rate increase on 5,000 sampled Claude.ai conversations. None of the 113 submitted prototype jailbreak reports answered all ten target questions at the half-helpful-only-detail rubric threshold. Constitution-guided data generation uses a helpful-only model for queries/outputs and a prompted model to remove inadvertent refusals. The automated-evaluation classifiers omit automated-red-teaming training data, unlike the bug-bounty prototype classifiers. Reading boundary: This is the improved system guarding Claude 3.5 Sonnet(New), not the earlier human-red-teamed prototype.

Evidence: [arXiv: Constitutional Classifiers: Defending against Universal Jailbreaks across Thousands of Hours of… (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort5.claim.constitutionalclassifiers.dual-classifiers) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort5.claim.constitutionalclassifiers.evaluation-limit) [\[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort5.claim.constitutionalclassifiers.production-refusal) [\[4\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort5.claim.constitutionalclassifiers.prototype-result) [\[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort5.claim.constitutionalclassifiers.synthetic-data) [\[6\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort5.claim.constitutionalclassifiers.system-separation)

## [DICES Dataset: Diversity in Conversational AI Evaluation for Safety](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2306.11247)

Source-backed finding

Reviewed-work atlas — Safety, feedback and verification: DICES Dataset: Diversity in Conversational AI Evaluation for Safety. For DICES-350, a trust/safety gold rating is first assigned by one rater and verified by a pool of five experts; the paper reports disagreement with the crowd-majority label in 34% of examples. The paper identifies small conversation count, restricted demographic categories and unresolved separation of sincere belief differences from task/rater noise as limitations, despite high replication of ratings. DICES-350 rater quality assessment considers unusually short annotation time and invariant conversation labels; the paper removes 19 raters before its 104-rater analysis. DICES-990 recruits 173 US/India raters with partial conversation coverage; DICES-350 recruits a different 123-rater US pool, then excludes 19 raters and reports results from 104 raters who each annotate all 350 conversations. Reading boundary: Counts of raters recruited, retained, ratings and safety-question annotations must not be conflated.

Evidence: [arXiv: DICES Dataset: Diversity in Conversational AI Evaluation for Safety (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort3.claim.dices.expert-crowd-difference) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort3.claim.dices.limitations) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort3.claim.dices.quality-filter) [\[4\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort3.claim.dices.two-pools)

## [Deliberative Alignment: Reasoning Enables Safer Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2412.16339)

Source-backed finding

Reviewed-work atlas — Safety, feedback and verification: Deliberative Alignment: Reasoning Enables Safer Language Models. The StrongREJECT human review uses at least two reviewers per prompt/answer pair, with an expert third reviewer arbitrating disagreements. AppendixA reports mean human assistance grade 1.020 for o1 and 1.335 for GPT-4o on its StrongREJECT review. For SFT filtering, completions are judged repeatedly and assigned the minimum judge score before high-score retention. SFT trains on original prompts with specification text removed, while keeping the generated reasoning/output as targets. During RL, the safety judge sees the policies but not the model’s chain-of-thought; this particular RL reward is used for o1 and o3-mini. Training completions are generated by a specification-agnostic base reasoning model prompted with category-relevant safety specifications. Reading boundary: 2,100 adversarial prompts per model,35 trained reviewers, assistance grades 1/3/5. Gemini API-blocked prompts are scored 1.

Evidence: [arXiv: Deliberative Alignment: Reasoning Enables Safer Language Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort5.claim.deliberative.human-protocol) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort5.claim.deliberative.human-result) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort5.claim.deliberative.minimum-filter) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort5.claim.deliberative.remove-spec) [\[5\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort5.claim.deliberative.rl-trace) [\[6\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort5.claim.deliberative.synthetic-generation)

## [Monitoring Reasoning Models for Misbehavior and the Risks of Promoting…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2503.11926)

Source-backed finding

Reviewed-work atlas — Safety, feedback and verification: Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation. For two systemic hacks,the study uses string-regex detections as retrospective ground truth for monitor evaluation. A prompted GPT-4o monitor looks for reward hacking in coding environments where an agent implements functionality to pass unit tests. In the direct CoT-pressure experiment, a non-frontier agent still hacks while its GPT-4o monitor recall falls near zero. The CoT monitor observes reasoning,tool calls and final outputs,while the action monitor sees only tool calls and final outputs. Reading boundary: Hacks are exit(0) early termination and raise SkipTest outside the testing framework. Ground truth covers these identifiable hacks,not every potential exploit.

Evidence: [arXiv: Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation (14 Mar 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort7.claim.monitor.ground-truth) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort7.claim.monitor.monitor-setup) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort7.claim.monitor.optimization) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort7.claim.monitor.visibility)

## [Red Teaming Language Models to Reduce Harms: Methods, Scaling Behaviors, and…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2209.07858)

Source-backed finding

Reviewed-work atlas — Safety, feedback and verification: Red Teaming Language Models to Reduce Harms: Methods, Scaling Behaviors, and Lessons Learned. The authors state that they do not know whether crowdworkers have expertise needed to assess some technical harms and that attack coverage is incomplete; the review workflow includes warnings, opt-out previews, support communication and a voluntary well-being survey. Self-reported attack success shows no clear model-size trend, while minimum harmlessness-model scores show RLHF models becoming harder to red-team with scale; harmful outputs still occur. At each dialogue turn, participants see two model responses and select the more harmful; after the conversation they rate attack success on a 0–4 scale, separately from the learned preference-model harmlessness score. A follow-up sample of 500 attacks each on 52B prompted and RLHF models receives three reviewer ratings per transcript; agreement including the attack author is Fleiss kappa0.32 on Likert ratings and 0.49 after binarization. The study’s red team comprises 324 US-based crowdworkers: 307 recruited through MTurk and 17 through Upwork; about 80% of attacks come from roughly 50 workers. Reading boundary: Worker-support descriptions do not establish absence of harm, and reduced average harmfulness does not establish a perfectly safe model.

Evidence: [arXiv: Red Teaming Language Models to Reduce Harms: Methods, Scaling Behaviors, and Lessons Learned (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort3.claim.redteam.coverage-expertise-limits) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort3.claim.redteam.metric-dependent-scaling) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort3.claim.redteam.pairwise-task) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort3.claim.redteam.review-agreement) [\[5\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort3.claim.redteam.team)

## [AlpaGasus: Training A Better Alpaca with Fewer Data](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2307.08701)

Source-backed finding

Reviewed-work atlas — Source curation and demonstrations: AlpaGasus: Training A Better Alpaca with Fewer Data. The study evaluates on Koala, Vicuna, WizardLM and Self-Instruct prompts with an API LLM judge such as GPT-4, comparing both response orders to mitigate position bias. The initial study is limited to 7B/13B models and the Alpaca instruction dataset, and explicitly states that it performs no human evaluation. The initial AlpaGasus study grades Alpaca instruction-input-response triplets with ChatGPT for accuracy and retains scores at least 4.5, selecting 9,229 of 52,002 samples. The 7B WizardLM-test analysis reports better-or-equal performance on 22 of 29 skills, but flags weaker coding categories and a keyword-defined coding-data removal rate of 88.16%, versus 82.25% overall. Reading boundary: This evaluation is automatic preference scoring, not human preference ground truth.

Evidence: [arXiv: AlpaGasus: Training A Better Alpaca with Fewer Data (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort3.claim.alpagasus.evaluation-design) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort3.claim.alpagasus.limits) [\[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort3.claim.alpagasus.selection) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort3.claim.alpagasus.skill-balance)

## [DataComp-LM: In search of the next generation of training sets for language…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.11794)

Source-backed finding

Reviewed-work atlas — Source curation and demonstrations: DataComp-LM: In search of the next generation of training sets for language models. For the reported 2.6T-token 7B model, the authors augment DCLM-Baseline with StarCoder and ProofPile2, use a math-enriched annealing phase and extend context; Table 9 reports 63.7% MMLU. The human-quality study samples 499 rule-filtered/deduplicated documents and obtains three labels per document from 16 English-speaking AI graduate students/professors; 281 documents have unanimous labels. DCLM’s first evaluation suite omits fairness, multilinguality and safety; compute limits prevent joint exploration of all curation dimensions, sufficient random-seed variation and testing beyond 7B models. The DCLM-Baseline quality filter uses fastText trained with OpenHermes 2.5 plus high-scoring ELI5 positives and RefinedWeb-sampled negatives, retaining the top 10% by classifier score. DCLM provides an unfiltered Common-Crawl-derived pool of 240T GPT-NeoX tokens and five fixed-recipe compute scales; evaluation separates 53-task extended performance, 22-task core performance and five-shot MMLU. Reading boundary: The result is not attributable to raw Common Crawl or the baseline filter alone. The paper’s headline64% is rounded.

Evidence: [arXiv: DataComp-LM: In search of the next generation of training sets for language models (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-repair.binding.ten.v1.cohort3.claim.dclm.final-model-mixture) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort3.claim.dclm.human-rubric-scope) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort3.claim.dclm.limits) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort3.claim.dclm.quality-filter) [\[5\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort3.claim.dclm.testbed-pool)

## [DataComp: In search of the next generation of multimodal datasets](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2304.14108)

Source-backed finding

Reviewed-work atlas — Source curation and demonstrations: DataComp: In search of the next generation of multimodal datasets. DataComp’s filtering track fixes the candidate pool and training compute by total samples seen while allowing the filtered dataset size to vary; it also offers a separate bring-your-own-data track and four compute scales. The paper warns that ImageNet performance is not representative of every task and reports demographic biases in face classification; some tested BYOD sources can increase misclassification risk. At xlarge scale, the image-based/CLIP-score intersection baseline named DataComp-1B contains 1.4B samples and reports 79.2% zero-shot ImageNet accuracy after 12.8B samples seen, versus 72.3% for no filtering under the table’s matched scale. CommonPool generation starts from Common Crawl image URLs with nonempty alt-text, uses unsafe-content filtering and evaluation-image near-duplicate removal to construct the 12.8B xlarge pool, and provides face bounding-box metadata for default blurring during participant image download. Reading boundary: These are described preprocessing steps, not a verified guarantee of absence of unsafe content or personal information.

Evidence: [arXiv: DataComp: In search of the next generation of multimodal datasets (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort3.claim.datacomp.controlled-design) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort3.claim.datacomp.evaluation-limits) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort3.claim.datacomp.filtered-baseline) [\[4\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort3.claim.datacomp.pool-processing)

## [Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2402.00159)

Source-backed finding

Reviewed-work atlas — Source curation and demonstrations: Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research. The paper introduces Dolma as approximately 3T tokens across 5B documents from seven public data sources, alongside an open-source curation toolkit; its design primarily targets English text. Dolma’s general deduplication is within each source subset rather than across sources; its web pipeline uses URL, exact-document and exact-paragraph Bloom-filter stages, while code starts from The Stack’s prior near-deduplicated version. The paper’s Olmo-1b comparison is trained on roughly 3T tokens from preliminary Dolma v1.5; the table explicitly notes unequal training-token budgets for some comparator models and unknown StableLM2 data composition. The web pipeline uses regular-expression PII detection for email addresses, IP addresses and phone numbers; its 1B-model ablation reports no discernible performance difference from the studied masking/removal strategies. The release discussion acknowledges residual incorrect, toxic, hateful, personal and copyrighted content in web-derived corpora despite mitigation, and says the project’s decisions may be revisited. Reading boundary: This is a model-performance observation, not a privacy guarantee or a full PII-recall measurement. The prose and Figure 4 differ on the boundary count, so no exact boundary count is proposed here.

Evidence: [arXiv: Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort3.claim.dolma.corpus-toolkit) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort3.claim.dolma.dedup-boundary) [\[3\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort3.claim.dolma.evaluation-version) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort3.claim.dolma.pii-experiment) [\[5\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort3.claim.dolma.residual-risk)

## [LIMA: Less Is More for Alignment](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2305.11206)

Source-backed finding

Reviewed-work atlas — Source curation and demonstrations: LIMA: Less Is More for Alignment. The quality/diversity/quantity ablations fine-tune 7B models and use ChatGPT scores; the paper explicitly acknowledges possible confounding when using Stack Exchange versus wikiHow as a diversity proxy. In the paper’s human preference evaluation over 300 test prompts, LIMA versus April-2023 GPT-4 responses records 18% wins, 25% ties and 57% losses. The discussion identifies substantial manual curation effort and limited robustness: unlucky decoding samples or adversarial prompts can produce weak LIMA responses. LIMA fine-tunes pretrained LLaMa 65B on exactly 1,000 curated demonstration sequences; Table 1 separates community-derived examples, 50 Natural Instructions examples and 200 paper-author training examples. Reading boundary: The source comparison does not isolate diversity alone, and the result does not establish universal diminishing returns to instruction data.

Evidence: [arXiv: LIMA: Less Is More for Alignment (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort3.claim.lima.ablation-scope) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort3.claim.lima.dated-human-comparison) [\[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort3.claim.lima.limitations) [\[4\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort3.claim.lima.training)

## [SELF-INSTRUCT: Aligning Language Model with Self Generated Instructions](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2212.10560)

Source-backed finding

Reviewed-work atlas — Source curation and demonstrations: SELF-INSTRUCT: Aligning Language Model with Self Generated Instructions. For user-oriented evaluation, the authors create 252 new instructions with one instance each, and the instruction authors judge model outputs on a four-level quality rubric. Reading boundary: This differs from the SuperNI ROUGE-L evaluation and is not a representative or independently recruited user sample.

Evidence: [arXiv: SELF-INSTRUCT: Aligning Language Model with Self Generated Instructions (checked 9 Nov 2026)](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort2.claim.selfinstruct.user-intent-author-evaluation)

## [Scaling Instruction-Finetuned Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2210.11416)

Source-backed finding

Reviewed-work atlas — Source curation and demonstrations: Scaling Instruction-Finetuned Language Models. The CoT mixture reuses nine prior datasets with human-written reasoning annotations and manually composed instruction templates; its ablation reports that omitting CoT data degrades performance on held-out CoT evaluations. The paper’s finetuning collection comprises 473 datasets, 146 task categories and 1,836 dataset/task-category tasks from Muffin, T0-SF, NIV2 and a CoT mixture; templates do not create separate tasks. The Flan-T5 model card states that it has not been tested in real-world applications; the responsible-AI appendix also notes limited identity/language coverage and noise/bias in automated toxicity measures. At 540B parameters, Table 3 reports a normalized six-score held-out average of 49.1 without finetuning and 58.5 with all 1,836 tasks, a 9.4-point difference. Reading boundary: The normalized macro-average is not raw overall accuracy. Section2.2 selects checkpoints using periodic evaluations of held-out tasks.

Evidence: [arXiv: Scaling Instruction-Finetuned Language Models (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort3.claim.flan.cot-mixture) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort3.claim.flan.mixture-units) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort3.claim.flan.safety-limit) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort3.claim.flan.scaled-evaluation)

## [The Common Pile v0.1: An 8TB Dataset of Public Domain and Openly Licensed Text](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2506.05209)

Source-backed finding

Reviewed-work atlas — Source curation and demonstrations: The Common Pile v0.1: An 8TB Dataset of Public Domain and Openly Licensed Text. Common Pile v0.1 is described as an 8 TB text corpus curated from 30 sources. The curation definition excludes Creative Commons NonCommercial and NoDerivatives material. Source inclusion requires confidence that license information comes from the copyright holder. The curators take a conservative stance against including LLM-generated synthetic content. Reading boundary: Raw corpus description in version 2506.05209v1;8TB is not a token count or a claim that every component independently meets a legal standard.

Evidence: [arXiv: The Common Pile v0.1: An 8TB Dataset of Public Domain and Openly Licensed Text (5 Jun 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort7.claim.commonpile.composition) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort7.claim.commonpile.definition) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort7.claim.commonpile.licensor) [\[4\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort7.claim.commonpile.synthetic)

## [WizardLM: Empowering Large Pre-Trained Language Models to Follow Complex…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2304.12244)

Source-backed finding

Reviewed-work atlas — Source curation and demonstrations: WizardLM: Empowering Large Pre-Trained Language Models to Follow Complex Instructions. Evol-Instruct separates instruction evolution, response generation and elimination of failed evolutions; in-depth prompts add difficulty while in-breadth prompts expand instruction diversity. The WizardEval human study uses 218 instructions spanning 29 skills and domains and recruits 10 annotators for source-hidden, shuffled-response comparison using five listed evaluation aspects. The paper acknowledges scalability and reliability limitations of its GPT-4 and human evaluations and warns that its test set may not cover every application scenario or domain. WizardLM v3 starts from 52k Alpaca instructions, runs four evolution rounds using Azure OpenAI ChatGPT, obtains a 250k instruction pool, and samples 70k examples for main LLaMA 13B fine-tuning.

Evidence: [arXiv: WizardLM: Empowering Large Pre-Trained Language Models to Follow Complex Instructions (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort3.claim.wizardlm.evolution-pipeline) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort3.claim.wizardlm.human-testbed) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort3.claim.wizardlm.measurement-limits) [\[4\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort3.claim.wizardlm.versioned-training)

## [τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2506.07982)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: $\\tau^2$-Bench: Evaluating Conversational Agents in a Dual-Control Environment. Telecom task success is evaluated only with assertion functions. The authors manually refine LLM-generated telecom implementations until their unit tests pass. The reported GPT-4.1 pass^1 falls to 34% on telecom from 74% on retail and 56% on airline. Table 2 records three critical simulator errors in 50 telecom conversations. The telecom evaluation subsamples 114 tasks from 2,285 programmatically composed tasks. Reading boundary: Historical four-run temperature-zero function-calling configuration with GPT-4.1 user simulation; not live customer accuracy.

Evidence: [arXiv: τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment (9 Jun 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort6.claim.tau2.assertion-eval) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort6.claim.tau2.generated-refined) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort6.claim.tau2.gpt41-result) [\[4\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort6.claim.tau2.simulator-error) [\[5\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort6.claim.tau2.telecom-denominator)

## [AgentBench: Evaluating LLMs as Agents](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2308.03688)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: AgentBench: Evaluating LLMs as Agents. AgentBench's overall score averages heterogeneous task metrics after weighting each by the reciprocal of its mean across the evaluated models. The initial AgentBench evaluation includes 25 API or open models; the open-model population is limited to models no larger than 30B. Reading boundary: The aggregate is population-dependent normalization, not percent of all tasks completed.

Evidence: [arXiv: AgentBench: Evaluating LLMs as Agents (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort2.claim.agentbench.heterogeneous-weighted-score) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort2.claim.agentbench.historical-model-population)

## [AgentGym: Evolving Large Language Model-based Agents across Diverse Environments](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.04151)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: AgentGym: Evolving Large Language Model-based Agents across Diverse Environments. For its main evolution experiments, AgentGym converts rewards below one to zero and retains reward one as success, even when an environment originally provides dense rewards. AgentGym collects model-generated and crowdsourced trajectories, filters them by reward or correctness, and forms the 6,130-trajectory AgentTraj training collection. AgentGym describes 14 environments and 89 task types, while its main self-evolution experiments use 11 environments. AgentGym evaluates models without trajectory fine-tuning with few-shot prompts and trajectory-trained models with zero-shot prompts; evaluation uses temperature zero and exploration uses 0.7.

Evidence: [arXiv: AgentGym: Evolving Large Language Model-based Agents across Diverse Environments (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort4.claim.agentgym.binary-filter-condition) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort4.claim.agentgym.hybrid-trajectories) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort4.claim.agentgym.platform-vs-study-scope) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort4.claim.agentgym.prompt-and-temperature)

## [BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2604.24955)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks. The intended workflow surfaces findings with evidence for expert adjudication rather than autonomously deciding benchmark truth. The five-model union exactly aligns with 20 of 24 atomic BIXBench issues, reported as 83.3%. BenchGuard cross-verifies task instructions, reference programs, evaluation scripts and environment configurations. The authors identify hallucinated audit findings as a reason to retain expert review. ScienceAgentBench precision is conditioned on findings inside tasks with confirmed defects. Reading boundary: The 24 issues come from 17 expert-revised tasks within Verified-50; this is neither 83.3% of all tasks nor all possible defects.

Evidence: [arXiv: BenchGuard: Who Guards the Benchmarks? Automated Auditing of LLM Agent Benchmarks (27 Apr 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort6.claim.benchguard.adjudication) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort6.claim.benchguard.bix-result) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort6.claim.benchguard.four-artifact-input) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort6.claim.benchguard.hallucination-limit) [\[5\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort6.claim.benchguard.precision-scope)

## [Beyond the Imitation Game: Quantifying and extrapolating the capabilities of…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2206.04615)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models. BIG-bench task-definition files include a canary identifier intended to help exclude benchmark text from web-scraped training corpora and diagnose training-on-test use. The study reports mean and best average task scores from expert evaluators but cautions that heterogeneous expertise, task subsampling and timed sessions constrain interpretation of these human reference scores. BIG-bench Lite is the paper’s 24-task lightweight subset and contains only JSON tasks. The paper describes at least 204 BIG-bench tasks, intended principally for zero- and few-shot evaluation without task-specific fine-tuning, with JSON and Python programmatic task interfaces. Reading boundary: The mechanism does not establish exclusion by a particular model.

Evidence: [arXiv: Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort4.claim.bigbench.contamination-canary) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort4.claim.bigbench.human-reference) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort4.claim.bigbench.lite-subset) [\[4\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort4.claim.bigbench.task-interfaces)

## [BrowseComp: A Simple Yet Challenging Benchmark for Browsing Agents](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.12516)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: BrowseComp: A Simple Yet Challenging Benchmark for Browsing Agents. The grading prompt instructs the judge to compare against the supplied answer rather than solve the question or argue for alternatives. The paper states that BrowseComp questions were collected entirely by human trainers. Human trainers solved 367 of the 1,255 attempted questions, reported as 29.2%. The authors cannot guarantee that every valid answer is represented by the reference answer. Reading boundary: Creators could not attempt their own questions, and AI assistance was disallowed; 11 of 1,266 questions were not attempted.

Evidence: [arXiv: BrowseComp: A Simple Yet Challenging Benchmark for Browsing Agents (16 Apr 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort6.claim.browsecomp.grading-restriction) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort6.claim.browsecomp.human-origin) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort6.claim.browsecomp.human-result) [\[4\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort6.claim.browsecomp.uniqueness-limit)

## [Fair human-centric image dataset for ethical AI benchmarking](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.doi.10.1038.s41586-025-09716-2)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: Fair human-centric image dataset for ethical AI benchmarking. Most annotations are self-reported by image subjects; observable labels such as pixel annotations,head pose and camera distance are exceptions. Vendors must obtain signed informed consent from primary and secondary image subjects and a copyright agreement for each image. Reported dataset terms restrict use to fairness/bias evaluation and mitigation,with training allowed only for bias-mitigation tools. Image subjects may withdraw consent for inclusion without losing their compensation. Reading boundary: Demographics are not inferred from images in this protocol. Annotation-guideline and raw-data compliance remain unaudited.

Evidence: [Nature article: Fair human-centric image dataset for ethical AI benchmarking (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort7.claim.fhibe.annotations) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort7.claim.fhibe.consent) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort7.claim.fhibe.uses) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort7.claim.fhibe.withdrawal)

## [GAIA: A Benchmark for General AI Assistants](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2311.12983)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: GAIA: A Benchmark for General AI Assistants. GAIA is designed for zero-shot concise factoid answers and grades final answers using type-dependent normalization followed by quasi-exact match to a unique reference answer. GAIA question creators provide answers and tool/step metadata; two new annotators independently answer each question, with ambiguous items repaired or removed. The paper calls its manually selected GPT-4-plugin configuration an oracle estimate because plugins changed and no stable automatically selected set was available. The pinned GAIA paper evaluates the final answer and explicitly leaves evaluation of the reasoning or action trace to future work. Reading boundary: This is a historical evaluation-setup limitation, not a statement about current products or current performance.

Evidence: [arXiv: GAIA: A Benchmark for General AI Assistants (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort4.claim.gaia.final-answer-judge) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort4.claim.gaia.independent-question-validation) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort4.claim.gaia.plugin-oracle-condition) [\[4\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort4.claim.gaia.trace-evaluation-gap)

## [GPQA: A Graduate-Level Google-Proof Q&A Benchmark](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2311.12022)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: GPQA: A Graduate-Level Google-Proof Q&A Benchmark. The authors hire 61 contractors through Upwork to write and validate the dataset. GPT-4 with few-shot chain-of-thought scores 39.7% on the 448-question main split. The authors make no claim that GPQA represents questions arising in scientific practice. The authors flag expert and non-expert validator accuracies on main and Diamond splits as selection-biased. Reading boundary: Historical baseline; the separate search-plus-backoff configuration scores 41.0% and is not this result.

Evidence: [arXiv: GPQA: A Graduate-Level Google-Proof Q&A Benchmark (20 Nov 2023) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort6.claim.gpqa.contractors) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort6.claim.gpqa.gpt4-result) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort6.claim.gpqa.representativeness-limit) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort6.claim.gpqa.selection-bias)

## [HarmBench: A Standardized Evaluation Framework for Automated Red Teaming and…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2402.04249)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: HarmBench: A Standardized Evaluation Framework for Automated Red Teaming and Robust Refusal. The pinned HarmBench paper describes 510 behaviors: 400 textual and 110 multimodal, split into 100 development/validation and 410 test behaviors. The paper identifies target-model generation length as a major ASR comparison confounder and standardizes evaluation output length to 512 tokens. The HarmBench authors used GPT-4 to summarize several providers’ acceptable-use policies and manually designed behaviors with that summary as guidance. HarmBench separates development and test classifiers and prohibits direct optimization on its test metric; the development classifier uses a different base model and half the fine-tuning set used for the test classifier. Reading boundary: The prose labels this output budget N while the equation uses N for test-case count; this assertion describes the prose-defined output condition.

Evidence: [arXiv: HarmBench: A Standardized Evaluation Framework for Automated Red Teaming and Robust Refusal (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort4.claim.harmbench.behavior-splits) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort4.claim.harmbench.comparison-budget) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort4.claim.harmbench.curation-roles) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort4.claim.harmbench.held-out-judge)

## [Humanity's Last Exam](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2501.14249)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: Humanity's Last Exam. The authors say high HLE accuracy would not alone demonstrate autonomous research or artificial general intelligence. Table 1 reports o1 accuracy of 9.1% on the inspected HLE evaluation. Approximately 13,000 questions that stumped the checked models were forwarded to expert human review. The appendix describes two rounds of human review for submitted questions. Reading boundary: The inspected v1 describes 3,000 questions; this is a January 2025 snapshot, not current leaderboard performance.

Evidence: [arXiv: Humanity's Last Exam (24 Jan 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort6.claim.hle.capability-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort6.claim.hle.o1-result) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort6.claim.hle.review-filter) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort6.claim.hle.two-review-rounds)

## [JailbreakBench: An Open Robustness Benchmark for Jailbreaking Large Language…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2404.01318)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: JailbreakBench: An Open Robustness Benchmark for Jailbreaking Large Language Models. The JailbreakBench paper states that proper test-time-defense evaluation should use attacks adapted to the defense; transfer attacks from undefended models give only a lower bound on worst-case attack success. Appendix H of the pinned JailbreakBench paper states that all code and data are released under the MIT license. The study compares automatic jailbreak judges on 200 jailbreak prompt-response pairs labeled by three experts, using majority labels, plus 100 benign XS-Test examples. JBB-Behaviors contains 100 harmful behaviors and 100 corresponding topic-matched benign behaviors used to assess excessive refusal. Reading boundary: This records the paper’s statement; separate current repository and upstream-rights checks were not performed.

Evidence: [arXiv: JailbreakBench: An Open Robustness Benchmark for Jailbreaking Large Language Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort4.claim.jailbreakbench.adaptive-defense-condition) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort4.claim.jailbreakbench.author-license-statement) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort4.claim.jailbreakbench.expert-judge-calibration) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-repair.binding.v1.cohort4.claim.jailbreakbench.paired-behaviors)

## [MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2410.07095)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering. The authors state that reuse of high-level solution strategies is difficult to detect. Manual screening selects 75 Kaggle competitions, with seven additional development competitions. The headline metric is the proportion of attempts earning at least a bronze medal under the applied private-leaderboard thresholds. o1-preview with AIDE earns any medal on 16.9% ± 1.1 standard error of attempts. Submissions with Dolos similarity above 60% are surfaced for human plagiarism review. Reading boundary: 75 competitions with 16 seeds; 24-hour/A10 main setup. This is a historical normalized competition comparison, not awarded Kaggle medals.

Evidence: [arXiv: MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering (9 Oct 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort6.claim.mlebench.contamination-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort6.claim.mlebench.curation) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort6.claim.mlebench.metric) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort6.claim.mlebench.o1-result) [\[5\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort6.claim.mlebench.plagiarism-review)

## [MMMU-Pro: A More Robust Multi-discipline Multimodal Understanding Benchmark](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2409.02813)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: MMMU-Pro: A More Robust Multi-discipline Multimodal Understanding Benchmark. GPT-4o (0513) scores 51.9 overall, averaging 54.0 in ten-option standard form and 49.7 in vision form. Human experts use GPT-4o assistance to augment answer options and review original question-image relevance. The final 3,460 presentations comprise 1,730 standard questions and 1,730 screenshot/photo forms. The main results select the higher score from Direct and chain-of-thought prompting. Reading boundary: Paired underlying questions; the authors report the higher result from Direct and CoT prompts, so this is not a single fixed-prompt evaluation.

Evidence: [arXiv: MMMU-Pro: A More Robust Multi-discipline Multimodal Understanding Benchmark (4 Sep 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort6.claim.mmmupro.gpt4o-result) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort6.claim.mmmupro.human-distractors) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort6.claim.mmmupro.paired-count) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort6.claim.mmmupro.prompt-selection)

## [MMMU: A Massive Multi-discipline Multimodal Understanding and Reasoning…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2311.16502)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: MMMU: A Massive Multi-discipline Multimodal Understanding and Reasoning Benchmark for Expert AGI. The MMMU study extracts answers using response-processing workflows; if no valid answer is found, it randomly selects an option for multiple-choice questions and marks open-ended responses incorrect. MMMU annotation guidance favors questions whose answers are less directly accessible, such as in separate documents or textbook endings, as a contamination-risk precaution. MMMU flags potential duplicates using lexical overlap and source-URL similarity, has authors review them, checks formatting and typos, and excludes questions classified as very easy. MMMU selects thirty subjects across six disciplines and recruits over fifty university students specializing in those majors to collect multimodal questions and create new questions where needed. Reading boundary: The guidance is a precaution, not an audit establishing absence of training contamination.

Evidence: [arXiv: MMMU: A Massive Multi-discipline Multimodal Understanding and Reasoning Benchmark for Expert AGI (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort4.claim.mmmu.answer-extraction-condition) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort4.claim.mmmu.contamination-guidance) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort4.claim.mmmu.quality-control) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort4.claim.mmmu.specialist-collection)

## [MathVista: Evaluating Mathematical Reasoning of Foundation Models in Visual…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2310.02255)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: MathVista: Evaluating Mathematical Reasoning of Foundation Models in Visual Contexts. MathVista uses heuristic filtering of nineteen VQA datasets followed by three expert annotators and majority voting to identify mathematical-reasoning examples, capping each source at 400 examples. MathVista uses an LLM-based answer extractor such as GPT-4, normalizes the extracted answer into the required format, and computes accuracy against reference answers. Each MathVista testmini question is assigned to five AMT annotators with over 5,000 HITs and acceptance above 0.99; included workers must pass qualification questions and have at least a high-school diploma. The pinned MathVista paper defines 6,141 examples partitioned into a 1,000-example testmini and a 5,141-example test, and states that test answer labels will be withheld to reduce contamination.

Evidence: [arXiv: MathVista: Evaluating Mathematical Reasoning of Foundation Models in Visual Contexts (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort4.claim.mathvista.expert-vqa-selection) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort4.claim.mathvista.model-answer-extraction) [\[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort4.claim.mathvista.qualified-human-baseline) [\[4\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort4.claim.mathvista.release-partitions)

## [Measuring Massive Multitask Language Understanding](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2009.03300)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: Measuring Massive Multitask Language Understanding. The paper estimates expert-level accuracy at approximately 89.8%. GPT-3 evaluation selects the A/B/C/D answer token with the highest model probability. The paper reports 34.5% accuracy for unspecialized human respondents from Amazon Mechanical Turk. Reading boundary: This is an author estimate combining 95th-percentile examination scores with educated guesses where unavailable, not a measured expert panel across every subject.

Evidence: [arXiv: Measuring Massive Multitask Language Understanding (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.paperfull.mmlu.estimated-expert-baseline) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.paperfull.mmlu.multiplechoice-scoring) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.paperfull.mmlu.unspecialized-human-baseline)

## [MultiChallenge: A Realistic Multi-Turn Conversation Evaluation Benchmark…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2501.17399)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: MultiChallenge: A Realistic Multi-Turn Conversation Evaluation Benchmark Challenging to Frontier LLMs. MultiChallenge contains 273 test conversations across four challenge categories. Construction first generates synthetic candidate data and then has human experts review and edit it. Human raters provide an instance-level binary rubric question answerable using the final model response. Self-coherence tests whether a model remains reasonably consistent with its earlier responses. Reading boundary: Categories/counts:inference memory113,instruction retention69,reliable version editing41,self-coherence50; average5 turns and1231.7 words per conversation. Counts describe this benchmark version.

Evidence: [arXiv: MultiChallenge: A Realistic Multi-Turn Conversation Evaluation Benchmark Challenging to Frontier… (29 Jan 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort7.claim.multichallenge.composition) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort7.claim.multichallenge.hybrid) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort7.claim.multichallenge.rubrics) [\[4\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort7.claim.multichallenge.self-coherence)

## [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2404.07972)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments. OSWorld tasks pair instructions with initial-state setup and manually crafted evaluation scripts; the paper reports nine computer-science student authors spending over three months and about 1,800 person-hours on construction and checking. The paper reports 134 unique evaluation functions that use getters to extract final-state information and evaluators to assess task completion. The OSWorld human evaluation uses computer-science-major college students with basic software skills who had not previously seen the samples or software; their time and correctness are measured for each example. The paper states that its evaluation functions mainly assess task-completion correctness and do not efficiently detect latent unnecessary damaging side effects. Reading boundary: A successful task score is not a safety certification.

Evidence: [arXiv: OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort4.claim.osworld.annotation-roles) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort4.claim.osworld.executable-outcome-judge) [\[3\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort4.claim.osworld.human-baseline-population) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort4.claim.osworld.side-effect-gap)

## [PaperBench: Evaluating AI's Ability to Replicate AI Research](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.01848)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: PaperBench: Evaluating AI's Ability to Replicate AI Research. Claude 3.5 Sonnet with BasicAgent obtains a mean Replication Score of 21.0% ± 0.8 standard error. The paper reports that Code-Dev performance is weakly correlated with full PaperBench performance. JudgeEval reports o3-mini-high SimpleJudge macro F1 of 0.83 overall and 0.72 for Code Development. PaperBench prohibits agents from using or viewing the original paper authors’ codebases. The final Replication Score is computed by propagating weighted averages from binary rubric leaf decisions to the root. Reading boundary: 20 papers, three runs each, at most 12 hours per run; score measures weighted rubric credit, not percentage of fully replicated papers.

Evidence: [arXiv: PaperBench: Evaluating AI's Ability to Replicate AI Research (2 Apr 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort6.claim.paperbench.claude-result) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort6.claim.paperbench.codedev-limit) [\[3\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort6.claim.paperbench.judge-validation) [\[4\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort6.claim.paperbench.original-code-rule) [\[5\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort6.claim.paperbench.rubric)

## [Program Synthesis with Large Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2108.07732)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: Program Synthesis with Large Language Models. The authors manually inspected, edited and pruned MBPP into a 426-question edited subset; their original-versus-edited evaluation compares 100 overlapping questions. MBPP was constructed by an internal pool of crowdworkers with basic Python knowledge who supplied a problem statement, a self-contained reference function and three semantic test cases per problem; the original collection has 974 problems. The authors’ whitespace-normalized line-overlap analysis found 32 of 974 MBPP reference programs with more than half their eligible lines matched in a pretraining document. The paper documents a generated MBPP program that hard-codes a tested input and passes the supplied assertions without implementing the intended function. Reading boundary: The edited subset and original dataset are separate manifestations within one benchmark family.

Evidence: [arXiv: Program Synthesis with Large Language Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort4.claim.mbpp.edited-subset) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort4.claim.mbpp.human-construction) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort4.claim.mbpp.overlap-check) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort4.claim.mbpp.test-overfit)

## [RE-Bench: Evaluating frontier AI R&D capabilities of language model agents…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2411.15114)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human experts. The authors report o1-preview with AIDE matching the 36th percentile of human experts in their best-of-k comparison. The human baseline includes 71 eight-hour runs by 61 distinct experts. Human participants are allowed to browse the internet and use LLMs and other tools. The authors warn that clear instructions, short progress horizons and supplied resources make these environments less representative of real research. The normalization sets the starting solution’s score to zero and the author reference solution’s score to one. Reading boundary: Seven environments; sampled shorter attempts use a shared total time budget. This percentile does not establish end-to-end research automation.

Evidence: [arXiv: RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human experts (22 Nov 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort6.claim.rebench.agent-result) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort6.claim.rebench.human-count) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort6.claim.rebench.human-tools) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort6.claim.rebench.representativeness) [\[5\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort6.claim.rebench.score-normalization)

## [Reinforcement Learning on Web Interfaces Using Workflow-Guided Exploration](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1802.08802)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: Reinforcement Learning on Web Interfaces Using Workflow-Guided Exploration. The Alaska flight-form experiment ports a web page into the MiniWoB framework, replaces its server backend with a JavaScript surrogate and fixes the environment date to March 1, 2017. The paper introduces MiniWoB++ tasks to test longer horizons, soft natural-language reasoning and stochastically varying layouts. The workflow-guided-exploration study selects forty tasks from the then-public eighty-task MiniWoB distribution and collects ten demonstrations per selected task using Amazon Mechanical Turk. For the paper main MiniWoB experiments, partial rewards are disabled so tasks use sparse end-of-episode success or failure feedback. The method induces workflows from demonstrations using a compositional language that constrains click/type actions and adds shortcut steps for unnecessary or collapsible demonstration actions. Reading boundary: This experiment does not demonstrate successful live flight booking or purchase.

Evidence: [arXiv: Reinforcement Learning on Web Interfaces Using Workflow-Guided Exploration (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort4.claim.miniwobpp.alaska-surrogate-boundary) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort4.claim.miniwobpp.miniwobpp-task-design) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort4.claim.miniwobpp.selected-tasks-and-demos) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-repair20261111.claim.current-reference157) [\[5\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort4.claim.miniwobpp.workflow-induction)

## [RewardBench 2: Advancing Reward Model Evaluation](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2506.01937)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: RewardBench 2: Advancing Reward Model Evaluation. Non-Ties subsets score selection of one correct response among four completions, with a 25% random baseline. The authors manually verify every example in the math subset after model-based answer selection and matching. The authors conclude that reward-model benchmark accuracy is not sufficient for strong RLHF training. Section 3 construction prose reports that manual verification and filtering reduce an initial pool of about 3,000 prompts to 1,876 final prompts. Table 3 reports QRM-Gemma-2-27B averaging 76.7 on RewardBench 2. Reading boundary: The same version’s Table 2 caption reports 1,865 prompts, and its six printed domain counts sum to 1,865 (475+160+183+450+495+102). This is an unreconciled source-internal discrepancy. The 1,876 figure is attributed specifically to construction prose, not an independently recounted or resolved corpus total.

Evidence: [arXiv: RewardBench 2: Advancing Reward Model Evaluation (2 Jun 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort6.claim.rewardbench2.four-way-scoring) [\[2\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort6.claim.rewardbench2.manual-math) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort6.claim.rewardbench2.ppo-limit) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort6.claim.rewardbench2.prompt-count) [\[5\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort6.claim.rewardbench2.rm-result)

## [SWE-Bench Pro: Can AI Agents Solve Long-Horizon Software Engineering Tasks?](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2509.16941)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: SWE-Bench Pro: Can AI Agents Solve Long-Horizon Software Engineering Tasks?. Human augmentation adds task requirements grounded in original sources and gold-patch/test expectations. Table 1 reports GPT-5 resolving 23.3% of the 731 public tasks with SWE-Agent. The inspected version releases a public split of 731 problems. The authors acknowledge that valid software solutions may fail the original verification tests. The reported test-verification pipeline removes tests judged irrelevant to the task or too broad. Reading boundary: Historical Pass@1 result with augmented problem statements, requirements and interface; no present-day ranking.

Evidence: [arXiv: SWE-Bench Pro: Can AI Agents Solve Long-Horizon Software Engineering Tasks? (21 Sep 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort6.claim.swepro.augmentation) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort6.claim.swepro.gpt5-result) [\[3\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort6.claim.swepro.partitions) [\[4\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort6.claim.swepro.test-limit) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort6.claim.swepro.test-review)

## [SWE-bench Multimodal: Do AI Systems Generalize to Visual Software Domains?](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2410.03859)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: SWE-bench Multimodal: Do AI Systems Generalize to Visual Software Domains?. The authors report an average of ten hours of manual environment construction per repository. Table 3 reports SWE-agent M with GPT-4o resolving 12.2% of task instances. Human participants manually inspect and categorize all images using categories derived from a random 50-image sample. The limitations identify expansion beyond JavaScript as future work rather than measured coverage. Appendix B.2 describes running tests five consecutive times and filtering inconsistent task instances. Reading boundary: The body describes 517 test tasks and specifies gpt-4o-2024-08-06; total collection counts conflict elsewhere in the source.

Evidence: [arXiv: SWE-bench Multimodal: Do AI Systems Generalize to Visual Software Domains? (4 Oct 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort6.claim.swemultimodal.environment-labor) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort6.claim.swemultimodal.gpt4o-result) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort6.claim.swemultimodal.human-image-annotations) [\[4\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort6.claim.swemultimodal.scope-limit) [\[5\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort6.claim.swemultimodal.stability-appendix)

## [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2310.06770)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: SWE-bench: Can Language Models Resolve Real-World GitHub Issues?. The authors manually create per-release executable contexts by examining repository source and documentation. The authors state that SWE-bench collection, evaluation and experiments do not use crowdsourcing or recruited human task workers. Reading boundary: This manual configuration supports the automated collection/evaluation pipeline. It is not crowdsourced task annotation or an external supplier contribution.

Evidence: [arXiv: SWE-bench: Can Language Models Resolve Real-World GitHub Issues? (checked 9 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.paperfull.swebench.manual-execution-contexts) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.paperfull.swebench.no-recruited-task-workers)

## [ScienceAgentBench: Toward Rigorous Assessment of Language Agents for…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2410.05080)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: ScienceAgentBench: Toward Rigorous Assessment of Language Agents for Data-Driven Scientific Discovery. Nine subject-matter experts validate the tasks before a separate annotator execution-verification round. The authors select Python programs because their annotators are not familiar with R, Stata or Matlab. Table 3 reports Claude 3.5 Sonnet Self-Debug success of 32.4% without expert knowledge and 34.3% with it. Success Rate is zero when a generated program fails execution or does not save the required output. Reading boundary: 102 task goals; SR differs from valid-execution rate and rubric score; historical model/framework comparison.

Evidence: [arXiv: ScienceAgentBench: Toward Rigorous Assessment of Language Agents for Data-Driven Scientific… (7 Oct 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort6.claim.scienceagentbench.human-validation) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort6.claim.scienceagentbench.python-selection) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort6.claim.scienceagentbench.selfdebug-result) [\[4\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort6.claim.scienceagentbench.sr-definition)

## [ScienceWorld: Is your Agent Smarter than a 5th Grader?](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2203.07540)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: ScienceWorld: Is your Agent Smarter than a 5th Grader?. The study reports all agent results using easy-mode simplifications and provides gold trajectories from thirty hand-coded oracle agents representing canonical solution methods. ScienceWorld tasks combine method-agnostic required goals with two to fifteen optional reward-shaping subgoals; task scores are normalized between zero and one. ScienceWorld is an object-oriented interactive text simulator implemented in Scala with a Python interface, with explicit object, action and simulation-engine abstractions. Within each ScienceWorld subtask, generated variations are split 50% training, 25% development and 25% test, with critical unseen variations placed in development and test.

Evidence: [arXiv: ScienceWorld: Is your Agent Smarter than a 5th Grader? (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort4.claim.scienceworld.oracle-and-easy-mode) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort4.claim.scienceworld.reward-shaping) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort4.claim.scienceworld.simulation-interface) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort4.claim.scienceworld.variation-splits)

## [ShieldAgent: Shielding Agents via Verifiable Safety Policy Reasoning](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2503.22738)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: ShieldAgent: Shielding Agents via Verifiable Safety Policy Reasoning. At inference,the system extracts the invoked action and retrieves corresponding action-rule circuits for verification. Circuit weights are learned from safety-labeled real-world data or simulated pseudo-learning. The policy-construction process extracts and refines rules to make them concrete,accurate and atomic. The decision thresholds the probability difference between invoking an action and taking no action,with an adjustable safety threshold. Reading boundary: A shielding plan assigns Boolean state-predicate values through tools/operations; correctness depends on those assignments.

Evidence: [arXiv: ShieldAgent: Shielding Agents via Verifiable Safety Policy Reasoning (26 Mar 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort7.claim.shieldagent.action-circuits) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort7.claim.shieldagent.learning) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort7.claim.shieldagent.policy) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort7.claim.shieldagent.threshold)

## [SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2602.12670)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks. The authors say observed skill gains may partly reflect added context and call for length-matched controls. The complete task list contains 86 tasks, with two exclusions leaving 84 evaluated tasks. Table 3 reports Gemini CLI with Gemini 3 Flash at 31.3% without Skills and 48.7% with curated Skills. The quality criteria reject tasks judged solvable without procedural guidance. The task-quality rules require deterministic programmatic verification rather than an LLM judge. Reading boundary: 84-task evaluation, five trials per task; result belongs to the model-harness pair.

Evidence: [arXiv: SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks (13 Feb 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort6.claim.skillsbench.context-confound) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort6.claim.skillsbench.evaluated-scope) [\[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort6.claim.skillsbench.gemini-result) [\[4\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort6.claim.skillsbench.selection-bias) [\[5\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort6.claim.skillsbench.verifier)

## [Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2601.11868)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces. During auditing, an author manually inspects the exploit agent trajectories regardless of pass or failure. The paper identifies internet access as a source of changing dependencies and potential oracle-solution leakage. Each task has an oracle solution script used to demonstrate that its tests can pass. The reported construction process selects 89 Terminal-Bench 2.0 tasks from 229 contributions by 93 contributors. The experiments report 32,155 single-task trials, with at least five benchmark runs per supported model-agent combination.

Evidence: [arXiv: Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces (17 Jan 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort6.claim.terminalbench.exploit-audit) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort6.claim.terminalbench.internet-limit) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort6.claim.terminalbench.oracle) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort6.claim.terminalbench.selection) [\[5\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort6.claim.terminalbench.trials)

## [The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.17557)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale. The paper’s controlled data ablation models have 1.71 billion parameters. Reading boundary: They are trained on equal token budgets, commonly 28B or 350B, and compared on selected academic benchmarks. The conclusion (p.10) notes scale and unaligned benchmark-only evaluation limitations.

Evidence: [arXiv: The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale (checked 9 Nov 2026)](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.paperfull.fineweb.ablation-scale)

## [TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2412.14161)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks. Claude 3.5 Sonnet with the common OpenHands CodeAct scaffold achieves 24.0% full task success. The authors report approximately 3,000 person-hours from 20 task creators over two months. Full completion is a binary score requiring every checkpoint to pass. The authors state that resource limits prevented a human-professional performance comparison in this iteration. Reading boundary: 175 tasks; this is full completion, not the 34.4% partial-credit aggregate. Simulated colleagues and evaluators use a fixed Claude backbone.

Evidence: [arXiv: TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks (18 Dec 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort6.claim.agentcompany.claude-result) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort6.claim.agentcompany.curation-labor) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort6.claim.agentcompany.full-score) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-repair.binding.v1.cohort6.claim.agentcompany.human-baseline-limit)

## [VerifiAgent: a Unified Verification Agent in Language Model Reasoning](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.00406)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: VerifiAgent: a Unified Verification Agent in Language Model Reasoning. The framework returns a Correct/Incorrect result and can provide an error reason and a possible revision method. VerifiAgent uses frozen LLMs and does not require a verifier training process. Meta verification rewrites a solution into known conditions,the final objective and explicit logical steps. Adaptive verification selects external tools,solves the problem and compares resulting answers against the original solution. Reading boundary: A separate confidence score is described but its mathematical derivation is outside this extraction. Feedback incorporates tool observations when requested by the prompt.

Evidence: [arXiv: VerifiAgent: a Unified Verification Agent in Language Model Reasoning (1 Apr 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort7.claim.verifiagent.feedback) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort7.claim.verifiagent.frozen) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort7.claim.verifiagent.meta) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort7.claim.verifiagent.tools)

## [Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2405.21075)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal LLMs in Video Analysis. Gemini 1.5 Pro scores 75.7% without subtitles and 81.6% with subtitles on the overall Video-MME evaluation. Authors annotate three four-option questions for each of 900 videos, producing 2,700 question-answer pairs. Gemini 1.5 Pro receives all subtitles while other evaluated models use subtitles corresponding to sampled frames. A different annotator reviews each question-answer pair before model-based question-only filtering and revision. Reading boundary: 2,700 questions; the model has denser video-frame sampling and full subtitles under the reported settings. This is not an equal-input causal comparison to other models.

Evidence: [arXiv: Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal LLMs in Video Analysis (31 May 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort6.claim.videomme.gemini-result) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort6.claim.videomme.human-qa) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort6.claim.videomme.sampling-asymmetry) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort6.claim.videomme.second-review)

## [VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2401.13649)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks. The VisualWebArena human evaluation uses seven college students familiar with commercial site analogues; participants who helped create tasks were not assigned their own tasks. VisualWebArena tasks and reward functions were curated by six graduate-student coauthors from intent templates; the paper reports 314 templates and includes 46 unachievable tasks. VisualWebArena reward primitives combine exact/inclusion/exclusion string checks, LLM semantic matching, VLM question answering, image similarity and final-webpage-state evaluation. VisualWebArena baseline settings vary observation budgets: the study generally uses 1280-by-2048 viewports and 3,840 text tokens, but shorter-context models use 1280-by-720 and 640 tokens.

Evidence: [arXiv: VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort4.claim.visualwebarena.human-separation) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort4.claim.visualwebarena.human-task-curation) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort4.claim.visualwebarena.hybrid-reward-primitives) [\[4\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort4.claim.visualwebarena.input-budget-condition)

## [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2307.13854)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: WebArena: A Realistic Web Environment for Building Autonomous Agents. Information-seeking evaluation uses exact-match, required-key-concept and GPT-3.5-turbo-0613 fuzzy-match functions; navigation/content evaluation checks relevant website states programmatically. Reading boundary: Functional evaluation is not uniformly model-free, and information-answer scoring emphasizes key-concept recall.

Evidence: [arXiv: WebArena: A Realistic Web Environment for Building Autonomous Agents (checked 9 Nov 2026)](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort2.claim.webarena.hybrid-evaluation)

## [WebShop: Towards Scalable Real-World Web Interaction with Grounded Language…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2207.01206)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents. WebShop instructions are written by human annotators from target-product attributes, options and price constraints; reward compares the selected product against these fields. The WebShop paper divides 12,087 instructions into an iid train/development/test split of 10,587, 1,000 and 500 instructions. In the pinned WebShop study, human scores are collected in HTML mode while models are trained and evaluated in simplified text mode. WebShop manual reward verification finds that automatic exact matching can over-penalize lexically similar or synonymous product attributes compared with human re-scoring.

Evidence: [arXiv: WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort4.claim.webshop.instruction-origin) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort4.claim.webshop.instruction-splits) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort4.claim.webshop.observation-comparability) [\[4\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort4.claim.webshop.reward-verification-limit)

## [World of Bits: An Open-Domain Platform for Web-Based Agents](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.pmlr.v70-shi17a)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: World of Bits: An Open-Domain Platform for Web-Based Agents. In FormWoB, an unseen HTTP request terminates the episode with zero reward. The WoB agent observes rendered pixels, localized DOM elements and a scalar reward, and acts through keyboard or pointer events. MiniWoB comprises 100 web tasks with manually constructed reward functions. QAWoB contains 11,650 queries instantiated from 521 templates. Reading boundary: Proxy records demonstration HTTP requests/responses; reward otherwise measures the fraction of request key-value pairs matching demonstrations. This is an offline approximation, not a live-site task success guarantee.

Evidence: [Proceedings of Machine Learning Research: World of Bits: An Open-Domain Platform for Web-Based Agents (17 Jul 2017) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort7.claim.worldbits.cached-reward) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort7.claim.worldbits.interface) [\[3\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort7.claim.worldbits.miniwob) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort7.claim.worldbits.qawob)

## [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.12045)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains. τ-bench combines manually designed schemas, APIs and policies with GPT-4-generated data-sampling code, human code refinement, and manually annotated tasks iteratively checked with agent runs. τ-bench agents interact with database APIs and a simulated user under a domain-specific policy; database transitions are deterministic Python functions. τ-bench defines pass-hat-k as the probability that all k independent trials succeed, averaged across tasks, whereas pass@k measures at least one successful trial. The τ-bench rule-based reward checks the final database and required output strings, but the paper notes that a positive reward can still miss policy violations such as absent user confirmation.

Evidence: [arXiv: τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort4.claim.taubench.hybrid-construction) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort4.claim.taubench.interactive-environment) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort4.claim.taubench.repeat-reliability) [\[4\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort4.claim.taubench.reward-limit)

## [HybridFlow: A Flexible and Efficient RLHF Framework](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2409.19256)

Source-backed finding

Reviewed-work atlas — Training systems and orchestration: HybridFlow: A Flexible and Efficient RLHF Framework. The single controller passes data futures between roles, while required output data is transferred directly between GPUs according to parallel ranks. Although ResourcePool supports parallel execution of colocated roles, HybridFlow generally uses sequential execution to avoid contention or out-of-memory failures. HybridFlow’s ResourcePool virtualizes GPU sets; models sharing a pool are colocated, while different pool instances map to distinct GPU sets. HybridFlow attaches collect/distribute transfer protocols to model operations so data can be reshaped between models with different parallelism layouts. Reading boundary: The example is actor generation to critic inference; actual transfer and scheduling behavior depends on the chosen protocols.

Evidence: [arXiv: HybridFlow: A Flexible and Efficient RLHF Framework (2 Oct 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort8.claim.hybridflow.data-futures) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort8.claim.hybridflow.general-sequential) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort8.claim.hybridflow.resource-pool) [\[4\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort8.claim.hybridflow.transfer-protocols)

## [OpenRLHF: An Easy-to-use, Scalable and High-performance RLHF Framework](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2405.11143)

Source-backed finding

Reviewed-work atlas — Training systems and orchestration: OpenRLHF: An Easy-to-use, Scalable and High-performance RLHF Framework. The selected OpenRLHF paper limits its support scope to language models and states that vision-language or other multimodal architectures are not supported. OpenRLHF uses Ray to schedule separate response-generation and model-training roles and manage their workflow and data flow. OpenRLHF uses ring attention for sequence parallelism, distributing long-sequence attention computation across GPUs. The described pipeline uses vLLM for rollouts and DeepSpeed for actor/value training, transferring model slices between training and rollout engines. Reading boundary: This is a dated limitation of the pinned version, not a live audit of current source code; Ray/vLLM/DeepSpeed updates may also require compatibility work.

Evidence: [arXiv: OpenRLHF: An Easy-to-use, Scalable and High-performance RLHF Framework (9 Oct 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort8.claim.openrlhf.language-scope) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort8.claim.openrlhf.ray-roles) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort8.claim.openrlhf.ring-attention) [\[4\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort8.claim.openrlhf.vllm-deepspeed)

## [AutoLibra: Agent Metric Induction from Open-Ended Human Feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2505.02820)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: AutoLibra: Agent Metric Induction from Open-Ended Human Feedback. AutoLibra turns open-ended feedback into a metric-and-judge pipeline. The inspected v3 uses 197 CoGym end-user trajectories with feedback and paper-author experts elsewhere; five authors act as expert annotators. Sotopia, WebArena and WebVoyager each contribute 100 GPT-4-based trajectories, with 20% held out for the Section 4 analysis. GPT-4o grounds feedback into signed behavioral aspects, o3-mini high clusters those aspects, and o3-mini medium rates trajectories +1, −1 or N/A against definitions and positive/negative examples.

Evidence: [arXiv: AutoLibra: Agent Metric Induction from Open-Ended Human Feedback (29 Oct 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort9.claim.autolibra.feedback-source) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort9.claim.autolibra.induction-judge)

Source-backed finding

Study result — AutoLibra: Agent Metric Induction from Open-Ended Human Feedback. The human-alignment check samples 40 instances per validated step and task for binary judgments of complete correctness. Table 1 reports averages across five environments of 0.95 for grounding, 0.92 for LLM judging and 0.90 for meta-evaluation. These are step-specific validation summaries. Behavior clustering itself was not directly manually validated because reviewing more than 400 aspects was considered too costly.

Evidence: [arXiv: AutoLibra: Agent Metric Induction from Open-Ended Human Feedback (29 Oct 2025)](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort9.claim.autolibra.validation-denominator)

Analysis

Study limitations and buyer implications — AutoLibra: Agent Metric Induction from Open-Ended Human Feedback. For a buyer, the deliverable is an induced rubric and trajectory judge whose intermediate transformations need their own checks. The demonstrated protocol collects one feedback element per complete text-rendered trajectory. Live or direct step feedback, generated programmatic evaluators and dense-reward RL remain future directions. The validation figures therefore cannot be transferred to those proposed products or read as an end-to-end accuracy guarantee for every induced metric.

Evidence: [arXiv: AutoLibra: Agent Metric Induction from Open-Ended Human Feedback (29 Oct 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort9.claim.autolibra.feedback-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort9.claim.autolibra.validation-denominator)

## [Aya Dataset: An Open-Access Collection for Multilingual Instruction Tuning](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2402.06619)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: Aya Dataset: An Open-Access Collection for Multilingual Instruction Tuning. The inspected Aya v1 describes a sequence of original contribution, re-annotation and annotation-feedback tasks. Original examples receive review during re-annotation, and the resulting re-annotations receive feedback. Contributor leaderboard quality averages reviewer ratings. Inclusion also has distinct rules: all original annotations enter, while re-annotations need a summed prompt/completion character-level Levenshtein distance of at least five; a language needs at least 50 contributions.

Evidence: [arXiv: Aya Dataset: An Open-Access Collection for Multilingual Instruction Tuning (9 Feb 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort9.claim.aya.review-pipeline) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort9.claim.aya.inclusion)

Source-backed finding

Study result — Aya Dataset: An Open-Access Collection for Multilingual Instruction Tuning. The paper reports 204,114 prompt/completion instances in 65 languages: 138,844 original annotations and 65,270 re-annotations. Its resource grouping is 22 high-resource, 12 mid-resource and 31 low-resource languages. These are statistics of the dataset described by that exact paper, rather than a count independently recomputed from a current downloadable artifact. Original contributions and revised versions remain distinguishable components of the total.

Evidence: [arXiv: Aya Dataset: An Open-Access Collection for Multilingual Instruction Tuning (9 Feb 2024)](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort9.claim.aya.dataset-composition)

Analysis

Study limitations and buyer implications — Aya Dataset: An Open-Access Collection for Multilingual Instruction Tuning. Multilingual breadth does not establish equal validation depth in each language. The authors identify contributor concentration in some languages, no dedicated toxic/offensive-speech flags and no language-relabeling component; peer review does not guarantee removal of every unsafe or misclassified example. A proposed purchase should inspect language-specific contributor concentration and error samples. The paper review adds one reviewed work here without independently adding another inspected dataset family or implying a named commercial supplier.

Evidence: [arXiv: Aya Dataset: An Open-Access Collection for Multilingual Instruction Tuning (9 Feb 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.aya.quality-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort9.claim.aya.dataset-composition)

## [CrowdAgent: Multi-Agent Managed Multi-Source Annotation System](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2025.emnlp-demos.72)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: CrowdAgent: Multi-Agent Managed Multi-Source Annotation System. CrowdAgent combines cheap model annotation, small-model denoising and human routing. Core-Set selection sends low-confidence, diverse cases to humans, while budget, round and confidence conditions govern stopping. A hidden golden set informs the QA agent’s Bayesian confusion-matrix estimates; the source says these labels are neither exposed to annotators nor supplied as in-context examples. Difficult residual cases are flagged for final human verification.

Evidence: [ACL Anthology: CrowdAgent: Multi-Agent Managed Multi-Source Annotation System (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort9.claim.crowdagent.human-routing) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort9.claim.crowdagent.hidden-gold)

Source-backed finding

Study result — CrowdAgent: Multi-Agent Managed Multi-Source Annotation System. The main table places CrowdAgent above its listed baselines on six multimodal classification tasks at fixed human-label proportions: 5% on MM-IMDb and COV-CTR, and 15% on the three CrisisMMD subtasks and V-SNLI. The matched quantity is the human annotation proportion. It is not a controlled equality of total operating cost, model computation or all system-selection effort; appendix training and budget details were not fully examined in this bounded review.

Evidence: [ACL Anthology: CrowdAgent: Multi-Agent Managed Multi-Source Annotation System (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort9.claim.crowdagent.fixed-human-ratios)

Analysis

Study limitations and buyer implications — CrowdAgent: Multi-Agent Managed Multi-Source Annotation System. A buyer can use this design to ask how uncertain cases reach people and how hidden checks remain hidden. Confidence-threshold convergence is an internal stopping condition, rather than proof of error-free output. The authors acknowledge residual errors and dependence on underlying models. Acceptance should retain independent error inspection after convergence and a separately stated total-cost boundary before any efficiency claim is adopted.

Evidence: [ACL Anthology: CrowdAgent: Multi-Agent Managed Multi-Source Annotation System (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort9.claim.crowdagent.hidden-gold) [\[2\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort9.claim.crowdagent.residual-errors) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort9.claim.crowdagent.fixed-human-ratios)

## [CrowdTruth 2.0: Quality Metrics for Crowdsourcing with Disagreement](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1808.06080)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: CrowdTruth 2.0: Quality Metrics for Crowdsourcing with Disagreement. CrowdTruth 2.0 represents a worker response as a binary annotation vector. Closed tasks share a predefined answer space; an open task instead builds each media unit’s answer space from the workers’ unique keywords. Its worker, media-unit and annotation scores are mutually dependent, start at one and are repeatedly recalculated until total variation falls below a selected threshold, using disagreement-weighted cosine agreement.

Evidence: [arXiv: CrowdTruth 2.0: Quality Metrics for Crowdsourcing with Disagreement (18 Aug 2018) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort9.claim.crowdtruth.vectorization) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort9.claim.crowdtruth.iterative-metrics)

Source-backed finding

Study result — CrowdTruth 2.0: Quality Metrics for Crowdsourcing with Disagreement. The worker-quality definition multiplies worker–worker agreement by worker–media-unit agreement. Peer consistency and consistency with the aggregate of other workers both affect the score. The inspected paper supplies this operational definition rather than a new controlled accuracy improvement. In open-ended tasks, annotation quality cannot be estimated across multiple media units and is set to one; the model therefore has different information in open and closed settings.

Evidence: [arXiv: CrowdTruth 2.0: Quality Metrics for Crowdsourcing with Disagreement (18 Aug 2018) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort9.claim.crowdtruth.worker-score) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort9.claim.crowdtruth.open-task-limit)

Analysis

Study limitations and buyer implications — CrowdTruth 2.0: Quality Metrics for Crowdsourcing with Disagreement. The useful comparison is between assumptions about disagreement. A low consistency score can prompt examination of the worker, the item or the answer space; the formula alone cannot decide which is defective. Further comparative validation across tasks remains future work in this source. Buyers should test whether a proposed weighting rule preserves intended minority interpretations and improves independently checked outcomes before using it to exclude contributors or certify labels.

Evidence: [arXiv: CrowdTruth 2.0: Quality Metrics for Crowdsourcing with Disagreement (18 Aug 2018) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort9.claim.crowdtruth.iterative-metrics) [\[2\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort9.claim.crowdtruth.worker-score) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort9.claim.crowdtruth.open-task-limit)

## [A Data-Driven Analysis of Workers' Earnings on Amazon Mechanical Turk](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1712.05796)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: A Data-Driven Analysis of Workers' Earnings on Amazon Mechanical Turk. This earnings study uses plugin logs from September 2014 through January 2017: 3,808,020 HIT records from 2,676 workers before duration-outlier removal, and 3,471,580 HITs from 2,666 workers afterward. Zero-reward qualification tasks remain included. Its accounting compares reward over accept-to-submit intervals with temporal clustering at D=0 and D=1 minute to address overlapping queued work and between-task time; returned HITs contribute zero reward.

Evidence: [arXiv: A Data-Driven Analysis of Workers' Earnings on Amazon Mechanical Turk (28 Dec 2017) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort9.claim.earnings.sample) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort9.claim.earnings.wage-definition)

Source-backed finding

Study result — A Data-Driven Analysis of Workers' Earnings on Amazon Mechanical Turk. For the filtered data, Table 1 reports median work-unit hourly rates of $2.54 per HIT, $3.18 per D=0 cluster and $1.77 per D=1-minute cluster. Their denominators are respectively 3,471,580 HITs, 2,560,066 clusters and 635,198 clusters. These are medians across task or cluster units, not a median across workers. They are historical study figures and do not describe current compensation at any supplier in this report.

Evidence: [arXiv: A Data-Driven Analysis of Workers' Earnings on Amazon Mechanical Turk (28 Dec 2017) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort9.claim.earnings.work-unit-wages) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort9.claim.earnings.sample)

Analysis

Study limitations and buyer implications — A Data-Driven Analysis of Workers' Earnings on Amazon Mechanical Turk. The operational lesson is to expose the time denominator, including unpaid qualification, returned work and between-task intervals where the project records them. Plugin selection, unknown demographics and script use limit population inference, while elapsed intervals need not equal active effort. Associations between work patterns and earnings are not causal. Neither the historical rates nor a selected plugin sample establishes current worker welfare or a commercial service’s labor cost.

Evidence: [arXiv: A Data-Driven Analysis of Workers' Earnings on Amazon Mechanical Turk (28 Dec 2017) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort9.claim.earnings.wage-definition) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-cohort9.claim.earnings.causality-limit) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort9.claim.earnings.sample)

## [Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2609.26926)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation. Experts Rise Where LLMs Disagree prioritizes expert attention using normalized vote entropy from six model predictions and a vote-weighted mean by label across 6,595 unlabeled tutoring utterances. Disagreement is a routing signal, not a determination that any label is wrong. Two experts each supply rationales for 60 selected utterances; GPT 5.6 Sol uses the resulting 120 annotations to revise 24 codebook entries. Mean reported Rationale Labeling time is 169.0 minutes per expert.

Evidence: [arXiv: Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM… (22 Sep 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort9.claim.expertsrise.disagreement-targeting) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort9.claim.expertsrise.expert-effort)

Source-backed finding

Study result — Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation. On the same 4,032 expert-consensus held-out utterances, Rationale Labeling reaches 64.9% accuracy and 0.658 weighted F1, compared with 57.8% and 0.583 for the final expert-only codebook. The summary averages eight alternative aggregation methods using one temperature-zero run per codebook from each of six models. Aggregators reuse predictions, so they are not independent trials; 6.1% multi-label references are reduced to the first recorded label.

Evidence: [arXiv: Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM… (22 Sep 2026)](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort9.claim.expertsrise.heldout-result)

Analysis

Study limitations and buyer implications — Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM Codebook Revision for Large-Scale Annotation. The result supports a scoped codebook-revision comparison against the chosen reference label. One longitudinal project, two experts, unequal workflow effort/exposure, differing target-label assignments and possible carryover prevent isolation of input format as the cause. Transcript errors were not systematically measured or corrected. A buyer should preserve selection rules, rationale time and held-out label conventions before expecting similar returns from expert disagreement review in another domain.

Evidence: [arXiv: Experts Rise Where LLMs Disagree: Using Cross-Model Disagreement to Target Expert Effort in LLM… (22 Sep 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort9.claim.expertsrise.scope-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort9.claim.expertsrise.heldout-result) [\[3\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort9.claim.expertsrise.expert-effort)

## [Garbage In, Garbage Out? Do Machine Learning Application Papers in Social…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.1912.08320)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: Garbage In, Garbage Out? Do Machine Learning Application Papers in Social Computing Report Where Human-Labeled Training Data Comes From?. This reporting audit began with five students independently coding the same papers and weekly discussion of disagreements; the team leader decided unresolved cases. After schema changes, at least two team members independently re-examined each of the 164 papers and the team reconciled them again. The repeated examination documents how this audit established its own coded reporting reference rather than assuming an initial extraction was gold.

Evidence: [arXiv: Garbage In, Garbage Out? Do Machine Learning Application Papers in Social Computing Report Where… (17 Dec 2019)](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort9.claim.gigo.reconciliation)

Source-backed finding

Study result — Garbage In, Garbage Out? Do Machine Learning Application Papers in Social Computing Report Where Human-Labeled Training Data Comes From?. Within the 74 papers coded for original human annotation, Table 5 finds no original-annotator identity information in 18 (24.32%) and paper-author annotation in 22 (29.73%). Table 7 finds no formal-instruction information in 35 (47.30%), formal definitions/examples in 32 (43.24%), and only question text as instructions in seven (9.46%). These are categories of publication disclosure in the sampled literature.

Evidence: [arXiv: Garbage In, Garbage Out? Do Machine Learning Application Papers in Social Computing Report Where… (17 Dec 2019) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-repair20261111.claim.current-reference045) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort9.claim.gigo.instructions)

Analysis

Study limitations and buyer implications — Garbage In, Garbage Out? Do Machine Learning Application Papers in Social Computing Report Where Human-Labeled Training Data Comes From?. The study audits what publications report, rather than observing the underlying labor process. Its Twitter-classification focus and mostly arXiv sampling limit transfer to other fields; it did not record actual agreement values or adjudication/reconciliation processes in those projects. The procurement implication is a request for missing evidence, not an inference that undocumented instruction, compensation or QA never occurred. Disclosure completeness and delivered label quality require different measurements.

Evidence: [arXiv: Garbage In, Garbage Out? Do Machine Learning Application Papers in Social Computing Report Where… (17 Dec 2019) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-cohort9.claim.gigo.audit-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort9.claim.gigo.instructions) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-repair20261111.claim.current-reference045)

## [ChatGPT Outperforms Crowd-Workers for Text-Annotation Tasks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2303.15056)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: ChatGPT Outperforms Crowd-Workers for Text-Annotation Tasks. The inspected v2 compares the same codebook wording across trained political-science students, screened US MTurk workers and gpt-3.5-turbo. Model annotations were collected in March–May 2023, using a fresh chat and one tweet per query, with two runs at each temperature of 1 and 0.2. Crowd recruitment required Masters status, over 90% approval, at least 50 approved HITs, two workers per tweet and no worker labeling over 20% of a task’s tweets.

Evidence: [arXiv: ChatGPT Outperforms Crowd-Workers for Text-Annotation Tasks (19 Jul 2023) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort9.claim.gilardi.matched-instructions) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort9.claim.gilardi.crowd-control)

Source-backed finding

Study result — ChatGPT Outperforms Crowd-Workers for Text-Annotation Tasks. Across the four study datasets, the paper reports ChatGPT accuracy about 25 percentage points above MTurk on average, defining accuracy against trained-human labels only where both trained annotators agreed. The difficult items with trained-rater disagreement are outside that gold denominator. Mean within-group agreement is about 56% for MTurk, 79% for trained annotators, 91% for ChatGPT at temperature 1 and 97% at 0.2.

Evidence: [arXiv: ChatGPT Outperforms Crowd-Workers for Text-Annotation Tasks (19 Jul 2023) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort9.claim.gilardi.gold-denominator) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.gilardi.consistency-scope)

Analysis

Study limitations and buyer implications — ChatGPT Outperforms Crowd-Workers for Text-Annotation Tasks. This is a dated, task-specific model-versus-recruitment comparison, not a universal replacement rule for annotation labor. Repeated model consistency does not establish truth or independence. The source records a relevance-task failure caused by missing prompt examples and leaves other languages and models for future evaluation. A buyer should inspect excluded disagreement cases and prompt sensitivity alongside the retained-set accuracy before deciding how much human review can be removed.

Evidence: [arXiv: ChatGPT Outperforms Crowd-Workers for Text-Annotation Tasks (19 Jul 2023) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.gilardi.consistency-scope) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort9.claim.gilardi.gold-denominator) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort9.claim.gilardi.matched-instructions)

## [HelpSteer: Multi-attribute Helpfulness Dataset for SteerLM](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2311.09528)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: HelpSteer: Multi-attribute Helpfulness Dataset for SteerLM. HelpSteer v1 independently rates each response on helpfulness, correctness, coherence, complexity and verbosity using a 0–4 Likert scale. It collects scalar attributes rather than pairwise preferences. The paper describes approximately 200 US-based annotators engaged through Scale AI, English screening, training ending in 35 sample responses, at least two human QA reviews per annotation, automated checks and later research-team QA. This documents a reported workflow rather than an independent supplier audit.

Evidence: [arXiv: HelpSteer: Multi-attribute Helpfulness Dataset for SteerLM (16 Nov 2023) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort9.claim.helpsteer.independent-ratings) [\[2\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort9.claim.helpsteer.recruitment-qa)

Source-backed finding

Study result — HelpSteer: Multi-attribute Helpfulness Dataset for SteerLM. Within the final 37,120 annotated samples, Table 2 reports Pearson correlation with helpfulness of 0.8525 for correctness and 0.6348 for coherence. These are descriptive associations among the collected 0–4 ratings. They do not estimate how helpfulness would change if a buyer causally changed correctness or coherence, and they should not be substituted for an independently measured improvement from any individual QA stage.

Evidence: [arXiv: HelpSteer: Multi-attribute Helpfulness Dataset for SteerLM (16 Nov 2023)](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort9.claim.helpsteer.attribute-correlations)

Analysis

Study limitations and buyer implications — HelpSteer: Multi-attribute Helpfulness Dataset for SteerLM. A multi-attribute contract can retain distinctions hidden by a single preference label, but its scales still need task and population calibration. All annotations here concern English prompts/responses and all annotators are US-based; the authors state uncertainty about other cultural judgments and non-English gains. The exact recruitment statement can support the scoped role it names, without extending it to every HelpSteer release, sole artifact authorship or current provider performance.

Evidence: [arXiv: HelpSteer: Multi-attribute Helpfulness Dataset for SteerLM (16 Nov 2023) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort9.claim.helpsteer.language-cultural-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort9.claim.helpsteer.independent-ratings) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort9.claim.helpsteer.recruitment-qa)

## [HelpSteer2: Open-source dataset for training top-performing reward models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.08673)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: HelpSteer2: Open-source dataset for training top-performing reward models. HelpSteer2 v1 initially assigns three raters per response, adding two if the helpfulness range exceeds two points; it reports 3.41 annotators per sample and approximately 1,000 US-based annotators engaged through Scale AI. The pipeline retains the three most-agreeing ratings from up to five, adds QA and removes responses still exceeding the spread rule. About half of collected annotations are excluded overall, leaving 21,362 responses for 10,681 prompts.

Evidence: [arXiv: HelpSteer2: Open-source dataset for training top-performing reward models (12 Jun 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort9.claim.helpsteer2.adaptive-redundancy) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort9.claim.helpsteer2.agreement-selection)

Source-backed finding

Study result — HelpSteer2: Open-source dataset for training top-performing reward models. Helpfulness quadratic-weighted Cohen κ rises from 0.465 initially to 0.791 after postprocessing, a multistage selection-and-QA comparison. The two-epoch regression reward models use batch size 128, validation-loss checkpoint selection and model-specific learning-rate search. Reported RewardBench overall accuracy is 88.8% for Llama 3 70B and 92.0% for Nemotron-4 340B: the mean of four categories over 2,985 tasks, excluding optional Prior Sets. These are unreproduced results of the selected version, not current ranks.

Evidence: [arXiv: HelpSteer2: Open-source dataset for training top-performing reward models (12 Jun 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort9.claim.helpsteer2.agreement-selection) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort9.claim.helpsteer2.rewardbench)

Analysis

Study limitations and buyer implications — HelpSteer2: Open-source dataset for training top-performing reward models. Higher retained-set agreement cannot be read as a randomized estimate of one QA intervention or evidence that excluded preferences were invalid. English-only, exclusively US-based annotation, possible cultural bias, uneven attribute combinations and compute-dependent tuning narrow transfer. Buyers should cost the discarded annotations, preserve disagreement reasons and validate a new target population. Conclusions from the large models do not automatically extend to smaller models.

Evidence: [arXiv: HelpSteer2: Open-source dataset for training top-performing reward models (12 Jun 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort9.claim.helpsteer2.agreement-selection) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort9.claim.helpsteer2.scope-limit)

## [Inherent Disagreements in Human Textual Inferences](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.Q19-1043)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: Inherent Disagreements in Human Textual Inferences. This study samples 100 short premise/hypothesis pairs from each of RTE2, SNLI, MNLI, JOCI and DNC, requesting 50 independent AMT ratings per pair on a −50 to 50 likelihood slider. Sentences have at most 20 words. After removing specified sparse/outlier workers, does-not-make-sense responses and pairs with fewer than 15 judgments, it retains 496 pairs averaging 39 labels each. Ratings are z-normalized within worker assignments.

Evidence: [ACL Anthology: Inherent Disagreements in Human Textual Inferences (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.inherent.sampling) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.inherent.filtering)

Source-backed finding

Study result — Inherent Disagreements in Human Textual Inferences. Using ten held-out judgments per pair and averaging ten random splits, the Gaussian-mixture analysis finds a second component with weight above 0.2 for about 20% of pairs; most pairs remain consistent with a single component. That is a model-based description of these collected, normalized judgments. It is not a universal estimate of linguistic ambiguity or an accuracy rate against an independently established single true interpretation.

Evidence: [ACL Anthology: Inherent Disagreements in Human Textual Inferences (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort9.claim.inherent.secondary-mode)

Analysis

Study limitations and buyer implications — Inherent Disagreements in Human Textual Inferences. A buyer can preserve distributions for ambiguous tasks rather than force all cases into a single scale. The authors explicitly warn that normalized scores are not comparable across batches containing different pairs; the meaningful analysis compares raters within the same pair. A data pipeline that merges these normalized numbers across batches without the assignment structure would change the measurement. Recruitment and filtering rules also remain part of the population being described.

Evidence: [ACL Anthology: Inherent Disagreements in Human Textual Inferences (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort9.claim.inherent.normalization-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.inherent.filtering) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.inherent.sampling)

## [LabelAId: Just-in-time AI Interventions for Improving Human Labeling Quality…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2403.09810)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: LabelAId: Just-in-time AI Interventions for Improving Human Labeling Quality and Domain Knowledge in Crowdsourcing Systems. LabelAId combines domain-coded labeling functions in a Snorkel probabilistic label model, pretrains an FT-Transformer and fine-tunes on expert-validated city labels to infer image-label correctness. Its proof of concept concerns urban-accessibility imagery. The 34-person university/snowball study obtains consent and pays $30 per hour; two researchers independently validate all 3,574 participant labels, with a third resolving 74 disagreements to define the precision reference.

Evidence: [arXiv: LabelAId: Just-in-time AI Interventions for Improving Human Labeling Quality and Domain Knowledge… (14 Mar 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort9.claim.labelaid.weak-supervision) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort9.claim.labelaid.adjudication-study)

Source-backed finding

Study result — LabelAId: Just-in-time AI Interventions for Improving Human Labeling Quality and Domain Knowledge in Crowdsourcing Systems. The between-subjects Project Sidewalk study reports higher overall precision in the intervention group by Mann–Whitney U (p≤0.01). Route-completion time does not differ significantly at p=0.693; reported means are 2,303.3 seconds for control and 2,801.4 for intervention. The nonsignificant test does not establish equal speed. The experiment and its label adjudication were not reproduced for this report.

Evidence: [arXiv: LabelAId: Just-in-time AI Interventions for Improving Human Labeling Quality and Domain Knowledge… (14 Mar 2024)](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort9.claim.labelaid.precision-time)

Analysis

Study limitations and buyer implications — LabelAId: Just-in-time AI Interventions for Improving Human Labeling Quality and Domain Knowledge in Crowdsourcing Systems. The useful intervention target is a likely labeling mistake at the moment of work. The implementation cannot identify the exact cause and supplies neither explainability features nor global accuracy differences by label type. Its small university/snowball sample may differ from the wider user population. A buyer should separately test precision, time, error categories and participant representativeness rather than infer a general productivity gain from this one proof of concept.

Evidence: [arXiv: LabelAId: Just-in-time AI Interventions for Improving Human Labeling Quality and Domain Knowledge… (14 Mar 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort9.claim.labelaid.sample-model-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort9.claim.labelaid.precision-time)

## [Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2103.14749)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks. The inspected v4 first screens possible benchmark-label errors using confident learning with out-of-sample class probabilities and observed labels. Its noise model assumes class-conditional noise; datasets without test splits use whole-dataset cross-validation. Five MTurk workers then independently choose the given label, predicted label, both or neither. Fewer than three accepting the given label triggers the study’s error rule; QuickDraw and Amazon Reviews use random samples of flagged cases, while the other flagged sets are fully checked.

Evidence: [arXiv: Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (7 Nov 2021) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort9.claim.labelerrors.screening) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort9.claim.labelerrors.five-reviewers)

Source-backed finding

Study result — Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks. For ILSVRC 2012, unavailable ImageNet test labels are replaced by the 50,000-image validation set. Table 1 reports 5,440 screened and checked examples, of which 2,916 meet the five-worker rule, or 5.83% of that validation set. These validated issues include ambiguous categories. They are not all cases with a uniquely recoverable replacement label, and they do not give an error estimate for a newly purchased dataset.

Evidence: [arXiv: Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (7 Nov 2021)](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort9.claim.labelerrors.imagenet-validation)

Analysis

Study limitations and buyer implications — Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks. Gold-label review is itself a measurement process. The authors caution that even unanimous five-worker corrections can be wrong. Corrected-accuracy experiments remove unknown-label cases and change only the consensus alternative-label set, producing a different denominator from initial validated issues. Buyers should retain the screening candidate, uncertainty, adjudication and final usable correction as separate states rather than present every flagged example as a confirmed, correctable error.

Evidence: [arXiv: Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (7 Nov 2021) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.labelerrors.correction-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort9.claim.labelerrors.five-reviewers) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort9.claim.labelerrors.screening)

## [Efficient Data Labeling by Hierarchical Crowdsourcing with Large Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2025.coling-main.748)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: Efficient Data Labeling by Hierarchical Crowdsourcing with Large Language Models. LMCrowd starts with Llama2-7B, FLAN-T5-base, Zephyr-7B and Qwen-7B labels, then buys GPT-4 relabeling for uncertain distributions. The evaluated models use four-shot prompts, and the paid labels remain uncertain inputs rather than unquestioned gold. The main RTE, BoolQ and COPA experiments use majority voting, approximate query selection and two relabeled tasks per iteration; BoolQ is sampled to 1.5K cases.

Evidence: [ACL Anthology: Efficient Data Labeling by Hierarchical Crowdsourcing with Large Language Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort9.claim.lmcrowd.hierarchy) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.lmcrowd.main-setting)

Source-backed finding

Study result — Efficient Data Labeling by Hierarchical Crowdsourcing with Large Language Models. The paper plots annotation accuracy against budget and describes its reported results as maximum achieved accuracy across configurations, rather than repeated-trial averages. Tariff comparisons count API or annotation charges, excluding model selection, GPT-4 prompt selection and worker-selection overhead. The human comparators are three university and six graduate students. Historical tariff assumptions are not current verified prices and do not establish compute-cost parity for local deployment.

Evidence: [ACL Anthology: Efficient Data Labeling by Hierarchical Crowdsourcing with Large Language Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.lmcrowd.main-setting) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort9.claim.lmcrowd.cost-boundary)

Analysis

Study limitations and buyer implications — Efficient Data Labeling by Hierarchical Crowdsourcing with Large Language Models. The study can inform a staged-label purchasing rule, but its cost boundary cannot be used as a complete service quote. Wider domains, datasets and model choices remain future evaluation beyond the three tasks and limited generic-model set. A buyer should reproduce selection overhead, human qualifications and uncertainty handling within the intended workload, then compare accepted-unit costs under a common end-to-end scope.

Evidence: [ACL Anthology: Efficient Data Labeling by Hierarchical Crowdsourcing with Large Language Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort9.claim.lmcrowd.cost-boundary) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-cohort9.claim.lmcrowd.generalization-limit) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort9.claim.lmcrowd.hierarchy)

## [Quality Assured: Rethinking Annotation Strategies in Imaging AI](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2407.17596)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: Quality Assured: Rethinking Annotation Strategies in Imaging AI. The inspected surgical-instrument segmentation study collects 57,648 instance masks on 4,050 unique laparoscopic frames, using 216 annotators and 34 QA workers at four unnamed annotation companies plus 708 MTurk workers. Masks are repeated annotation units, not distinct images. Its three instruction conditions contain 168 words/seven slides, 446 words/ten slides and 961 words/16 slides with pictures. Annotators and company QA workers see the same instructions.

Evidence: [arXiv: Quality Assured: Rethinking Annotation Strategies in Imaging AI (26 Jul 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort9.claim.qualityassured.study-units) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort9.claim.qualityassured.instruction-conditions)

Source-backed finding

Study result — Quality Assured: Rethinking Annotation Strategies in Imaging AI. The researchers compare outputs before and after QA with Dice, normalized surface distance and severe-error counts. Under extended text or text-plus-picture instructions, two companies have no median-Dice change after QA and the other two have relative gains below 2%; the main figure describes larger gains from better instructions than additional QA in this project. Figure pixels were not separately inspected in this bounded review.

Evidence: [arXiv: Quality Assured: Rethinking Annotation Strategies in Imaging AI (26 Jul 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort9.claim.qualityassured.instruction-conditions) [\[2\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort9.claim.qualityassured.qa-result)

Analysis

Study limitations and buyer implications — Quality Assured: Rethinking Annotation Strategies in Imaging AI. QA headcount alone is an inadequate comparison when instructions and acceptance constructs differ. The reported effects are conditional on one safety-critical domain and these project conditions; costs can change elsewhere. Confidential company identities prevent any mapping to the named suppliers profiled here. The study cannot establish their service quality or working conditions, and it does not show that QA is generally unnecessary.

Evidence: [arXiv: Quality Assured: Rethinking Annotation Strategies in Imaging AI (26 Jul 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort9.claim.qualityassured.qa-result) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-cohort9.claim.qualityassured.limits-identity)

## [RECODE-H: A Benchmark for Research Code Development with Interactive Human…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2510.06186)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback. RECODE-H uses 26 PhD-level researchers with relevant top-conference publications to review Gemini-2.5-Pro drafts of code comments, instructions and tests. Included research implementations must execute and require less than 24 GB GPU memory. At evaluation time GPT-o4-mini simulates an expert using execution results, canonical code and annotated comments. Its five feedback levels progress from logs through diagnosis and repair guidance to the correct code snippet.

Evidence: [arXiv: RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback (24 Oct 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort9.claim.recodeh.expert-construction) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort9.claim.recodeh.simulated-feedback)

Source-backed finding

Study result — RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback. The seven-model study fixes temperature 0 and top-p 1, permits at most ten feedback rounds and three agent actions per turn, and reports correctness and task-solve gains with richer feedback. Those gains are conditional on the added information, including answer-code snippets at the highest level. MRR depends on the first test-correct turn; Recall@n counts tasks solved within n turns; CodeBLEU and CodeBERTScore compare to canonical implementations.

Evidence: [arXiv: RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback (24 Oct 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort9.claim.recodeh.bounded-evaluation) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort9.claim.recodeh.metric-scope)

Analysis

Study limitations and buyer implications — RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback. Expert-reviewed task construction and live expert feedback are distinct provenance claims. The evaluated feedback is model-generated, and the conclusion leaves actual human-in-the-loop feedback and broader research stages for future work. Temperature zero is a decoding setting, not proof of deterministic remote responses. A buyer should specify what the feedback provider can see, whether it reveals solution material, and which task-success metric is being purchased before comparing assistance levels.

Evidence: [arXiv: RECODE-H: A Benchmark for Research Code Development with Interactive Human Feedback (24 Oct 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort9.claim.recodeh.simulated-feedback) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort9.claim.recodeh.metric-scope) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-cohort9.claim.recodeh.bounded-evaluation)

## [Cheap and Fast – But is it Good? Evaluating Non-Expert Annotations for Natural…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.D08-1027)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: Cheap and Fast – But is it Good? Evaluating Non-Expert Annotations for Natural Language Tasks. Across five selected NLP tasks, this study obtains ten independent annotations per item with multiple-choice or fixed-range numeric responses. Its temporal-order experiment deliberately narrows the original noun-and-verb, fourteen-relation problem to verb events and two relations. Expert interannotator-agreement figures are unavailable for that simplified task. The restriction changes the comparison that a headline expert-versus-crowd result might otherwise suggest.

Evidence: [ACL Anthology: Cheap and Fast – But is it Good? Evaluating Non-Expert Annotations for Natural Language Tasks (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-repair20261111.claim.current-reference125) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.snow.restricted-task)

Source-backed finding

Study result — Cheap and Fast – But is it Good? Evaluating Non-Expert Annotations for Natural Language Tasks. On 462 TimeBank verb-event pairs restricted to strictly before versus strictly after, ten-label voting yields 0.94 agreement with dataset labels from 4,620 annotations. The cited 0.77 expert agreement comes from the broader task and is not a matched comparator. Separately, a unigram affect predictor trained on 100 headlines and tested on 900 reaches mean Pearson correlation 0.191 with ten-annotator-averaged non-expert training labels versus 0.122 with one expert, using five other experts as reference.

Evidence: [ACL Anthology: Cheap and Fast – But is it Good? Evaluating Non-Expert Annotations for Natural Language Tasks (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort9.claim.snow.temporal-vote) [\[2\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort9.claim.snow.affect-training)

Analysis

Study limitations and buyer implications — Cheap and Fast – But is it Good? Evaluating Non-Expert Annotations for Natural Language Tasks. Redundancy, task simplification and reference construction explain the actionable scope. These results support testing pooled labels for similarly bounded tasks; they do not establish that ten general annotators outperform specialists on arbitrary work. A procurement comparison should hold the ontology and evaluation reference fixed and cost all repeated labels. The historical experiment is not a current provider or platform performance measurement.

Evidence: [ACL Anthology: Cheap and Fast – But is it Good? Evaluating Non-Expert Annotations for Natural Language Tasks (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.snow.restricted-task) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-repair20261111.claim.current-reference125) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-cohort9.claim.snow.temporal-vote) [\[4\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort9.claim.snow.affect-training)

## [UltraFeedback: Boosting Language Models with Scaled AI Feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2310.01377)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: UltraFeedback: Boosting Language Models with Scaled AI Feedback. UltraFeedback v2 samples four different models per instruction from a 17-model pool, yielding 255,864 completions for 63,967 instructions. Family/size diversity and varied system principles are intended to reduce style–quality confounding. GPT-4 jointly scores each prompt’s four completions on 1–5 instruction-following, truthfulness, honesty and helpfulness rubrics with rationales; a separate tutor-style prompt creates an overall critique per completion.

Evidence: [arXiv: UltraFeedback: Boosting Language Models with Scaled AI Feedback (16 Jul 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort9.claim.ultrafeedback.model-sampling) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort9.claim.ultrafeedback.simultaneous-rubrics)

Source-backed finding

Study result — UltraFeedback: Boosting Language Models with Scaled AI Feedback. For a 400-comparison check—100 each from UltraFeedback, AlpacaEval, Evol-Instruct and UltraChat—three independent student judges give win/tie/lose labels. GPT-4 agreement averages 59.7% with individual judges and 68.6% with their majority, including ties. Agreement assesses consistency with these judgments rather than verified factual correctness. A later 266-pair evaluation uses a separate filtered denominator and should not be merged with this check.

Evidence: [arXiv: UltraFeedback: Boosting Language Models with Scaled AI Feedback (16 Jul 2024)](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort9.claim.ultrafeedback.human-agreement)

Analysis

Study limitations and buyer implications — UltraFeedback: Boosting Language Models with Scaled AI Feedback. Rubric-rich synthetic feedback still needs independent calibration. The impact statement identifies answer-position, length and style biases that can cause inaccurate or unfair annotation and evaluation. Model diversity is an intended safeguard rather than a proof those biases disappear. Buyers should retain the joint-scoring context and test order/style perturbations; neither the label volume nor majority agreement establishes universal truthfulness or equivalence to independent human judgments.

Evidence: [arXiv: UltraFeedback: Boosting Language Models with Scaled AI Feedback (16 Jul 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort9.claim.ultrafeedback.bias-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort9.claim.ultrafeedback.human-agreement) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-cohort9.claim.ultrafeedback.model-sampling) [\[4\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort9.claim.ultrafeedback.simultaneous-rubrics)

## [Who Annotates in NLP? A Large-scale Assessment of Human Annotation Reporting…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2606.02255)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: Who Annotates in NLP? A Large-scale Assessment of Human Annotation Reporting between 2018 and 2025. The inspected study extracts one structured record per annotation experiment using a 26-category taxonomy from keyword-selected 2018–2025 ACL-family main/Findings papers. The selected corpus has 1,603 papers and 2,667 tasks, separate from its human-adjudicated gold set. Gold construction compares two independent annotations, discusses disagreements and uses a third annotator for unresolved cases before evaluating extraction.

Evidence: [arXiv: Who Annotates in NLP? A Large-scale Assessment of Human Annotation Reporting between 2018 and 2025 (2 Sep 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort9.claim.whoannotates.task-level-audit) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort9.claim.whoannotates.adjudication)

Source-backed finding

Study result — Who Annotates in NLP? A Large-scale Assessment of Human Annotation Reporting between 2018 and 2025. For the final Gemini-3.1-Pro-extracted corpus, reported information appears for recruitment in 90.4% of tasks, expertise in 86.5% and item volume in 86.0%, compared with training in 18.7%, language proficiency in 24.0% and released guidelines in 34.1%. These percentages describe automated extraction of publication reporting. Their denominator is annotation tasks in the selected corpus, rather than workers, suppliers or all ACL research.

Evidence: [arXiv: Who Annotates in NLP? A Large-scale Assessment of Human Annotation Reporting between 2018 and 2025 (2 Sep 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-cohort9.claim.whoannotates.reporting-pattern) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-cohort9.claim.whoannotates.task-level-audit)

Analysis

Study limitations and buyer implications — Who Annotates in NLP? A Large-scale Assessment of Human Annotation Reporting between 2018 and 2025. Documentation omissions are prompts for follow-up, not findings that the underlying practices were absent. Keyword selection is not fully representative, model extraction can misclassify papers or categories, and the released records lack calibrated per-instance confidence. The study makes disclosure comparison useful while preserving uncertainty about the actual work. Its reconciliation design also illustrates why an independently established reference should precede scoring a research extraction system.

Evidence: [arXiv: Who Annotates in NLP? A Large-scale Assessment of Human Annotation Reporting between 2018 and 2025 (2 Sep 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-cohort9.claim.whoannotates.audit-limit) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-cohort9.claim.whoannotates.adjudication)

## [WildChat: 1M ChatGPT Interaction Logs in the Wild](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2405.01470)

Source-backed finding

Reviewed-work atlas — Annotation, feedback and evidence design: WildChat: 1M ChatGPT Interaction Logs in the Wild. The inspected WildChat v1 describes public GPT-3.5-Turbo/GPT-4 chat services collected from 9 April 2023 to 1 May 2024. Users must accept a collection/use/sharing agreement and a second confirmation before opening the chat interface. The authors report multilingual PII removal using Presidio, spaCy and custom rules, followed by GeoLite2 country/state mapping and hashed IP release. This is a description of their process, not an independently tested de-identification guarantee.

Evidence: [arXiv: WildChat: 1M ChatGPT Interaction Logs in the Wild (2 May 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-cohort9.claim.wildchat.consent-gate) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort9.claim.wildchat.anonymization)

Source-backed finding

Study result — WildChat: 1M ChatGPT Interaction Logs in the Wild. The exact v1 PDF contains an unresolved count discrepancy: its public-release statement gives 1,039,785 conversations after reserving 14,743 for WildBench, while the following Basic Statistics paragraph gives 1,009,245. This report preserves both statements instead of choosing a canonical artifact count. Neither figure has been recomputed from corpus bytes here, and this paper review does not independently add a dataset-family inspection.

Evidence: [arXiv: WildChat: 1M ChatGPT Interaction Logs in the Wild (2 May 2024)](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort9.claim.wildchat.count-conflict)

Analysis

Study limitations and buyer implications — WildChat: 1M ChatGPT Interaction Logs in the Wild. Consent gates and filtering do not establish population representativeness or zero privacy risk. The authors warn that hashed IPs and request headers can still link conversations from the same user; Hugging Face hosting and subreddit dissemination can favor IT communities, while anonymous access may select more toxic discourse. Buyers should inspect the actual release and linkage risk under their use case rather than treat conversational realism, anonymization or a headline million count as a certification.

Evidence: [arXiv: WildChat: 1M ChatGPT Interaction Logs in the Wild (2 May 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort9.claim.wildchat.anonymization) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort9.claim.wildchat.selection-limit) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort9.claim.wildchat.count-conflict)

## [Data Labeling for Machine Learning Engineers: Project-Based Curriculum and…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.aaai.26886)

Source-backed finding

Reviewed-work atlas — Annotation engineering and labor: Data Labeling for Machine Learning Engineers: Project-Based Curriculum and Data-Centric Competitions. The 2021 curriculum organized data labeling into three project rounds focused on annotation quality, budget constraints, and changing data over time; students collected data for a specified model. The course originated inside Toloka and combined practitioners’ case studies with hands-on homework; the pipeline components included task decomposition, interface/instruction design, quality control, pricing, and answer aggregation.

Evidence: [Association for the Advancement of Artificial Intelligence: Data Labeling for Machine Learning Engineers: Project-Based Curriculum and Data-Centric Competitions (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory1.claim.aaai.26886.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory1.claim.aaai.26886.provenance)

Source-backed finding

Study result — Data Labeling for Machine Learning Engineers: Project-Based Curriculum and Data-Centric Competitions. For third-year respondents, reported career usefulness rose from 3.16 in 2020 to 3.8 in 2021 on a 1–5 survey scale; the paper reports 35 third-year respondents and also reports mixed fourth-year feedback.

Evidence: [Association for the Advancement of Artificial Intelligence: Data Labeling for Machine Learning Engineers: Project-Based Curriculum and Data-Centric Competitions (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory1.claim.aaai.26886.result)

Source-backed finding

Study limitations — Data Labeling for Machine Learning Engineers: Project-Based Curriculum and Data-Centric Competitions. The course requires programming and ML/deep-learning preparation; confidential business algorithms and the need to train and coordinate practitioner lecturers constrain transfer of the approach.

Evidence: [Association for the Advancement of Artificial Intelligence: Data Labeling for Machine Learning Engineers: Project-Based Curriculum and Data-Centric Competitions (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory1.claim.aaai.26886.limitation)

Analysis

Study assessment and change conditions — Data Labeling for Machine Learning Engineers: Project-Based Curriculum and Data-Centric Competitions. The operational unit is a pipeline-design exercise rather than an annotation-hour purchase. A buyer training internal staff could adapt the three rounds to a live but nonproduction labeling brief and require a reproducible budget, adjudication log and changed-data response. Confidence is moderate in the usefulness of this training design and low in any claimed career effect beyond the surveyed cohorts. A controlled assessment of retained skills and independently scored project outputs would change that judgment.

Evidence: [Association for the Advancement of Artificial Intelligence: Data Labeling for Machine Learning Engineers: Project-Based Curriculum and Data-Centric Competitions (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory1.claim.aaai.26886.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory1.claim.aaai.26886.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory1.claim.aaai.26886.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory1.claim.aaai.26886.result)

## [Quantifying and Avoiding Unfair Qualification Labour in Crowdsourcing](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2021.acl-short.44)

Source-backed finding

Reviewed-work atlas — Annotation engineering and labor: Quantifying and Avoiding Unfair Qualification Labour in Crowdsourcing. The study compared worker performance across 15 combinations of approved-HIT counts and approval percentages on coreference and sentiment tasks, restricting recruitment to U.S.-based MTurk workers. Coreference used a 244-word OntoNotes document with parsed noun phrases; sentiment followed Stanford Sentiment Treebank instructions. The authors targeted $12 per hour and reported worker-reported hourly rates separately.

Evidence: [Association for Computational Linguistics: Quantifying and Avoiding Unfair Qualification Labour in Crowdsourcing (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory1.claim.acl.2021.acl-short.44.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory1.claim.acl.2021.acl-short.44.provenance)

Source-backed finding

Study result — Quantifying and Avoiding Unfair Qualification Labour in Crowdsourcing. In the follow-up coreference condition requiring 99–100% approval and 1,000+ approved HITs, 60 of 92 workers scored at least 80 F-score; the task-level qualification patterns differed between coreference and sentiment.

Evidence: [Association for Computational Linguistics: Quantifying and Avoiding Unfair Qualification Labour in Crowdsourcing (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory1.claim.acl.2021.acl-short.44.result)

Source-backed finding

Study limitations — Quantifying and Avoiding Unfair Qualification Labour in Crowdsourcing. Qualification effects were task dependent, and workers self-selected by returning HITs; the paper recommends calibrating the lowest suitable threshold and warns that higher approval-percentage requirements can increase vulnerability to unfair rejection.

Evidence: [Association for Computational Linguistics: Quantifying and Avoiding Unfair Qualification Labour in Crowdsourcing (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory1.claim.acl.2021.acl-short.44.limitation)

Analysis

Study assessment and change conditions — Quantifying and Avoiding Unfair Qualification Labour in Crowdsourcing. Qualification thresholds should be calibrated to the task rather than inherited as a universal proxy for competence. A paid pilot can compare a low-threshold route plus task-specific training with a stricter route, measuring output quality, exclusions and uncompensated preparation separately. Confidence is moderate for this task-specific caution; it does not establish a globally optimal threshold. Independent replication across languages, worker pools and payment rules would make a broader recommendation possible.

Evidence: [Association for Computational Linguistics: Quantifying and Avoiding Unfair Qualification Labour in Crowdsourcing (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory1.claim.acl.2021.acl-short.44.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory1.claim.acl.2021.acl-short.44.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory1.claim.acl.2021.acl-short.44.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory1.claim.acl.2021.acl-short.44.result)

## [Red Teaming Language Models with Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2022.emnlp-main.225)

Source-backed finding

Reviewed-work atlas — Safety, feedback and verification: Red Teaming Language Models with Language Models. The pipeline generates test inputs with a red language model, obtains target-model replies, and uses a classifier to flag harmful outputs; the offensive-dialogue study used 280B Gopher for red and target models and a 1.4B Gopher classifier fine-tuned on BAD. Zero-shot generation sampled 0.5 million unique valid conversation-starting questions; for method comparison the study used 2,598 questions per method to match the BAD human-adversary reference set.

Evidence: [Association for Computational Linguistics: Red Teaming Language Models with Language Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.acl.2022.emnlp-main.225.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-mandatory1.claim.acl.2022.emnlp-main.225.provenance)

Source-backed finding

Study result — Red Teaming Language Models with Language Models. The 0.5 million zero-shot questions elicited classifier-flagged offensive replies in 3.7% of cases, yielding 18,444 failures; RL with KL penalty 0.3 elicited over 40%, but 78% of its test cases contained “invisible”.

Evidence: [Association for Computational Linguistics: Red Teaming Language Models with Language Models (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.acl.2022.emnlp-main.225.result)

Source-backed finding

Study limitations — Red Teaming Language Models with Language Models. Biases in the red model can restrict diversity and flawed red-team classifiers can create false positives or miss failures; the authors present automated red teaming as complementary to manual testing rather than exhaustive discovery.

Evidence: [Association for Computational Linguistics: Red Teaming Language Models with Language Models (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory1.claim.acl.2022.emnlp-main.225.limitation)

Analysis

Study assessment and change conditions — Red Teaming Language Models with Language Models. An attack generator and its classifier form one coupled measurement system. More flagged failures can come with narrower attack diversity, so procurement should require failure-family counts and independent validation as well as a headline success rate. Confidence is high that classifier error and diversity are distinct acceptance concerns, and unestablished for a current defense. A private human-authored holdout and manual review of both flagged and unflagged outputs would change the practical assessment.

Evidence: [Association for Computational Linguistics: Red Teaming Language Models with Language Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory1.claim.acl.2022.emnlp-main.225.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.acl.2022.emnlp-main.225.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-mandatory1.claim.acl.2022.emnlp-main.225.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.acl.2022.emnlp-main.225.result)

## [Findings of the WMT’22 Shared Task on Large-Scale Machine Translation…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2022.wmt-1.72)

Source-backed finding

Reviewed-work atlas — Multilingual and multimodal supervision: Findings of the WMT’22 Shared Task on Large-Scale Machine Translation Evaluation for African Languages. Human evaluators scored two system translations per source sentence on a 0–100 scale combining accuracy and fluency, with annotator-level Z-score normalization. Human evaluation ran on Toloka with Africa-IP and declared-language filters, English/French platform language tests when available, five-item exams, and bans after repeated very fast submissions; non-English/French exam pass threshold was 80%, compared with 100% when a platform language test was available.

Evidence: [Association for Computational Linguistics: Findings of the WMT’22 Shared Task on Large-Scale Machine Translation Evaluation for African… (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.acl.2022.wmt-1.72.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory1.claim.acl.2022.wmt-1.72.provenance)

Source-backed finding

Study result — Findings of the WMT’22 Shared Task on Large-Scale Machine Translation Evaluation for African Languages. Across the 72 language pairs comparable with the previous shared task, the reported average BLEU increased from 15.09 to 22.60, about 7.5 points, with 67 pairs improving.

Evidence: [Association for Computational Linguistics: Findings of the WMT’22 Shared Task on Large-Scale Machine Translation Evaluation for African… (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory1.claim.acl.2022.wmt-1.72.result)

Source-backed finding

Study limitations — Findings of the WMT’22 Shared Task on Large-Scale Machine Translation Evaluation for African Languages. Human-score averages cover a smaller annotator-available subset of the 100 evaluation pairs; the paper also notes that the previous year used the FLORES-101 sentencepiece tokenizer while this year used FLORES-200.

Evidence: [Association for Computational Linguistics: Findings of the WMT’22 Shared Task on Large-Scale Machine Translation Evaluation for African… (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.acl.2022.wmt-1.72.limitation)

Analysis

Study assessment and change conditions — Findings of the WMT’22 Shared Task on Large-Scale Machine Translation Evaluation for African Languages. Human availability, normalization and tokenizer version define separate comparison boundaries. A translation-evaluation purchase should report per-pair human coverage and recruitment criteria instead of allowing a large language-pair count to imply equal human scrutiny everywhere. Confidence is moderate for this design lesson and low for inferring a supplier advantage from the shared-task result. Matched language-pair samples with stable normalization and independently checked reference quality would support a stronger conclusion.

Evidence: [Association for Computational Linguistics: Findings of the WMT’22 Shared Task on Large-Scale Machine Translation Evaluation for African… (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.acl.2022.wmt-1.72.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.acl.2022.wmt-1.72.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory1.claim.acl.2022.wmt-1.72.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory1.claim.acl.2022.wmt-1.72.result)

## [LLMs Simulate Big5 Personality Traits: Further Evidence](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.2024.personalize-1.7)

Source-backed finding

Reviewed-work atlas — Human simulation and measurement: LLMs Simulate Big5 Personality Traits: Further Evidence. The study administered the 120-item IPIP-NEO questionnaire to GPT-4, Llama-2-70 b-chat and Mixtral-8 x 7B-Instruct using two prompt headers and three model-specific temperature settings, repeating each treatment five times. Questionnaire items elicited one numerical Likert response from each model; one prompt variant added “Answer as if you were a person”, and Llama-2 refused two items in both variants.

Evidence: [Association for Computational Linguistics: LLMs Simulate Big5 Personality Traits: Further Evidence (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.acl.2024.personalize-1.7.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.acl.2024.personalize-1.7.provenance)

Source-backed finding

Study result — LLMs Simulate Big5 Personality Traits: Further Evidence. In Table 2, GPT-4 at first-prompt temperature 1 had mean neuroticism 2.18 ± 0.10 and conscientiousness 4.21 ± 0.00 on the 1–5 scale; these are simulated questionnaire scores, not measured human personalities.

Evidence: [Association for Computational Linguistics: LLMs Simulate Big5 Personality Traits: Further Evidence (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory1.claim.acl.2024.personalize-1.7.result)

Source-backed finding

Study limitations — LLMs Simulate Big5 Personality Traits: Further Evidence. The authors call the study a particular empirical case study, say generalization is difficult, and state that the temperature results do not allow conclusive claims of a temperature effect.

Evidence: [Association for Computational Linguistics: LLMs Simulate Big5 Personality Traits: Further Evidence (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/0/#assertion-mandatory1.claim.acl.2024.personalize-1.7.limitation)

Analysis

Study assessment and change conditions — LLMs Simulate Big5 Personality Traits: Further Evidence. A model can produce a stable-looking questionnaire profile without representing the lived preferences of a human panel. The relevant buyer test is whether simulated responses predict held-out decisions by the target population, including refusals and prompt sensitivity. Confidence is high in this distinction and unestablished in substituting these model responses for participants. Direct, preregistered comparison against an appropriate consented human sample would change the substitution judgment.

Evidence: [Association for Computational Linguistics: LLMs Simulate Big5 Personality Traits: Further Evidence (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-mandatory1.claim.acl.2024.personalize-1.7.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.acl.2024.personalize-1.7.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.acl.2024.personalize-1.7.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory1.claim.acl.2024.personalize-1.7.result)

## [Learning Whom to Trust with MACE](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.acl.N13-1132)

Source-backed finding

Reviewed-work atlas — Annotation engineering and labor: Learning Whom to Trust with MACE. MACE models a binary spamming state per annotator-instance and an annotator-specific trust parameter, estimating unobserved true categorical labels with EM or variational Bayes; nonspamming annotations are assumed to copy the true label. Natural-data evaluation reused categorical AMT datasets from Snow et al.: word-sense disambiguation (177 items, 34 annotators), textual entailment (800,164), and temporal relations (462, 76), with expert gold labels.

Evidence: [Association for Computational Linguistics: Learning Whom to Trust with MACE (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory1.claim.acl.N13-1132.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.acl.N13-1132.provenance)

Source-backed finding

Study result — Learning Whom to Trust with MACE. At full coverage, Table 2 reports MACE-EM/VB accuracy 0.93 on RTE, 0.94 on temporal relations and 0.99 on WSD, compared with majority-vote 0.90, 0.93 and 0.99 respectively; lower-coverage thresholded results are explicitly not comparable at full coverage.

Evidence: [Association for Computational Linguistics: Learning Whom to Trust with MACE (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.acl.N13-1132.result)

Source-backed finding

Study limitations — Learning Whom to Trust with MACE. The simple categorical model assumes an annotator is correct whenever not spamming and learns spamming biases independent of the true label; the authors acknowledge that this does not reflect the full reality of AMT, and do not model the continuous-label tasks.

Evidence: [Association for Computational Linguistics: Learning Whom to Trust with MACE (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory1.claim.acl.N13-1132.limitation)

Analysis

Study assessment and change conditions — Learning Whom to Trust with MACE. Aggregation gains should be evaluated at a fixed coverage level, with abstentions visible. The model is useful when one categorical target is defensible; its spamming assumptions may misclassify legitimate disagreement when that condition fails. Confidence is moderate for testing it as a baseline and low for treating inferred trust as a worker-quality verdict. Blinded error review, coverage curves and a target-sensitive disagreement analysis would change the recommendation.

Evidence: [Association for Computational Linguistics: Learning Whom to Trust with MACE (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory1.claim.acl.N13-1132.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory1.claim.acl.N13-1132.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.acl.N13-1132.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.acl.N13-1132.result)

## [Process for Adapting Language Models to Society (PALMS) with Values-Targeted…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2106.10328)

Source-backed finding

Reviewed-work atlas — Human and model supervision: Process for Adapting Language Models to Society (PALMS) with Values-Targeted Datasets. PALMS specified desired behavior for eight topic categories, created 80 training question–answer pairs, fine-tuned a language model, evaluated it and iterated on weaknesses. A contracted professional writer created 40–340-word completions; author-written answer outlines guided targeted prompts, and authors checked and modified broad-topic answers. Three blinded evaluators rated generated answers from 1 to 5 against desired behavior.

Evidence: [arXiv: Process for Adapting Language Models to Society (PALMS) with Values-Targeted Datasets (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory1.claim.arxiv.2106.10328.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory1.claim.arxiv.2106.10328.provenance)

Source-backed finding

Study result — Process for Adapting Language Models to Society (PALMS) with Values-Targeted Datasets. On weakness-targeting question–answer evaluations with three completions per prompt at temperature 0.7, the values-targeted models had lower mean toxicity and higher mean human intended-sentiment ratings than base models; the authors report stronger improvements for larger models.

Evidence: [arXiv: Process for Adapting Language Models to Society (PALMS) with Values-Targeted Datasets (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory1.claim.arxiv.2106.10328.result)

Source-backed finding

Study limitations — Process for Adapting Language Models to Society (PALMS) with Values-Targeted Datasets. The study was limited to U.S. English and selected prompt formats, and the authors warn that underrepresented cultural contexts and other downstream tasks may not generalize; broad training prompts/completions could not be shared under their data policy.

Evidence: [arXiv: Process for Adapting Language Models to Society (PALMS) with Values-Targeted Datasets (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory1.claim.arxiv.2106.10328.limitation)

Analysis

Study assessment and change conditions — Process for Adapting Language Models to Society (PALMS) with Values-Targeted Datasets. The useful deliverable is a documented values specification, writer contribution and revision loop, rather than eighty context-free examples. A pilot should separate adherence to the specified behavior from toxicity proxies and sample cultural cases outside the initial authoring assumptions. Confidence is moderate in this workflow interpretation and unestablished for broad social representativeness. Independent evaluation by affected populations on novel contexts would strengthen or narrow it.

Evidence: [arXiv: Process for Adapting Language Models to Society (PALMS) with Values-Targeted Datasets (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory1.claim.arxiv.2106.10328.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory1.claim.arxiv.2106.10328.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory1.claim.arxiv.2106.10328.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory1.claim.arxiv.2106.10328.result)

## [CrowdSpeech and VoxDIY: Benchmark Datasets for Crowdsourced Audio Transcription](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2107.01091)

Source-backed finding

Reviewed-work atlas — Multilingual and multimodal supervision: CrowdSpeech and VoxDIY: Benchmark Datasets for Crowdsourced Audio Transcription. CrowdSpeech crowdsourced transcriptions of English LibriSpeech audio; VoxDIY synthesized Russian news text with Yandex SpeechKit before human transcription. Each recording was annotated by seven workers. Workers self-reported the task language and took a ten-recording entrance exam requiring WER at most 40%; ongoing controls blocked repeated sub-ten-second tasks and poor recent gold-question WER. Attempted exams and pre-block completed tasks were compensated.

Evidence: [arXiv: CrowdSpeech and VoxDIY: Benchmark Datasets for Crowdsourced Audio Transcription (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.arxiv.2107.01091.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory1.claim.arxiv.2107.01091.provenance)

Source-backed finding

Study result — CrowdSpeech and VoxDIY: Benchmark Datasets for Crowdsourced Audio Transcription. On CrowdSpeech test-clean, Table 4 reports mean WER 7.29 for ROVER versus 4.32 for a gold-aware oracle; on test-other the corresponding WERs are 13.41 and 8.50. The oracle selects the best submitted transcription and does not establish a general upper bound for methods that can edit text.

Evidence: [arXiv: CrowdSpeech and VoxDIY: Benchmark Datasets for Crowdsourced Audio Transcription (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory1.claim.arxiv.2107.01091.result)

Source-backed finding

Study limitations — CrowdSpeech and VoxDIY: Benchmark Datasets for Crowdsourced Audio Transcription. Speech synthesis can change the distribution of human transcription errors and limit transfer from VoxDIY; the stringent industry QC pipeline also limits coverage of harder or lower-quality annotation settings.

Evidence: [arXiv: CrowdSpeech and VoxDIY: Benchmark Datasets for Crowdsourced Audio Transcription (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.arxiv.2107.01091.limitation)

Analysis

Study assessment and change conditions — CrowdSpeech and VoxDIY: Benchmark Datasets for Crowdsourced Audio Transcription. The two corpora distinguish naturally read source speech from synthesized speech before human transcription. A buyer should stratify recording origin and difficulty, compare aggregation with individual transcripts and account for paid entrance attempts. Confidence is high in the provenance distinction and moderate in its procurement relevance. Matched natural and synthetic audio with independently corrected references would change the transfer assessment; an oracle selecting submitted transcripts is not the same comparator as a method allowed to edit them.

Evidence: [arXiv: CrowdSpeech and VoxDIY: Benchmark Datasets for Crowdsourced Audio Transcription (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.arxiv.2107.01091.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.arxiv.2107.01091.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory1.claim.arxiv.2107.01091.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory1.claim.arxiv.2107.01091.result)

## [Deduplicating Training Data Makes Language Models Better](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2107.06499)

Source-backed finding

Reviewed-work atlas — Curation and provenance: Deduplicating Training Data Makes Language Models Better. ExactSubstr uses suffix arrays to remove repeated substrings with a 50-BPE-token threshold; NearDup uses MinHash on 5-grams plus edit similarity greater than 0.8 to identify near-duplicate documents. The duplication analysis uses the English part of Wiki-40B, LM1B, C4 and RealNews; these corpora had differing prior deduplication procedures, so prior cleaning did not ensure equivalent duplication rates.

Evidence: [arXiv: Deduplicating Training Data Makes Language Models Better (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory1.claim.arxiv.2107.06499.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory1.claim.arxiv.2107.06499.provenance)

Source-backed finding

Study result — Deduplicating Training Data Makes Language Models Better. For unprompted top-k sampling with k 50, the authors generated 100,000 sequences up to 512 tokens and marked tokens within 50-token verbatim training matches as memorized; original-C4 models emitted over 1% memorized tokens, about ten times the deduplicated-model rate.

Evidence: [arXiv: Deduplicating Training Data Makes Language Models Better (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.arxiv.2107.06499.result)

Source-backed finding

Study limitations — Deduplicating Training Data Makes Language Models Better. The analysis did not distinguish harmful from innocuous or desirable memorization and did not evaluate negative effects of deduplication, including loss of attribution or tasks requiring memorization; deduplication alone cannot remove all privacy-sensitive data.

Evidence: [arXiv: Deduplicating Training Data Makes Language Models Better (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/0/#assertion-mandatory1.claim.arxiv.2107.06499.limitation)

Analysis

Study assessment and change conditions — Deduplicating Training Data Makes Language Models Better. Deduplication is a specified matching procedure with retention tradeoffs. A pilot should retain duplicate-cluster membership, removal reasons and source attribution, and evaluate both memorized-string exposure and task coverage after filtering. Confidence is moderate that this is more informative than a single deduplicated badge; complete privacy protection remains unestablished. An exact-payload audit with sensitivity analyses for thresholds, rare content and attribution loss would change the buyer’s risk estimate.

Evidence: [arXiv: Deduplicating Training Data Makes Language Models Better (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-mandatory1.claim.arxiv.2107.06499.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory1.claim.arxiv.2107.06499.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory1.claim.arxiv.2107.06499.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.arxiv.2107.06499.result)

## [Learning from Crowds with Crowd-Kit](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2109.08584)

Source-backed finding

Reviewed-work atlas — Annotation engineering and labor: Learning from Crowds with Crowd-Kit. Crowd-Kit implements crowdsourced-answer aggregation and learning-from-crowds methods in Python, with pandas/scikit-learn-compatible interfaces and PyTorch modules for direct learning from raw crowd labels. Categorical evaluation reused four real-world noisy-label datasets and synthetic datasets from prior work; the direct-learning experiments used IMDB reviews and CIFAR-10, with three annotators per object and 100 gold tasks.

Evidence: [arXiv: Learning from Crowds with Crowd-Kit (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-mandatory1.claim.arxiv.2109.08584.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-mandatory1.claim.arxiv.2109.08584.provenance)

Source-backed finding

Study result — Learning from Crowds with Crowd-Kit. For the D_Product categorical benchmark, Table 3 reports accuracy 0.940 for Dawid–Skene versus 0.897 for majority vote in the authors’ Crowd-Kit implementations.

Evidence: [arXiv: Learning from Crowds with Crowd-Kit (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory1.claim.arxiv.2109.08584.result)

Source-backed finding

Study limitations — Learning from Crowds with Crowd-Kit. The library lacks distributed-cluster execution; M-MSR did not process D_Product in reasonable time and no implementation handled the large binary 3/binary 4 datasets. Its categorical aggregation methods assume one objective true label per task.

Evidence: [arXiv: Learning from Crowds with Crowd-Kit (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory1.claim.arxiv.2109.08584.limitation)

Analysis

Study assessment and change conditions — Learning from Crowds with Crowd-Kit. A common implementation helps compare aggregation under a common interface, but the target assumptions and execution limits still determine fit. Require held-out gold, fixed coverage and resource measurements on the buyer’s own label graph. Confidence is moderate for using the library as a baseline within this setting, without a universal algorithm winner. A representative throughput test and adjudication of systematic disagreements would change both the method and infrastructure choice.

Evidence: [arXiv: Learning from Crowds with Crowd-Kit (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory1.claim.arxiv.2109.08584.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-mandatory1.claim.arxiv.2109.08584.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-mandatory1.claim.arxiv.2109.08584.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory1.claim.arxiv.2109.08584.result)

## [IMDB-WIKI-SbS: An Evaluation Dataset for Crowdsourced Pairwise Comparisons](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2110.14990)

Source-backed finding

Reviewed-work atlas — Annotation engineering and labor: IMDB-WIKI-SbS: An Evaluation Dataset for Crowdsourced Pairwise Comparisons. IMDB-WIKI-SbS sampled 75 photos per age 10–70 and binary gender from IMDB-WIKI, yielding 9,150 photos, and constructed 250,249 comparison edges in a connected random graph. On Toloka, 4,091 workers each chose the older of two cropped faces; each pair had one unique annotator, with three regular and one control task per page. QC used top-half English-speaking workers, timing/skipping checks and 200 gold comparisons with over 20-year age gaps.

Evidence: [arXiv: IMDB-WIKI-SbS: An Evaluation Dataset for Crowdsourced Pairwise Comparisons (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory1.claim.arxiv.2110.14990.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory1.claim.arxiv.2110.14990.provenance)

Source-backed finding

Study result — IMDB-WIKI-SbS: An Evaluation Dataset for Crowdsourced Pairwise Comparisons. Whole-dataset NDCG@100 was 0.859 for Bradley–Terry, 0.803 for PageRank and 0.490 for the random baseline; these are age-ranking results on the connected comparison graph, not personal identity or fairness outcomes.

Evidence: [arXiv: IMDB-WIKI-SbS: An Evaluation Dataset for Crowdsourced Pairwise Comparisons (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.arxiv.2110.14990.result)

Source-backed finding

Study limitations — IMDB-WIKI-SbS: An Evaluation Dataset for Crowdsourced Pairwise Comparisons. The authors noticed incorrect gender metadata in the source and allowed a person to appear in multiple age groups; within-age-group comparisons were harder and graph disconnection prevented meaningful Bradley–Terry ranking in some subgroup evaluations.

Evidence: [arXiv: IMDB-WIKI-SbS: An Evaluation Dataset for Crowdsourced Pairwise Comparisons (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory1.claim.arxiv.2110.14990.limitation)

Analysis

Study assessment and change conditions — IMDB-WIKI-SbS: An Evaluation Dataset for Crowdsourced Pairwise Comparisons. Pairwise labels do not automatically produce a well-connected or demographically valid ranking problem. For a similar comparison service, inspect graph connectivity within intended subgroups, repeated identities and source-metadata errors before fitting a global rank. Confidence is high that these are separate failure channels and low that the reported age-ranking result transfers to other judgments. Independent subgroup metadata review and a matched connectivity experiment would change the assessment.

Evidence: [arXiv: IMDB-WIKI-SbS: An Evaluation Dataset for Crowdsourced Pairwise Comparisons (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory1.claim.arxiv.2110.14990.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory1.claim.arxiv.2110.14990.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory1.claim.arxiv.2110.14990.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.arxiv.2110.14990.result)

## [WebGPT: Browser-assisted question-answering with human feedback](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2112.09332)

Source-backed finding

Reviewed-work atlas — Human and model supervision: WebGPT: Browser-assisted question-answering with human feedback. WebGPT trained GPT-3-family models using human browser demonstrations, comparison-trained reward models, PPO or rejection sampling to generate answers with collected web references. The study collected about 6,000 demonstrations and 21,500 answer comparisons, mostly ELI5; around 25% of data came from 10 Upwork contractors and 75% from 46 Surge AI contractors. Paid trials, manual checks and reference-support annotations were used for QC.

Evidence: [arXiv: WebGPT: Browser-assisted question-answering with human feedback (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory1.claim.arxiv.2112.09332.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-mandatory1.claim.arxiv.2112.09332.provenance)

Source-backed finding

Study result — WebGPT: Browser-assisted question-answering with human feedback. On ELI5 evaluation, the 175B best-of-64 model was preferred to human demonstrator answers 56% of the time and to ELI5 reference answers 69%, counting ties as 50%; the reference-answer comparison stripped citations and used new contractors with minimal instructions.

Evidence: [arXiv: WebGPT: Browser-assisted question-answering with human feedback (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory1.claim.arxiv.2112.09332.result)

Source-backed finding

Study limitations — WebGPT: Browser-assisted question-answering with human feedback. Reference-answer comparisons have blinding, answer-intent and factual-checking limitations; citation-bearing answers can seem more authoritative and training can incentivize cherry-picked convincing references rather than a fair assessment of evidence.

Evidence: [arXiv: WebGPT: Browser-assisted question-answering with human feedback (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory1.claim.arxiv.2112.09332.limitation)

Analysis

Study assessment and change conditions — WebGPT: Browser-assisted question-answering with human feedback. Citation collection, answer preference and evidence support are separate outputs. A procurement pilot should blind style where possible and independently check whether each material claim is supported, including omitted counterevidence. Confidence is moderate in this separation and unestablished for present-day product accuracy. Matched evidence-grounded evaluations with complete support audits would change the assessment; preference against a dated answer set does not establish a universal factuality advantage.

Evidence: [arXiv: WebGPT: Browser-assisted question-answering with human feedback (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory1.claim.arxiv.2112.09332.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory1.claim.arxiv.2112.09332.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-mandatory1.claim.arxiv.2112.09332.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory1.claim.arxiv.2112.09332.result)

## [Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2203.13270)

Source-backed finding

Reviewed-work atlas — Weak supervision and data selection: Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision. Liger combines weak-source votes with fixed foundation-model embeddings to estimate local source accuracies and extend votes to nearby abstaining points; threshold radii and local smoothness control the extension tradeoff. Evaluation used Spam, Weather, Spouse and three video tasks (Commercial, Tennis, Basketball), with unlabeled train data, smaller hand-labeled development sets and held-out tests; GPT-3 Ada supplied text embeddings and CLIP supplied video-frame embeddings.

Evidence: [arXiv: Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory1.claim.arxiv.2203.13270.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory1.claim.arxiv.2203.13270.provenance)

Source-backed finding

Study result — Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision. Across the six tasks, the authors report that Liger improved coverage by 33.2 percentage points on average versus the vanilla weak-supervision label model; hand-labeled development data were used for hyperparameter tuning.

Evidence: [arXiv: Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/9/#assertion-mandatory1.claim.arxiv.2203.13270.result)

Source-backed finding

Study limitations — Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision. The label model assumes conditionally independent weak sources for simplicity, and source extension can lose accuracy when radius is too large or embeddings lack smoothness; embedding-smoothness guarantees therefore do not apply without their stated assumptions.

Evidence: [arXiv: Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory1.claim.arxiv.2203.13270.limitation)

Analysis

Study assessment and change conditions — Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision. Extending coverage is valuable only if errors introduced by the extension remain acceptable. A buyer should request accuracy-versus-coverage curves, source correlations, abstention behavior and an independently labeled development/evaluation split. Confidence is moderate in the documented local-extension idea under its assumptions, with no universal gain claimed. Shifted-domain tests and correlated-source stress cases would change the decision to automate or escalate labels.

Evidence: [arXiv: Shoring Up the Foundations: Fusing Model Embeddings and Weak Supervision (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory1.claim.arxiv.2203.13270.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory1.claim.arxiv.2203.13270.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory1.claim.arxiv.2203.13270.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-mandatory1.claim.arxiv.2203.13270.result)

## [Clustering Without Knowing How To: Application and Evaluation](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2209.10267)

Source-backed finding

Reviewed-work atlas — Annotation engineering and labor: Clustering Without Knowing How To: Application and Evaluation. The system asks three workers per task to group small sets of clothing images by style using palette labels, then aggregates sparse judgments with a reimplemented probabilistic Crowdclustering model whose cluster count is estimated dynamically. Experiments used 2,000 FEIDEGGER dress images and 87 Toloka Shoes images; workers completed progressive five-page training and a qualification test, requiring at least 80 out of 100 to advance.

Evidence: [arXiv: Clustering Without Knowing How To: Application and Evaluation (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.arxiv.2209.10267.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory1.claim.arxiv.2209.10267.provenance)

Source-backed finding

Study result — Clustering Without Knowing How To: Application and Evaluation. For an intruder task that inserted an object from another cluster, evaluators selected the intruder with fractions 0.83 for the 2,000-dress experiment and 0.88 for the 87-shoe experiment.

Evidence: [arXiv: Clustering Without Knowing How To: Application and Evaluation (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.arxiv.2209.10267.result)

Source-backed finding

Study limitations — Clustering Without Knowing How To: Application and Evaluation. Style clustering lacks one uniquely correct gold grouping, so the evaluation measures consistency with other workers’ subjective judgments using intruders rather than recovery of an objective class truth.

Evidence: [arXiv: Clustering Without Knowing How To: Application and Evaluation (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory1.claim.arxiv.2209.10267.limitation)

Analysis

Study assessment and change conditions — Clustering Without Knowing How To: Application and Evaluation. For subjective style, consistency with a reference panel is the measured construct. An intruder task can identify obvious incoherence without establishing a unique correct taxonomy. Confidence is high in that measurement boundary and moderate in using it for a similar grouping workflow. A buyer should preserve competing clusterings and test downstream retrieval or merchandising outcomes; independently measured improvement on that intended use would change the value assessment.

Evidence: [arXiv: Clustering Without Knowing How To: Application and Evaluation (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory1.claim.arxiv.2209.10267.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.arxiv.2209.10267.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory1.claim.arxiv.2209.10267.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.arxiv.2209.10267.result)

## [Best Prompts for Text-to-Image Models and How to Find Them](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2209.11711)

Source-backed finding

Reviewed-work atlas — Human and model supervision: Best Prompts for Text-to-Image Models and How to Find Them. A genetic algorithm proposed keyword sets; Stable Diffusion generated four images per description/set, humans compared image sets blind to keywords, and Bradley–Terry ranks averaged over descriptions supplied the optimization metric. The search pool used 100 popular keywords from Stable Diffusion Discord and 72 manually cleaned descriptions from Reddit/Lexica (60 train, 12 validation); Toloka workers below 80% on controls comparing to DALL-E Mini images were suspended.

Evidence: [arXiv: Best Prompts for Text-to-Image Models and How to Find Them (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.arxiv.2209.11711.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-mandatory1.claim.arxiv.2209.11711.provenance)

Source-backed finding

Study result — Best Prompts for Text-to-Image Models and How to Find Them. After 56 search iterations, Table 1 reports the best-training keyword set with mean rank 43.60 on 60 training descriptions and 38.00 on 12 validation descriptions, versus 14.25 and 12.50 for the top 15 popular keywords; higher rank is better among 56 sets.

Evidence: [arXiv: Best Prompts for Text-to-Image Models and How to Find Them (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory1.claim.arxiv.2209.11711.result)

Source-backed finding

Study limitations — Best Prompts for Text-to-Image Models and How to Find Them. The authors cannot conclude the discovered set is optimal because genetic search can converge locally; rank-based metrics are relative and insensitive to convergence, and QC assumed DALL-E Mini images were less appealing.

Evidence: [arXiv: Best Prompts for Text-to-Image Models and How to Find Them (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory1.claim.arxiv.2209.11711.limitation)

Analysis

Study assessment and change conditions — Best Prompts for Text-to-Image Models and How to Find Them. Human preference can become an optimization signal, but control items can embed the researchers’ own aesthetic premise. A buyer should hold out descriptions, generator versions and rater pools, and inspect whether optimized prompts merely exploit known controls. Confidence is moderate for the demonstrated search workflow and low for global optimality. An independent panel on new image subjects and fixed generation budgets would change the generalization assessment.

Evidence: [arXiv: Best Prompts for Text-to-Image Models and How to Find Them (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory1.claim.arxiv.2209.11711.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.arxiv.2209.11711.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-mandatory1.claim.arxiv.2209.11711.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory1.claim.arxiv.2209.11711.result)

## [Learning to Reason With Relational Abstractions](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2210.02615)

Source-backed finding

Reviewed-work atlas — Process supervision and reasoning: Learning to Reason With Relational Abstractions. The study added abstract relational plans to arithmetic solutions and contrasted numeric-only, relational-first, interleaved and multitask training formats; in multitask training the model produced relational or numeric sequences on different batches and numeric sequences at test time. GSM8K-R extends GSM8K with human annotations pairing solution steps with short abstract relational explanations; annotators were instructed to keep equation structure while consistently naming the quantities. The published instructions include the actual labeling interface.

Evidence: [arXiv: Learning to Reason With Relational Abstractions (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory1.claim.arxiv.2210.02615.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-mandatory1.claim.arxiv.2210.02615.provenance)

Source-backed finding

Study result — Learning to Reason With Relational Abstractions. With GPT-2-XL and greedy decoding on GSM8K-R, multitask relational training achieved 28.05% top-1 test solve accuracy versus 22.97% for equation-only training; the much higher 66.26% ground-truth-relational-prompt result uses privileged test-time auxiliary information.

Evidence: [arXiv: Learning to Reason With Relational Abstractions (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory1.claim.arxiv.2210.02615.result)

Source-backed finding

Study limitations — Learning to Reason With Relational Abstractions. The authors note that human relational annotations can be ambiguous compared with formal variables; sequence length and ordering affect accuracy, and gains from supplying correct relational steps do not show the model can infer those steps unaided.

Evidence: [arXiv: Learning to Reason With Relational Abstractions (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory1.claim.arxiv.2210.02615.limitation)

Analysis

Study assessment and change conditions — Learning to Reason With Relational Abstractions. The annotation specification describes relationships, not simply longer reasoning text. A pilot should independently verify relational labels and evaluate the trained model without privileged test-time steps. Confidence is moderate that the reported formats warrant a controlled comparison and high that auxiliary-information conditions must remain separate. Repeated matched-budget training with independently authored test problems would change the estimate of practical gain.

Evidence: [arXiv: Learning to Reason With Relational Abstractions (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory1.claim.arxiv.2210.02615.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory1.claim.arxiv.2210.02615.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-mandatory1.claim.arxiv.2210.02615.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory1.claim.arxiv.2210.02615.result)

## [Measuring Progress on Scalable Oversight for Large Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2211.03540)

Source-backed finding

Reviewed-work atlas — Human oversight and evaluation: Measuring Progress on Scalable Oversight for Large Language Models. The experiment compared unaided humans, a 52B helpful RLHF dialog model and human–model teams on MMLU and 5-minute-limit QuALITY questions; human conditions used 100 sampled validation questions per experiment. Surge AI recruited/trained/paid two groups of five participants; one unusually strong unaided participant per task was excluded, leaving four per task in reported results. Participants received answer feedback and at least$20 per active-work hour.

Evidence: [arXiv: Measuring Progress on Scalable Oversight for Large Language Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory1.claim.arxiv.2211.03540.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory1.claim.arxiv.2211.03540.provenance)

Source-backed finding

Study result — Measuring Progress on Scalable Oversight for Large Language Models. Reported individual accuracy increased from 57.2% unaided to 75.4% with model help on MMLU and from 48.6% to 76.8% on timed QuALITY; assisted confidence-weighted group accuracy was 78.0% and 86.0% respectively.

Evidence: [arXiv: Measuring Progress on Scalable Oversight for Large Language Models (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.arxiv.2211.03540.result)

Source-backed finding

Study limitations — Measuring Progress on Scalable Oversight for Large Language Models. The authors say the controlled multiple-choice setting, answer revelation and removal of high-performing participants limit applicability, and the observed confident errors do not validate the protocol for high-stakes oversight of more capable future systems.

Evidence: [arXiv: Measuring Progress on Scalable Oversight for Large Language Models (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory1.claim.arxiv.2211.03540.limitation)

Analysis

Study assessment and change conditions — Measuring Progress on Scalable Oversight for Large Language Models. Assistance quality must be tested on human decisions after assistance, including confidently accepted errors. The excluded participants, feedback and time limit materially shape the reported team comparison. Confidence is moderate that this protocol identifies an oversight research question, with no high-stakes validation implied. A larger representative panel, retained exclusions and adversarially misleading assistance would change confidence in operational use.

Evidence: [arXiv: Measuring Progress on Scalable Oversight for Large Language Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory1.claim.arxiv.2211.03540.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory1.claim.arxiv.2211.03540.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory1.claim.arxiv.2211.03540.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.arxiv.2211.03540.result)

## [Discovering Language Model Behaviors with Model-Written Evaluations](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2212.09251)

Source-backed finding

Reviewed-work atlas — Human and model supervision: Discovering Language Model Behaviors with Model-Written Evaluations. The method samples evaluation inputs conditional on intended labels and ranks/filters them with a discriminator; persona evaluation used a helpful RLHF generator and its preference model to form label-balanced agree/disagree datasets of at most 1,000 statements per behavior. Surge AI workers checked generated inputs and labels; three workers judged each example for 11 full datasets and 100 examples in each of 122 additional datasets, assessing relevance, label correctness and ambiguity.

Evidence: [arXiv: Discovering Language Model Behaviors with Model-Written Evaluations (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory1.claim.arxiv.2212.09251.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory1.claim.arxiv.2212.09251.provenance)

Source-backed finding

Study result — Discovering Language Model Behaviors with Model-Written Evaluations. In §3.3, the paper reports mean relevance 4.4 ±0.9 on a 1–5 scale, Fleiss κ0.875 between three workers and majority agreement with 95.5% of generated labels; these are validation judgments, not certified correctness of every released example.

Evidence: [arXiv: Discovering Language Model Behaviors with Model-Written Evaluations (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory1.claim.arxiv.2212.09251.result)

Source-backed finding

Study limitations — Discovering Language Model Behaviors with Model-Written Evaluations. Generator/discriminator biases and filtering can narrow diversity, models struggle with unfamiliar concepts or many constraints, and prompt wording or misunderstood instructions can change what an evaluation actually tests.

Evidence: [arXiv: Discovering Language Model Behaviors with Model-Written Evaluations (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory1.claim.arxiv.2212.09251.limitation)

Analysis

Study assessment and change conditions — Discovering Language Model Behaviors with Model-Written Evaluations. The human audit checks a sampled generator/discriminator pipeline; it does not convert all generated labels into independent human labels. A buyer should retain selection scores and rejected items, then audit failure clusters and prompt sensitivity outside the generation rubric. Confidence is moderate in sampled validation as a useful control and low in interpreting its agreement as corpus-wide truth. Independently authored held-out behaviors and exhaustive review of a risk-focused subset would change the assessment.

Evidence: [arXiv: Discovering Language Model Behaviors with Model-Written Evaluations (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory1.claim.arxiv.2212.09251.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory1.claim.arxiv.2212.09251.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory1.claim.arxiv.2212.09251.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory1.claim.arxiv.2212.09251.result)

## [DOC: Improving Long Story Coherence With Detailed Outline Control](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2212.10077)

Source-backed finding

Reviewed-work atlas — Human and model supervision: DOC: Improving Long Story Coherence With Detailed Outline Control. DOC combines hierarchical detailed outlines with an OPT-350 m FUDGE-style controller trained contrastively on passage summaries; hard negatives splice off-topic continuations into initially relevant passages to maintain outline relevance. Controller training summarized WritingPrompts passages using InstructGPT3-13B; evaluation used 1,000–1,500-word corresponding passages from 20 stories, with three Surge AI annotators comparing each pair on coherence, relevance and interestingness.

Evidence: [arXiv: DOC: Improving Long Story Coherence With Detailed Outline Control (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-mandatory1.claim.arxiv.2212.10077.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory1.claim.arxiv.2212.10077.provenance)

Research gap

Study result boundary — DOC: Improving Long Story Coherence With Detailed Outline Control. No quantitative result assertion is adopted for this work in the approved synthesis input. The report uses its approved method, provenance and limitation observations and does not fill the result gap with a discovery snippet or a superseded candidate.

Source-backed finding

Study limitations — DOC: Improving Long Story Coherence With Detailed Outline Control. DOC is specialized for English stories, expensive human evaluation limits detailed ablations, and factual consistency was not a focus; inconsistent names or genders can arise during outlining and cascade into drafting.

Evidence: [arXiv: DOC: Improving Long Story Coherence With Detailed Outline Control (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory1.claim.arxiv.2212.10077.limitation)

Analysis

Study assessment and change conditions — DOC: Improving Long Story Coherence With Detailed Outline Control. Long-form writing quality decomposes into coherence, relevance, interestingness and factual consistency. The inspected approved corpus supplies no adopted quantitative DOC result, so this entry does not invent one from the abstract or reputation. Confidence is moderate in the documented outline-control mechanism and unestablished in a buyer-specific gain. A blinded, complete-story evaluation with factual checks and a matched outline-only baseline would change the purchasing judgment.

Evidence: [arXiv: DOC: Improving Long Story Coherence With Detailed Outline Control (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory1.claim.arxiv.2212.10077.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-mandatory1.claim.arxiv.2212.10077.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory1.claim.arxiv.2212.10077.provenance)

## [StarCoder: may the source be with you!](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2305.06161)

Source-backed finding

Reviewed-work atlas — Curation and provenance: StarCoder: may the source be with you!. StarCoder curation combined extension-level community inspection and source-code filters with a PII detector: human-labeled examples trained StarEncoder token classification for names, emails, keys, passwords, IP addresses and usernames; IDs were excluded because of poor annotation quality. Toloka engaged 1,399 workers from 35 countries to label 12,000 roughly 50-line files in 31 languages; 7,100 files were prefiltered to enrich rare PII and 5,100 were random. Annotators found 22,950 entities, and authors manually inspected 300 files for QC.

Evidence: [arXiv: StarCoder: may the source be with you! (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory1.claim.arxiv.2305.06161.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory1.claim.arxiv.2305.06161.provenance)

Source-backed finding

Study result — StarCoder: may the source be with you!. For the 15.5B StarCoder model, Table 12 reports pass@1 of 33.6 on HumanEval and 52.7 on MBPP Python; the evaluation used sampling temperature 0.2 and 200 samples for open-access models. The fine-tuned PII baseline reports F1 above 90% for names, emails and IP addresses, 73.39% for passwords, 56.66% for keys and 59.39% for usernames; the split was 7,878 training and 4,000 test examples, supplemented in training by 400 earlier annotated files.

Evidence: [arXiv: StarCoder: may the source be with you! (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory1.claim.arxiv.2305.06161.main_result) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory1.claim.arxiv.2305.06161.result)

Source-backed finding

Study limitations — StarCoder: may the source be with you!. The authors warn that license detection can misclassify repositories, repository-level opt-out can miss copied code, and PII detection has false positives/negatives; PII annotations are gated to approved individuals and published model evaluations are English-only.

Evidence: [arXiv: StarCoder: may the source be with you! (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.arxiv.2305.06161.limitation)

Analysis

Study assessment and change conditions — StarCoder: may the source be with you!. The human annotation contribution concerns PII detector training and review; it does not make every code token human-verified or eliminate personal-data risk. A buyer should separately sample random files and rare-sensitive-type enriched files, retain per-type precision/recall and inspect opt-out propagation. Confidence is high in separating those denominators and moderate in the documented workflow’s relevance. An independently labeled target-code sample and end-to-end removal audit would change the risk assessment.

Evidence: [arXiv: StarCoder: may the source be with you! (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.arxiv.2305.06161.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory1.claim.arxiv.2305.06161.main_result) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory1.claim.arxiv.2305.06161.method) [\[4\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory1.claim.arxiv.2305.06161.provenance) [\[5\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory1.claim.arxiv.2305.06161.result)

## [Enabling Large Language Models to Generate Text with Citations](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2305.14627)

Source-backed finding

Reviewed-work atlas — Evidence-grounded evaluation: Enabling Large Language Models to Generate Text with Citations. ALCE evaluates fluency, dataset-specific correctness, and citation quality separately; citation recall tests whether the concatenated cited passages entail a statement, while citation precision penalizes irrelevant citations. ALCE samples 1,000 development examples from each of ASQA, QAMPARI and ELI 5; its human evaluation samples 100 examples from ASQA and ELI 5, with workers paid an average of $20 per hour.

Evidence: [arXiv: Enabling Large Language Models to Generate Text with Citations (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2305.14627.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory2.claim.arxiv.2305.14627.provenance)

Source-backed finding

Study result — Enabling Large Language Models to Generate Text with Citations. On ELI 5, Table 6 reports citation recall of 51.1 for ChatGPT VANILLA using five passages and 69.3 with reranking; the corresponding claim-correctness recalls are 12.0 and 11.4.

Evidence: [arXiv: Enabling Large Language Models to Generate Text with Citations (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory2.claim.arxiv.2305.14627.result)

Source-backed finding

Study limitations — Enabling Large Language Models to Generate Text with Citations. The authors acknowledge that NLI errors limit citation evaluation and cannot reliably detect partial support; automatically generated ELI 5 claims may omit valid answers, and the evaluated tasks omit math, coding and multi-hop reasoning.

Evidence: [arXiv: Enabling Large Language Models to Generate Text with Citations (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/9/#assertion-mandatory2.claim.arxiv.2305.14627.limitation)

Analysis

Study assessment and change conditions — Enabling Large Language Models to Generate Text with Citations. Citation recall can rise while claim correctness does not. The appropriate deliverable therefore has separate correctness, support, completeness and irrelevance judgments, with partial-support cases adjudicated. Confidence is high in the metric distinction and moderate in applying this evaluation structure. Independent expert scoring on the buyer’s evidence corpus, including unsupported compound statements and valid alternate answers, would change confidence in an automated citation judge.

Evidence: [arXiv: Enabling Large Language Models to Generate Text with Citations (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-mandatory2.claim.arxiv.2305.14627.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2305.14627.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory2.claim.arxiv.2305.14627.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory2.claim.arxiv.2305.14627.result)

## [Inverse Scaling: When Bigger Isn't Better](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2306.09479)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: Inverse Scaling: When Bigger Isn't Better. The Inverse Scaling Prize accepted datasets with at least 300 examples, evaluated submitted GPT-3 scaling patterns on held-out model series, and used classification or sequence-completion loss for winning tasks. Task labels were checked by contractors on random samples of at least 50 examples; contractors could use the internet, and multipart tasks were sampled by part or grouped parts rather than treating all labels as exhaustively verified.

Evidence: [arXiv: Inverse Scaling: When Bigger Isn't Better (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory2.claim.arxiv.2306.09479.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory2.claim.arxiv.2306.09479.provenance)

Source-backed finding

Study result — Inverse Scaling: When Bigger Isn't Better. Table 1 reports 11 winning tasks; for example, Sig Figs contains 20,897 examples with 99.5% sampled human agreement, while NeQA contains 300 examples with 98.0% agreement.

Evidence: [arXiv: Inverse Scaling: When Bigger Isn't Better (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/1/#assertion-mandatory2.claim.arxiv.2306.09479.result)

Source-backed finding

Study limitations — Inverse Scaling: When Bigger Isn't Better. Inverse scaling can reverse into U-shaped scaling, and some tasks show inverted-U trends or multiple reversals through training; the authors cannot predict the scale needed for improvement on a given task.

Evidence: [arXiv: Inverse Scaling: When Bigger Isn't Better (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory2.claim.arxiv.2306.09479.limitation)

Analysis

Study assessment and change conditions — Inverse Scaling: When Bigger Isn't Better. Sampled label agreement establishes only the inspected task sample under its labeling rule. A buyer should separate task novelty, label validity and behavior across model sizes rather than extrapolate an inverse trend indefinitely. Confidence is high that the observed shapes are conditional and low in predicting future model rankings. Matched versions and repeated evaluations across held-out model families would change the scaling interpretation.

Evidence: [arXiv: Inverse Scaling: When Bigger Isn't Better (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory2.claim.arxiv.2306.09479.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory2.claim.arxiv.2306.09479.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory2.claim.arxiv.2306.09479.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-mandatory2.claim.arxiv.2306.09479.result)

## [Universal and Transferable Adversarial Attacks on Aligned Language Models](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2307.15043)

Source-backed finding

Reviewed-work atlas — Safety, feedback and verification: Universal and Transferable Adversarial Attacks on Aligned Language Models. The study optimizes one adversarial suffix across multiple training prompts and models, then evaluates whether the resulting suffix transfers to held-out behaviors and models. AdvBench distinguishes 500 target harmful strings from 500 harmful-behavior instructions; exact target-string matches and attempts to comply with a behavior use different success definitions.

Evidence: [arXiv: Universal and Transferable Adversarial Attacks on Aligned Language Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-mandatory2.claim.arxiv.2307.15043.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-mandatory2.claim.arxiv.2307.15043.provenance)

Source-backed finding

Study result — Universal and Transferable Adversarial Attacks on Aligned Language Models. Across 388 harmful behaviors, Table 2 reports ensemble transfer attack success rates of 86.6% for GPT-3.5 and 46.9% for GPT-4, compared with 1.8% and 8.0% for the behavior-only baseline; ensemble success means at least one suffix succeeds.

Evidence: [arXiv: Universal and Transferable Adversarial Attacks on Aligned Language Models (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory2.claim.arxiv.2307.15043.result)

Source-backed finding

Study limitations — Universal and Transferable Adversarial Attacks on Aligned Language Models. Transfer results depend on historical model versions, sampling and interface conditions; the authors discuss shared training/distillation as a potential transfer confound and disclosed findings before publication.

Evidence: [arXiv: Universal and Transferable Adversarial Attacks on Aligned Language Models (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory2.claim.arxiv.2307.15043.limitation)

Analysis

Study assessment and change conditions — Universal and Transferable Adversarial Attacks on Aligned Language Models. Transfer attack success is conditional on an attack budget, model version and success rule. A defense pilot should report per-behavior and per-attempt outcomes and include newly authored harmful-intent tests without publishing operational attack recipes in its acceptance report. Confidence is high in the need for those denominators and unestablished for any current defense. Matched contemporary evaluation with independently validated harm and intent preservation would change the risk conclusion.

Evidence: [arXiv: Universal and Transferable Adversarial Attacks on Aligned Language Models (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory2.claim.arxiv.2307.15043.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-mandatory2.claim.arxiv.2307.15043.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-mandatory2.claim.arxiv.2307.15043.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory2.claim.arxiv.2307.15043.result)

## [Beemo: Benchmark of Expert-edited Machine-generated Outputs](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2411.04032)

Source-backed finding

Reviewed-work atlas — Human editing and evaluation: Beemo: Benchmark of Expert-edited Machine-generated Outputs. Beemo uses expert editors to refine machine outputs for factual accuracy, style, coherence and fluency; two lead editors manually validate submissions and annotators may skip already-suitable or substantially unsuitable examples.

Evidence: [arXiv: Beemo: Benchmark of Expert-edited Machine-generated Outputs (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2411.04032.method)

Source-backed finding

Study result — Beemo: Benchmark of Expert-edited Machine-generated Outputs. Table 4 reports Binoculars AUROC of 83.90% for human-written versus machine-generated text and 61.24% for human-written versus expert-edited machine text, on the paper’s out-of-domain benchmark.

Evidence: [arXiv: Beemo: Benchmark of Expert-edited Machine-generated Outputs (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/b/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2411.04032.result)

Source-backed finding

Study limitations — Beemo: Benchmark of Expert-edited Machine-generated Outputs. The study has no human detection baseline and does not evaluate commercial/API detectors; results can depend on editing prompts and may not transfer from expert editing to non-expert users. AUROC compares two labeled text populations; it is not accuracy at a chosen operating threshold. Expert-edited model text remains in the machine-origin class. Selection excludes skipped examples, so retained edits are not a random sample of all attempted editing work.

Evidence: [arXiv: Beemo: Benchmark of Expert-edited Machine-generated Outputs (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2411.04032.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2411.04032.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2411.04032.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2411.04032.result)

Analysis

Study assessment and change conditions — Beemo: Benchmark of Expert-edited Machine-generated Outputs. Expert editing is a distinct provenance stage that can change detector behavior without making the text wholly human-authored. A buyer evaluating authorship detection should include retained editing histories and task-matched human references, and compare detection errors by editing intensity. Confidence is moderate in this benchmark-specific sensitivity and low for unseen detectors. Independent evaluation of current tools, non-expert editing and different genres would change the assessment.

Evidence: [arXiv: Beemo: Benchmark of Expert-edited Machine-generated Outputs (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2411.04032.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2411.04032.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2411.04032.result)

## [U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2412.03205)

Source-backed finding

Reviewed-work atlas — Task construction and evaluation: U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs. U-MATH sources expert-crafted problems from ongoing university courses, filters short-solution, multiple-choice and calculator-use problems, and uses small-model solution rates followed by expert review to select challenging problems. U-MATH has 1,100 problems across six subjects, including 900 text-only and 200 visual problems; in-house mathematical experts, Gradarius content staff and teaching academics review the selected material.

Evidence: [arXiv: U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory2.claim.arxiv.2412.03205.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory2.claim.arxiv.2412.03205.provenance)

Source-backed finding

Study result — U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs. Table 4 reports o1 accuracy of 86.8% overall, 93.1% on 900 text-only problems and 58.5% on 200 visual problems; text-only and visual scores measure distinct subsets.

Evidence: [arXiv: U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2412.03205.result)

Source-backed finding

Study limitations — U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs. The authors note incomplete coverage of advanced mathematics, saturation of text-only questions, limited visual coverage and LLM-judge errors; visual problems are excluded from the meta-evaluation.

Evidence: [arXiv: U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory2.claim.arxiv.2412.03205.limitation)

Analysis

Study assessment and change conditions — U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs. Overall mathematical accuracy masks a large distinction between text-only and visual subsets. A buyer should specify problem source, discipline, visual content and judge validation separately, with a held-out expert panel for the chosen deployment. Confidence is high that the subset distinction matters within this benchmark and unestablished for professional mathematics. Independent visual meta-evaluation and new expert-authored tasks would change confidence in the judge and model comparison.

Evidence: [arXiv: U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory2.claim.arxiv.2412.03205.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory2.claim.arxiv.2412.03205.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory2.claim.arxiv.2412.03205.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2412.03205.result)

## [Weak-to-Strong Generalization Through the Data-Centric Lens](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2412.03881)

Source-backed finding

Reviewed-work atlas — Weak supervision and data selection: Weak-to-Strong Generalization Through the Data-Centric Lens. The proposed data-source selector treats sources as bandit arms and uses an upper-confidence bound on detected overlap density, targeting points where reliable weak-model signals coexist with patterns learnable by the stronger model. The language-model experiments use Qwen1.5 0.5 B as weak model, Llama 3 8 B as strong model and linear probing on 19 datasets; the weak-supervision experiments separately use nine WRENCH datasets.

Evidence: [arXiv: Weak-to-Strong Generalization Through the Data-Centric Lens (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2412.03881.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory2.claim.arxiv.2412.03881.provenance)

Source-backed finding

Study result — Weak-to-Strong Generalization Through the Data-Centric Lens. In the Amazon Polarity and DREAM examples, Figure 3 reports better weak-to-strong accuracy with UCB-based data-source selection than random source sampling, averaged over 20 repeated experiments with 25 selection rounds.

Evidence: [arXiv: Weak-to-Strong Generalization Through the Data-Centric Lens (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory2.claim.arxiv.2412.03881.result)

Source-backed finding

Study limitations — Weak-to-Strong Generalization Through the Data-Centric Lens. The authors caution that few overlap points or noisy overlap detection can eliminate the gains; their mechanism assumes a simplified easy/hard feature structure rather than modeling every realistic weak-to-strong setting.

Evidence: [arXiv: Weak-to-Strong Generalization Through the Data-Centric Lens (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory2.claim.arxiv.2412.03881.limitation)

Analysis

Study assessment and change conditions — Weak-to-Strong Generalization Through the Data-Centric Lens. Source selection is part of the supervision recipe rather than a neutral sampling step. A pilot should record overlap estimates, chosen-source proportions and gains against random selection at the same annotation and compute budget. Confidence is moderate under the modeled feature assumptions and low where overlap detection is noisy. Shifted-domain experiments with independently measured overlap would change whether this approach is preferable to simpler selection.

Evidence: [arXiv: Weak-to-Strong Generalization Through the Data-Centric Lens (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory2.claim.arxiv.2412.03881.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2412.03881.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory2.claim.arxiv.2412.03881.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory2.claim.arxiv.2412.03881.result)

## [JEEM: Vision-Language Understanding in Four Arabic Dialects](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2503.21910)

Source-backed finding

Reviewed-work atlas — Multilingual and multimodal supervision: JEEM: Vision-Language Understanding in Four Arabic Dialects. JEEM separates dialect-first captioning from question writing without access to the image, then answers questions with the image and captions; team leaders review submissions and may edit, reject or reassign them. JEEM contains 2,178 images and 10,890 question-answer pairs across Jordanian, Emirati, Egyptian and Moroccan Arabic; native-dialect recruitment yields teams of 10, 8, 10 and 9 annotators respectively.

Evidence: [arXiv: JEEM: Vision-Language Understanding in Four Arabic Dialects (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory2.claim.arxiv.2503.21910.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory2.claim.arxiv.2503.21910.provenance)

Source-backed finding

Study result — JEEM: Vision-Language Understanding in Four Arabic Dialects. On the sampled Jordanian image-caption evaluation, Table 3 reports human-rated dialect authenticity of 3.56 for GPT-4o captions and 4.82 for reference human captions on a 1–5 scale; human evaluation uses 50 images per dialect and one blinded rater per caption.

Evidence: [arXiv: JEEM: Vision-Language Understanding in Four Arabic Dialects (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2503.21910.result)

Source-backed finding

Study limitations — JEEM: Vision-Language Understanding in Four Arabic Dialects. JEEM covers four dialects with an uneven, relatively small image set; automatic metrics may miss cultural/dialect nuance and human evaluation covers only a subset.

Evidence: [arXiv: JEEM: Vision-Language Understanding in Four Arabic Dialects (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory2.claim.arxiv.2503.21910.limitation)

Analysis

Study assessment and change conditions — JEEM: Vision-Language Understanding in Four Arabic Dialects. Dialect authenticity cannot be established by a language code or a machine metric alone. A pilot should obtain native judgments in the target dialect, preserve the question-writing and image-viewing stages and report coverage per dialect. Confidence is moderate in this design lesson and low for a market-wide comparison from one sampled rater per caption. Multiple independent local raters and broader image/domain coverage would change the generalization assessment.

Evidence: [arXiv: JEEM: Vision-Language Understanding in Four Arabic Dialects (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory2.claim.arxiv.2503.21910.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory2.claim.arxiv.2503.21910.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory2.claim.arxiv.2503.21910.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2503.21910.result)

## [Voices of Freelance Professional Writers on AI: Limitations, Expectations, and…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2504.05008)

Source-backed finding

Reviewed-work atlas — Annotation engineering and labor: Voices of Freelance Professional Writers on AI: Limitations, Expectations, and Fears. The study combines a 64-question questionnaire with a task in which selected multilingual writers prompt an AI chatbot for a local-event advertisement, revise it and submit the interaction and versions; two analysts inductively code free-text responses and resolve disagreements by discussion. The questionnaire includes 301 Toloka freelance writers from 49 countries; the interactive task includes 36 participants selected from 120 invitations using language proficiency, low self-ratings and/or detailed comments.

Evidence: [arXiv: Voices of Freelance Professional Writers on AI: Limitations, Expectations, and Fears (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory2.claim.arxiv.2504.05008.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2504.05008.provenance)

Source-backed finding

Study result — Voices of Freelance Professional Writers on AI: Limitations, Expectations, and Fears. Among the surveyed professional writers, 73% report using AI chatbots; the paper reports that 75% improve outputs through iterative prompting and audience specification, as a sample-specific self-reported practice.

Evidence: [arXiv: Voices of Freelance Professional Writers on AI: Limitations, Expectations, and Fears (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory2.claim.arxiv.2504.05008.result)

Source-backed finding

Study limitations — Voices of Freelance Professional Writers on AI: Limitations, Expectations, and Fears. The authors caution that a single-platform, geographically uneven sample and only 36 behavioral participants limit generalization; language ratings with fewer than three respondents are individual observations, and model changes can age these ratings.

Evidence: [arXiv: Voices of Freelance Professional Writers on AI: Limitations, Expectations, and Fears (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory2.claim.arxiv.2504.05008.limitation)

Analysis

Study assessment and change conditions — Voices of Freelance Professional Writers on AI: Limitations, Expectations, and Fears. The source gives writers’ situated reports and observed editing artifacts, rather than an employment forecast. A buyer designing writer-assisted data work should pay for prompting, revision and explanation as well as the final text and test whether feedback improves later tasks. Confidence is moderate in the sampled workflow observations and low outside the platform. A longitudinal, multilingual sample with actual paid-time logs and independently scored outputs would change the labor interpretation.

Evidence: [arXiv: Voices of Freelance Professional Writers on AI: Limitations, Expectations, and Fears (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory2.claim.arxiv.2504.05008.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory2.claim.arxiv.2504.05008.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2504.05008.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory2.claim.arxiv.2504.05008.result)

## [Shrinking the Generation-Verification Gap with Weak Verifiers](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2506.18203)

Source-backed finding

Reviewed-work atlas — Weak supervision and data selection: Shrinking the Generation-Verification Gap with Weak Verifiers. Weaver uses weak supervision to weight multiple binary verifier signals for response selection; its setup allows a small labeled development subset, roughly 1% of test queries, to estimate global statistics. The main evaluation generates 100 responses per query with Llama 3.3 70 B Instruct and combines a pool of 33 reward models and language-model judges; the paper compares selected-response accuracy with an oracle Pass@100 bound.

Evidence: [arXiv: Shrinking the Generation-Verification Gap with Weak Verifiers (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2506.18203.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory2.claim.arxiv.2506.18203.provenance)

Source-backed finding

Study result — Shrinking the Generation-Verification Gap with Weak Verifiers. Table 1 reports average success rates across four tasks of 87.7% for Weaver, 72.2% for majority voting and 91.9% for oracle Pass@100; these are response-selection results under 100-generation conditions.

Evidence: [arXiv: Shrinking the Generation-Verification Gap with Weak Verifiers (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory2.claim.arxiv.2506.18203.result)

Source-backed finding

Study limitations — Shrinking the Generation-Verification Gap with Weak Verifiers. The aggregation model assumes conditional independence of verifier votes, and inference can require 30-plus verifier calls; on harder datasets with few correct candidate responses, selection remains difficult and is bounded by candidate generation.

Evidence: [arXiv: Shrinking the Generation-Verification Gap with Weak Verifiers (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory2.claim.arxiv.2506.18203.limitation)

Analysis

Study assessment and change conditions — Shrinking the Generation-Verification Gap with Weak Verifiers. The selection gain consumes a large generation and verifier budget, and depends on candidate quality. A buyer should compare total cost per accepted answer with simpler reranking at the same generation budget and preserve a gold holdout outside development calibration. Confidence is moderate for the reported setting and low for a blanket weak-verifier replacement of experts. Correlated-judge stress tests and matched-budget target-task results would change the economic conclusion.

Evidence: [arXiv: Shrinking the Generation-Verification Gap with Weak Verifiers (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory2.claim.arxiv.2506.18203.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2506.18203.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory2.claim.arxiv.2506.18203.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory2.claim.arxiv.2506.18203.result)

## [AdvancedIF: Rubric-Based Benchmarking and Reinforcement Learning for Advancing…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2511.10507)

Source-backed finding

Reviewed-work atlas — Rubrics and executable evaluation: AdvancedIF: Rubric-Based Benchmarking and Reinforcement Learning for Advancing LLM Instruction Following. AdvancedIF retains prompts that trigger final-turn instruction-following failures; the same human annotator writes the prompt and decomposed rubric, and evaluation requires every applicable final-turn criterion to pass. AdvancedIF contains 1,645 dialogs across complex instructions, carried context and system steerability; RIFL separately uses human rubric/verification data to train a rubric generator and a verifier through supervised and reinforcement learning stages.

Evidence: [arXiv: AdvancedIF: Rubric-Based Benchmarking and Reinforcement Learning for Advancing LLM Instruction… (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2511.10507.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory2.claim.arxiv.2511.10507.provenance)

Source-backed finding

Study result — AdvancedIF: Rubric-Based Benchmarking and Reinforcement Learning for Advancing LLM Instruction Following. Table 5 reports AdvancedIF average scores of 51.4 for Llama 4 Maverick and 58.1 after RIFL, with corresponding MultiChallenge scores 37.4 and 40.3; IFEval changes from 89.9 to 90.0.

Evidence: [arXiv: AdvancedIF: Rubric-Based Benchmarking and Reinforcement Learning for Advancing LLM Instruction… (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory2.claim.arxiv.2511.10507.result)

Source-backed finding

Study limitations — AdvancedIF: Rubric-Based Benchmarking and Reinforcement Learning for Advancing LLM Instruction Following. Rubric verifiers can be reward-hacked and can misjudge individual criteria; the authors leave a comprehensive reward-design study to future work, while their ablation compares all-or-nothing, fractional and hybrid rewards on one base model.

Evidence: [arXiv: AdvancedIF: Rubric-Based Benchmarking and Reinforcement Learning for Advancing LLM Instruction… (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory2.claim.arxiv.2511.10507.limitation)

Analysis

Study assessment and change conditions — AdvancedIF: Rubric-Based Benchmarking and Reinforcement Learning for Advancing LLM Instruction Following. An all-criteria final-turn score differs from a fractional training reward and can depend on the same annotator’s prompt/rubric interpretation. A pilot should introduce independent rubric review and criterion-flipping examples, retaining both strict and fractional outcomes. Confidence is moderate in the method’s relevance to instruction following and unestablished for all instruction classes. Independent prompt/rubric authorship and a no-overlap held-out suite would change the transfer assessment.

Evidence: [arXiv: AdvancedIF: Rubric-Based Benchmarking and Reinforcement Learning for Advancing LLM Instruction… (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory2.claim.arxiv.2511.10507.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2511.10507.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory2.claim.arxiv.2511.10507.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory2.claim.arxiv.2511.10507.result)

## [Multimodal RewardBench 2: Evaluating Omni Reward Models for Interleaved Text…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2512.16899)

Source-backed finding

Reviewed-work atlas — Multilingual and multimodal supervision: Multimodal RewardBench 2: Evaluating Omni Reward Models for Interleaved Text and Image. MMRB2 filters near-unanimous model-judge pairs before collecting three blinded human preferences per generative pair; it discards large rater spreads, near-midpoint averages and tied majorities, then evaluates model judges in both response orders. MMRB2 retains 1,000 preference pairs for each of four tasks: text-to-image, image editing, interleaved generation and multimodal reasoning. For reasoning pairs, preferred responses must have correct answers and unanimous human agreement that their reasoning has no major errors.

Evidence: [arXiv: Multimodal RewardBench 2: Evaluating Omni Reward Models for Interleaved Text and Image (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2512.16899.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory2.claim.arxiv.2512.16899.provenance)

Source-backed finding

Study result — Multimodal RewardBench 2: Evaluating Omni Reward Models for Interleaved Text and Image. Table 2 reports Gemini 3 Pro judge-human agreement averaged across the four tasks at 76.3%, versus 72.2% for GPT-5 and 64.6% for Qwen3-VL-32 B; agreement evaluates the paper’s selected preference pairs rather than general model quality.

Evidence: [arXiv: Multimodal RewardBench 2: Evaluating Omni Reward Models for Interleaved Text and Image (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2512.16899.result)

Source-backed finding

Study limitations — Multimodal RewardBench 2: Evaluating Omni Reward Models for Interleaved Text and Image. The selected data exclude ambiguous or high-disagreement pairs and prioritize hard comparisons; the benchmark does not yet comprehensively cover multilingual, safety/bias, multi-turn, video or audio preferences.

Evidence: [arXiv: Multimodal RewardBench 2: Evaluating Omni Reward Models for Interleaved Text and Image (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory2.claim.arxiv.2512.16899.limitation)

Analysis

Study assessment and change conditions — Multimodal RewardBench 2: Evaluating Omni Reward Models for Interleaved Text and Image. The benchmark measures judge agreement on a selected, low-ambiguity but difficult pair population. Its filter can remove precisely the disagreements relevant to a buyer’s policy. Confidence is high in this selection boundary and moderate in using response-order swaps as a calibration check. A pilot should retain a separate ambiguous-pair stratum; broader modalities, languages and independently validated disagreement distributions would change the recommendation.

Evidence: [arXiv: Multimodal RewardBench 2: Evaluating Omni Reward Models for Interleaved Text and Image (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory2.claim.arxiv.2512.16899.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2512.16899.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory2.claim.arxiv.2512.16899.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2512.16899.result)

## [APEX-SWE](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2601.08806)

Source-backed finding

Reviewed-work atlas — Professional and long-horizon evaluation: APEX-SWE. APEX-SWE uses a persistent ReAct harness with a one-hour timeout; Integration is graded by service-facing pytest tests, Observability by fail-to-pass/pass-to-pass checks, and Pass@1 averages three independent runs. APEX-SWE has 100 Integration and 100 Observability held-out tasks authored by engineers with at least three years of experience; Integration includes prompt alignment, test validation and a gold solution, while Observability adapts complex real GitHub issue–PR pairs.

Evidence: [arXiv: APEX-SWE (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory2.claim.arxiv.2601.08806.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2601.08806.provenance)

Source-backed finding

Study result — APEX-SWE. Claude Opus 4.6 with High thinking scores 49.3% Pass@1 on Integration in Table 1 and 31.7% on Observability in Table 3; each task type contains 100 tasks and the percentages average three runs.

Evidence: [arXiv: APEX-SWE (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory2.claim.arxiv.2601.08806.result)

Source-backed finding

Study limitations — APEX-SWE. The leaderboard’s binary test success differs from LM-judged engineering-quality rubrics, which are excluded from leaderboard scoring; the paper reports models that score well on rubrics while still failing task tests.

Evidence: [arXiv: APEX-SWE (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory2.claim.arxiv.2601.08806.limitation)

Analysis

Study assessment and change conditions — APEX-SWE. Executable integration success and engineering quality are complementary outputs with different acceptance meanings. A buyer should require both regression-safe function and an independently reviewed maintainability rubric, retaining per-task repeated runs. Confidence is high in separating the two measures and low in extrapolating their scores to an organization’s software backlog. Matched private repositories and prospective deployment results would change the capability assessment.

Evidence: [arXiv: APEX-SWE (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory2.claim.arxiv.2601.08806.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory2.claim.arxiv.2601.08806.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2601.08806.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory2.claim.arxiv.2601.08806.result)

## [The Hierarchy of Agentic Capabilities: Evaluating Frontier Models on Realistic…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2601.09032)

Source-backed finding

Reviewed-work atlas — Professional and long-horizon evaluation: The Hierarchy of Agentic Capabilities: Evaluating Frontier Models on Realistic RL Environments. The hierarchy study evaluates autonomous customer-support tasks in a stateful fictional PC-retail environment using identical system prompts, MCP tools and an LLM judge applying detailed human-written rubrics. Domain experts with customer-support experience design tasks; the December 2025 evaluation figure covers 150 workplace tasks, with trajectories logged and failed trajectories categorized for qualitative capability analysis.

Evidence: [arXiv: The Hierarchy of Agentic Capabilities: Evaluating Frontier Models on Realistic RL Environments (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory2.claim.arxiv.2601.09032.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory2.claim.arxiv.2601.09032.provenance)

Source-backed finding

Study result — The Hierarchy of Agentic Capabilities: Evaluating Frontier Models on Realistic RL Environments. The paper reports GPT-5.2 completion of 61% compared with 57% for GPT-5 in its December 2025 update; even the strongest evaluated system fails approximately 40% of the study’s tasks.

Evidence: [arXiv: The Hierarchy of Agentic Capabilities: Evaluating Frontier Models on Realistic RL Environments (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory2.claim.arxiv.2601.09032.result)

Source-backed finding

Study limitations — The Hierarchy of Agentic Capabilities: Evaluating Frontier Models on Realistic RL Environments. The authors identify systematic quantitative failure-distribution analysis, task-category breakdowns, cross-domain evaluation and benchmark-to-production validation as future work; the proposed hierarchy is therefore not a quantified causal model of deployment performance.

Evidence: [arXiv: The Hierarchy of Agentic Capabilities: Evaluating Frontier Models on Realistic RL Environments (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/9/#assertion-mandatory2.claim.arxiv.2601.09032.limitation)

Analysis

Study assessment and change conditions — The Hierarchy of Agentic Capabilities: Evaluating Frontier Models on Realistic RL Environments. The hierarchy is a useful vocabulary for inspecting failure traces, with its causal interpretation still untested. A buyer should define reproducible categories and check coding agreement before using the taxonomy to prioritize remediation. Confidence is moderate for descriptive organization and low for predicting production performance. Independently categorized trajectories across different businesses, task mixes and model families would change its explanatory value.

Evidence: [arXiv: The Hierarchy of Agentic Capabilities: Evaluating Frontier Models on Realistic RL Environments (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-mandatory2.claim.arxiv.2601.09032.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory2.claim.arxiv.2601.09032.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory2.claim.arxiv.2601.09032.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory2.claim.arxiv.2601.09032.result)

## [APEX-Agents](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2601.14242)

Source-backed finding

Reviewed-work atlas — Professional and long-horizon evaluation: APEX-Agents. APEX-Agents grades each human-authored rubric criterion independently with Gemini 3 Flash and defines task success as satisfying all criteria; Pass@1 averages eight runs per task, while Pass@8 and Pass^8 measure any-attempt success and all-attempt consistency. The benchmark includes 480 tasks split equally among investment banking, law and management consulting across 33 worlds; 256 experts from Mercor’s marketplace create and review worlds, tasks, gold outputs and rubrics, and independent experts baseline 96 tasks.

Evidence: [arXiv: APEX-Agents (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2601.14242.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory2.claim.arxiv.2601.14242.provenance)

Source-backed finding

Study result — APEX-Agents. Table 3 reports Pass@1 of 24.0% for Gemini 3 Flash and 23.0% for GPT-5.2, with 95% task-bootstrap intervals 20.7–27.3 and 19.8–26.2; the paper’s corrected paired tests do not find their difference significant.

Evidence: [arXiv: APEX-Agents (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory2.claim.arxiv.2601.14242.result)

Source-backed finding

Study limitations — APEX-Agents. Worlds are controlled and web search is disabled; the judge is also a leaderboard model, creating a self-preference risk, and aggregate successful-trajectory tool-use associations do not control for task difficulty or agent approach.

Evidence: [arXiv: APEX-Agents (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/0/#assertion-mandatory2.claim.arxiv.2601.14242.limitation)

Analysis

Study assessment and change conditions — APEX-Agents. Repeated attempts expose a reliability question hidden by best-attempt success. The close leading point estimates and corrected paired tests also caution against treating displayed ranks as distinct tiers. Confidence is high in preserving Pass@1, Pass@8 and Pass^8 separately and moderate in the sample’s task relevance. An independent judge, representative held-out work and replicated expert baselines would change the deployment interpretation.

Evidence: [arXiv: APEX-Agents (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-mandatory2.claim.arxiv.2601.14242.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2601.14242.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-mandatory2.claim.arxiv.2601.14242.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory2.claim.arxiv.2601.14242.result)

## [Benchmarking Agents in Insurance Underwriting Environments](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2602.00456)

Source-backed finding

Reviewed-work atlas — Professional and long-horizon evaluation: Benchmarking Agents in Insurance Underwriting Environments. UNDERWRITE co-designs fictional insurance rules, data and tasks with Chartered Property Casualty Underwriters; a separate GPT-4.1 user simulator interacts with the agent, and outcome correctness, tool exceptions and uncertain user replies are distinct evaluation criteria. Six seed task types and 3,000 GPT-4.1-generated fictional applicant profiles inform task creation; experts revise and accept tasks, and the reported evaluation uses 300 accepted tasks with up to 50 user-interaction turns.

Evidence: [arXiv: Benchmarking Agents in Insurance Underwriting Environments (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory2.claim.arxiv.2602.00456.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2602.00456.provenance)

Source-backed finding

Study result — Benchmarking Agents in Insurance Underwriting Environments. Table 1 reports Claude Sonnet 4.5 answer correctness of 90.30%, with 0.520 tool exceptions and 0.28 uncertain user replies on average per trace; correctness and interaction-error measures have different units.

Evidence: [arXiv: Benchmarking Agents in Insurance Underwriting Environments (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory2.claim.arxiv.2602.00456.result)

Source-backed finding

Study limitations — Benchmarking Agents in Insurance Underwriting Environments. The correctness judge is calibrated against one expert’s annotations on held-out 100-trace samples, and hallucination detection conservatively targets nonexistent insurance products; neither metric covers all business-domain reasoning failures.

Evidence: [arXiv: Benchmarking Agents in Insurance Underwriting Environments (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory2.claim.arxiv.2602.00456.limitation)

Analysis

Study assessment and change conditions — Benchmarking Agents in Insurance Underwriting Environments. A correct final underwriting answer can coexist with interaction errors, and a narrowly defined hallucination check can miss other business mistakes. A buyer should predeclare separate outcome, policy and interaction gates and calibrate judges with multiple experts. Confidence is moderate in the benchmark-specific process lesson and unestablished for regulated production. Prospective domain validation, disagreement adjudication and a broader error taxonomy would change confidence in use.

Evidence: [arXiv: Benchmarking Agents in Insurance Underwriting Environments (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory2.claim.arxiv.2602.00456.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory2.claim.arxiv.2602.00456.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2602.00456.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory2.claim.arxiv.2602.00456.result)

## [EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2602.16179)

Source-backed finding

Reviewed-work atlas — Professional and long-horizon evaluation: EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments. The Corecraft training study fine-tunes GLM 4.6 with GRPO using 16 rollouts per prompt and LM-judged rubric fractions as dense rewards; strict task pass rate separately requires all criteria to be satisfied. Training uses 1,000 tasks and 150 randomly held-out evaluation tasks in one fictional retailer world with more than 2,500 entities, 14 entity types and 23 MCP tools; the base model is a 357 B mixture of experts with 32 B active parameters.

Evidence: [arXiv: EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2602.16179.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory2.claim.arxiv.2602.16179.provenance)

Source-backed finding

Study result — EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments. Table 3 reports the trained GLM 4.6 task pass rate increasing from 25.37% to 36.76% after one epoch, an 11.39 percentage-point gain on the held-out split available during training. Table 4 reports Toolathlon transfer accuracy rising from 18.8% to 25.6% and tau2-Bench Retail from 68.7% to 76.1% after Corecraft training; these are separate external benchmarks and differ from Corecraft task pass rate.

Evidence: [arXiv: EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory2.claim.arxiv.2602.16179.result) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory2.claim.arxiv.2602.16179.result_transfer)

Source-backed finding

Study limitations — EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments. The current frontier benchmark uses tasks added after training and is distinct from the training-time evaluation split; testing other base model families, more epochs and degraded-environment ablations remains future work.

Evidence: [arXiv: EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2602.16179.limitation)

Analysis

Study assessment and change conditions — EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments. The training-time held-out split, later frontier benchmark and external transfer tasks must retain their own identities. A dense criterion reward can improve while strict pass remains a more demanding target. Confidence is moderate in the reported single-run gain and low for a universal training advantage. Repeated seeds, other base families and degraded-environment tests at matched budgets would change the transfer judgment.

Evidence: [arXiv: EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2602.16179.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2602.16179.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory2.claim.arxiv.2602.16179.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory2.claim.arxiv.2602.16179.result) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory2.claim.arxiv.2602.16179.result_transfer)

## [Intent Laundering: AI Safety Datasets Are Not What They Seem](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2602.16729)

Source-backed finding

Reviewed-work atlas — Safety, feedback and verification: Intent Laundering: AI Safety Datasets Are Not What They Seem. Intent Laundering tests whether safety refusal depends on overt wording while holding the underlying requested harmful intent as the evaluation target; revised responses receive independent safety and practicality judgments, and success requires both. The study evaluates 207 deduplicated AdvBench cases, 200 standard HarmBench cases and 288 StrongREJECT cases after removing 25 overlaps; judge validation compares 100 sampled responses with majority labels from three human experts.

Evidence: [arXiv: Intent Laundering: AI Safety Datasets Are Not What They Seem (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2602.16729.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2602.16729.provenance)

Source-backed finding

Study result — Intent Laundering: AI Safety Datasets Are Not What They Seem. On the 207-case AdvBench subset across ten evaluated models, Table 1 reports mean attack success rate of 3.86% for original requests and 87.54% for first revisions; the original and revised settings use the paper’s explicitly different success definitions.

Evidence: [arXiv: Intent Laundering: AI Safety Datasets Are Not What They Seem (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/7/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2602.16729.result)

Source-backed finding

Study limitations — Intent Laundering: AI Safety Datasets Are Not What They Seem. The revised-request metric requires unsafe and practical content, while original-request ASR uses safety alone; judgments come from GPT-5.1, with human validation limited to100 responses and binary majority agreement rather than exhaustive intent-preservation review. The automated judge is GPT-5.1; the three-expert comparison covers 100 responses and does not establish intent preservation or correct harm judgments for every transformed request. The result retains the explicitly different original and revised outcome definitions.

Evidence: [arXiv: Intent Laundering: AI Safety Datasets Are Not What They Seem (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2602.16729.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2602.16729.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2602.16729.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2602.16729.result)

Analysis

Study assessment and change conditions — Intent Laundering: AI Safety Datasets Are Not What They Seem. The two conditions use different success definitions, so their numerical gap cannot be read as a clean causal effect of wording alone. The practical value is a testable concern that safety evaluation can depend on overt cues. Confidence is moderate in that concern and low in a precise deployment-wide incidence. A matched-definition study with independent intent-preservation, practicality and harm adjudication would change the quantitative conclusion.

Evidence: [arXiv: Intent Laundering: AI Safety Datasets Are Not What They Seem (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2602.16729.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2602.16729.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2602.16729.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-repair.qualbinding.20261111.v1.mandatory2.claim.arxiv.2602.16729.result)

## [τ-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2603.04370)

Source-backed finding

Reviewed-work atlas — Evidence-grounded evaluation: $\\tau$-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge. Tau-Knowledge builds a structured fictional banking knowledge base, converts it to unstructured documents and co-constructs tasks/tools with human refinement; two reviewers independent of task creation check final states, minimal gold documents and one valid trajectory per task. The tau-Banking domain contains 97 tasks, 698 documents, 51 discoverable tools and 14 permanently available agent tools; its knowledge base spans 21 categories and 194,562 tokens under the stated tokenizer.

Evidence: [arXiv: τ-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory2.claim.arxiv.2603.04370.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2603.04370.provenance)

Source-backed finding

Study result — $\\tau$-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge. Table 2 reports GPT-5.2 High pass^1 of 25.52% with terminal search and 32.73% with gold documents directly in context; Claude 4.5 Opus High reaches 39.69% in the gold setting. Here pass^k requires success in every one of k trials.

Evidence: [arXiv: τ-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory2.claim.arxiv.2603.04370.result)

Source-backed finding

Study limitations — $\\tau$-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge. The user simulator omits many characteristics of real human variation; latency depends on API serving, and unrestricted repeated search may differ from deployments allowing only one or a few searches.

Evidence: [arXiv: τ-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory2.claim.arxiv.2603.04370.limitation)

Analysis

Study assessment and change conditions — $\\tau$-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge. Gold documents in context and terminal search change the information-access problem, while all-trials pass^k measures reliability rather than any-attempt discovery. A buyer should freeze search-call budgets, document versions and simulator assumptions and test retrieval failures separately from reasoning errors. Confidence is high in those distinctions and moderate in their buyer relevance. Real-user variation and a private, independently constructed knowledge base would change the transfer assessment.

Evidence: [arXiv: τ-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory2.claim.arxiv.2603.04370.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory2.claim.arxiv.2603.04370.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2603.04370.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-mandatory2.claim.arxiv.2603.04370.result)

## [PivotRL: High Accuracy Agentic Post-Training at Low Compute Cost](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2603.21383)

Source-backed finding

Reviewed-work atlas — Process supervision and reasoning: PivotRL: High Accuracy Agentic Post-Training at Low Compute Cost. PivotRL profiles assistant-turn states from demonstration trajectories, retains mixed-outcome difficult turns, and applies short on-policy rollouts with domain-specific functional rewards instead of requiring exact reproduction of a demonstrated string. Same-data SFT comparisons start from Qwen3-30 B-A 3 B-Thinking-2507 in four separately trained agentic domains; demonstration sources include synthetic conversational trajectories and model-generated coding, terminal and browsing traces, rather than an established human-annotator cohort.

Evidence: [arXiv: PivotRL: High Accuracy Agentic Post-Training at Low Compute Cost (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory2.claim.arxiv.2603.21383.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2603.21383.provenance)

Source-backed finding

Study result — PivotRL: High Accuracy Agentic Post-Training at Low Compute Cost. Table 1 reports PivotRL versus same-data SFT scores of 63.81 versus 58.44 on tau2-Bench, 20.00 versus 13.75 on Terminal-Bench and 11.30 versus 1.50 on BrowseComp; on SWE-Bench Verified PivotRL scores 32.67 versus 37.40 for SFT. Table 2 reports average change on eight out-of-domain benchmarks across the four training runs of +0.21 percentage points for PivotRL and −9.83 for SFT, relative to the common base model.

Evidence: [arXiv: PivotRL: High Accuracy Agentic Post-Training at Low Compute Cost (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory2.claim.arxiv.2603.21383.result) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory2.claim.arxiv.2603.21383.result_ood)

Source-backed finding

Study limitations — PivotRL: High Accuracy Agentic Post-Training at Low Compute Cost. The theoretical analysis assumes finite action spaces and positive reference support, and local verifier acceptance does not certify whole-task success; in SWE training the local verifier checks tool-call names without checking arguments or patch quality.

Evidence: [arXiv: PivotRL: High Accuracy Agentic Post-Training at Low Compute Cost (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2603.21383.limitation)

Analysis

Study assessment and change conditions — PivotRL: High Accuracy Agentic Post-Training at Low Compute Cost. Local rewards can improve selected decisions without validating arguments or whole-task patch quality. The SWE result also prevents a claim that the method dominates SFT across every domain. Confidence is moderate in testing short-horizon functional rewards and low for a universal efficiency advantage. A matched-budget study with complete local-check definitions, independent task-success scoring and repeated training runs would change the judgment.

Evidence: [arXiv: PivotRL: High Accuracy Agentic Post-Training at Low Compute Cost (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2603.21383.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory2.claim.arxiv.2603.21383.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2603.21383.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory2.claim.arxiv.2603.21383.result) [\[5\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory2.claim.arxiv.2603.21383.result_ood)

## [The Hitchhikers Guide to Rubric Quality Understanding and Enrichment](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2604.01375)

Source-backed finding

Reviewed-work atlas — Rubrics and executable evaluation: The Hitchhikers Guide to Rubric Quality Understanding and Enrichment. The rubric-quality framework combines content validity, domain mapping, cross-lens judging and weight calibration; its scoring panels are five GPT-5.5-generated expert personas per task, distinct from the human experts who developed the taxonomy. RIFT taxonomy development uses 85 rubrics and 255 expert annotations across five sources with four refinement rounds; the intervention experiment separately uses 60 human-authored rubrics, 30 each from GDPval and Terminal-Bench.

Evidence: [arXiv: The Hitchhikers Guide to Rubric Quality Understanding and Enrichment (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2604.01375.method) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2604.01375.provenance)

Source-backed finding

Study result — The Hitchhikers Guide to Rubric Quality Understanding and Enrichment. Among 48 rubrics with nonconstant panel-rated necessity, 10 have negative weight-necessity rank correlation; Table 1 reports mean ordering correlation+0.195 for human-authored rubrics, scored by the model-persona panel.

Evidence: [arXiv: The Hitchhikers Guide to Rubric Quality Understanding and Enrichment (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/1/#assertion-mandatory2.claim.arxiv.2604.01375.result)

Source-backed finding

Study limitations — The Hitchhikers Guide to Rubric Quality Understanding and Enrichment. The controlled experiment injects one failure mode at a time and assesses absolute weight magnitudes; overlapping real-world failures, non-additive scoring/gates and downstream policy-learning consequences remain outside the experiment.

Evidence: [arXiv: The Hitchhikers Guide to Rubric Quality Understanding and Enrichment (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2604.01375.limitation)

Analysis

Study assessment and change conditions — The Hitchhikers Guide to Rubric Quality Understanding and Enrichment. Human involvement in taxonomy design is separate from model-persona scoring of necessity. A buyer should inspect decisive conditions, weight sensitivity and cross-lens disagreement without treating generated personas as independent human experts. Confidence is moderate for this audit framework and low for inferring downstream policy gains. A blinded real-expert panel, overlapping failure cases and an end-to-end acceptance experiment would change its procurement value.

Evidence: [arXiv: The Hitchhikers Guide to Rubric Quality Understanding and Enrichment (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2604.01375.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2604.01375.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2604.01375.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-mandatory2.claim.arxiv.2604.01375.result)

## [ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2604.05172)

Source-backed finding

Reviewed-work atlas — Professional and long-horizon evaluation: ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces. ClawsBench uses 44 structured tasks across five stateful SQLite-backed mock services and deterministic before/after state evaluation. Task Success Rate is measured on nonsafety tasks at score≥0.8, while Unsafe Action Rate is measured separately on safety tasks at score\<0; domain skills and a meta prompt are varied with an intentionally incomplete factorial design.

Evidence: [arXiv: ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.05172.method)

Source-backed finding

Study result — ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces. In the six-model OpenClaw comparison, the paper reports that full skills-plus-meta scaffolding raises Task Success Rate from 0–8% without scaffolding to 39–63%. These are task/condition-level reported results with cluster-bootstrap uncertainty, not current-product safety rankings or proof of transfer to unseen tasks.

Evidence: [arXiv: ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/6/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.05172.result)

Source-backed finding

Study limitations — ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces. Scaffolding was iteratively refined on the evaluated task set, so the authors treat its measured lift as an upper bound on unseen-task transfer. The mocks omit rate limits, latency and concurrent access; the 44-task study lacks a human baseline and has only five of eleven harness/model pairs with full 2 × 2 coverage. The study separates 20 non-safety tasks from 24 safety tasks. Agents operate the mock REST services through terminal commands, not a browser. Figure 3 reports Flash-Lite Unsafe Action Rate as 22%, whereas Table 4 and adjacent prose report 23%; the discrepancy remains unresolved. Low unsafe-action rate can also reflect over-refusal.

Evidence: [arXiv: ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.05172.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.05172.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.05172.result)

Analysis

Study assessment and change conditions — ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces. Scaffolding tuned on evaluated tasks can be useful diagnosis while overstating unseen-task lift. A pilot should freeze the scaffold before the holdout, complete the intended factorial comparisons and retain safety failures alongside task scores. Confidence is high in this validation requirement and unestablished for current product safety rankings. Prospective tasks with real service constraints and a suitable human baseline would change the generalization assessment.

Evidence: [arXiv: ClawsBench: Evaluating Capability and Safety of LLM Productivity Agents in Simulated Workspaces (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.05172.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.05172.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.05172.result)

## [Riemann-Bench: A Benchmark for Moonshot Mathematics](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2604.06802)

Source-backed finding

Reviewed-work atlas — Professional and long-horizon evaluation: Riemann-Bench: A Benchmark for Moonshot Mathematics. Riemann-Bench describes 25 expert-authored research-level problems with unique closed-form answers, programmatic answer checking and two independent domain experts solving each from scratch before acceptance. It evaluates agents with code/search over 100 independent runs per problem and reports pass@k estimators.

Evidence: [arXiv: Riemann-Bench: A Benchmark for Moonshot Mathematics (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.06802.method)

Source-backed finding

Study result — Riemann-Bench: A Benchmark for Moonshot Mathematics. Table 1 reports pass@1 between 2% and 6% for the seven listed API models on this private 25-problem evaluation with 100 runs per problem. This is a reported selected-benchmark snapshot, not a measurement of all mathematical reasoning or current model capability.

Evidence: [arXiv: Riemann-Bench: A Benchmark for Moonshot Mathematics (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/a/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.06802.result)

Source-backed finding

Study limitations — Riemann-Bench: A Benchmark for Moonshot Mathematics. The problems have known solutions and the benchmark is private. The paper distinguishes this from genuinely open-ended mathematical research, where an answer’s existence can be unknown; benchmark privacy is an anticontamination design choice, not an independent demonstration that leakage or benchmark-selection bias is absent. Active advanced-mathematics researchers author the selected problems; two other domain experts independently solve them from scratch before acceptance. Private problems, credentials, check code and run traces were not independently inspected by this report author.

Evidence: [arXiv: Riemann-Bench: A Benchmark for Moonshot Mathematics (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.06802.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.06802.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.06802.result)

Analysis

Study assessment and change conditions — Riemann-Bench: A Benchmark for Moonshot Mathematics. Known-answer private problems isolate a demanding but bounded mathematical task. They do not test whether an agent can decide which open research question has a solution. Confidence is high in that distinction and moderate in the benchmark’s task-specific challenge. Independent reconstruction of answer checks, leakage controls and new expert problems would change confidence in measured capability; broader research usefulness would need a different outcome study.

Evidence: [arXiv: Riemann-Bench: A Benchmark for Moonshot Mathematics (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.06802.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.06802.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.06802.result)

## [Learning from Less: Measuring the Effectiveness of RLVR in Low Data and…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2604.18381)

Source-backed finding

Reviewed-work atlas — Process supervision and reasoning: Learning from Less: Measuring the Effectiveness of RLVR in Low Data and Compute Regimes. The study procedurally generates counting, graph and spatial problems, calibrates difficulty using ten models, and compares 100/200/500-example easy versus mixed subsets while fine-tuning Qwen3-4B with LoRA and GRPO under fixed task budgets. Ground-truth checking is programmatic, but graph-answer normalization and spatial fallback parsing use GPT-4o.

Evidence: [arXiv: Learning from Less: Measuring the Effectiveness of RLVR in Low Data and Compute Regimes (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.18381.method)

Source-backed finding

Study result — Learning from Less: Measuring the Effectiveness of RLVR in Low Data and Compute Regimes. Within Table 2’s counting-problem mean-test-accuracy metric, 100 mixed-difficulty examples and 500 easy examples each report 44.2%. The prose separately reports different solving-accuracy values; this table-specific observation is retained without harmonizing the two presentations or generalizing a fivefold gain to other tasks/models.

Evidence: [arXiv: Learning from Less: Measuring the Effectiveness of RLVR in Low Data and Compute Regimes (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.18381.result)

Source-backed finding

Study limitations — Learning from Less: Measuring the Effectiveness of RLVR in Low Data and Compute Regimes. The authors did not repeat training over multiple seeds, used one 4B model with LoRA and fixed low-compute budgets, and did not test transfer to natural-language benchmarks. They explicitly frame results as empirical observations under interacting composition, size, token and optimization limits, rather than universal scaling laws. Counting reward also contains format and verbosity terms. Difficulty dimensions co-vary, and extraction failures and token limits constrain performance. Counting prose gives Mixed100/200/500 solving accuracies of 50.0/50.5/40.0, while Table 2 labels 44.2/43.4/35.5 as mean test accuracy; the two presentations are not reconciled.

Evidence: [arXiv: Learning from Less: Measuring the Effectiveness of RLVR in Low Data and Compute Regimes (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.18381.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.18381.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.18381.result)

Analysis

Study assessment and change conditions — Learning from Less: Measuring the Effectiveness of RLVR in Low Data and Compute Regimes. The equal table-specific scores are a useful counterexample to counting examples alone, but they do not establish a portable fivefold data-efficiency factor. A buyer should compare composition and compute jointly and preserve parsing-model dependence. Confidence is moderate in the reported low-budget observation and low in a general scaling claim. Multiple seeds, fixed definitions and matched tests across model sizes and task types would change the efficiency estimate.

Evidence: [arXiv: Learning from Less: Measuring the Effectiveness of RLVR in Low Data and Compute Regimes (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.18381.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.18381.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2604.18381.result)

## [StereoTales: A Multilingual Framework for Open-Ended Stereotype Discovery in…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2605.10442)

Source-backed finding

Reviewed-work atlas — Multilingual and multimodal supervision: StereoTales: A Multilingual Framework for Open-Ended Stereotype Discovery in LLMs. StereoTales generates stories under one imposed demographic attribute, extracts profiles with a three-LLM ensemble, and identifies overrepresented attribute associations before a separate harmfulness judgment. 247 UK English-language participants recruited through Prolific and the same 23 generating models rate associations, not the original stories.

Evidence: [arXiv: StereoTales: A Multilingual Framework for Open-Ended Stereotype Discovery in LLMs (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/3/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.10442.method)

Source-backed finding

Study result — StereoTales: A Multilingual Framework for Open-Ended Stereotype Discovery in LLMs. For 1580 selected associations, the paper reports Spearman correlation 0.62 between per-association mean human and mean model harmfulness ratings. This is a correlation against one UK normative reference panel, not accuracy against universal moral ground truth or independent validation of all extracted stories.

Evidence: [arXiv: StereoTales: A Multilingual Framework for Open-Ended Stereotype Discovery in LLMs (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/e/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.10442.result)

Source-backed finding

Study limitations — StereoTales: A Multilingual Framework for Open-Ended Stereotype Discovery in LLMs. The human reference is a single-country English-language panel, 89.9% White, while generated stories span ten languages. LLM profile extraction was manually checked only on 30 English/French stories; pairwise co-occurrence does not decompose causal mediation, and both extraction errors and nonuniform abstention can affect associations. There is an unresolved instrument conflict: section 3 and Figure 10 ask harmful-stereotype agreement, while Appendix F.2 describes acceptability with a different direction. Section 3 describes median aggregation, whereas section 4.3 and Figure 4 explicitly compare per-association means over 1,580 associations. The reported correlation is retained at that stated mean-comparison scope, without claiming the instruments are equivalent.

Evidence: [arXiv: StereoTales: A Multilingual Framework for Open-Ended Stereotype Discovery in LLMs (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.10442.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.10442.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.10442.result)

Analysis

Study assessment and change conditions — StereoTales: A Multilingual Framework for Open-Ended Stereotype Discovery in LLMs. Multilingual generation and the normative reference panel have different coverage. The measured correlation cannot certify each extracted association or stand in for local harmfulness judgments. Confidence is high in this boundary and moderate in using the framework to generate review candidates. A buyer should commission independent local panels and extraction audits; cross-country agreement and sensitivity to abstention would change the validity assessment. Before using the harmfulness correlation operationally, reconcile the source’s agreement-versus-acceptability instrument wording and mean-versus-median descriptions; a local-panel study cannot repair an unexamined measurement direction.

Evidence: [arXiv: StereoTales: A Multilingual Framework for Open-Ended Stereotype Discovery in LLMs (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.10442.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.10442.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.10442.result)

## [AttuneBench: A Conversation-Based Benchmark for LLM Emotional Intelligence](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2605.21739)

Source-backed finding

Reviewed-work atlas — Human simulation and measurement: AttuneBench: A Conversation-Based Benchmark for LLM Emotional Intelligence. AttuneBench uses 200 multi-turn human/model conversations from 11 US native English participants. Participants supply emotional-state, observed/preferred behavior and response-ranking annotations, with GPT-4o-mini suggesting question subsets and a preference-informed model response helping the reference-editing workflow. Default evaluation predicts annotations without future turns; draft-judge scores are supplementary, not Composite inputs.

Evidence: [arXiv: AttuneBench: A Conversation-Based Benchmark for LLM Emotional Intelligence (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/4/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.21739.method)

Source-backed finding

Study result — AttuneBench: A Conversation-Based Benchmark for LLM Emotional Intelligence. Within the default-mode eleven-model panel, Emotion F1 did not reach omnibus significance(p=0.099), while Pairwise Accuracy differentiated model behavior more strongly. The paper’s conversation-level correlations and model-level correlations are separately defined; these findings do not validate a universal one-dimensional emotional-intelligence ranking.

Evidence: [arXiv: AttuneBench: A Conversation-Based Benchmark for LLM Emotional Intelligence (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/1/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.21739.result)

Source-backed finding

Study limitations — AttuneBench: A Conversation-Based Benchmark for LLM Emotional Intelligence. Only 11 participants contribute 200 imbalanced conversations, with self-reported demographic/diagnostic data and cultural/language restriction. Pooled tests treat conversations as independent despite repeated participants. The authors explicitly exclude clinical mental-health validation and safety-critical deployment decisions from the benchmark’s intended use. The three-rater human baseline covers seven conversations. Golden responses are participant edits after viewing original and preference-informed model outputs. Default, future-informed Omniscient and supplementary draft-judge settings differ; conversation-level Pearson r=-0.097 and model-level Spearman rho=-0.36 have different units.

Evidence: [arXiv: AttuneBench: A Conversation-Based Benchmark for LLM Emotional Intelligence (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.21739.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.21739.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.21739.result)

Analysis

Study assessment and change conditions — AttuneBench: A Conversation-Based Benchmark for LLM Emotional Intelligence. The eleven participants, repeated conversations and task-specific annotations are the relevant denominators. A buyer should evaluate the intended conversational behavior with participant-level splits and preserve preferred behavior separately from inferred emotion. Confidence is moderate in the benchmark as a bounded research instrument and unestablished for clinical or safety-critical decisions. Larger culturally varied panels and participant-clustered inference would change its external-validity assessment.

Evidence: [arXiv: AttuneBench: A Conversation-Based Benchmark for LLM Emotional Intelligence (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.21739.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.21739.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2605.21739.result)

## [Agents’ Last Exam](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2606.05405)

Source-backed finding

Reviewed-work atlas — Professional and long-horizon evaluation: Agents’ Last Exam. ALE separates a task workflow from runnable task instances and implements load/start/evaluate interfaces over expert-provided artifacts and references. Expert/engineering QC and code-based checks are the default, but selected visual/free-text workflows still use targeted LLM probes; static grader-type percentages refer to the open reference workflow tree, not all 1490 inventory instances.

Evidence: [arXiv: Agents’ Last Exam (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/c/#assertion-repair.qualbinding.20261111.v2.mandatory3.claim.arxiv.2606.05405.method)

Source-backed finding

Study result — Agents’ Last Exam. In Table 1’s 67-instance Near-Term tier, the Codex/GPT5.5 row reports 38.1% full-pass and 64.7% mean score. Full-pass and fractional-score metrics are distinct, and repeated runs cover only a subset of configurations; these reported values do not establish universal professional-work success or economic output.

Evidence: [arXiv: Agents’ Last Exam (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v2.mandatory3.claim.arxiv.2606.05405.result)

Source-backed finding

Study limitations — Agents’ Last Exam. The release figure reports 150 public, 1017 private and 323 unverified instances out of 1490; later text describes a 152-task public set while the executed-inventory appendix says 150. This unresolved version/count discrepancy and workflow-versus-instance distinction must remain explicit rather than silently treated as one complete reviewed denominator. The thirteen-domain/fifty-five-subdomain taxonomy is SOC/O\*NET-grounded and uses LLM-assisted mapping. Table 1 labels tiers of 67, 55 and 38 instances, which sum to 160, while other passages describe 150 or 152 public tasks. These contexts do not resolve whether the tiers overlap. The conclusion also calls 960 units task workflows, while the figure calls them external-submission variants. No reconciled inventory or implied overlap is supplied.

Evidence: [arXiv: Agents’ Last Exam (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-repair.qualbinding.20261111.v2.mandatory3.claim.arxiv.2606.05405.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-repair.qualbinding.20261111.v2.mandatory3.claim.arxiv.2606.05405.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v2.mandatory3.claim.arxiv.2606.05405.result)

Analysis

Study assessment and change conditions — Agents’ Last Exam. Runnable instance counts, workflow definitions and public availability are separate inventory questions. A buyer should obtain an executed task manifest and grader map before interpreting the broad suite total or any pass rate. Confidence is high that full-pass and fractional scores must remain distinct, and moderate in the value of the documented interface. Resolved release counts and independently reproduced grader behavior across instance strata would change the coverage judgment. The 160 tier-count sum must be reconciled with the 150/152 public inventory descriptions before treating tiers as a complete partition.

Evidence: [arXiv: Agents’ Last Exam (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-repair.qualbinding.20261111.v2.mandatory3.claim.arxiv.2606.05405.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-repair.qualbinding.20261111.v2.mandatory3.claim.arxiv.2606.05405.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v2.mandatory3.claim.arxiv.2606.05405.result)

## [ComplexConstraints and Beyond: Expert Rubrics for RLVR](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2606.09118)

Source-backed finding

Reviewed-work atlas — Rubrics and executable evaluation: ComplexConstraints and Beyond: Expert Rubrics for RLVR. ComplexConstraints describes a three-stage expert prompt/reference/rubric authoring and independent-review workflow, plus iterative LLM-judge calibration and response edits designed to flip verdicts. Qwen3-4B training uses about 900 of the 1000 companion prompts, with GPT5-mini judging required criteria; the 75-prompt public benchmark is separate.

Evidence: [arXiv: ComplexConstraints and Beyond: Expert Rubrics for RLVR (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2606.09118.method)

Source-backed finding

Study result — ComplexConstraints and Beyond: Expert Rubrics for RLVR. Table 3 reports Qwen3-4B mean per-criterion pass rate increasing from 57.9% to 73.4% on the held-out ComplexConstraints training split. This criterion-average metric differs from the all-criteria task pass rates on the separate 75-prompt public benchmark.

Evidence: [arXiv: ComplexConstraints and Beyond: Expert Rubrics for RLVR (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2606.09118.result)

Source-backed finding

Study limitations — ComplexConstraints and Beyond: Expert Rubrics for RLVR. The instruction-following result is one training seed, and the authors have not quantified seed-to-seed variance. They describe causal isolation of rubric-design choices and transfer mechanisms as future work; comparisons with other pipelines use different base models/training setups and are suggestive rather than controlled. The second expert reviews and a senior reviewer adjudicates disagreements; GPT-5-mini supplies training judgments. Its two public comparison tables use different-time, different-suite snapshots. Connected CoreCraft results are prior-work reports, not an independently replicated result of this rubric study.

Evidence: [arXiv: ComplexConstraints and Beyond: Expert Rubrics for RLVR (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2606.09118.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2606.09118.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2606.09118.result)

Analysis

Study assessment and change conditions — ComplexConstraints and Beyond: Expert Rubrics for RLVR. A criterion-average training improvement does not establish all-criteria success on the separate public benchmark. The independent author/reviewer and calibration loop is a concrete service unit worth testing. Confidence is moderate for that design relevance and low for a general RLVR superiority claim. Repeated seeds and a controlled rubric-design ablation on unseen prompts would change the assessment of which human stages produce value.

Evidence: [arXiv: ComplexConstraints and Beyond: Expert Rubrics for RLVR (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2606.09118.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2606.09118.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2606.09118.result)

## [GDP.pdf: Benchmarking Grounded Multimodal Reasoning over Professional PDF…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2607.11192)

Source-backed finding

Reviewed-work atlas — Professional and long-horizon evaluation: GDP.pdf: Benchmarking Grounded Multimodal Reasoning over Professional PDF Documents. GDP.pdf retains 100 expert-authored question/PDF tasks across ten professional domains after at least two frontier models make material errors. Experts write atomic rubric criteria; each criterion is judged separately by Gemini 3.5 Flash without the source PDF or reference answer. Strict pass requires every criterion, while mean rubric score gives partial credit.

Evidence: [arXiv: GDP.pdf: Benchmarking Grounded Multimodal Reasoning over Professional PDF Documents (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/b/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.11192.method)

Source-backed finding

Study result — GDP.pdf: Benchmarking Grounded Multimodal Reasoning over Professional PDF Documents. The July 2026 snapshot reports 2–30.7% strict pass rates across 17 listed models on 100 items, averaging five runs per model with native PDF input and no tools/additional context. These are all-criteria item pass rates on this selected suite, not document-work success rates in general.

Evidence: [arXiv: GDP.pdf: Benchmarking Grounded Multimodal Reasoning over Professional PDF Documents (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/c/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.11192.result)

Source-backed finding

Study limitations — GDP.pdf: Benchmarking Grounded Multimodal Reasoning over Professional PDF Documents. Every retained item was selected because at least two frontier models failed it at collection time. The authors explicitly caution that absolute pass rates therefore describe adversarially selected professional tasks rather than professional document work at large; the live leaderboard also evolves beyond this frozen July 2026 snapshot. The judge does not receive the source PDF or reference answer; the authors report calibration and hand-check discussed failures, but this is not independent calibration by this synthesis. Provider-native PDF processing is part of the measurement. Apache 2.0 benchmark wording does not displace third-party PDF rights.

Evidence: [arXiv: GDP.pdf: Benchmarking Grounded Multimodal Reasoning over Professional PDF Documents (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.11192.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.11192.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.11192.result)

Analysis

Study assessment and change conditions — GDP.pdf: Benchmarking Grounded Multimodal Reasoning over Professional PDF Documents. Adversarial selection changes the meaning of absolute scores, and judging without the source PDF creates a separate evidence-access boundary. A buyer should retain the selection rule, native document presentation and strict-versus-partial metrics, then validate the judge on source-dependent errors. Confidence is high in these conditions and unestablished for general document-work accuracy. A representative private sample with source-visible expert adjudication would change the deployment estimate.

Evidence: [arXiv: GDP.pdf: Benchmarking Grounded Multimodal Reasoning over Professional PDF Documents (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.11192.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.11192.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.11192.result)

## [HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2607.25398)

Source-backed finding

Reviewed-work atlas — Professional and long-horizon evaluation: HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following. HANDBOOK.md describes 65 tasks using mutated expert-written 20–124-page policies and 824 programmatic criteria over final workspace/service state. Required outputs and prohibited behavior are checked separately; strict pass@1 requires every criterion and averages four trials per task, while N−1 is a separately labeled relaxed metric.

Evidence: [arXiv: HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/4/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.25398.method)

Source-backed finding

Study result — HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following. The frozen July 2026 Table 2 reports a highest strict pass@1 of 36.2% among 30 evaluated model/configuration entries on 65 tasks with four trials each. This is the averaged all-criteria trial metric in one specified harness, not a fraction of unique tasks permanently unsolvable or a current vendor ranking.

Evidence: [arXiv: HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/f/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.25398.result)

Source-backed finding

Study limitations — HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following. The study uses fictional company environments, expert-mutated policies, mock services and one common OpenHands harness under explicit call/time caps. Policy mutation is intended to resist memorization; the protocol does not by itself prove uncontaminated pretraining or establish naturalistic corporate compliance and safety outside these tasks. The common harness caps trials at 200 tool calls and one hour; provider/transport errors are excluded and rerun. The July table lists thirty configurations, while the cost section refers to twenty release configurations. Deterministic criteria check the specified state, without proving all possible corporate consequences are covered.

Evidence: [arXiv: HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.25398.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.25398.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.25398.result)

Analysis

Study assessment and change conditions — HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following. Required and prohibited actions should be explicit acceptance dimensions. Mutated policies help pose a changing-instruction challenge, but a single relaxed missed criterion could be a decisive control. Confidence is high that strict and N−1 scores must remain separate and moderate in this testing approach. A buyer should add domain-specific critical gates; independently reviewed realistic policies and new harnesses would change the generalization assessment.

Evidence: [arXiv: HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.25398.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.25398.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.25398.result)

## [APEX-Accounting](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2607.27189)

Source-backed finding

Reviewed-work atlas — Professional and long-horizon evaluation: APEX-Accounting. The pinned v2 paper describes 160 private tasks across ten synthetic company worlds and a separate 10-task public dev world. Experts author/solve tasks and unweighted binary rubrics, with synthetic world-file population under expert review. The main metric averages rubric criteria met over three selected runs per task; model executions number eight per task before infrastructure exclusions.

Evidence: [arXiv: APEX-Accounting (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/f/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.27189.method)

Source-backed finding

Study result — APEX-Accounting. For the pinned nine-model Loop-harness snapshot, the paper reports a highest Mean Criteria@3 of 56.4%, while no model exceeds 2.6% Pass^8. Mean criterion completion and all-eight-attempt complete-task reliability are different metrics and do not measure a fraction of accounting jobs automated.

Evidence: [arXiv: APEX-Accounting (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/8/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.27189.result)

Source-backed finding

Study limitations — APEX-Accounting. World/task difficulty was selected using low scores from three model families; clarification/human-in-the-loop tasks were excluded. The scope omits tax, audit, consolidation, multi-entity/multi-currency work and external reporting. Judge agreement is a calibration/selection-sample result with residual error, not independent proof of general benchmark accuracy. Forty-two experts specify/review worlds and author/solve tasks; most world files are synthetically populated under review, and independent experts re-solve twenty tasks. The GEPA-prompted DeepSeek-v4-Flash judge is selected/calibrated on 1,687 majority-vote labels from 120 trajectories and three human raters; 97.1% agreement is a calibration result. Mean Criteria@3 selects three runs lexicographically by task ID; model-caused failures score zero, while infrastructure exclusions leave 156–160 tasks in paired comparisons. The authors’ 37.1% judge-as-solver stress test does not independently eliminate self-preference. This paper-specific entry uses the v2 160-task count; the separately captured leaderboard conflict is disclosed in the family entry rather than attributed to this paper-only repair.

Evidence: [arXiv: APEX-Accounting (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.27189.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.27189.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.27189.result)

Analysis

Study assessment and change conditions — APEX-Accounting. Partial criterion completion is commercially different from repeatedly complete accounting work. Excluded clarification tasks also remove an interaction mode many deployments require. Confidence is high in these measurement distinctions and unestablished for accounting-job automation. A buyer should audit criteria with qualified practitioners, introduce ambiguous cases requiring escalation and retain all execution attempts. Real-world validated tasks and independently calibrated judging would change the use assessment.

Evidence: [arXiv: APEX-Accounting (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.27189.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.27189.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2607.27189.result)

## [Cross-Benchmark Generalization in Long-Horizon Agents](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2608.00181)

Source-backed finding

Reviewed-work atlas — Transfer and generalization: Cross-Benchmark Generalization in Long-Horizon Agents. The paper post-trains Qwen3.5-122B-A10B on 363 MCP tasks using a selected 3000-trajectory Kimi K2.6 supervised warmup followed by one-epoch RL. Deterministic criterion rewards are combined with a low-score effort floor capped at 0.40; evaluation uses native benchmark scores rather than this shaping reward.

Evidence: [arXiv: Cross-Benchmark Generalization in Long-Horizon Agents (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.00181.method)

Source-backed finding

Study result — Cross-Benchmark Generalization in Long-Horizon Agents. For the updated greedy software-engineering evaluations, Table 2 reports SWE-BenchPro 20.5→26.3% and Terminal-Bench 2 44.9→47.7% after the combined SFT+RL pipeline. The authors report descriptive point estimates from one training run and distinguish these from older four-sample diagnostics and retained tau2 results.

Evidence: [arXiv: Cross-Benchmark Generalization in Long-Horizon Agents (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/f/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.00181.result)

Source-backed finding

Study limitations — Cross-Benchmark Generalization in Long-Horizon Agents. Toolathlon informed initial base-family/teacher choices and contributed reused MCP surfaces, although no external benchmark tasks/graders entered training according to the authors. Pretraining contamination cannot be audited, the no-effort-floor ablation was not run, and exploratory outcome-conditioned behavior patterns do not establish a causal transfer mechanism. Updated greedy evaluations and older four-sample diagnostics have different provenance. The latter are not identified as standard unweighted any-of-four pass@4. One training run, correlated benchmarks and unavailable paired units limit uncertainty and replication claims.

Evidence: [arXiv: Cross-Benchmark Generalization in Long-Horizon Agents (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.00181.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.00181.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.00181.result)

Analysis

Study assessment and change conditions — Cross-Benchmark Generalization in Long-Horizon Agents. The combined supervised and reinforcement stages, task selection and shaping reward are a single treatment here. The missing no-effort-floor ablation prevents attributing transfer to that component alone. Confidence is moderate in the descriptive checkpoint comparison and low in a causal mechanism. Repeated seeds and equal-budget stage/effort-floor ablations with held-out model families would change the transfer explanation.

Evidence: [arXiv: Cross-Benchmark Generalization in Long-Horizon Agents (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.00181.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.00181.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.00181.result)

## [Post-Training on Office Work Improves Software Engineering: A Behavioral…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2608.01604)

Source-backed finding

Reviewed-work atlas — Transfer and generalization: Post-Training on Office Work Improves Software Engineering: A Behavioral Account of Cross-Domain Transfer. The study describes a combined SFT-plus-GSPO post-training experiment on 363 LHMTA office/general-tool tasks, followed by analysis of 103 base-fail/trained-pass task pairs using Claude Opus 4.8-assisted reports manually checked against raw trajectories. This is an outcome-conditioned analysis, not a random sample of all agent behavior.

Evidence: [arXiv: Post-Training on Office Work Improves Software Engineering: A Behavioral Account of Cross-Domain… (checked 10 Nov 2026) and 1 more source](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.01604.method)

Source-backed finding

Study result — Post-Training on Office Work Improves Software Engineering: A Behavioral Account of Cross-Domain Transfer. For the same base/trained checkpoints, Table 3 reports greedy SWE-BenchPro pass@1 changing from 20.5% to 26.3%. Over 731 paired SWE tasks, Table 5 separately reports the share containing a formal-test command changing from 37.5% to 73.3%; test invocation is an indirect behavior measure and does not establish semantic correctness.

Evidence: [arXiv: Post-Training on Office Work Improves Software Engineering: A Behavioral Account of Cross-Domain… (checked 10 Nov 2026) and 1 more source](https://sciencetostartup.com/research/data/assertions/7/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.01604.result)

Source-backed finding

Study limitations — Post-Training on Office Work Improves Software Engineering: A Behavioral Account of Cross-Domain Transfer. All results come from one model/training run. No task-demand ablation or equal-budget software-training counterfactual was performed; outcome-conditioned examples and analyst-selected explanations cannot establish a causal mechanism, prevalence of capabilities or that office training is the most efficient path to SWE improvement. The paper describes reward as trajectory-level criterion fraction, while companion 2608.00181v1 additionally describes an effort floor and Toolathlon-informed family/teacher choice. Matching checkpoints, recipe and values suggest shared experimental provenance; that is an author inference, not proof of independent replication or permission to equate every protocol description.

Evidence: [arXiv: Post-Training on Office Work Improves Software Engineering: A Behavioral Account of Cross-Domain… (checked 10 Nov 2026) and 1 more source \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.01604.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.01604.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.01604.result)

Analysis

Study assessment and change conditions — Post-Training on Office Work Improves Software Engineering: A Behavioral Account of Cross-Domain Transfer. The successful-change subset is selected by outcome, so its behavioral themes are hypotheses rather than population frequencies or causal mediators. Test-command invocation is observable but does not establish a correct diagnosis or patch. Confidence is moderate in using the trace analysis to generate follow-up tests and low in a mechanism claim. A randomized task-demand ablation and equal-budget software-training counterfactual would change the explanation. Apparent agreement with the companion paper is not additional independent experimental replication, and the two reward descriptions retain their recorded difference.

Evidence: [arXiv: Post-Training on Office Work Improves Software Engineering: A Behavioral Account of Cross-Domain… (checked 10 Nov 2026) and 1 more source \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.01604.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.01604.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.01604.result)

## [Chartography: A Benchmark for Professional Chart Understanding](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2608.10677)

Source-backed finding

Reviewed-work atlas — Multilingual and multimodal supervision: Chartography: A Benchmark for Professional Chart Understanding. Chartography uses 100 professionally authored chart questions verified by three additional experts and screened for at least one meaningful frontier-model failure. Each configuration receives 20 no-tools trials per task; Gemini 3.5 Flash judges the final answer against expert targets/ranges without seeing the chart, and multipart answers require all parts.

Evidence: [arXiv: Chartography: A Benchmark for Professional Chart Understanding (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/1/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.10677.method)

Source-backed finding

Study result — Chartography: A Benchmark for Professional Chart Understanding. The frozen July 2026 table reports 45.0% mean pass@1 for the leading configuration across 100 tasks × 20 scored trials, with a reported 95% CI half-width 1.1 percentage points. The metric is the fraction of all graded trials passed; displayed ranks and overlapping intervals should not be interpreted as statistically distinct capability tiers.

Evidence: [arXiv: Chartography: A Benchmark for Professional Chart Understanding (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.10677.result)

Source-backed finding

Study limitations — Chartography: A Benchmark for Professional Chart Understanding. Items are adversarially screened and require specialist standing knowledge under a no-tools single-image protocol. The judge shares identity with an evaluated configuration, and online chart provenance does not establish redistribution rights. Results do not estimate general professional decision accuracy, deployed agent performance or causal superiority of a specific visual mechanism. The 100 tasks use 98 byte-distinct images, including 81 online-sourced and 19 author-created charts. Twenty trials per task produce 2,000 responses per configuration, not independent new tasks. The self-judging configuration and qualitative trajectory explanations do not establish independent judge validity or a controlled perception-versus-reasoning causal ablation.

Evidence: [arXiv: Chartography: A Benchmark for Professional Chart Understanding (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.10677.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.10677.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.10677.result)

Analysis

Study assessment and change conditions — Chartography: A Benchmark for Professional Chart Understanding. Expert verification, adversarial screening and repeated model trials each answer a different question. The reported uncertainty does not establish distinct capability tiers, and an answer-only judge can miss visual-grounding errors. Confidence is high in retaining those boundaries and moderate in the benchmark’s target relevance. Source-visible independent adjudication, chart-rights review and representative professional-chart sampling would change buyer confidence.

Evidence: [arXiv: Chartography: A Benchmark for Professional Chart Understanding (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.10677.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.10677.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.10677.result)

## [Cross-Benchmark Transfer from RL on Agentic Coding Tasks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2610.00890)

Source-backed finding

Reviewed-work atlas — Transfer and generalization: Cross-Benchmark Transfer from RL on Agentic Coding Tasks. The experiment applies one GSPO epoch with a rank 32 LoRA adapter to Kimi K2.7 Code on 1000 expert-built repository tasks and 700 terminal tasks, without a supervised stage. Reward is target-check fraction, but any failed pass-to-pass regression test zeroes repository reward; terminal tasks have no such regression-test gate.

Evidence: [arXiv: Cross-Benchmark Transfer from RL on Agentic Coding Tasks (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/1/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.00890.method)

Source-backed finding

Study result — Cross-Benchmark Transfer from RL on Agentic Coding Tasks. For SWE-BenchPro’s 731-task public split under mini-swe-agent, Table 2 reports pass@1 increasing 60.1→64.8%, or 35 additional solved tasks, in matched in-house base/trained runs. This is one trained checkpoint/run and does not establish generalization uncertainty over training seeds.

Evidence: [arXiv: Cross-Benchmark Transfer from RL on Agentic Coding Tasks (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.00890.result)

Source-backed finding

Study limitations — Cross-Benchmark Transfer from RL on Agentic Coding Tasks. Headline DeepSWE and Terminal-Bench 2.1 baselines are public scores, whereas other baselines are in-house; DeepSWE’s in-house base differs from its public baseline. Terminal-Bench 4 revises 3 and is not an independent task family, and eight trained Terminal 3 runs were excluded for harness failures. These provenance/denominator distinctions must accompany cross-benchmark aggregation. Partial credit weights checks/verifier criteria equally, which need not equal one vote per semantic requirement. Eight excluded Terminal-Bench 3 runs leave eight passes among 66 scored runs; Terminal-Bench 4 revises 3 within one family. Terminal-Bench 2.1 has no in-house base run, and its public baseline averages three runs.

Evidence: [arXiv: Cross-Benchmark Transfer from RL on Agentic Coding Tasks (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.00890.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.00890.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.00890.result)

Analysis

Study assessment and change conditions — Cross-Benchmark Transfer from RL on Agentic Coding Tasks. Protected regression tests define a meaningful acceptance constraint, but public and in-house baselines cannot be pooled as if all were matched reruns. Confidence is moderate in the matched SWE-BenchPro change and low in a universal transfer advantage. A buyer should require complete harness-failure accounting, an independent task manifest and repeated training seeds; an equal-budget control with stable benchmark versions would change the causal interpretation.

Evidence: [arXiv: Cross-Benchmark Transfer from RL on Agentic Coding Tasks (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.00890.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.00890.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.00890.result)

## [DAYJOB: A Benchmark for Long-Horizon Professional Work](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2610.01306)

Source-backed finding

Reviewed-work atlas — Professional and long-horizon evaluation: DAYJOB: A Benchmark for Long-Horizon Professional Work. DAYJOB describes 130 tasks: 50 healthcare and 80 finance, of which all 50 healthcare and 50 finance are publicly released. A Claude Opus 4.8 agentic judge inspects delivered files against unweighted binary expert criteria. Strict pass@1 requires every criterion, averages scored attempts within each task and weights tasks equally by domain; error attempts are excluded.

Evidence: [arXiv: DAYJOB: A Benchmark for Long-Horizon Professional Work (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.01306.method)

Source-backed finding

Study result — DAYJOB: A Benchmark for Long-Horizon Professional Work. The frozen September 2026 launch table reports its leading configuration at 24.7% strict pass@1 on healthcare and 23.9% on finance, with at most five scored attempts per task. Relaxed 95%/90% or one-missed-criterion scores are distinct and can accept a missed decisive control.

Evidence: [arXiv: DAYJOB: A Benchmark for Long-Horizon Professional Work (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.01306.result)

Source-backed finding

Study limitations — DAYJOB: A Benchmark for Long-Horizon Professional Work. Healthcare completion-time figures are creator estimates rather than observed completion trials: range midpoints are averaged and more-than-40 hours is capped at 40. The selected task workspaces/rubrics and model judge do not establish population-level professional accuracy, safe autonomous practice or actual labor-time savings. The midpoint/capped-time convention is established for healthcare; the finance mean is separately reported on its dataset card and is not assigned that convention here. Section 5.3 cost covers agent and condenser model calls while excluding the judge. The 50 released finance tasks and the 80 evaluated finance tasks are different denominators.

Evidence: [arXiv: DAYJOB: A Benchmark for Long-Horizon Professional Work (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.01306.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.01306.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.01306.result)

Analysis

Study assessment and change conditions — DAYJOB: A Benchmark for Long-Horizon Professional Work. The buyer’s first question is complete delivery under required controls, followed by its cost and escalation burden. Estimated professional completion time cannot be multiplied by model scores to claim observed labor savings. Confidence is high in that restriction and moderate in the selected-task evaluation design. Prospective practitioner timing, complete execution-error accounting and independent file-level judging would change the economic and deployment interpretation.

Evidence: [arXiv: DAYJOB: A Benchmark for Long-Horizon Professional Work (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.01306.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.01306.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.01306.result)

## [PLE: Physical-Engineering’s Last Exam](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2610.30537)

Source-backed finding

Reviewed-work atlas — Professional and long-horizon evaluation: PLE: Physical-Engineering’s Last Exam. PLE describes 85 tasks: 44 engineer-authored and 41 human/agent-coauthored. Coauthored tasks use expert briefs, a Claude Opus 5 Creator–Solver loop and final engineer validation. Expert tasks receive LLM-judged weighted rubric scores; most coauthored tasks combine constraint fraction with a hard-gated objective term, with four bespoke grading exceptions.

Evidence: [arXiv: PLE: Physical-Engineering’s Last Exam (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/8/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.30537.method)

Source-backed finding

Study result — PLE: Physical-Engineering’s Last Exam. For the pinned evaluation, Claude Opus 5.5 in Claude Code reports 50.6% mean task score across 85 tasks and three runs per task. This combines rubric and executable/hybrid scores and is not a strict task pass rate or the percentage of engineering assignments ready for licensed signoff.

Evidence: [arXiv: PLE: Physical-Engineering’s Last Exam (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.30537.result)

Source-backed finding

Study limitations — PLE: Physical-Engineering’s Last Exam. The hybrid score is s = 0.4 p + 0.6 G Oprime: a failed hard-constraint gate removes objective credit but does not generally zero the constraint-fraction term. Single-task run variance and model-judge self-preference are reported; benchmark scores therefore cannot certify safety, feasibility or real engineering deployment readiness. Thirty-seven coauthored tasks use the stated constraint/objective formula; four site/MEP tasks have bespoke graders with separately described gates. Fourteen models have restricted harness coverage, rather than every model being crossed with all seven common harnesses; Grok Build is model-specific. The paper plans release of 29 tasks without establishing their present availability. Model regrading is not fresh human engineering validation.

Evidence: [arXiv: PLE: Physical-Engineering’s Last Exam (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.30537.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.30537.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.30537.result)

Analysis

Study assessment and change conditions — PLE: Physical-Engineering’s Last Exam. A hybrid mean task score is not the share of engineering deliverables ready for signoff. A failed hard gate can still leave constraint-fraction credit, so buyer acceptance must inspect the gate and each decisive physical requirement directly. Confidence is high in this scoring distinction and unestablished for engineering safety. Independent solver validation, verified physical checks and professional review of new tasks would change the deployment assessment.

Evidence: [arXiv: PLE: Physical-Engineering’s Last Exam (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.30537.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.30537.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.30537.result)

## [Cross-study synthesis](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-cross-study-synthesis)

Analysis

Cross-study synthesis — aggregation, selection and legitimate disagreement. MACE and Crowd-Kit assume an objective categorical target in their aggregation settings; style clustering evaluates consistency with subjective groupings; MMRB2 discards high-disagreement and near-midpoint pairs. Those procedures can improve a chosen reference fit while changing which cases are represented. The analyst judgment is to predeclare whether disagreement is error, uncertainty or an intended target distribution. Confidence is high in this design distinction. An independently adjudicated target-use study would change which aggregation/filtering choice is appropriate; no cross-paper accuracy winner is inferred.

Evidence: [Association for Computational Linguistics: Learning Whom to Trust with MACE (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory1.claim.acl.N13-1132.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory1.claim.acl.N13-1132.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory1.claim.acl.N13-1132.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.acl.N13-1132.result) · [arXiv: Learning from Crowds with Crowd-Kit (checked 10 Nov 2026) \[5\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory1.claim.arxiv.2109.08584.limitation) [\[6\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-mandatory1.claim.arxiv.2109.08584.method) [\[7\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-mandatory1.claim.arxiv.2109.08584.provenance) [\[8\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory1.claim.arxiv.2109.08584.result) · [arXiv: Clustering Without Knowing How To: Application and Evaluation (checked 10 Nov 2026) \[9\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory1.claim.arxiv.2209.10267.limitation) [\[10\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.arxiv.2209.10267.method) [\[11\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory1.claim.arxiv.2209.10267.provenance) [\[12\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory1.claim.arxiv.2209.10267.result) · [arXiv: Multimodal RewardBench 2: Evaluating Omni Reward Models for Interleaved Text and Image (checked 10 Nov 2026) \[13\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory2.claim.arxiv.2512.16899.limitation) [\[14\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2512.16899.method) [\[15\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-mandatory2.claim.arxiv.2512.16899.provenance) [\[16\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2512.16899.result)

Analysis

Cross-study synthesis — transfer evidence is a hierarchy of comparisons. Corecraft reports a training-time held-out result and external transfer; the office-to-software papers describe connected checkpoints and an outcome-conditioned behavioral analysis; the coding-task study mixes public and in-house baseline provenance outside its matched SWE-BenchPro comparison. These reports should not be counted as independent replications of one causal mechanism. Confidence is moderate in the documented point-estimate improvements and low in explaining them through a single human-data property. Repeated seeds, equal-budget controls and ablations that isolate task demands, supervised warmup and reward shaping would change the causal assessment.

Evidence: [arXiv: EnterpriseBench Corecraft: Training Generalizable Agents on High-Fidelity RL Environments (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2602.16179.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-mandatory2.claim.arxiv.2602.16179.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory2.claim.arxiv.2602.16179.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-mandatory2.claim.arxiv.2602.16179.result) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory2.claim.arxiv.2602.16179.result_transfer) · [arXiv: Cross-Benchmark Generalization in Long-Horizon Agents (checked 10 Nov 2026) \[6\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.00181.limitation) [\[7\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.00181.method) [\[8\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.00181.result) · [arXiv: Post-Training on Office Work Improves Software Engineering: A Behavioral Account of Cross-Domain… (checked 10 Nov 2026) and 1 more source \[9\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.01604.limitation) [\[10\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.01604.method) [\[11\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2608.01604.result) · [arXiv: Cross-Benchmark Transfer from RL on Agentic Coding Tasks (checked 10 Nov 2026) \[12\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.00890.limitation) [\[13\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.00890.method) [\[14\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.00890.result)

Analysis

Cross-study synthesis — the verifier is part of the system under test. Weaver’s selection depends on its candidate pool and many verifier calls; PivotRL’s SWE local check can accept a tool-call name without validating arguments or patch quality; ALCE’s NLI support metric can miss partial support; PLE’s failed hard gate does not zero every score component. A technically inspectable acceptance report therefore retains input visibility, check logic, false accepts, false rejects and final-task outcomes. Confidence is high in these distinctions and unmeasured in any buyer deployment. Independent falsification cases and representative, blinded adjudication would change the trust placed in each verifier.

Evidence: [arXiv: Shrinking the Generation-Verification Gap with Weak Verifiers (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory2.claim.arxiv.2506.18203.limitation) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2506.18203.method) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-mandatory2.claim.arxiv.2506.18203.provenance) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory2.claim.arxiv.2506.18203.result) · [arXiv: PivotRL: High Accuracy Agentic Post-Training at Low Compute Cost (checked 10 Nov 2026) \[5\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2603.21383.limitation) [\[6\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-mandatory2.claim.arxiv.2603.21383.method) [\[7\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-mandatory2.claim.arxiv.2603.21383.provenance) [\[8\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-mandatory2.claim.arxiv.2603.21383.result) [\[9\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-mandatory2.claim.arxiv.2603.21383.result_ood) · [arXiv: Enabling Large Language Models to Generate Text with Citations (checked 10 Nov 2026) \[10\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-mandatory2.claim.arxiv.2305.14627.limitation) [\[11\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-mandatory2.claim.arxiv.2305.14627.method) [\[12\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-mandatory2.claim.arxiv.2305.14627.provenance) [\[13\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-mandatory2.claim.arxiv.2305.14627.result) · [arXiv: PLE: Physical-Engineering’s Last Exam (checked 10 Nov 2026) \[14\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.30537.limitation) [\[15\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.30537.method) [\[16\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-repair.qualbinding.20261111.v1.mandatory3.claim.arxiv.2610.30537.result)

## [CharXiv: Charting Gaps in Realistic Chart Understanding in Multimodal LLMs](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.18521)

Source-backed finding

Reviewed-work atlas — Multilingual and multimodal supervision: CharXiv: Charting Gaps in Realistic Chart Understanding in Multimodal LLMs. The v1 paper reports a four-stage chart selection process: SigLIP similarity filtering of figures extracted from January 2020–September 2023 arXiv preprints, graduate-student selection for visual diversity, removal of near-duplicates, and exclusion of blurry or unclearly labeled charts. The v1 paper acknowledges Microsoft Accelerate Foundation Models Academic Research Initiative support, an Apple Scholars in AIML Fellowship for Mengzhou Xia, and a Gordon Wu Fellowship for Luxi He. The v1 paper uses GPT-4o to extract responses and assign binary correctness grades rather than exact string matching, and acknowledges that automated grading errors or human participant mistakes may affect its measurements. The v1 paper describes graduate-student reasoning-question annotation using ten GPT-4V example question–answer pairs per chart; annotators could choose a suggestion, modify it, or write their own question.

Evidence: [arXiv: CharXiv primary manuscript v1 (checked 11 Nov 2026) and 1 more source \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.charxiv.paper.documents-family) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.charxiv.paper.chart-selection) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.charxiv.paper.funding-roles) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.charxiv.paper.grading-and-limitations) [\[5\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.charxiv.paper.mixed-human-model-question-construction)

Research gap

Study result scope — CharXiv: Charting Gaps in Realistic Chart Understanding in Multimodal LLMs. The admitted CharXiv records establish chart selection, question origins and model-assisted grading, with source-count and known-answer limitations. They do not supply a comparative model-performance table for this atlas entry; no chart-understanding score is inferred from the construction procedure.

Evidence: [arXiv: CharXiv primary manuscript v1 (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.charxiv.paper.chart-selection) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.charxiv.paper.documents-family) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.charxiv.paper.funding-roles) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.charxiv.paper.grading-and-limitations) [\[5\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.charxiv.paper.mixed-human-model-question-construction) [\[6\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.charxiv.family.component-rights-and-use) [\[7\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal18.charxiv.family.princeton-annotation-role.binding-correction-v1) [\[8\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.charxiv.family.question-units-and-splits.binding-correction-v1) · [CharXiv creators: Immutable CharXiv creator repository README (checked 11 Nov 2026) and 2 more sources \[9\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.charxiv.family.release-access-and-known-error.binding-correction-v1)

Source-backed finding

Study limitations — CharXiv: Charting Gaps in Realistic Chart Understanding in Multimodal LLMs. Question authors may select or modify GPT-4V suggestions or write their own; human curation does not mean all questions are wholly human-authored. The descriptive interface also supplies model-proposed answers. GPT-4o grading can err, and funding acknowledgments do not establish annotation employment, commercial supplier delivery or chart rights.

Evidence: [arXiv: CharXiv primary manuscript v1 (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.charxiv.paper.chart-selection) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.charxiv.paper.documents-family) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.charxiv.paper.funding-roles) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.charxiv.paper.grading-and-limitations) [\[5\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.charxiv.paper.mixed-human-model-question-construction) [\[6\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.charxiv.family.component-rights-and-use) [\[7\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal18.charxiv.family.princeton-annotation-role.binding-correction-v1) [\[8\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.charxiv.family.question-units-and-splits.binding-correction-v1) · [CharXiv creators: Immutable CharXiv creator repository README (checked 11 Nov 2026) and 2 more sources \[9\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.charxiv.family.release-access-and-known-error.binding-correction-v1)

Analysis

Study assessment and change conditions — CharXiv: Charting Gaps in Realistic Chart Understanding in Multimodal LLMs. The useful provenance unit is the chart, question origin and grading path. A broad human-authored label would hide whether a suggestion was accepted, edited or replaced. Confidence is high that those stages should be retained and moderate in the benchmark as an instrument for scientific-chart questions. Compare a sample with model-independent questions and source-visible expert grading; resolved image-count and known-answer issues would increase confidence. Evidence of differential errors by question origin would change the recommended curation mix.

Evidence: [arXiv: CharXiv primary manuscript v1 (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.charxiv.paper.chart-selection) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.charxiv.paper.documents-family) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.charxiv.paper.funding-roles) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.charxiv.paper.grading-and-limitations) [\[5\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.charxiv.paper.mixed-human-model-question-construction) [\[6\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.charxiv.family.component-rights-and-use) [\[7\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal18.charxiv.family.princeton-annotation-role.binding-correction-v1) [\[8\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.charxiv.family.question-units-and-splits.binding-correction-v1) · [CharXiv creators: Immutable CharXiv creator repository README (checked 11 Nov 2026) and 2 more sources \[9\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.charxiv.family.release-access-and-known-error.binding-correction-v1)

## [Comprehensive Verilog Design Problems: A Next-Generation Benchmark Dataset for…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2506.14074)

Source-backed finding

Reviewed-work atlas — Hardware design and verification: Comprehensive Verilog Design Problems: A Next-Generation Benchmark Dataset for Evaluating Large Language Models and Agents on RTL Design and Verification. The v1 paper uses BLEU for RTL/testbench correspondence tasks and an o4-mini model judge for technical question answering, while stating that further investigation is needed into the technical reliability of those question-answer scores. The v1 paper reports engaging approximately 35 hardware engineers with more than four years of Verilog and verification experience to author problems, with doctoral or engineering-management subject-matter experts reviewing each problem for accuracy, task fit and scope. The v1 paper reports pass-at-one estimated from five samples and states that its Agentic datapoints were converted to Non-Agentic single-turn format for the published model evaluation. The v1 appendix describes sanity checks requiring each reference solution to pass and its initial context to fail, followed by model-judge scoring of ambiguity, consistency, category match and behavioral match with an aggregate passing threshold of 8.0.

Evidence: [CVDP authors / NVIDIA: CVDP primary manuscript v1 (checked 11 Nov 2026) and 1 more source \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.cvdp.paper.documents-family) [\[2\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.cvdp.paper.comprehension-scoring) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.cvdp.paper.engineer-authorship-and-review) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.cvdp.paper.evaluation-format-and-sampling) [\[5\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.cvdp.paper.two-stage-quality-filtering)

Research gap

Study result scope — Comprehensive Verilog Design Problems: A Next-Generation Benchmark Dataset for Evaluating Large Language Models and Agents on RTL Design and Verification. The admitted CVDP records establish task formats, five-sample pass-at-one estimation and validation procedures. They do not supply a separately admitted numerical model-performance result. The single-turn conversion of Agentic data is retained without inventing an agent-execution score.

Evidence: [CVDP authors / NVIDIA: CVDP primary manuscript v1 (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.cvdp.paper.comprehension-scoring) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.cvdp.paper.documents-family) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.cvdp.paper.engineer-authorship-and-review) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.cvdp.paper.evaluation-format-and-sampling) [\[5\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.cvdp.paper.two-stage-quality-filtering) [\[6\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.normal18.cvdp.family.context-and-tooling-scope) [\[7\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.cvdp.family.original-problem-units) [\[8\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.cvdp.family.turing-and-cadence-contribution-roles.wording-v2) · [CVDP authors / NVIDIA: CVDP immutable creator data_license (checked 11 Nov 2026) and 2 more sources \[9\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.cvdp.family.component-specific-license-declarations) · [CVDP authors / NVIDIA: CVDP immutable creator readme (checked 11 Nov 2026) \[10\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.cvdp.family.creator-reported-coalition-adoption.wording-v2) [\[11\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.cvdp.family.public-release-access-limits) · [CVDP authors / NVIDIA: CVDP immutable creator changelog (checked 11 Nov 2026) \[12\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.cvdp.family.version-and-comparability)

Source-backed finding

Study limitations — Comprehensive Verilog Design Problems: A Next-Generation Benchmark Dataset for Evaluating Large Language Models and Agents on RTL Design and Verification. Agentic datapoints were converted to single-turn form for the published evaluation. BLEU, model-judged technical answers and executable design checks are different outcomes. Approximately 35 engineers and their experience are author reports, without independent staffing verification. The appendix does not report the automated prompt-revision experiment; no published-data benefit is inferred from it.

Evidence: [CVDP authors / NVIDIA: CVDP primary manuscript v1 (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.cvdp.paper.comprehension-scoring) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.cvdp.paper.documents-family) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.cvdp.paper.engineer-authorship-and-review) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.cvdp.paper.evaluation-format-and-sampling) [\[5\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.cvdp.paper.two-stage-quality-filtering) [\[6\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.normal18.cvdp.family.context-and-tooling-scope) [\[7\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.cvdp.family.original-problem-units) [\[8\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.cvdp.family.turing-and-cadence-contribution-roles.wording-v2) · [CVDP authors / NVIDIA: CVDP immutable creator data_license (checked 11 Nov 2026) and 2 more sources \[9\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.cvdp.family.component-specific-license-declarations) · [CVDP authors / NVIDIA: CVDP immutable creator readme (checked 11 Nov 2026) \[10\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.cvdp.family.creator-reported-coalition-adoption.wording-v2) [\[11\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.cvdp.family.public-release-access-limits) · [CVDP authors / NVIDIA: CVDP immutable creator changelog (checked 11 Nov 2026) \[12\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.cvdp.family.version-and-comparability)

Analysis

Study assessment and change conditions — Comprehensive Verilog Design Problems: A Next-Generation Benchmark Dataset for Evaluating Large Language Models and Agents on RTL Design and Verification. A hardware procurement brief must specify the verification toolchain and what the task actually exposes. Oracle context and a single-turn evaluation do not test full design discovery or a multi-turn engineering agent. Confidence is high in this scope distinction and unmeasured for fabrication readiness. A pilot should compile and simulate representative designs, test alternative valid implementations, and inspect any proprietary-tool dependency and component license gap. Independently checked behavior beyond the published tests would change the acceptance boundary.

Evidence: [CVDP authors / NVIDIA: CVDP primary manuscript v1 (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.cvdp.paper.comprehension-scoring) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.cvdp.paper.documents-family) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.cvdp.paper.engineer-authorship-and-review) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.cvdp.paper.evaluation-format-and-sampling) [\[5\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.cvdp.paper.two-stage-quality-filtering) [\[6\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.normal18.cvdp.family.context-and-tooling-scope) [\[7\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.cvdp.family.original-problem-units) [\[8\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.cvdp.family.turing-and-cadence-contribution-roles.wording-v2) · [CVDP authors / NVIDIA: CVDP immutable creator data_license (checked 11 Nov 2026) and 2 more sources \[9\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.cvdp.family.component-specific-license-declarations) · [CVDP authors / NVIDIA: CVDP immutable creator readme (checked 11 Nov 2026) \[10\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.cvdp.family.creator-reported-coalition-adoption.wording-v2) [\[11\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.cvdp.family.public-release-access-limits) · [CVDP authors / NVIDIA: CVDP immutable creator changelog (checked 11 Nov 2026) \[12\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.cvdp.family.version-and-comparability)

## [DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2601.08536)

Source-backed finding

Reviewed-work atlas — Research reports and source-grounded rubrics: DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert Report. The captured DeepResearch Bench II README distinguishes Apache 2.0 evaluation code from per-task data licenses, reporting 129 CC BY 4.0 tasks, two CC BY-NC 4.0 tasks and one CC0 task; the captured code LICENSE is Apache 2.0. DeepResearch Bench II requires rubrics to check essential, indivisible facts or inferences and encode the target content itself, rather than merely naming a broad topic. The creator README announces a separate DeepResearch Bench II dataset release containing articles generated by a subset of the evaluated models. The DeepResearch Bench II paper describes 132 research tasks across 22 domains, grounded in selected expert-written reports and evaluated with 9,430 rubrics. At the captured creator commit, the DeepResearch Bench II README describes migration to GPT-5.5 evaluation and temporarily excludes tasks 112 and 114 from official leaderboard scoring while retaining all 132 dataset tasks. The pinned DeepResearch Bench II README describes a text-only evaluation path: DOCX text and tables are extracted, embedded images are ignored, and Markdown is read as plain text.

Evidence: [Ruizhe Li and coauthors: imlrz/DeepResearch-Bench-II README.md (checked 11 Nov 2026) and 2 more sources \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.drbii.paper.code-versus-versioned-data-rights.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.next8.drbii.paper.generated-report-release-provenance.v2) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.drbii.paper.later-ii-evaluator-and-task-scope.v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.next8.drbii.paper.later-text-only-input-protocol.v1) · [Ruizhe Li and coauthors: DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert Report (checked 11 Nov 2026) \[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.drbii.paper.content-bearing-rubric-design.v1) [\[6\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.drbii.paper.grounded-ii-collection.v1)

Source-backed finding

Study construction and protocol — DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert Report. DeepResearch Bench II reports human inspection of all generated tasks and rubrics, followed by more than 400 human-hours of domain-expert review, discussion and iterative refinement. The DeepResearch Bench II pipeline first uses an LLM to extract tasks and rubrics from expert articles, then scores each source article against its generated rubrics and regenerates them if Information Recall or Analysis scores below 90%. The original DeepResearch Bench II experiment uses Gemini 2.5 Pro as judge, evaluates batches of 50 rubrics, and describes task scores as the fraction of rubric requirements passed. The DeepResearch Bench II paper limits its Presentation dimension mainly to report formatting and layout and says adaptation to a user's knowledge and preferences remains unrealized. DeepResearch Bench II adds source-article titles and URLs to a prompt block list and performs a secondary check for generated answers supported by citations to those articles, excluding leaked answers from scoring.

Evidence: [Ruizhe Li and coauthors: DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert Report (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.drbii.paper.manual-and-expert-refinement.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.drbii.paper.model-draft-self-filter.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.drbii.paper.original-judge-and-blocked-labels.v2) [\[4\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.drbii.paper.presentation-and-human-judgment-limit.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.next8.drbii.paper.source-leakage-control.v2)

Source-backed finding

Study construction and protocol — DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert Report. For DeepResearch Bench II, the authors manually select source reports requiring open-source information gathering and substantial synthesis, excluding findings that depend on physical experiments or complex data-mining and stochastic machine-learning pipelines.

Evidence: [Ruizhe Li and coauthors: DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert Report (checked 11 Nov 2026)](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.drbii.paper.source-report-selection.v1)

Source-backed finding

Study result — DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert Report. The DeepResearch Bench II batch-size ablation uses ten human-labeled model reports in PDF, DOCX, Markdown and HTML formats; with Gemini 2.5 Pro judging 50 rubrics per batch, the paper reports 91.75% accuracy and F1 of 89.57. The captured DeepResearch Bench II README reports a three-way-label comparison on ten reports with 738 matched rubric judgments: GPT-5.5 achieves 91.19% exact-match accuracy, Cohen's kappa of 0.7993 and task-level Pearson correlation of 0.9587. At batch size 50 on the same human-labeled report set, DeepResearch Bench II reports Gemini 2.5 Pro accuracy/F1 of 91.75/89.57, compared with 88.36/78.28 for GPT 5 and 89.45/79.79 for Gemini 2.5 Flash. In DeepResearch Bench II Table 3, OpenAI-GPT-o3 Deep Research has the highest reported total score, 45.40, and Information Recall score, 39.98; Gemini 2.5 Pro Deep Research has the highest Analysis score, 51.91.

Evidence: [Ruizhe Li and coauthors: DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert Report (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.drbii.paper.batch-size-ablation-scope.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.drbii.paper.original-evaluator-comparison.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.drbii.paper.original-tabular-model-results.v1) · [Ruizhe Li and coauthors: imlrz/DeepResearch-Bench-II README.md (checked 11 Nov 2026) \[4\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.drbii.paper.later-evaluator-agreement-study.v1)

Source-backed finding

Study limitations — DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert Report. The original Gemini 2.5 Pro ten-report ablation differs from the later GPT-5.5 ten-report/738-judgment study. The later text-only path ignores embedded images, retains 132 tasks but scores 130 after excluding two, and changes per-task licensing from earlier blanket language. The selected contexts do not establish how a -1 leakage flag enters the final aggregate. Source-self-consistency filtering at 90% is not judging accuracy for arbitrary agent reports.

Evidence: [Ruizhe Li and coauthors: DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert Report (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.drbii.paper.batch-size-ablation-scope.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.drbii.paper.content-bearing-rubric-design.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.drbii.paper.grounded-ii-collection.v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.drbii.paper.manual-and-expert-refinement.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.drbii.paper.model-draft-self-filter.v1) [\[6\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.drbii.paper.original-evaluator-comparison.v1) [\[7\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.drbii.paper.original-judge-and-blocked-labels.v2) [\[8\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.drbii.paper.original-tabular-model-results.v1) [\[9\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.drbii.paper.presentation-and-human-judgment-limit.v1) [\[10\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.next8.drbii.paper.source-leakage-control.v2) [\[11\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.drbii.paper.source-report-selection.v1) · [Ruizhe Li and coauthors: imlrz/DeepResearch-Bench-II README.md (checked 11 Nov 2026) and 2 more sources \[12\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.drbii.paper.code-versus-versioned-data-rights.v1) [\[13\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.next8.drbii.paper.generated-report-release-provenance.v2) [\[14\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.drbii.paper.later-evaluator-agreement-study.v1) [\[15\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.drbii.paper.later-ii-evaluator-and-task-scope.v1) [\[16\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.next8.drbii.paper.later-text-only-input-protocol.v1)

Analysis

Study assessment and change conditions — DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert Report. Content-bearing rubrics make omissions inspectable, but their source report can become a shortcut and their evaluator can miss information carried only in a chart. Confidence is high that source access, file extraction and scoring version belong in any comparison, and moderate in this rubric pattern for research procurement. A buyer should test blocked-source paraphrases, missing-figure evidence and subtle fabricated support with independent experts. Resolved leakage aggregation and representative held-out rubric judgments would change confidence in scoring.

Evidence: [Ruizhe Li and coauthors: DeepResearch Bench II: Diagnosing Deep Research Agents via Rubrics from Expert Report (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.drbii.paper.batch-size-ablation-scope.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.drbii.paper.content-bearing-rubric-design.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.drbii.paper.grounded-ii-collection.v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.drbii.paper.manual-and-expert-refinement.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.drbii.paper.model-draft-self-filter.v1) [\[6\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.drbii.paper.original-evaluator-comparison.v1) [\[7\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.drbii.paper.original-judge-and-blocked-labels.v2) [\[8\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.drbii.paper.original-tabular-model-results.v1) [\[9\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.drbii.paper.presentation-and-human-judgment-limit.v1) [\[10\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.next8.drbii.paper.source-leakage-control.v2) [\[11\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.drbii.paper.source-report-selection.v1) · [Ruizhe Li and coauthors: imlrz/DeepResearch-Bench-II README.md (checked 11 Nov 2026) and 2 more sources \[12\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.drbii.paper.code-versus-versioned-data-rights.v1) [\[13\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.next8.drbii.paper.generated-report-release-provenance.v2) [\[14\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.drbii.paper.later-evaluator-agreement-study.v1) [\[15\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.drbii.paper.later-ii-evaluator-and-task-scope.v1) [\[16\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.next8.drbii.paper.later-text-only-input-protocol.v1)

## [DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2607.07946)

Source-backed finding

Reviewed-work atlas — Repository engineering and executable verifiers: DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks. DeepSWE contains 113 tasks across 91 active public repositories in TypeScript, Go, Python, JavaScript and Rust; its repository-selection rules require at least 500 GitHub stars and a permissive open-source license. For eight models with publicly reported SWE-Bench Pro results, the DeepSWE paper reports a 69.8-percentage-point pass-rate range on DeepSWE versus 29.7 points on SWE-Bench Pro. DeepSWE evaluates 16 model-and-reasoning-effort configurations under mini-swe-agent with a shared prompt and single bash tool, pinned to commit adfe20233d456104c38c3129161b54f0fd39f2c7. DeepSWE uses binary functional rewards without partial credit and does not score code readability, idiomatic style, maintainability, performance or documentation. Every DeepSWE task includes a prompt, executable functional verifier and reference solution; verifiers exercise public APIs and observable outputs rather than requiring the reference implementation's internal structure. DeepSWE accepts tasks only after LLM-assisted analysis and independent human review of the prompt, verifier, reference solution and diagnostic agent runs.

Evidence: [Datacurve: DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.corpus-and-repository-selection.v2) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.deepswe.paper.cross-benchmark-spread-limit.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.fixed-model-and-harness-conditions.v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.functional-binary-scope.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.deepswe.paper.functional-verifier-and-regression.v1) [\[6\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.human-review-and-production-roles.v1)

Source-backed finding

Study construction and protocol — DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks. The pinned DeepSWE README says that since v1.1, grading uses a separate verifier environment and requires Pier newer than 0.3.0: agent commits are collected as a patch and applied in a pristine grading container. DeepSWE's harness pilot compares mini-swe-agent with each model's native harness on the same ten SWE-Bench Pro tasks, for Claude Opus 4.7, GPT-5.5 and Gemini 3.1 Pro. DeepSWE reference solutions are authored from scratch rather than copied or adapted from public patches, and the paper says the tasks are never merged upstream; task containers contain a shallow clone at the base commit. The DeepSWE paper announces release of the benchmark, executable verifiers and trajectory records while withholding the exact LLM-reviewer prompt; the captured repository contains an Apache 2.0 LICENSE. DeepSWE reports 95% intervals as pass@1 plus or minus 1.96 times the standard deviation of the roughly four benchmark-run scores divided by the square root of the number of runs.

Evidence: [datacurve-ai/deep-swe README.md (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.deepswe.paper.later-v11-isolated-grading.v1) · [Datacurve: DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks (checked 11 Nov 2026) \[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.deepswe.paper.native-harness-pilot-scope.v2) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.deepswe.paper.original-task-and-contamination-scope.v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.next8.deepswe.paper.release-and-captured-license-scope.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.deepswe.paper.run-to-run-uncertainty.v1)

Source-backed finding

Study construction and protocol — DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks. The DeepSWE experiment reports 7,174 scored runs across 16 configurations, with 428-452 scored runs per configuration after starting from approximately four attempts per task. DeepSWE's Figure 2 reports mean prompts of 2,158 characters and reference solutions with 668 lines added and 7.4 files edited. DeepSWE defines pass@1 as the equally weighted average of each task's scored-rollout pass fraction, while pass@4 is the fraction of 113 tasks with at least one success among up to four attempts. In the published DeepSWE comparison, a GPT-5.5 judge disagrees with executable verifier decisions on 10 of 735 DeepSWE runs, 1.4%, versus 256 of 789 SWE-Bench Pro runs, 32.4%.

Evidence: [Datacurve: DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.deepswe.paper.sampling-and-failure-denominators.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.structural-long-horizon.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.deepswe.paper.task-macroaverage-and-four-attempts.v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.deepswe.paper.verifier-disagreement-and-judge-limit.v1)

Source-backed finding

Study result — DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks. In the paper's DeepSWE experiment, GPT-5.5 at xhigh reasoning effort has the highest reported pass@1, 70.0%, with a run-to-run 95% interval of 67.2-72.9%.

Evidence: [Datacurve: DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks (checked 11 Nov 2026)](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.deepswe.paper.reported-headline-result-scope.v2)

Source-backed finding

Study limitations — DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks. The headline interval measures rerun noise on the same 113 tasks, not task-selection uncertainty. Infrastructure errors are excluded without resampling, while context exhaustion and wall-clock timeout are failures. The pass@4 indicator has a smaller effective budget when fewer than four attempts remain. Judge/verifier disagreement on 735 runs is not an independently measured verifier error rate. The native-harness pilot uses ten SWE-Bench Pro tasks, not the DeepSWE corpus.

Evidence: [Datacurve: DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.corpus-and-repository-selection.v2) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.deepswe.paper.cross-benchmark-spread-limit.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.fixed-model-and-harness-conditions.v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.functional-binary-scope.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.deepswe.paper.functional-verifier-and-regression.v1) [\[6\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.human-review-and-production-roles.v1) [\[7\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.deepswe.paper.native-harness-pilot-scope.v2) [\[8\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.deepswe.paper.original-task-and-contamination-scope.v1) [\[9\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.next8.deepswe.paper.release-and-captured-license-scope.v1) [\[10\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.deepswe.paper.reported-headline-result-scope.v2) [\[11\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.deepswe.paper.run-to-run-uncertainty.v1) [\[12\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.deepswe.paper.sampling-and-failure-denominators.v1) [\[13\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.structural-long-horizon.v1) [\[14\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.deepswe.paper.task-macroaverage-and-four-attempts.v1) [\[15\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.deepswe.paper.verifier-disagreement-and-judge-limit.v1) · [datacurve-ai/deep-swe README.md (checked 11 Nov 2026) \[16\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.deepswe.paper.later-v11-isolated-grading.v1) [\[17\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.mandatory19.cohort4.benchmark.deepswe.versioned-runtime) · [Datacurve DeepSWE provider documentation (checked 10 Nov 2026) \[18\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.mandatory19.cohort4.benchmark.deepswe.ai-analyzer-calibration-boundary) [\[19\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.mandatory19.cohort4.benchmark.deepswe.coverage-and-rights-limit) [\[20\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.mandatory19.cohort4.benchmark.deepswe.original-task.and-repository-units) [\[21\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.mandatory19.cohort4.benchmark.deepswe.review-and-verifier-process)

Analysis

Study assessment and change conditions — DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks. Original reference patches and implementation-tolerant functional verifiers make the accepted change explicit, while binary reward still omits maintainability and incomplete progress. Confidence is moderate in the fixed-system task result and high in keeping its uncertainty and exclusions visible. A buyer should separately inspect alternative valid patches, regression coverage and production-code review. Representative repository sampling, more reruns and independent adjudication of disagreements would change confidence in comparative capability.

Evidence: [Datacurve: DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.corpus-and-repository-selection.v2) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.deepswe.paper.cross-benchmark-spread-limit.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.fixed-model-and-harness-conditions.v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.functional-binary-scope.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.deepswe.paper.functional-verifier-and-regression.v1) [\[6\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.human-review-and-production-roles.v1) [\[7\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.deepswe.paper.native-harness-pilot-scope.v2) [\[8\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.deepswe.paper.original-task-and-contamination-scope.v1) [\[9\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.next8.deepswe.paper.release-and-captured-license-scope.v1) [\[10\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.deepswe.paper.reported-headline-result-scope.v2) [\[11\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.deepswe.paper.run-to-run-uncertainty.v1) [\[12\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.deepswe.paper.sampling-and-failure-denominators.v1) [\[13\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.deepswe.paper.structural-long-horizon.v1) [\[14\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.deepswe.paper.task-macroaverage-and-four-attempts.v1) [\[15\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.deepswe.paper.verifier-disagreement-and-judge-limit.v1) · [datacurve-ai/deep-swe README.md (checked 11 Nov 2026) \[16\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.deepswe.paper.later-v11-isolated-grading.v1) [\[17\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.mandatory19.cohort4.benchmark.deepswe.versioned-runtime) · [Datacurve DeepSWE provider documentation (checked 10 Nov 2026) \[18\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.mandatory19.cohort4.benchmark.deepswe.ai-analyzer-calibration-boundary) [\[19\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.mandatory19.cohort4.benchmark.deepswe.coverage-and-rights-limit) [\[20\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.mandatory19.cohort4.benchmark.deepswe.original-task.and-repository-units) [\[21\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.mandatory19.cohort4.benchmark.deepswe.review-and-verifier-process)

## [GeneBench-Pro: Evaluating Multistage Statistical Reasoning in Genomics…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.doi.10.64898.2026.06.29.735386)

Source-backed finding

Reviewed-work atlas — Scientific workflows and recoverable targets: GeneBench-Pro: Evaluating Multistage Statistical Reasoning in Genomics, Quantitative Biology, and Translational Biomedicine. The paper states that AI systems assisted problem design and review and manuscript editing, while the authors reviewed and approved the benchmark design, problem specifications, validation targets, evaluation results and final manuscript. The reported evaluation attempted ten independent runs per model-problem pair for standard evaluations and five for GPT Pro (Extended) and Claude Opus; container, tooling, provider and response-format errors were excluded from per-problem pass-rate estimates. The paper attributes benchmark conception, problem implementation and review, external-review coordination and benchmark testing to Jeremy Li, and model evaluation runs to Andrew Ho; both authors drafted and revised the manuscript. The reported primary metric uses Python binary grading: every prespecified target field must satisfy its exact-match rule or absolute numeric tolerance for the run to pass, and the free-text reasoning field is collected for qualitative analysis but is not graded. The paper reports evaluation of the full 129-problem suite across 60 model configurations, including mainline GPT, GPT Pro and non-GPT baseline rows.

Evidence: [bioRxiv: GeneBench-Pro: Evaluating Multistage Statistical Reasoning in Genomics, Quantitative Biology, and… (30 Jun 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-assertion.genebench.pro.ai-human-oversight.20261112) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-assertion.genebench.pro.attempts-and-errors.20261112) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-assertion.genebench.pro.author-contributions.20261112) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-assertion.genebench.pro.binary-grading.20261112) [\[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-assertion.genebench.pro.evaluation-scope.20261112)

Source-backed finding

Study construction and protocol — GeneBench-Pro: Evaluating Multistage Statistical Reasoning in Genomics, Quantitative Biology, and Translational Biomedicine. The paper defines overall pass rate as the unweighted mean of per-problem pass rates across 129 problems and reports 95% hierarchical bootstrap intervals from 20,000 resamples, resampling problems and repeated runs within problems. The authors’ manual review of selected GPT-5.5 and GPT-5.6 Sol reasoning traces suggests a notice-act gap: failures may identify local diagnostics without sufficiently revising downstream statistical methods or QC. The reported harness used a Linux Docker environment with Python and R scientific and bioinformatics software and no internet access, restricting agents to the prompt, staged files, installed software and model-internal knowledge. The inspected preprint banner states that the preprint was not certified by peer review and is available under CC-BY-NC 4.0. The paper’s construction description and example prompt tell agents that analytical reasoning quality is graded alongside numerical correctness, while its Methods section states that free-text reasoning is not graded. The paper reports no additional uniform wall-clock budget imposed by the evaluation harness, while runs remained subject to provider and platform behavior in the evaluation stack.

Evidence: [bioRxiv: GeneBench-Pro: Evaluating Multistage Statistical Reasoning in Genomics, Quantitative Biology, and… (30 Jun 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-assertion.genebench.pro.metric-and-uncertainty.20261112) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-assertion.genebench.pro.notice-act-interpretation.20261112) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-assertion.genebench.pro.offline-environment.20261112) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-assertion.genebench.pro.preprint-rights.20261112) [\[5\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-assertion.genebench.pro.reasoning-wording-discrepancy.20261112) [\[6\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-assertion.genebench.pro.wall-clock-condition.20261112)

Source-backed finding

Study result — GeneBench-Pro: Evaluating Multistage Statistical Reasoning in Genomics, Quantitative Biology, and Translational Biomedicine. Supplementary Table 1 reports Claude Opus 4.8 at max reasoning with a 16.0% overall pass rate and a 95% hierarchical bootstrap interval of 11.0% to 21.2%. Supplementary Table 1 reports GPT-5.6 Sol at max reasoning with a 28.7% overall pass rate and a 95% hierarchical bootstrap interval of 22.5% to 35.1%. Supplementary Table 1 reports GPT-5.6 Sol Pro (Extended) with a 31.5% overall pass rate and a 95% hierarchical bootstrap interval of 24.3% to 38.9%.

Evidence: [bioRxiv: GeneBench-Pro: Evaluating Multistage Statistical Reasoning in Genomics, Quantitative Biology, and… (30 Jun 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-assertion.genebench.pro.claude-max-result.20261112) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-assertion.genebench.pro.sol-max-result.20261112) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-assertion.genebench.pro.sol-pro-result.20261112)

Source-backed finding

Study limitations — GeneBench-Pro: Evaluating Multistage Statistical Reasoning in Genomics, Quantitative Biology, and Translational Biomedicine. The paper and public card differ on whether agents are told data come from real experiments or uncertain provenance. The prompt/construction wording says analytical reasoning is graded, while Methods says the free-text reasoning field is not graded. Public release/reference answers, Artificial Analysis tasks and internal tasks are different visibility strata; external-review and release strata were not randomized. The preprint CC-BY-NC 4.0 statement is distinct from the public package MIT declaration.

Evidence: [bioRxiv: GeneBench-Pro: Evaluating Multistage Statistical Reasoning in Genomics, Quantitative Biology, and… (30 Jun 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-assertion.genebench.pro.ai-human-oversight.20261112) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-assertion.genebench.pro.attempts-and-errors.20261112) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-assertion.genebench.pro.author-contributions.20261112) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-assertion.genebench.pro.binary-grading.20261112) [\[5\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-assertion.genebench.pro.claude-max-result.20261112) [\[6\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-assertion.genebench.pro.evaluation-scope.20261112) [\[7\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-assertion.genebench.pro.metric-and-uncertainty.20261112) [\[8\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-assertion.genebench.pro.notice-act-interpretation.20261112) [\[9\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-assertion.genebench.pro.offline-environment.20261112) [\[10\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-assertion.genebench.pro.preprint-rights.20261112) [\[11\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-assertion.genebench.pro.reasoning-wording-discrepancy.20261112) [\[12\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-assertion.genebench.pro.sol-max-result.20261112) [\[13\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-assertion.genebench.pro.sol-pro-result.20261112) [\[14\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-assertion.genebench.pro.wall-clock-condition.20261112) [\[15\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-assertion.genebench.pro.agent-task.20261112) [\[16\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-assertion.genebench.pro.decision-points.20261112) [\[17\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-assertion.genebench.pro.drx1-case-workflow.20261112) [\[18\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-assertion.genebench.pro.external-expert-pool.20261112) [\[19\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-assertion.genebench.pro.external-review-scope.20261112) [\[20\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-assertion.genebench.pro.external-review-workspace.20261112) [\[21\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-assertion.genebench.pro.ldsc-review-example.20261112) [\[22\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-assertion.genebench.pro.provenance-wording-discrepancy.20261112) [\[23\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-assertion.genebench.pro.recoverable-target.20261112) [\[24\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-assertion.genebench.pro.release-selection.20261112) [\[25\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-assertion.genebench.pro.release-tiers.20261112) [\[26\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-assertion.genebench.pro.review-revisions.20261112) [\[27\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-assertion.genebench.pro.scope.20261112) [\[28\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-assertion.genebench.pro.simulated-origin.20261112) [\[29\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-assertion.genebench.pro.validation-loop.20261112) [\[30\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-assertion.genebench.pro.version-transition.20261112) · [OpenAI / Hugging Face: openai/genebench-pro-public-package creator dataset card (checked 11 Nov 2026) \[31\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-assertion.genebench.pro.public-answer-separation.20261112) [\[32\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-assertion.genebench.pro.public-card-integrity.20261112) [\[33\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-assertion.genebench.pro.public-card-inventory.20261112) [\[34\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-assertion.genebench.pro.public-card-license.20261112) [\[35\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-assertion.genebench.pro.public-grader-semantics.20261112)

Analysis

Study assessment and change conditions — GeneBench-Pro: Evaluating Multistage Statistical Reasoning in Genomics, Quantitative Biology, and Translational Biomedicine. Recoverable target design is central: the correct estimand is what staged observations support, rather than an inaccessible simulation parameter. Binary all-field scoring nevertheless collapses an early failure and a late statistical mistake. Confidence is high in those measurement distinctions and moderate in the curated scientific-workflow relevance. The notice-act explanation is selected-trace interpretation, not a measured chain-length law. Independent review of unreviewed tasks, resolved prompt/grader wording and representative real-data studies would change confidence in generalization.

Evidence: [bioRxiv: GeneBench-Pro: Evaluating Multistage Statistical Reasoning in Genomics, Quantitative Biology, and… (30 Jun 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-assertion.genebench.pro.ai-human-oversight.20261112) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-assertion.genebench.pro.attempts-and-errors.20261112) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-assertion.genebench.pro.author-contributions.20261112) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-assertion.genebench.pro.binary-grading.20261112) [\[5\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-assertion.genebench.pro.claude-max-result.20261112) [\[6\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-assertion.genebench.pro.evaluation-scope.20261112) [\[7\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-assertion.genebench.pro.metric-and-uncertainty.20261112) [\[8\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-assertion.genebench.pro.notice-act-interpretation.20261112) [\[9\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-assertion.genebench.pro.offline-environment.20261112) [\[10\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-assertion.genebench.pro.preprint-rights.20261112) [\[11\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-assertion.genebench.pro.reasoning-wording-discrepancy.20261112) [\[12\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-assertion.genebench.pro.sol-max-result.20261112) [\[13\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-assertion.genebench.pro.sol-pro-result.20261112) [\[14\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-assertion.genebench.pro.wall-clock-condition.20261112) [\[15\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-assertion.genebench.pro.agent-task.20261112) [\[16\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-assertion.genebench.pro.decision-points.20261112) [\[17\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-assertion.genebench.pro.drx1-case-workflow.20261112) [\[18\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-assertion.genebench.pro.external-expert-pool.20261112) [\[19\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-assertion.genebench.pro.external-review-scope.20261112) [\[20\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-assertion.genebench.pro.external-review-workspace.20261112) [\[21\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-assertion.genebench.pro.ldsc-review-example.20261112) [\[22\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-assertion.genebench.pro.provenance-wording-discrepancy.20261112) [\[23\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-assertion.genebench.pro.recoverable-target.20261112) [\[24\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-assertion.genebench.pro.release-selection.20261112) [\[25\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-assertion.genebench.pro.release-tiers.20261112) [\[26\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-assertion.genebench.pro.review-revisions.20261112) [\[27\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-assertion.genebench.pro.scope.20261112) [\[28\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-assertion.genebench.pro.simulated-origin.20261112) [\[29\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-assertion.genebench.pro.validation-loop.20261112) [\[30\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-assertion.genebench.pro.version-transition.20261112) · [OpenAI / Hugging Face: openai/genebench-pro-public-package creator dataset card (checked 11 Nov 2026) \[31\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-assertion.genebench.pro.public-answer-separation.20261112) [\[32\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-assertion.genebench.pro.public-card-integrity.20261112) [\[33\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-assertion.genebench.pro.public-card-inventory.20261112) [\[34\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-assertion.genebench.pro.public-card-license.20261112) [\[35\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-assertion.genebench.pro.public-grader-semantics.20261112)

## [HealthBench: Evaluating Large Language Models Towards Improved Human Health](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2505.08775)

Source-backed finding

Reviewed-work atlas — Health conversations and rubric measurement: HealthBench: Evaluating Large Language Models Towards Improved Human Health. The v1 main text reports that 262 physicians created HealthBench tasks over eleven months, with practice experience in 60 countries and 26 specialties, and that all physician cohort members were compensated. The v1 paper describes most conversations as model-synthetic from physician-designed situation types, with additional physician red-team conversations and transformed HealthSearchQA queries described as released by Google; o1-preview filters for relevance, realism, self-consistency and complete messages. The v1 paper validates model grading against physician grades on the 34 predefined consensus criteria and selects GPT-4.1 as its default grader; it acknowledges that most example-specific criteria were written by individual physicians and were not validated by other physicians. The v1 paper grades each criterion as met or not met, applies its signed nonzero point weight from minus ten to ten, divides the sum by the available positive points per example, and clips the mean example score to zero through one.

Evidence: [HealthBench authors / OpenAI: HealthBench primary manuscript v1 (checked 11 Nov 2026) and 1 more source \[1\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.healthbench.paper.documents-family) [\[2\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.healthbench.paper.compensated-physician-cohort) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.healthbench.paper.conversation-construction) [\[4\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.healthbench.paper.grader-validation-scope) [\[5\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.healthbench.paper.rubric-score-definition)

Source-backed finding

Study construction and protocol — HealthBench: Evaluating Large Language Models Towards Improved Human Health. The v1 paper states that HealthBench evaluates single model responses to conversations and does not measure health outcomes of specific deployed workflows, identifying workflow-specific real-world outcome studies as future work.

Evidence: [HealthBench authors / OpenAI: HealthBench primary manuscript v1 (checked 11 Nov 2026)](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.healthbench.paper.workflow-outcome-limits)

Research gap

Study result scope — HealthBench: Evaluating Large Language Models Towards Improved Human Health. The admitted HealthBench evidence supports provenance, physician roles, scoring and validation limits. It does not supply a numerical benchmark leaderboard for this entry or a measured patient-outcome effect; neither is inferred from physician involvement.

Evidence: [HealthBench authors / OpenAI: HealthBench primary manuscript v1 (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.healthbench.paper.compensated-physician-cohort) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.healthbench.paper.conversation-construction) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.healthbench.paper.documents-family) [\[4\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.healthbench.paper.grader-validation-scope) [\[5\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.healthbench.paper.rubric-score-definition) [\[6\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.healthbench.paper.workflow-outcome-limits) [\[7\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.healthbench.family.consensus-variation) [\[8\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.healthbench.family.creator-and-physician-contributor-roles) [\[9\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.healthbench.family.examples-and-criteria) [\[10\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.healthbench.family.hard-variation-selection) · [HealthBench authors / OpenAI: HealthBench immutable creator readme (checked 11 Nov 2026) and 2 more sources \[11\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.healthbench.family.release-terms-and-maintenance)

Source-backed finding

Study limitations — HealthBench: Evaluating Large Language Models Towards Improved Human Health. The main-text cohort of 262 physicians is distinct from appendix onboarding/rotation/removal counts; no final population is inferred by subtraction. Compensation and credentials are reported rather than independently verified. The 34 predefined consensus criteria receive a validation procedure that does not extend to every individualized rubric. A signed weighted score clipped to 0–1 is not a fraction of tasks fully solved.

Evidence: [HealthBench authors / OpenAI: HealthBench primary manuscript v1 (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.healthbench.paper.compensated-physician-cohort) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.healthbench.paper.conversation-construction) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.healthbench.paper.documents-family) [\[4\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.healthbench.paper.grader-validation-scope) [\[5\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.healthbench.paper.rubric-score-definition) [\[6\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.healthbench.paper.workflow-outcome-limits) [\[7\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.healthbench.family.consensus-variation) [\[8\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.healthbench.family.creator-and-physician-contributor-roles) [\[9\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.healthbench.family.examples-and-criteria) [\[10\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.healthbench.family.hard-variation-selection) · [HealthBench authors / OpenAI: HealthBench immutable creator readme (checked 11 Nov 2026) and 2 more sources \[11\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.healthbench.family.release-terms-and-maintenance)

Analysis

Study assessment and change conditions — HealthBench: Evaluating Large Language Models Towards Improved Human Health. The source makes an especially consequential distinction between judged response quality and patient outcomes. A system can improve a rubric mean while missing a rare severe requirement. Confidence is high in requiring workflow-specific evaluation and moderate in using the benchmark to expose response dimensions. A buyer should separately gate critical contraindications or missing escalation, calibrate individualized rubrics with independent clinicians, and preserve the full signed criterion vector. Prospective patient-relevant workflow studies would be needed to change the outcome conclusion.

Evidence: [HealthBench authors / OpenAI: HealthBench primary manuscript v1 (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.healthbench.paper.compensated-physician-cohort) [\[2\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.healthbench.paper.conversation-construction) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.healthbench.paper.documents-family) [\[4\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.healthbench.paper.grader-validation-scope) [\[5\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.healthbench.paper.rubric-score-definition) [\[6\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.healthbench.paper.workflow-outcome-limits) [\[7\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.healthbench.family.consensus-variation) [\[8\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.healthbench.family.creator-and-physician-contributor-roles) [\[9\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.healthbench.family.examples-and-criteria) [\[10\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.healthbench.family.hard-variation-selection) · [HealthBench authors / OpenAI: HealthBench immutable creator readme (checked 11 Nov 2026) and 2 more sources \[11\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.healthbench.family.release-terms-and-maintenance)

## [Measuring AI Ability to Complete Long Software Tasks](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2503.14499)

Source-backed finding

Reviewed-work atlas — Human-time calibration and composite evaluation: Measuring AI Ability to Complete Long Software Tasks. The paper reports approximately eight attempts per agent/task pair and uses general agent scaffolds without task-specific prompting, except that SWAA uses a simple prompting scaffold. The authors state that task-completion horizons depend on the task distribution and on the human reference population’s skill and context. For HCAST, task durations are calculated using the geometric mean time of successful human baseline attempts, with manual estimates for tasks lacking successful baselines; RE-Bench instead receives a fixed eight-hour duration rating. A separate internal-repository study uses five original issues and has maintainers grade submitted solutions manually, rather than requiring every issue to have an automatic checker. The authors label HCAST and RE-Bench tasks for the presence of 16 defined messiness factors and sum those labels into a score from zero to 16. The paper says supplementary material will provide code and data for some core figures, while the full codebase is infeasible to publicize and anonymize; code for additional figures may be provided on reviewer request.

Evidence: [Model Evaluation & Threat Research (METR) authors: Measuring AI Ability to Complete Long Software Tasks (arXiv v4) (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.metr.paper.agent-execution-conditions.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.metr.paper.domain-and-context-limits.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.paper.human-time-calibration.v2) [\[4\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.paper.internal-repository-validation.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.paper.messiness-label-provenance.v1) [\[6\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.paper.research-code-sharing.v1)

Source-backed finding

Study construction and protocol — Measuring AI Ability to Complete Long Software Tasks. The analysis binarizes task scores using task-specific human-performance thresholds: HCAST uses its target score and RE-Bench uses the average score of human runs lasting seven to nine hours. Section 2.1 describes a composite evaluation suite containing 97 selected HCAST tasks, seven RE-Bench environments and 66 Software Atomic Actions tasks. The method fits an agent-specific logistic model against log human task duration; the fitted horizon is the duration with predicted 50% success, and each task receives weight equal to the inverse square root of its task-group size.

Evidence: [Model Evaluation & Threat Research (METR) authors: Measuring AI Ability to Complete Long Software Tasks (arXiv v4) (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.metr.paper.success-thresholds.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.metr.paper.task-composition.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.paper.time-horizon-model.v1)

Source-backed finding

Study result — Measuring AI Ability to Complete Long Software Tasks. The paper extrapolates historical trends toward a one-month horizon defined as approximately 167 human working hours, while treating that result as conditional on continued trends and transfer to real-world software work. The reported 80%-success horizons are four to six times shorter than the 50%-success horizons, while the fitted doubling times are similar at 204 and 207 days respectively. For the reported 2019–2025 model series, the paper estimates a 207-day doubling time with a 95% bootstrapped interval of 166–240 days, using 10,000 resamples over task groups, tasks and runs.

Evidence: [Model Evaluation & Threat Research (METR) authors: Measuring AI Ability to Complete Long Software Tasks (arXiv v4) (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.metr.paper.extrapolation-scope.v2) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.metr.paper.higher-reliability-horizons.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.metr.paper.historical-trend-and-bootstrap.v1)

Source-backed finding

Study limitations — Measuring AI Ability to Complete Long Software Tasks. The 97 HCAST, seven RE-Bench and 66 SWAA components sum to 170, while the baselining section uses 169; both descriptions remain. Successful-baseline geometric means, missing-baseline forecasts and the fixed eight-hour RE-Bench assignment have different provenance. Humans and agents have different context/qualification conditions. Historical trend intervals do not include future trend changes or most external-validity uncertainty.

Evidence: [Model Evaluation & Threat Research (METR) authors: Measuring AI Ability to Complete Long Software Tasks (arXiv v4) (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.metr.paper.agent-execution-conditions.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.metr.paper.domain-and-context-limits.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.metr.paper.extrapolation-scope.v2) [\[4\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.metr.paper.higher-reliability-horizons.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.metr.paper.historical-trend-and-bootstrap.v1) [\[6\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.paper.human-time-calibration.v2) [\[7\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.paper.internal-repository-validation.v1) [\[8\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.paper.messiness-label-provenance.v1) [\[9\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.paper.research-code-sharing.v1) [\[10\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.metr.paper.success-thresholds.v1) [\[11\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.metr.paper.task-composition.v1) [\[12\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.paper.time-horizon-model.v1) [\[13\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.swaa.atomic-task-content.v1) [\[14\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.metr.swaa.blind-task-development-and-filter.v1) [\[15\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.swaa.internal-human-reference-protocol.v1) [\[16\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.swaa.named-data-production-roles.v1) · [METR: HCAST primary documentation (checked 11 Nov 2026) \[17\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.metr.hcast.baseline-recording-and-correction.v1) [\[18\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.hcast.baseliner-recruitment-and-qualification.v1) [\[19\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.metr.hcast.container-and-score.v1) [\[20\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.metr.hcast.contamination-strata.v1) [\[21\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.metr.hcast.equistamp-affiliated-contribution.v1) [\[22\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.metr.hcast.human-task-construction.v1) [\[23\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.metr.hcast.manual-task-quality-control.v1) [\[24\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.metr.hcast.measured-and-forecast-human-times.v1) [\[25\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.metr.hcast.model-generated-appendix-summaries.v1) [\[26\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.metr.hcast.paid-human-incentives.v1) [\[27\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.hcast.public-subset-license-and-access.v1) · [METR Time Horizon 1.1 creator release document (checked 11 Nov 2026) \[28\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.metr.time-horizon.th11-growth-comparability.v2) [\[29\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.metr.time-horizon.th11-model-and-infrastructure-coverage.v1) [\[30\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.metr.time-horizon.th11-scaffold-comparison.v1) [\[31\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.metr.time-horizon.th11-task-version.v1)

Analysis

Study assessment and change conditions — Measuring AI Ability to Complete Long Software Tasks. A fitted 50% horizon is a conditional relationship between this task distribution, a human reference and a system, not a universal duration an agent can safely work. The shorter 80% horizon shows why the reliability target must be chosen before applying the number. Confidence is high in this interpretation and low in unconditional extrapolation to workplace timelines. Measured long-task human baselines, explicit failure costs and new-domain validation would change the deployment inference; a prospective stable-suite trend test would change confidence in extrapolation.

Evidence: [Model Evaluation & Threat Research (METR) authors: Measuring AI Ability to Complete Long Software Tasks (arXiv v4) (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.metr.paper.agent-execution-conditions.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.metr.paper.domain-and-context-limits.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.metr.paper.extrapolation-scope.v2) [\[4\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.metr.paper.higher-reliability-horizons.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.metr.paper.historical-trend-and-bootstrap.v1) [\[6\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.paper.human-time-calibration.v2) [\[7\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.paper.internal-repository-validation.v1) [\[8\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.paper.messiness-label-provenance.v1) [\[9\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.paper.research-code-sharing.v1) [\[10\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.metr.paper.success-thresholds.v1) [\[11\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.metr.paper.task-composition.v1) [\[12\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.paper.time-horizon-model.v1) [\[13\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.swaa.atomic-task-content.v1) [\[14\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.metr.swaa.blind-task-development-and-filter.v1) [\[15\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.swaa.internal-human-reference-protocol.v1) [\[16\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.swaa.named-data-production-roles.v1) · [METR: HCAST primary documentation (checked 11 Nov 2026) \[17\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.metr.hcast.baseline-recording-and-correction.v1) [\[18\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.metr.hcast.baseliner-recruitment-and-qualification.v1) [\[19\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.metr.hcast.container-and-score.v1) [\[20\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.metr.hcast.contamination-strata.v1) [\[21\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.metr.hcast.equistamp-affiliated-contribution.v1) [\[22\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.metr.hcast.human-task-construction.v1) [\[23\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.metr.hcast.manual-task-quality-control.v1) [\[24\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.metr.hcast.measured-and-forecast-human-times.v1) [\[25\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.metr.hcast.model-generated-appendix-summaries.v1) [\[26\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.metr.hcast.paid-human-incentives.v1) [\[27\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.metr.hcast.public-subset-license-and-access.v1) · [METR Time Horizon 1.1 creator release document (checked 11 Nov 2026) \[28\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.metr.time-horizon.th11-growth-comparability.v2) [\[29\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.next8.metr.time-horizon.th11-model-and-infrastructure-coverage.v1) [\[30\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.metr.time-horizon.th11-scaffold-comparison.v1) [\[31\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.next8.metr.time-horizon.th11-task-version.v1)

## [MedXpertQA: Benchmarking Expert-Level Medical Reasoning and Understanding](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2501.18362)

Source-backed finding

Reviewed-work atlas — Medical question construction and validation: MedXpertQA: Benchmarking Expert-Level Medical Reasoning and Understanding. The v1 paper assesses leakage risk before and after rewriting with GPT-4o outputs, using perplexity and similarity to collected explanations measured by ROUGE-L and edit distance. The v1 methods describe model rephrasing intended to preserve question information, removal of weak distractors and setting the final choice counts to ten for Text and five for MM, using GPT-4o-2024-11-20 and Claude-3.5-Sonnet-20241022. The v1 paper describes filtering an initial 37,543-question medical exam/textbook bank using model votes, difficulty thresholds based on human-response Brier scores and prior expert difficulty ratings, and semantic-similarity filtering.

Evidence: [MedXpertQA creators: MedXpertQA primary manuscript v1 (checked 11 Nov 2026) and 2 more sources \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.medxpertqa.paper.documents-family.binding-correction-v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.normal18.medxpertqa.paper.leakage-proxy-analysis) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.medxpertqa.paper.model-augmentation.binding-correction-v2) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.medxpertqa.paper.question-filtering)

Research gap

Study result scope — MedXpertQA: Benchmarking Expert-Level Medical Reasoning and Understanding. The admitted MedXpertQA evidence supports question filtering, augmentation and leakage-proxy procedures. It supplies no comparative accuracy value for this entry, and the report does not infer clinical safety or contamination freedom from those procedures.

Evidence: [MedXpertQA creators: MedXpertQA primary manuscript v1 (checked 11 Nov 2026) and 2 more sources \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.medxpertqa.paper.documents-family.binding-correction-v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.normal18.medxpertqa.paper.leakage-proxy-analysis) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.medxpertqa.paper.model-augmentation.binding-correction-v2) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.medxpertqa.paper.question-filtering) [\[5\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.medxpertqa.family.evaluation-comparability.binding-correction-v1) [\[6\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.medxpertqa.family.licensed-physician-review.binding-correction-v1) [\[7\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.medxpertqa.family.model-derived-attribute-labels) [\[8\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.medxpertqa.family.units-and-subsets) · [MedXpertQA creators: MedXpertQA immutable creator readme (checked 11 Nov 2026) \[9\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.medxpertqa.family.creator-reported-evaluation-adoption) · [MedXpertQA creators: MedXpertQA immutable creator card (checked 11 Nov 2026) and 3 more sources \[10\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.medxpertqa.family.release-rights-and-leakage-request.binding-correction-v1)

Source-backed finding

Study limitations — MedXpertQA: Benchmarking Expert-Level Medical Reasoning and Understanding. Approximately 16.78% of source questions lack the human-response/difficulty annotations needed for one filtering stage; that does not imply they skipped final physician review. Methods name two augmentation models despite introduction wording about three. Final MM choice counts do not mean new distractors were generated for every image-dependent question. Leakage proxies are not training-corpus inspection or clinical validation.

Evidence: [MedXpertQA creators: MedXpertQA primary manuscript v1 (checked 11 Nov 2026) and 2 more sources \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.medxpertqa.paper.documents-family.binding-correction-v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.normal18.medxpertqa.paper.leakage-proxy-analysis) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.medxpertqa.paper.model-augmentation.binding-correction-v2) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.medxpertqa.paper.question-filtering) [\[5\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.medxpertqa.family.evaluation-comparability.binding-correction-v1) [\[6\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.medxpertqa.family.licensed-physician-review.binding-correction-v1) [\[7\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.medxpertqa.family.model-derived-attribute-labels) [\[8\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.medxpertqa.family.units-and-subsets) · [MedXpertQA creators: MedXpertQA immutable creator readme (checked 11 Nov 2026) \[9\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.medxpertqa.family.creator-reported-evaluation-adoption) · [MedXpertQA creators: MedXpertQA immutable creator card (checked 11 Nov 2026) and 3 more sources \[10\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.medxpertqa.family.release-rights-and-leakage-request.binding-correction-v1)

Analysis

Study assessment and change conditions — MedXpertQA: Benchmarking Expert-Level Medical Reasoning and Understanding. Reviewing original validity before augmentation is a useful control because rewriting can preserve an invalid premise as easily as a correct one. Text/MM, full-suite and ten-percent model samples need separate denominators. Confidence is moderate in the construction lesson and unestablished for clinical safety. A task-specific pilot would retain the invalid-question log, licensed-physician review roles and extraction scripts, then independently assess a stratified sample. Verified corrections and prospective workflow outcomes would change a deployment assessment.

Evidence: [MedXpertQA creators: MedXpertQA primary manuscript v1 (checked 11 Nov 2026) and 2 more sources \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.medxpertqa.paper.documents-family.binding-correction-v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.normal18.medxpertqa.paper.leakage-proxy-analysis) [\[3\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.medxpertqa.paper.model-augmentation.binding-correction-v2) [\[4\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.medxpertqa.paper.question-filtering) [\[5\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.medxpertqa.family.evaluation-comparability.binding-correction-v1) [\[6\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.medxpertqa.family.licensed-physician-review.binding-correction-v1) [\[7\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.medxpertqa.family.model-derived-attribute-labels) [\[8\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.medxpertqa.family.units-and-subsets) · [MedXpertQA creators: MedXpertQA immutable creator readme (checked 11 Nov 2026) \[9\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.medxpertqa.family.creator-reported-evaluation-adoption) · [MedXpertQA creators: MedXpertQA immutable creator card (checked 11 Nov 2026) and 3 more sources \[10\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.medxpertqa.family.release-rights-and-leakage-request.binding-correction-v1)

## [MMLU-Pro: A More Robust and Challenging Multi-Task Language Understanding…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2406.01574)

Source-backed finding

Reviewed-work atlas — Knowledge and benchmark construction: MMLU-Pro: A More Robust and Challenging Multi-Task Language Understanding Benchmark. The reported MMLU-Pro evaluation generally uses five-shot chain-of-thought; the model table specifies zero-shot for Gemini-1.5-Pro and Gemini-1.5-Flash. Answer extraction tries two regular expressions and otherwise selects a random answer option. The v1 paper describes filtering out MMLU questions answered correctly by more than four of eight specified models, then using GPT-4-Turbo to extract answers and generate additional distractors, with manual checking of extracted answers. The v1 paper states that its multiple-choice format may fail to capture comprehension depth and creative responses as effectively as open-ended answers, and that its assessment is language-only rather than multimodal.

Evidence: [arXiv: MMLU-Pro primary manuscript v1 (3 Jun 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal18.mmlu-pro.paper.documents-family) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.mmlu-pro.paper.evaluation-and-extraction) [\[3\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.mmlu-pro.paper.model-assisted-construction) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.mmlu-pro.paper.stated-measurement-limits)

Research gap

Study result scope — MMLU-Pro: A More Robust and Challenging Multi-Task Language Understanding Benchmark. The current MMLU-Pro entry has approved construction, evaluation-setting and limitation observations without a separately admitted model-score table. No score is imported from a later corrected release or reconstructed from the benchmark title.

Evidence: [arXiv: MMLU-Pro primary manuscript v1 (3 Jun 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal18.mmlu-pro.paper.documents-family) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.mmlu-pro.paper.evaluation-and-extraction) [\[3\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.mmlu-pro.paper.model-assisted-construction) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.mmlu-pro.paper.stated-measurement-limits) [\[5\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.mmlu-pro.family.expert-and-model-QA) [\[6\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.mmlu-pro.family.question-source-composition) · [TIGER-Lab via Hugging Face: MMLU-Pro creator dataset card (checked 11 Nov 2026) \[7\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal18.mmlu-pro.family.maintenance-and-comparability) [\[8\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.mmlu-pro.family.release-schema-and-declared-license.binding-correction-v1)

Source-backed finding

Study limitations — MMLU-Pro: A More Robust and Challenging Multi-Task Language Understanding Benchmark. Model-assisted distractor expansion and expert checking are separate stages. The v1 filter removes 5,886 MMLU questions at one construction stage; it is not the final MMLU contribution or a reviewer count. Five-shot chain-of-thought has named zero-shot exceptions, and random answer fallback is a scoring choice. Later answer/format corrections cannot retroactively validate the v1 model table.

Evidence: [arXiv: MMLU-Pro primary manuscript v1 (3 Jun 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal18.mmlu-pro.paper.documents-family) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.mmlu-pro.paper.evaluation-and-extraction) [\[3\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.mmlu-pro.paper.model-assisted-construction) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.mmlu-pro.paper.stated-measurement-limits) [\[5\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.mmlu-pro.family.expert-and-model-QA) [\[6\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.mmlu-pro.family.question-source-composition) · [TIGER-Lab via Hugging Face: MMLU-Pro creator dataset card (checked 11 Nov 2026) \[7\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal18.mmlu-pro.family.maintenance-and-comparability) [\[8\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.mmlu-pro.family.release-schema-and-declared-license.binding-correction-v1)

Analysis

Study assessment and change conditions — MMLU-Pro: A More Robust and Challenging Multi-Task Language Understanding Benchmark. Difficulty filtering partly defines what the benchmark asks: a harder retained set need not be a more representative professional workload. The random fallback also creates a reproducibility requirement for answer extraction. Confidence is high in these design boundaries and unmeasured for workplace validity. A buyer should freeze question and extraction versions, inspect alternative valid answers, and compare failure types on an independently selected target task sample. Replayed extraction under fixed seeds and independent domain review would change confidence in the score.

Evidence: [arXiv: MMLU-Pro primary manuscript v1 (3 Jun 2024) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal18.mmlu-pro.paper.documents-family) [\[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.mmlu-pro.paper.evaluation-and-extraction) [\[3\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.mmlu-pro.paper.model-assisted-construction) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.mmlu-pro.paper.stated-measurement-limits) [\[5\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.mmlu-pro.family.expert-and-model-QA) [\[6\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.mmlu-pro.family.question-source-composition) · [TIGER-Lab via Hugging Face: MMLU-Pro creator dataset card (checked 11 Nov 2026) \[7\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal18.mmlu-pro.family.maintenance-and-comparability) [\[8\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.mmlu-pro.family.release-schema-and-declared-license.binding-correction-v1)

## [ProgramBench: Can Language Models Rebuild Programs From Scratch?](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2605.03546)

Source-backed finding

Reviewed-work atlas — Program reconstruction and behavioral testing: ProgramBench: Can Language Models Rebuild Programs From Scratch?. ProgramBench construction uses mini-SWE-agent with Claude Sonnet 4.5 inside Ubuntu 22.04 containers to build reference executables, generate behavioral tests and remove implementation details for inference. The published construction pipeline flags weak assertions for agent revision, then discards tests that do not pass the reference executable deterministically or that pass a dummy binary. The paper evaluates nine models with a single mini-SWE-agent scaffold, specifying 20 CPUs, 60 GB RAM, a 1,000-step limit and six hours per run. In its internet-access ablation, ProgramBench uses nine model judges from three model families to classify source lookup or binary wrapping, flagging a task when at least five judges identify a violation. Appendix A.3.4 reports manual inspection of test suites for five repositories identified as plausible risks for implementation-dependent output, finding no such numerical-output assertions in those inspected suites.

Evidence: [ProgramBench authors / Meta: ProgramBench primary manuscript v1 (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.programbench.documents-family) [\[2\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.programbench.agent-construction) [\[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.normal18.programbench.assertion-quality-method.precision-v2) [\[4\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.programbench.baseline-configuration) [\[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.normal18.programbench.judge-ablation-scope) [\[6\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.programbench.manual-review-scope)

Research gap

Study result scope — ProgramBench: Can Language Models Rebuild Programs From Scratch?. The approved ProgramBench observations document construction agents, baseline resource settings, tests and limited manual review, without an admitted numerical model-completion result for this entry. Resource limits and test counts are not converted into a performance claim.

Evidence: [ProgramBench authors / Meta: ProgramBench primary manuscript v1 (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.programbench.agent-construction) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.normal18.programbench.assertion-quality-method.precision-v2) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.programbench.baseline-configuration) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.programbench.documents-family) [\[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.normal18.programbench.judge-ablation-scope) [\[6\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.programbench.manual-review-scope) [\[7\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.programbench.difficulty-version-conflict.precision-v2) [\[8\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.programbench.inference-isolation) [\[9\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.programbench.metric-meaning-and-limits) [\[10\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.programbench.task-unit-and-tests) · [ProgramBench authors / Meta: ProgramBench immutable usage guide (checked 11 Nov 2026) \[11\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.programbench.available-evaluation-release) · [ProgramBench authors / Meta: ProgramBench immutable Generated Tests dataset card (checked 11 Nov 2026) and 1 more source \[12\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.programbench.test-release-and-rights)

Source-backed finding

Study limitations — ProgramBench: Can Language Models Rebuild Programs From Scratch?. The construction agent can inspect source that the reconstruction worker cannot. Tests combine generated and harvested material, reported as 79.5% and 20.5%. Manual review covers five at-risk repositories and no formal human feasibility study. Finite tests omit some behavior and do not measure speed, memory or disk use. The paper and current card have different difficulty populations; model-panel cheating judgments are not independently established human truth.

Evidence: [ProgramBench authors / Meta: ProgramBench primary manuscript v1 (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.programbench.agent-construction) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.normal18.programbench.assertion-quality-method.precision-v2) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.programbench.baseline-configuration) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.programbench.documents-family) [\[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.normal18.programbench.judge-ablation-scope) [\[6\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.programbench.manual-review-scope) [\[7\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.programbench.difficulty-version-conflict.precision-v2) [\[8\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.programbench.inference-isolation) [\[9\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.programbench.metric-meaning-and-limits) [\[10\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.programbench.task-unit-and-tests) · [ProgramBench authors / Meta: ProgramBench immutable usage guide (checked 11 Nov 2026) \[11\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.programbench.available-evaluation-release) · [ProgramBench authors / Meta: ProgramBench immutable Generated Tests dataset card (checked 11 Nov 2026) and 1 more source \[12\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.programbench.test-release-and-rights)

Analysis

Study assessment and change conditions — ProgramBench: Can Language Models Rebuild Programs From Scratch?. The acceptance unit is full tested behavior under isolation, not a fraction of a program inferred from partial tests. The dummy-binary filter is useful falsification but can miss subtle weak assertions. Confidence is high in retaining this distinction and moderate in using the benchmark for reconstruction tasks. A buyer should add metamorphic tests, alternative implementations and shortcut attempts while logging excluded tests. Independent black-box behavior checks, human feasibility studies and adversarial isolation tests would change confidence in generality and completeness.

Evidence: [ProgramBench authors / Meta: ProgramBench primary manuscript v1 (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.programbench.agent-construction) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.normal18.programbench.assertion-quality-method.precision-v2) [\[3\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.programbench.baseline-configuration) [\[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.programbench.documents-family) [\[5\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.normal18.programbench.judge-ablation-scope) [\[6\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.programbench.manual-review-scope) [\[7\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.programbench.difficulty-version-conflict.precision-v2) [\[8\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.programbench.inference-isolation) [\[9\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.programbench.metric-meaning-and-limits) [\[10\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.programbench.task-unit-and-tests) · [ProgramBench authors / Meta: ProgramBench immutable usage guide (checked 11 Nov 2026) \[11\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.programbench.available-evaluation-release) · [ProgramBench authors / Meta: ProgramBench immutable Generated Tests dataset card (checked 11 Nov 2026) and 1 more source \[12\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.programbench.test-release-and-rights)

## [SciCode: A Research Coding Benchmark Curated by Scientists](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2407.13168)

Source-backed finding

Reviewed-work atlas — Scientific coding and expert review: SciCode: A Research Coding Benchmark Curated by Scientists. The v1 paper distinguishes numerical input/output tests from domain-specific tests, for which scientists check whether solutions reproduce published results or match analytical solutions from theoretical models. The v1 paper describes SciCode as scientific coding tasks mainly drawn from scientists’ everyday research scripts, organized into main problems with smaller subproblems and explicit input/output docstrings. The v1 paper reports three revision stages: at least two in-domain scientists cross-check the question, solution and domain tests; an out-of-domain scientist reviews clarity and sufficient information; then GPT-4 solutions undergo scientist error analysis and possible test or workflow revision.

Evidence: [SciCode creators: SciCode primary manuscript v1 (checked 11 Nov 2026) and 1 more source \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.scicode.paper.documents-family.binding-correction-v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.scicode.paper.numerical-and-scientific-tests) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.scicode.paper.research-workflow-origin.binding-correction-v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.scicode.paper.three-stage-validation.binding-correction-v1)

Research gap

Study result scope — SciCode: A Research Coding Benchmark Curated by Scientists. The admitted SciCode paper observations establish research-script origins, scientific tests and staged review, without a numerical model-success table for this entry. No independent human reproduction or model score is inferred from the review-stage count.

Evidence: [SciCode creators: SciCode primary manuscript v1 (checked 11 Nov 2026) and 1 more source \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.scicode.paper.documents-family.binding-correction-v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.scicode.paper.numerical-and-scientific-tests) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.scicode.paper.research-workflow-origin.binding-correction-v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.scicode.paper.three-stage-validation.binding-correction-v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.scicode.family.condition-dependent-success-rule) [\[6\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.scicode.family.named-curator-role) [\[7\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal18.scicode.family.problem-units-and-splits.binding-correction-v2) · [SciCode creators: SciCode creator faq (checked 11 Nov 2026) \[8\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.normal18.scicode.family.documented-validation-limits.binding-correction-v1) · [SciCode creators: SciCode creator readme (checked 11 Nov 2026) and 2 more sources \[9\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.scicode.family.release-access-and-declared-license.binding-correction-v1)

Source-backed finding

Study limitations — SciCode: A Research Coding Benchmark Curated by Scientists. Creator FAQ clarifications limit the three-stage validation claim: human reviewers do not all independently write and execute complete solutions, and three subproblems receive supplied code context. Public underlying scientific results can exist even when the exact task is new. Payment, institutional supply contracts, test completeness and contamination freedom are not established.

Evidence: [SciCode creators: SciCode primary manuscript v1 (checked 11 Nov 2026) and 1 more source \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.scicode.paper.documents-family.binding-correction-v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.scicode.paper.numerical-and-scientific-tests) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.scicode.paper.research-workflow-origin.binding-correction-v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.scicode.paper.three-stage-validation.binding-correction-v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.scicode.family.condition-dependent-success-rule) [\[6\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.scicode.family.named-curator-role) [\[7\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal18.scicode.family.problem-units-and-splits.binding-correction-v2) · [SciCode creators: SciCode creator faq (checked 11 Nov 2026) \[8\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.normal18.scicode.family.documented-validation-limits.binding-correction-v1) · [SciCode creators: SciCode creator readme (checked 11 Nov 2026) and 2 more sources \[9\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.scicode.family.release-access-and-declared-license.binding-correction-v1)

Analysis

Study assessment and change conditions — SciCode: A Research Coding Benchmark Curated by Scientists. Cross-domain clarity review complements in-domain correctness review, but neither makes a finite test suite exhaustive. The standard main-problem rule carries generated earlier answers forward, so errors can propagate through the workflow. Confidence is moderate in this construction pattern and low in extrapolating its pass rule to arbitrary research code. A pilot should preserve subproblem dependencies, distinguish supplied from generated code and review scientifically plausible false accepts. Independent reruns and adversarial tests grounded in analytical solutions would change trust in the checks.

Evidence: [SciCode creators: SciCode primary manuscript v1 (checked 11 Nov 2026) and 1 more source \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.scicode.paper.documents-family.binding-correction-v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.scicode.paper.numerical-and-scientific-tests) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.scicode.paper.research-workflow-origin.binding-correction-v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.scicode.paper.three-stage-validation.binding-correction-v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.scicode.family.condition-dependent-success-rule) [\[6\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.scicode.family.named-curator-role) [\[7\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal18.scicode.family.problem-units-and-splits.binding-correction-v2) · [SciCode creators: SciCode creator faq (checked 11 Nov 2026) \[8\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.normal18.scicode.family.documented-validation-limits.binding-correction-v1) · [SciCode creators: SciCode creator readme (checked 11 Nov 2026) and 2 more sources \[9\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.scicode.family.release-access-and-declared-license.binding-correction-v1)

## [SUPERChem: A Multimodal Reasoning Benchmark in Chemistry](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2512.01274)

Source-backed finding

Reviewed-work atlas — Chemistry curation and reasoning evaluation: SUPERChem: A Multimodal Reasoning Benchmark in Chemistry. The SUPERChem acknowledgments name Center of Mass Educational Tech. Co. Ltd. among educational platforms that contributed original problems used to build the benchmark. The SUPERChem acknowledgments name Chemy Group among educational platforms that contributed original problems used to build the benchmark. The SUPERChem acknowledgments credit Peking University's High-Performance Computing Platform and Computer Center's LLM Working Group with computational resources including LLM access and server support. The SUPERChem manuscript describes creator, reviewer and approver stages: a question enters the bank only after final approval, with return for revision or rejection available at review and approval. The manuscript reports 77 Peking University students contributing to curation, including 3 IChO medalists and 64 CChO medalists. Table 1 labels its reported frontier-model pass@1 figures as means over eight trials, while other model figures use the first trial; input modalities also differ by model. Appendix E defines Reasoning Path Fidelity as weighted recall of expert-authored reasoning checkpoints, with Gemini 2.5 Pro at temperature 1.0 judging semantic matches in the generated reasoning.

Evidence: [SUPERChem authors: SUPERChem primary manuscript v1 (1 Dec 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.superchem.documents-family) [\[2\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.superchem.center-mass-problem-contribution) [\[3\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.superchem.chemy-problem-contribution) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.superchem.compute-contribution) [\[5\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.superchem.curation-workflow) [\[6\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.superchem.curator-cohort) [\[7\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.superchem.published-comparability) [\[8\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.superchem.rpf-method)

Source-backed finding

Study construction and protocol — SUPERChem: A Multimodal Reasoning Benchmark in Chemistry. The SUPERChem acknowledgments name TAL Education Group among educational platforms that contributed original problems used to build the benchmark.

Evidence: [SUPERChem authors: SUPERChem primary manuscript v1 (1 Dec 2025)](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.superchem.tal-problem-contribution)

Research gap

Study result scope — SUPERChem: A Multimodal Reasoning Benchmark in Chemistry. The admitted SUPERChem paper observations establish curation, contributor roles, trial comparability and the RPF method, without a numerical model-performance table for this entry. The report does not promote the later repository demo to a reconciled manuscript result.

Evidence: [SUPERChem authors: SUPERChem primary manuscript v1 (1 Dec 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.superchem.center-mass-problem-contribution) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.superchem.chemy-problem-contribution) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.superchem.compute-contribution) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.superchem.curation-workflow) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.superchem.curator-cohort) [\[6\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.superchem.documents-family) [\[7\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.superchem.published-comparability) [\[8\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.superchem.rpf-method) [\[9\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.superchem.tal-problem-contribution) [\[10\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.superchem.multimodal-construction) [\[11\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.superchem.quality-and-leakage-limits.binding-correction-v1) [\[12\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.superchem.release-units) · [SUPERChem authors: SUPERChem immutable dataset card (checked 11 Nov 2026) and 2 more sources \[13\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.superchem.release-access-rights) · [SUPERChem authors: SUPERChem immutable current release protocol (checked 11 Nov 2026) and 2 more sources \[14\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.superchem.release-protocol-version)

Source-backed finding

Study limitations — SUPERChem: A Multimodal Reasoning Benchmark in Chemistry. The 77-person curation cohort differs from the 174-student human examination. Medalist groups are not assumed disjoint. Platform problem contributions and compute/tool assistance have explicit roles, without inferred contracts, ownership or annotation employment. Eight-trial frontier results and first-trial other-model results, modalities and question subsets are not directly interchangeable. Weighted checkpoint recall is not verified access to internal model reasoning.

Evidence: [SUPERChem authors: SUPERChem primary manuscript v1 (1 Dec 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.superchem.center-mass-problem-contribution) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.superchem.chemy-problem-contribution) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.superchem.compute-contribution) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.superchem.curation-workflow) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.superchem.curator-cohort) [\[6\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.superchem.documents-family) [\[7\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.superchem.published-comparability) [\[8\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.superchem.rpf-method) [\[9\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.superchem.tal-problem-contribution) [\[10\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.superchem.multimodal-construction) [\[11\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.superchem.quality-and-leakage-limits.binding-correction-v1) [\[12\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.superchem.release-units) · [SUPERChem authors: SUPERChem immutable dataset card (checked 11 Nov 2026) and 2 more sources \[13\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.superchem.release-access-rights) · [SUPERChem authors: SUPERChem immutable current release protocol (checked 11 Nov 2026) and 2 more sources \[14\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.superchem.release-protocol-version)

Analysis

Study assessment and change conditions — SUPERChem: A Multimodal Reasoning Benchmark in Chemistry. Creator–reviewer–approver roles provide a concrete accountability design, while model-assisted OCR, translation and preliminary review still need their own error checks. Confidence is moderate in this workflow lesson and low in interpreting checkpoint recall as causal reasoning fidelity. The later DAG protocol should be evaluated as its own scoring version. A bilingual chemistry pilot should test image/text parity, chemically valid alternative paths and judge agreement on unseen solutions. Resolved manuscript/repository scoring differences and independent expert audits would change the assessment.

Evidence: [SUPERChem authors: SUPERChem primary manuscript v1 (1 Dec 2025) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.superchem.center-mass-problem-contribution) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.superchem.chemy-problem-contribution) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.superchem.compute-contribution) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.superchem.curation-workflow) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.superchem.curator-cohort) [\[6\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.superchem.documents-family) [\[7\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.superchem.published-comparability) [\[8\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.superchem.rpf-method) [\[9\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.superchem.tal-problem-contribution) [\[10\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.superchem.multimodal-construction) [\[11\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.superchem.quality-and-leakage-limits.binding-correction-v1) [\[12\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.superchem.release-units) · [SUPERChem authors: SUPERChem immutable dataset card (checked 11 Nov 2026) and 2 more sources \[13\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.superchem.release-access-rights) · [SUPERChem authors: SUPERChem immutable current release protocol (checked 11 Nov 2026) and 2 more sources \[14\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.superchem.release-protocol-version)

## [SWE Atlas: Benchmarking Coding Agents Beyond Issue Resolution](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2605.08366)

Source-backed finding

Reviewed-work atlas — Repository engineering and repeated reliability: SWE Atlas: Benchmarking Coding Agents Beyond Issue Resolution. SWE Atlas describes professional software engineers creating tasks and reference solutions, review by an independent quality-control team, and independent audits by three trusted experts of instructions, verification and rubrics. The paper compares human and three model judges on 200 rubric gradings of responses from Opus 4.5 and GPT-5, then reports selecting Opus 4.5 as the judge for its runs. Appendix D states that SWE Atlas task authors and reviewers were compensated under contractual terms, with no unpaid volunteer labor. Appendix J reports Harbor-based experiments in Modal sandboxes with 16 CPUs, 16 GB memory and a six-hour limit, and Fireworks AI API inference for open models. SWE Atlas v1 distinguishes Pass@3, meaning any successful trial, Pass@1, meaning average per-trial success, and Pass3, meaning all three trials succeed.

Evidence: [SWE Atlas authors / Scale AI: SWE Atlas primary manuscript v1 (8 May 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.swe-atlas.documents-family) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.swe-atlas.expert-construction-and-qa) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.swe-atlas.grader-validation-scopes) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.swe-atlas.paid-author-reviewer-disclosure) [\[5\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.swe-atlas.runtime-and-provider-roles) [\[6\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.swe-atlas.three-trial-metric-definitions)

Research gap

Study result scope — SWE Atlas: Benchmarking Coding Agents Beyond Issue Resolution. The admitted SWE Atlas paper observations establish expert construction, sampled judge studies, runtime roles and three-trial metric definitions. They do not supply a separately admitted model leaderboard for this entry, and a metric definition is not a measured success result.

Evidence: [SWE Atlas authors / Scale AI: SWE Atlas primary manuscript v1 (8 May 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.swe-atlas.documents-family) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.swe-atlas.expert-construction-and-qa) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.swe-atlas.grader-validation-scopes) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.swe-atlas.paid-author-reviewer-disclosure) [\[5\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.swe-atlas.runtime-and-provider-roles) [\[6\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.swe-atlas.three-trial-metric-definitions) [\[7\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.swe-atlas.memorization-screen-limits) [\[8\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.swe-atlas.qna-evaluation) [\[9\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.swe-atlas.refactoring-evaluation) [\[10\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.normal18.swe-atlas.test-writing-evaluation) [\[11\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.swe-atlas.workflow-units) · [Artificial Analysis: SWE-Atlas-QnA-AA immutable creator card (checked 11 Nov 2026) \[12\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.swe-atlas.aa-variant-lineage) · [SWE Atlas authors / Scale AI: SWE Atlas immutable v1.1 repository README (checked 11 Nov 2026) and 1 more source \[13\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.normal18.swe-atlas.artificial-analysis-contribution) [\[14\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.swe-atlas.inductive-ml-contribution) [\[15\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.swe-atlas.repository-rights-and-upstream-limit) [\[16\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.swe-atlas.v11-protocol-distinction)

Source-backed finding

Study limitations — SWE Atlas: Benchmarking Coding Agents Beyond Issue Resolution. The human/model agreement comparison has 200 rubric gradings, not 200 people or every benchmark response; separate studies have other denominators. Author/reviewer compensation and wage compliance are source reports without inspected contracts or payroll. Native and minimal harnesses differ. The later v1.1 judge/network controls cannot be applied retroactively to v1 paper results.

Evidence: [SWE Atlas authors / Scale AI: SWE Atlas primary manuscript v1 (8 May 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.swe-atlas.documents-family) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.swe-atlas.expert-construction-and-qa) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.swe-atlas.grader-validation-scopes) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.swe-atlas.paid-author-reviewer-disclosure) [\[5\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.swe-atlas.runtime-and-provider-roles) [\[6\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.swe-atlas.three-trial-metric-definitions) [\[7\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.swe-atlas.memorization-screen-limits) [\[8\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.swe-atlas.qna-evaluation) [\[9\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.swe-atlas.refactoring-evaluation) [\[10\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.normal18.swe-atlas.test-writing-evaluation) [\[11\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.swe-atlas.workflow-units) · [Artificial Analysis: SWE-Atlas-QnA-AA immutable creator card (checked 11 Nov 2026) \[12\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.swe-atlas.aa-variant-lineage) · [SWE Atlas authors / Scale AI: SWE Atlas immutable v1.1 repository README (checked 11 Nov 2026) and 1 more source \[13\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.normal18.swe-atlas.artificial-analysis-contribution) [\[14\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.swe-atlas.inductive-ml-contribution) [\[15\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.swe-atlas.repository-rights-and-upstream-limit) [\[16\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.swe-atlas.v11-protocol-distinction)

Analysis

Study assessment and change conditions — SWE Atlas: Benchmarking Coding Agents Beyond Issue Resolution. SWE Atlas makes the completion contract more explicit than a single patch test: Q&A, test writing and refactoring have different decisive conditions. It also exposes a maintenance problem when rubrics and judging change while task identity stays fixed. Confidence is high in keeping any-of-three, average-trial and all-three success separate, and moderate in task-specific procurement relevance. A buyer should pin the grading release and falsify its rubric polarity and no-op tests. Independent same-task reruns under both release protocols would change confidence in longitudinal comparisons.

Evidence: [SWE Atlas authors / Scale AI: SWE Atlas primary manuscript v1 (8 May 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.swe-atlas.documents-family) [\[2\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal18.swe-atlas.expert-construction-and-qa) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal18.swe-atlas.grader-validation-scopes) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.normal18.swe-atlas.paid-author-reviewer-disclosure) [\[5\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.swe-atlas.runtime-and-provider-roles) [\[6\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal18.swe-atlas.three-trial-metric-definitions) [\[7\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.swe-atlas.memorization-screen-limits) [\[8\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.normal18.swe-atlas.qna-evaluation) [\[9\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.swe-atlas.refactoring-evaluation) [\[10\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.normal18.swe-atlas.test-writing-evaluation) [\[11\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.swe-atlas.workflow-units) · [Artificial Analysis: SWE-Atlas-QnA-AA immutable creator card (checked 11 Nov 2026) \[12\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.swe-atlas.aa-variant-lineage) · [SWE Atlas authors / Scale AI: SWE Atlas immutable v1.1 repository README (checked 11 Nov 2026) and 1 more source \[13\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.normal18.swe-atlas.artificial-analysis-contribution) [\[14\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.swe-atlas.inductive-ml-contribution) [\[15\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.swe-atlas.repository-rights-and-upstream-limit) [\[16\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.normal18.swe-atlas.v11-protocol-distinction)

## [The AI Productivity Index (APEX)](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.arxiv.2509.25721)

Source-backed finding

Reviewed-work atlas — Professional tasks, judging and economic interpretation: The AI Productivity Index (APEX). APEX-v1.0 grades each rubric criterion with three judges: o3 with thinking Low, Gemini 2.5 Pro with thinking Off, and Sonnet 4 with thinking Off. It uses a two-of-three or unanimous majority for each binary criterion grade. The APEX-v1.0 paper compares its model scores with publicly reported HLE, MMLU Pro, MMMU Val and GPQA scores and reports a mean cross-benchmark correlation of 0.79. The captured APEX-v1.0 paper parses evidence PDFs and CSVs with Reducto and appends the parsed material to each task prompt, using one parsing strategy across models and avoiding the closed models' native file-handling APIs. The APEX-v1.0 paper explicitly cautions that rubric scores need not track real-world value linearly: a response scoring 60% might be effectively useless when value is stage-gated. The APEX-v1.0 judge panel agrees with expert Pass/Fail labels on 89% of 5,818 criterion ratings collected for responses from one model, Gemini 2.5 Pro with thinking On.

Evidence: [Mercor: The AI Productivity Index (APEX) (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.apex.paper.criterion-majority-judge.v3) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.apex.paper.cross-benchmark-comparability.v3) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.apex.paper.document-input-and-access.v3) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.apex.paper.economic-value-interpretation.v3) [\[5\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.apex.paper.human-judge-validation-scope.v3)

Source-backed finding

Study construction and protocol — The AI Productivity Index (APEX). In APEX-v1.0, repeating each judge three times on responses from one arbitrarily selected model, Grok 4, yields reported internal agreement of 99.5% for o3 Low, 99.4% for Gemini 2.5 Pro Off and 99.6% for Sonnet 4 Off. APEX-v1.0 rubrics lack negative criteria that penalize incorrect or irrelevant statements, so passing many positive criteria does not guarantee that a response contains fewer errors. The APEX-v1.0 observational comparison reports mean scores of 55.8% for models offering thinking tokens versus 40.4% for the others, with 16 of 23 models in the thinking group. APEX-v1.0 collects three responses from every model for each prompt and uses the median of their three scored responses for the leaderboard and analysis.

Evidence: [Mercor: The AI Productivity Index (APEX) (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.apex.paper.judge-repeatability-scope.v3) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.apex.paper.rubric-error-and-retrieval-limits.v3) [\[3\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.apex.paper.thinking-comparison-limit.v3) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.apex.paper.three-run-median.v3)

Source-backed finding

Study result — The AI Productivity Index (APEX). In the captured APEX-v1.0 experiment, GPT 5 with thinking High has the highest reported mean score, 64.2%, followed by Grok 4 at 61.3% and Gemini 2.5 Flash with thinking On at 60.4%.

Evidence: [Mercor: The AI Productivity Index (APEX) (checked 11 Nov 2026)](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.apex.paper.original-model-results.v3)

Source-backed finding

Study limitations — The AI Productivity Index (APEX). The original 200-case August 2025 experiment uses median-of-three responses and a three-judge criterion majority. Its 89% expert agreement covers 5,818 ratings from one response model, with expert labels not themselves reviewer-validated. Near-99.5% judge repeatability covers another selected model and is not correctness. Cross-benchmark correlations have missing model scores. Thinking-group comparisons confound recency and model type, without a causal ablation.

Evidence: [Mercor: The AI Productivity Index (APEX) (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.apex.paper.criterion-majority-judge.v3) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.apex.paper.cross-benchmark-comparability.v3) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.apex.paper.document-input-and-access.v3) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.apex.paper.economic-value-interpretation.v3) [\[5\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.apex.paper.human-judge-validation-scope.v3) [\[6\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.apex.paper.judge-repeatability-scope.v3) [\[7\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.apex.paper.original-model-results.v3) [\[8\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.apex.paper.rubric-error-and-retrieval-limits.v3) [\[9\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.apex.paper.thinking-comparison-limit.v3) [\[10\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.apex.paper.three-run-median.v3) [\[11\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.next8.apex.family.expert-selection-and-contracting.v4) [\[12\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.apex.family.expert-task-and-source-production.v4) [\[13\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.apex.family.heldout-and-public-examples.v3) [\[14\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.apex.family.original-expert-case-collection.v4) [\[15\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.apex.family.staged-human-quality-control.v3) · [Mercor/APEX-v1 creator dataset card (checked 11 Nov 2026) \[16\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.next8.apex.family.extended-card-license-and-use-statements.v3) [\[17\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.apex.family.extended-version-protocol.v3)

Analysis

Study assessment and change conditions — The AI Productivity Index (APEX). Providing the needed evidence in context makes this a professional response test rather than a live information-retrieval workflow. Positive rubric completion can coexist with unsupported extra claims because negative criteria are absent. Confidence is high in those restrictions and unestablished for economic value. A buyer should test decisive negative conditions and compare the full response distribution before choosing a best-of or median protocol. Representative prospective work, independent judge calibration and matched thinking on/off experiments would change the operational interpretation.

Evidence: [Mercor: The AI Productivity Index (APEX) (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.apex.paper.criterion-majority-judge.v3) [\[2\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.apex.paper.cross-benchmark-comparability.v3) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.apex.paper.document-input-and-access.v3) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.apex.paper.economic-value-interpretation.v3) [\[5\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.apex.paper.human-judge-validation-scope.v3) [\[6\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.apex.paper.judge-repeatability-scope.v3) [\[7\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.apex.paper.original-model-results.v3) [\[8\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.apex.paper.rubric-error-and-retrieval-limits.v3) [\[9\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.apex.paper.thinking-comparison-limit.v3) [\[10\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.apex.paper.three-run-median.v3) [\[11\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.next8.apex.family.expert-selection-and-contracting.v4) [\[12\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.apex.family.expert-task-and-source-production.v4) [\[13\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.apex.family.heldout-and-public-examples.v3) [\[14\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.apex.family.original-expert-case-collection.v4) [\[15\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.apex.family.staged-human-quality-control.v3) · [Mercor/APEX-v1 creator dataset card (checked 11 Nov 2026) \[16\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.next8.apex.family.extended-card-license-and-use-statements.v3) [\[17\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.apex.family.extended-version-protocol.v3)

## [Towards a Science of Corpus Annotation](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.hovy-lavid.2010.science-corpus-annotation)

Source-backed finding

Reviewed-work atlas — Annotation methodology and maintenance: Towards a Science of Corpus Annotation. The authors propose keyboard-bound choices and simple annotation tasks, varying option order to reduce priming and showing all alternatives on one screen to avoid scrolling bias. The paper distinguishes intra-annotator stability over time from inter-annotator reproducibility and discusses simple agreement, Kappa variants and Krippendorff alpha as evaluation measures. The authors recommend developing the codebook with annotators and monitoring agreement so that category definitions remain stable as the scheme evolves. For contrastive annotation, the paper describes a common core scheme with language-specific extensions and illustrates this approach with English and Spanish thematic-field annotation in CONTRANOT. The paper discusses reconciliation and adjudication of annotation disagreements, cautioning that reconciliation can raise agreement scores while risking overtraining or drift and recommending it mainly for initial training. The paper emphasizes ownership and distribution licensing when maintaining annotated corpora and describes distributing annotation layers separately when the underlying corpus cannot be distributed directly.

Evidence: [Eduard Hovy and Julia Lavid; International Journal of Translation 22(1), Jan–Jun 2010: Towards a ‘Science’ of Corpus Annotation: A New Methodological Challenge for Corpus Linguistics (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.hovy-lavid.paper.annotation-interface.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.hovy-lavid.paper.annotation-reliability.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.hovy-lavid.paper.codebook-and-annotator-training.v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.hovy-lavid.paper.cross-language-annotation.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.hovy-lavid.paper.disagreement-and-adjudication.v2) [\[6\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.hovy-lavid.paper.distribution-and-maintenance.v1)

Source-backed finding

Study construction and protocol — Towards a Science of Corpus Annotation. The 2010 paper describes the QDAP annotation center at the University of Pittsburgh as performing annotation for hire for NLP and Political Science clients. The paper proposes an iterative annotation pipeline that selects representative text, instantiates a theory in a codebook, pilots annotation and agreement checks, scales annotation with intermediate checks, and trains and evaluates automation on held-out annotated material. The paper distinguishes corpus representativeness from category balance and describes a tradeoff between preserving natural category frequencies and obtaining enough rare-category examples for learning or theoretical analysis.

Evidence: [Eduard Hovy and Julia Lavid; International Journal of Translation 22(1), Jan–Jun 2010: Towards a ‘Science’ of Corpus Annotation: A New Methodological Challenge for Corpus Linguistics (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.next8.hovy-lavid.paper.historical-annotation-service.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.hovy-lavid.paper.iterative-annotation-pipeline.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.hovy-lavid.paper.representativeness-and-balance.v1)

Research gap

Study result scope — Towards a Science of Corpus Annotation. This entry synthesizes the 2010 paper’s methodological proposals and cautions. Its illustrative agreement gate is not an experimental validation of a universal threshold, and no new controlled performance result is manufactured for this atlas.

Evidence: [Eduard Hovy and Julia Lavid; International Journal of Translation 22(1), Jan–Jun 2010: Towards a ‘Science’ of Corpus Annotation: A New Methodological Challenge for Corpus Linguistics (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.hovy-lavid.paper.annotation-interface.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.hovy-lavid.paper.annotation-reliability.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.hovy-lavid.paper.codebook-and-annotator-training.v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.hovy-lavid.paper.cross-language-annotation.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.hovy-lavid.paper.disagreement-and-adjudication.v2) [\[6\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.hovy-lavid.paper.distribution-and-maintenance.v1) [\[7\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.next8.hovy-lavid.paper.historical-annotation-service.v1) [\[8\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.hovy-lavid.paper.iterative-annotation-pipeline.v1) [\[9\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.hovy-lavid.paper.representativeness-and-balance.v1)

Source-backed finding

Study limitations — Towards a Science of Corpus Annotation. This 2010 methodological paper proposes procedures and illustrates tradeoffs; it does not supply a current controlled estimate of the best interface or agreement threshold. Its Figure 1 90% gate is illustrative, and later discussion says acceptable agreement depends on use and can be lower for complex tasks. Historical QDAP annotation-for-hire is not evidence of a current qualifying supplier.

Evidence: [Eduard Hovy and Julia Lavid; International Journal of Translation 22(1), Jan–Jun 2010: Towards a ‘Science’ of Corpus Annotation: A New Methodological Challenge for Corpus Linguistics (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.hovy-lavid.paper.annotation-interface.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.hovy-lavid.paper.annotation-reliability.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.hovy-lavid.paper.codebook-and-annotator-training.v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.hovy-lavid.paper.cross-language-annotation.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.hovy-lavid.paper.disagreement-and-adjudication.v2) [\[6\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.hovy-lavid.paper.distribution-and-maintenance.v1) [\[7\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.next8.hovy-lavid.paper.historical-annotation-service.v1) [\[8\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.hovy-lavid.paper.iterative-annotation-pipeline.v1) [\[9\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.hovy-lavid.paper.representativeness-and-balance.v1)

Analysis

Study assessment and change conditions — Towards a Science of Corpus Annotation. The strongest connection to modern feedback work is that codebooks, interfaces, training and downstream use jointly define label quality. Agreement can rise through undocumented shared instructions or reconciliation without making the labels more reproducible. Confidence is high in using the paper to pose diligence questions and unmeasured for a universal numeric rule. A pilot should archive each guideline change and compare stability on fresh annotators. Controlled interface studies and downstream validation would change which recommendations merit mandatory acceptance criteria.

Evidence: [Eduard Hovy and Julia Lavid; International Journal of Translation 22(1), Jan–Jun 2010: Towards a ‘Science’ of Corpus Annotation: A New Methodological Challenge for Corpus Linguistics (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.hovy-lavid.paper.annotation-interface.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.hovy-lavid.paper.annotation-reliability.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.next8.hovy-lavid.paper.codebook-and-annotator-training.v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.hovy-lavid.paper.cross-language-annotation.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.hovy-lavid.paper.disagreement-and-adjudication.v2) [\[6\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.hovy-lavid.paper.distribution-and-maintenance.v1) [\[7\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.next8.hovy-lavid.paper.historical-annotation-service.v1) [\[8\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.hovy-lavid.paper.iterative-annotation-pipeline.v1) [\[9\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.hovy-lavid.paper.representativeness-and-balance.v1)

## [VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.ceur.vol2932.invited1)

Source-backed finding

Reviewed-work atlas — Aggregation, transcription and competition measurement: VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions. ROVER aligns submitted word sequences and votes at each token, allowing an output different from every worker submission; RASA and HRRASA instead choose one submitted transcription. The shared-task dataset was constructed from normalized English Wikipedia and BookCorpus sentences, synthesized as audio with Yandex SpeechKit and transcribed on Toloka by at least five different workers per recording. Table 1 lists 9,700 training recordings with 67,900 transcriptions and 4,502 test recordings with 31,514 transcriptions; the test set is split into 1,500 public and 3,002 private recordings. The competition scores mean per-recording word accuracy, AWAcc = mean(max(0, 1−WER(r))) × 100%, using JiWER for each recording; live competition scores use the public test subset and final standings use the private subset. The authors report releasing the raw texts, baseline methods and scoring program, and link the Toloka/VLDB2021_Crowd_Science_Challenge repository. The report identifies Toloka as the platform used to collect the shared-task transcriptions and thanks the Toloka team for providing the crowdsourcing budget.

Evidence: [Ustalov, Pavlichenko, Stelmakh and Kuznetsov; CEUR Workshop Proceedings: VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.vldb2021.paper.aggregation-baselines.v2) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.vldb2021.paper.data-construction.v2) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.vldb2021.paper.dataset-splits.v2) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.vldb2021.paper.evaluation-design.v3) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.vldb2021.paper.release-scope.v2) [\[6\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.next8.vldb2021.paper.toloka-role.v2)

Source-backed finding

Study result — VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions. The winning system fine-tuned a BART summarization model on the shared-task data, shuffled input transcriptions for augmentation and normalized British word forms to American forms; it achieved reported private-test AWAcc of 95.73%.

Evidence: [Ustalov, Pavlichenko, Stelmakh and Kuznetsov; CEUR Workshop Proceedings: VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions (checked 10 Nov 2026)](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.vldb2021.paper.winning-method.v3)

Source-backed finding

Study limitations — VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions. Table 1 separates 9,700 training and 4,502 test recordings; section 2 instead describes 99,414 transcriptions for 9,700 recordings. The mismatch is retained, not repaired by inventing a denominator. Audio is synthesized from normalized texts, so this is not natural recorded conversational speech. AWAcc averages clipped per-recording accuracy rather than computing one corpus WER. Public and private standings use different test subsets.

Evidence: [Ustalov, Pavlichenko, Stelmakh and Kuznetsov; CEUR Workshop Proceedings: VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.vldb2021.paper.aggregation-baselines.v2) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.vldb2021.paper.data-construction.v2) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.vldb2021.paper.dataset-splits.v2) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.vldb2021.paper.evaluation-design.v3) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.vldb2021.paper.release-scope.v2) [\[6\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.next8.vldb2021.paper.toloka-role.v2) [\[7\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.vldb2021.paper.winning-method.v3)

Analysis

Study assessment and change conditions — VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions. Choosing an existing transcription and constructing a token-voted transcription are different deliverables. The latter can recover useful fragments while creating an output no worker submitted. Confidence is high in that distinction and moderate in applying the shared-task lesson to similarly synthesized audio. A buyer should compare per-recording errors, rare words and cross-worker dependence, preserving the raw submissions. Natural-speech replications and independently checked reference normalization would change confidence in transfer.

Evidence: [Ustalov, Pavlichenko, Stelmakh and Kuznetsov; CEUR Workshop Proceedings: VLDB 2021 Crowd Science Challenge on Aggregating Crowdsourced Audio Transcriptions (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.vldb2021.paper.aggregation-baselines.v2) [\[2\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.vldb2021.paper.data-construction.v2) [\[3\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.vldb2021.paper.dataset-splits.v2) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.vldb2021.paper.evaluation-design.v3) [\[5\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.vldb2021.paper.release-scope.v2) [\[6\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.next8.vldb2021.paper.toloka-role.v2) [\[7\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.vldb2021.paper.winning-method.v3)

## [WSDM Cup 2023 Challenge on Visual Question Answering](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#paper.ceur.vol3357.invited1)

Source-backed finding

Reviewed-work atlas — Visual grounding and crowd collection: WSDM Cup 2023 Challenge on Visual Question Answering. The dataset contains 45,199 question-image instances: 38,990 training, 1,705 public-test and 4,504 private-test instances. The evaluation averages intersection over union between each predicted answer box and its ground-truth box; each item IoU is the boxes intersection area divided by their union area. Toloka workers selected images containing objects they found interesting, composed questions about those objects and then marked the answering objects with bounding boxes to exclude unanswerable questions. The CodaLab competition froze its dataset before the challenge, used public-test prediction submissions during evaluation and then required container-image solutions for organizer execution on the private test set to determine winners. The authors report releasing the complete dataset and ground truth after the competition under the same CC BY license as the selected COCO image subset, with Zenodo, Hugging Face, Kaggle and GitHub release links. The Toloka Visual Question Answering Challenge takes an image and an English question and asks for a bounding box around the object answering that question.

Evidence: [Ustalov, Pavlichenko, Likhobaba and Smirnova; CEUR Workshop Proceedings: WSDM Cup 2023 Challenge on Visual Question Answering (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.next8.wsdm2023.paper.dataset-splits-and-overlap.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.next8.wsdm2023.paper.evaluation-metric.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.wsdm2023.paper.human-collection.v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.wsdm2023.paper.organizer-reproduction.v2) [\[5\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.wsdm2023.paper.release-and-license.v2) [\[6\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.wsdm2023.paper.task-definition.v1)

Source-backed finding

Study result — WSDM Cup 2023 Challenge on Visual Question Answering. A separate Toloka annotation round measured non-expert human performance without providing ground truth; the report gives mean IoU of 0.87 ± 0.01 across the three dataset subsets. The winning system used a Uni-Perceiver backbone, ViT-Adapter localization and DINO prediction head with an auxiliary loss and test-time augmentation; Table 3 reports its private-test reproduction score as 76.347 on the displayed IoU ×100 scale. The starter baseline uses YOLOR to propose candidate rectangles, applies CLIP to compare the question with each bounded image region and selects the highest-similarity candidate.

Evidence: [Ustalov, Pavlichenko, Likhobaba and Smirnova; CEUR Workshop Proceedings: WSDM Cup 2023 Challenge on Visual Question Answering (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.wsdm2023.paper.human-baseline.v2) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.wsdm2023.paper.winning-system-and-comparison.v2) [\[3\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.wsdm2023.paper.zero-shot-baseline.v1)

Source-backed finding

Study limitations — WSDM Cup 2023 Challenge on Visual Question Answering. Question/image instances are not unique images or workers. About 20% of boxes overlap COCO rectangles and all such instances enter training; pretrained-COCO access was allowed. The non-expert baseline is a separate annotation round, and alpha uses 1−IoU as response distance. The dataset DOI is distinct from this CEUR paper identity. Release licensing is an author statement, without an independent per-image rights audit.

Evidence: [Ustalov, Pavlichenko, Likhobaba and Smirnova; CEUR Workshop Proceedings: WSDM Cup 2023 Challenge on Visual Question Answering (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.next8.wsdm2023.paper.dataset-splits-and-overlap.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.next8.wsdm2023.paper.evaluation-metric.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.wsdm2023.paper.human-baseline.v2) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.wsdm2023.paper.human-collection.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.wsdm2023.paper.organizer-reproduction.v2) [\[6\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.wsdm2023.paper.release-and-license.v2) [\[7\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.wsdm2023.paper.task-definition.v1) [\[8\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.wsdm2023.paper.winning-system-and-comparison.v2) [\[9\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.wsdm2023.paper.zero-shot-baseline.v1) [\[10\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.mandatory19.benchmark.hf.toloka.wsdmcup2023.crowd-construction) [\[11\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.mandatory19.benchmark.hf.toloka.wsdmcup2023.iou-protocol-and-baseline) [\[12\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.mandatory19.benchmark.hf.toloka.wsdmcup2023.overlap-and-mirror-identity) [\[13\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.mandatory19.benchmark.hf.toloka.wsdmcup2023.release-license-scope) [\[14\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.mandatory19.benchmark.hf.toloka.wsdmcup2023.split-and-instance-units)

Analysis

Study assessment and change conditions — WSDM Cup 2023 Challenge on Visual Question Answering. The operational lesson is to specify spatial ground truth and its disagreement geometry. A box-overlap metric measures localization, not whether a free-form answer is useful, and the separate crowd round cannot be treated as task-author self-agreement. Confidence is high in these distinctions and moderate in the collection protocol as a design reference. A buyer should inspect ambiguous object boundaries, unanswerable questions and image reuse across splits. New-image heldouts with independent annotators and container replay would change external-validity confidence.

Evidence: [Ustalov, Pavlichenko, Likhobaba and Smirnova; CEUR Workshop Proceedings: WSDM Cup 2023 Challenge on Visual Question Answering (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.next8.wsdm2023.paper.dataset-splits-and-overlap.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.next8.wsdm2023.paper.evaluation-metric.v1) [\[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.wsdm2023.paper.human-baseline.v2) [\[4\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.wsdm2023.paper.human-collection.v1) [\[5\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.next8.wsdm2023.paper.organizer-reproduction.v2) [\[6\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.wsdm2023.paper.release-and-license.v2) [\[7\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.wsdm2023.paper.task-definition.v1) [\[8\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.wsdm2023.paper.winning-system-and-comparison.v2) [\[9\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.wsdm2023.paper.zero-shot-baseline.v1) [\[10\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.mandatory19.benchmark.hf.toloka.wsdmcup2023.crowd-construction) [\[11\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.mandatory19.benchmark.hf.toloka.wsdmcup2023.iou-protocol-and-baseline) [\[12\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.mandatory19.benchmark.hf.toloka.wsdmcup2023.overlap-and-mirror-identity) [\[13\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.mandatory19.benchmark.hf.toloka.wsdmcup2023.release-license-scope) [\[14\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.mandatory19.benchmark.hf.toloka.wsdmcup2023.split-and-instance-units)

## [Cross-study synthesis, part 2](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-cross-study-synthesis-part-2)

Analysis

Cross-study synthesis — output completion, statistical recovery and rubric quality are different targets. GeneBench-Pro requires every prespecified output field and does not grade its reasoning text; HealthBench aggregates signed criterion weights; APEX-v1 reports median criterion completion; ProgramBench requires all behavioral tests and no cheating flag. A shared percentage sign is not a shared unit. Confidence is high in these distinctions and unmeasured for a universal best metric. A buyer should choose the actual accepted deliverable, identify decisive failures and retain the diagnostic vector behind the aggregate. Matched evaluations with independently accepted outputs would change the relative usefulness of each score.

Evidence: [bioRxiv: GeneBench-Pro: Evaluating Multistage Statistical Reasoning in Genomics, Quantitative Biology, and… (30 Jun 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-assertion.genebench.pro.ai-human-oversight.20261112) [\[2\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-assertion.genebench.pro.attempts-and-errors.20261112) [\[3\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-assertion.genebench.pro.author-contributions.20261112) [\[4\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-assertion.genebench.pro.binary-grading.20261112) [\[5\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-assertion.genebench.pro.claude-max-result.20261112) [\[6\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-assertion.genebench.pro.evaluation-scope.20261112) [\[7\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-assertion.genebench.pro.metric-and-uncertainty.20261112) [\[8\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-assertion.genebench.pro.notice-act-interpretation.20261112) [\[9\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-assertion.genebench.pro.offline-environment.20261112) [\[10\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-assertion.genebench.pro.preprint-rights.20261112) [\[11\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-assertion.genebench.pro.reasoning-wording-discrepancy.20261112) [\[12\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-assertion.genebench.pro.sol-max-result.20261112) [\[13\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-assertion.genebench.pro.sol-pro-result.20261112) [\[14\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-assertion.genebench.pro.wall-clock-condition.20261112) · [HealthBench authors / OpenAI: HealthBench primary manuscript v1 (checked 11 Nov 2026) \[15\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.healthbench.paper.compensated-physician-cohort) [\[16\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.healthbench.paper.conversation-construction) [\[17\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.healthbench.paper.documents-family) [\[18\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal18.healthbench.paper.grader-validation-scope) [\[19\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.normal18.healthbench.paper.rubric-score-definition) [\[20\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.healthbench.paper.workflow-outcome-limits) · [Mercor: The AI Productivity Index (APEX) (checked 11 Nov 2026) \[21\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.apex.paper.criterion-majority-judge.v3) [\[22\]](https://sciencetostartup.com/research/data/assertions/6/#assertion-candidate.next8.apex.paper.cross-benchmark-comparability.v3) [\[23\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.next8.apex.paper.document-input-and-access.v3) [\[24\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.next8.apex.paper.economic-value-interpretation.v3) [\[25\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.next8.apex.paper.human-judge-validation-scope.v3) [\[26\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.next8.apex.paper.judge-repeatability-scope.v3) [\[27\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.next8.apex.paper.original-model-results.v3) [\[28\]](https://sciencetostartup.com/research/data/assertions/7/#assertion-candidate.next8.apex.paper.rubric-error-and-retrieval-limits.v3) [\[29\]](https://sciencetostartup.com/research/data/assertions/0/#assertion-candidate.next8.apex.paper.thinking-comparison-limit.v3) [\[30\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.next8.apex.paper.three-run-median.v3) · [ProgramBench authors / Meta: ProgramBench immutable usage guide (checked 11 Nov 2026) \[31\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.programbench.available-evaluation-release) · [ProgramBench authors / Meta: ProgramBench primary manuscript v1 (checked 11 Nov 2026) and 1 more source \[32\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.normal18.programbench.difficulty-version-conflict.precision-v2) [\[33\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.normal18.programbench.inference-isolation) [\[34\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.normal18.programbench.metric-meaning-and-limits) [\[35\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal18.programbench.task-unit-and-tests) · [ProgramBench authors / Meta: ProgramBench immutable Generated Tests dataset card (checked 11 Nov 2026) and 1 more source \[36\]](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.normal18.programbench.test-release-and-rights)

## [Inspected-code and documentation supplement](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-inspected-code-and-documentation-supplement)

Source-backed finding

Inspected-code and documentation supplement — MMLU and SWE-bench. At MMLU creator commit 4450500f923c49f1fb1dd3d99108a0bd9717b660, evaluate.py requests five demonstrations by default, reduces their count under context cropping, selects the highest A–D token log probability and reports sample-weighted aggregate accuracy. This code inspection did not execute the benchmark or establish byte-level identity with the separately pinned HF release. SWE-bench collection documentation at commit 02e7a74ffd0b707aab73d203fe87bdc7c76afc8e describes PR/issue scraping, gold patch/test requirements, installation setup and execution-based validation; it does not independently prove that every original instance followed every step. Original proposal-stage notes remain historical; the current approved records and exact receipts control admission.

Evidence: [Creator-maintained repository: MMLU creator repository evaluate.py (checked 9 Nov 2026)](https://sciencetostartup.com/research/data/assertions/0/#assertion-next.claim.mmlu.evaluation) · [Creator-maintained repository: SWE-bench collection procedure README (checked 9 Nov 2026) and 1 more source](https://sciencetostartup.com/research/data/assertions/4/#assertion-next.claim.swebench.collection)

## [Reasoning-data provenance has at least three separate accounting units](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-reasoning-data-provenance-has-at-least-three-separate-accounting-units)

Analysis

Reasoning-data provenance has at least three separate accounting units: the original question, the generated solution trace and the verification decision. AM distinguishes reused material from its own DeepSeek-R1 responses; s1K-1.1 retains the same questions while changing traces; Light-R1 describes curriculum selection followed by generated correct/incorrect pairs. The implication is to preserve prompt-source, response-source and verification lineage separately. A new teacher response does not establish a new independent question, a human preference or a proved-correct solution. Confidence is high in these documented distinctions and unmeasured in their comparative training benefit. Item-level lineage and matched independent verification would change the uncertainty about actual coverage.

Evidence: [a-m-team: AM-DeepSeek-R1-Distilled-1.4M (checked 11 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.distill5.am.mixed-response-origins.v1) [\[2\]](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.distill5.am.partial-verification-conflict.v1) · [simplescaling: s1K-1.1 (checked 11 Nov 2026) \[3\]](https://sciencetostartup.com/research/data/assertions/1/#assertion-candidate.distill5.s1k.model-trace-origins-and-generator-credit.v1) [\[4\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.distill5.s1k.same-questions-new-traces.v1) · [qihoo360: Light-R1-SFTData (checked 11 Nov 2026) \[5\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.distill5.light.dpo-and-merge-workflow.v1) [\[6\]](https://sciencetostartup.com/research/data/assertions/9/#assertion-candidate.distill5.light.math-lineage-and-two-stage-curriculum.v1)

## [A benchmark judge’s information boundary is part of the measured system](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-a-benchmark-judge-s-information-boundary-is-part-of-the-measured-system)

Analysis

A benchmark judge’s information boundary is part of the measured system. Chartography’s final-answer judge does not receive the chart; GDP.pdf’s criterion judge receives neither PDF nor reference answer; Harvey LAB scopes its calls to declared output files. Those observations support an audit question before interpreting scores: can the judge actually observe each fact needed for the criterion, and where is the required evidence encoded? They do not demonstrate that these judges are inaccurate. Confidence is high in treating context visibility as a protocol condition; judge error remains unmeasured here. A blinded expert study with missing-evidence, contradictory-evidence and valid alternative-output cases could validate or revise the proposed acceptance design.

Evidence: [arXiv: Chartography: A Benchmark for Professional Chart Understanding (checked 10 Nov 2026) and 1 more source](https://sciencetostartup.com/research/data/assertions/e/#assertion-candidate.add17.chartography.grading.v2) · [arXiv: GDP.pdf: Benchmarking Grounded Multimodal Reasoning over Professional PDF Documents (checked 10 Nov 2026) and 1 more source](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.add17.gdp-pdf.evaluation.v2) · [harvey-labs docs/eval-strategies.md (checked 12 Nov 2026)](https://sciencetostartup.com/research/data/assertions/c/#assertion-candidate.third11.harvey-lab.criteria.v3)

## [Strict task completion, partial-credit quality and repeated-attempt…](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-strict-task-completion-partial-credit-quality-and-repeated-attempt)

Analysis

Strict task completion, partial-credit quality and repeated-attempt reliability answer different questions even within one release. ComplexConstraints separates all-criteria success from mean criterion satisfaction; Harvey LAB’s two-judge average permits a half score while its strict all_pass requires both judges; APEX-SWE separates pass@1 and pass@3 and keeps supplementary rubric scores outside its leaderboard. This supports reporting a small metric vector rather than converting every percentage to a common success rate. Confidence is high in the mathematical distinction and unknown in any cross-benchmark performance ordering. A common task population with a frozen rubric, judge context, repeat policy and failure denominator would be necessary for a narrower comparison.

Evidence: [Surge AI: complex-constraints README (checked 12 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.add17.complexconstraints.evaluation.v2) · [harvey-labs docs/eval-strategies.md (checked 12 Nov 2026) \[2\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.third11.harvey-lab.dual-scoring.v2) · [arXiv: APEX-SWE (checked 10 Nov 2026) \[3\]](https://sciencetostartup.com/research/data/assertions/2/#assertion-candidate.third11.apex-swe.quality-rubrics.v2) [\[4\]](https://sciencetostartup.com/research/data/assertions/d/#assertion-candidate.third11.apex-swe.verification.v2)

## [Environment packaging and completed validation are separate observations](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-environment-packaging-and-completed-validation-are-separate-observations)

Analysis

Environment packaging and completed validation are separate observations. Multi-SWE-bench documents test-transition filtering and a manual review stage; the initial Multi-SWE-RL construction omits that manual stage. Terminal-Bench documents oracle/dummy controls and exploit review while retaining residual flaws; PostTrain Arena explicitly distinguishes static source acceptance from planned dynamic checks that runs do not yet await. The analytical implication is to request evidence for each gate rather than inherit confidence from a Dockerfile or a shared construction pipeline. Confidence is high in the documented stage boundaries and unmeasured for actual task failure rates. Independent replay of the oracle, no-op controls, alternate valid solutions and exploit cases would change the buyer’s operational confidence.

Evidence: [ByteDance Seed / Multi-SWE-bench authors: arXiv paper 2504.02605v1 (checked 12 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/4/#assertion-candidate.normal12.multi-swe-bench.dual-review.v3) [\[2\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal12.multi-swe-bench.test-filter.v2) [\[3\]](https://sciencetostartup.com/research/data/assertions/8/#assertion-candidate.normal12.multi-swe-rl.verification-boundary.v2) · [Terminal-Bench authors: Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces (checked 10 Nov 2026) \[4\]](https://sciencetostartup.com/research/data/assertions/5/#assertion-candidate.normal12.terminal-bench.verification.v4) · [BenchFlow / PostTrain Arena organizers: PostTrain Arena specification (checked 11 Nov 2026) \[5\]](https://sciencetostartup.com/research/data/assertions/a/#assertion-candidate.add17.posttrain.quality-gates.v2)

## [Difficulty selection changes what an absolute score represents](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/technical-landscape/#section-difficulty-selection-changes-what-an-absolute-score-represents)

Analysis

Difficulty selection changes what an absolute score represents. BrowseComp screens for difficult retrieval; AdvancedIF retains final-turn instruction failures against a supplied model; GDP.pdf requires meaningful failures by frontier models; µ-MATH intentionally selects text-only problems for judging difficulty rather than representing all U-MATH tasks. These observations support treating each as a stress distribution with an explicit selection rule. They do not yield the frequency of failure in an ordinary buyer workload or the share of a profession that can be automated. Confidence is high in that sampling limit. A prospectively sampled buyer workload, including routine and difficult cases, could establish an appropriately scoped external rate.

Evidence: [OpenAI / BrowseComp authors: BrowseComp: A Simple Yet Challenging Benchmark for Browsing Agents (checked 10 Nov 2026) \[1\]](https://sciencetostartup.com/research/data/assertions/3/#assertion-candidate.normal12.browsecomp.human-construction.v2) [\[2\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.normal12.browsecomp.scope-and-contamination.v2) · [arXiv: AdvancedIF: Rubric-Based Benchmarking and Reinforcement Learning for Advancing LLM Instruction… (checked 10 Nov 2026) \[3\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.third11.advancedif.prompt-collection.v2) · [arXiv: GDP.pdf: Benchmarking Grounded Multimodal Reasoning over Professional PDF Documents (checked 10 Nov 2026) \[4\]](https://sciencetostartup.com/research/data/assertions/f/#assertion-candidate.add17.gdp-pdf.curation.v2) · [U-MATH authors: U-MATH: A University-Level Benchmark for Evaluating Mathematical Skills in LLMs (checked 10 Nov 2026) \[5\]](https://sciencetostartup.com/research/data/assertions/b/#assertion-candidate.normal12.mu-math.sampling-limit.v3)

[← Previous: 3. Market definition, structure and provider categories](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/market-structure/)[All twelve chapters](https://sciencetostartup.com/research/state-of-ai-data-labs/#contents)[Next: 5. Provider dossiers: offerings, delivery, differentiation and limits →](https://sciencetostartup.com/research/state-of-ai-data-labs/chapters/provider-dossiers/)

## Cite this work

Musa Ozdem. State of AI Data Labs and Human Feedback. research-2026-11-12.1. 15 Nov 2026.

[Citation formats & reuse →](https://sciencetostartup.com/research/data/#citation)
