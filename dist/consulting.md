---
title: "AI Evaluation & Technical Consulting"
description: "Musa Ozdem evaluates coding agents, models, and business workflows. See a runnable evaluation and scope a pilot with ScienceToStartup."
canonical: "https://sciencetostartup.com/consulting/"
url: "https://sciencetostartup.com/consulting/"
last-updated: "2026-12-05"
---

# AI Evaluation & Technical Consulting

Before you ship a model or give an agent more responsibility, give it the work it will have to do. I build the tests and check the grading. Your team sees which cases failed and why.

[Discuss a project](https://sciencetostartup.com/consulting/#project-inquiries) [See the evaluation sample](https://sciencetostartup.com/consulting/#work-sample)

## What I can help you test

### Coding agents and technical assistants

Run the same tasks in Codex, Claude Code, or an assistant your team is building. I write reference solutions and test the grader against valid alternatives and plausible mistakes. You get the failed cases, the evidence behind each decision, and tests your engineers can rerun after a fix.

### Models and business workflows

Compare a new model with the current one on a held-out set. For spreadsheet and reporting work, I reconcile the outputs with the source records. For a workflow that spans several tools, I check what survives a retry and what goes wrong at the handoff.

### Training data and human feedback

I solve benchmark questions independently and check the evidence for the expected answers. I flag items with more than one defensible answer. For reinforcement learning from human feedback (RLHF), I build preference rubrics and use a small batch to find where reviewers interpret them differently.

### Expert demonstrations and supplier selection

For training agents on longer jobs, I design expert demonstrations that carry a finished file into the next task and record the decisions that affect the result. If you are choosing a data supplier, I compare what vendors offer and give you questions and acceptance checks to use in a pilot.

## When an invoice looks ready to pay

In this synthetic evaluation, an agent checks an invoice and hands its decision to accounts payable. The invoice billed for 10 cables and 10 sensors. The receiving log showed eight cables and 12 sensors. The invoice-wide check cleared $100 because the total quantity matched.

The line-level implementation checks quantities and prices by item. The verifier compares each decision with a reference answer and checks the cited records. It also catches a duplicate handoff after a retry.

| Check | Invoice totals | Line-level evidence |
| --- | --- | --- |
| Format only | 13/13 | 13/13 |
| Full acceptance | 6/13 | 13/13 |
| Incorrect approvals | 5/7 | 0/7 |

Seven of the 13 scored cases should have gone to review. Two additional cases had source failures and were excluded before scoring.

[Read the sample report (PDF)](https://sciencetostartup.com/consulting/invoice-agent-evaluation-report.pdf) [Download the runnable demo (ZIP)](https://sciencetostartup.com/consulting/invoice-agent-evaluation-source.zip)

## Musa Ozdem

At Snorkel AI, I built and reviewed coding tasks with reference solutions and automated grading. At Mercor, I audited benchmark questions, compared assistants on the same troubleshooting scenarios, and checked agent-produced business analyses against source records.

My earlier work includes warehouse systems at Amazon and predictive maintenance at Boeing. At Carnival, I led AI engineering and evaluated automation pilots against the baseline workflow.

ScienceToStartup LLC · Washington formation filing under review

[Capability statement (PDF)](https://sciencetostartup.com/consulting/capability-statement.pdf) [Founder portfolio](https://musaeminozdem.com/)

## Scope a pilot

Start with one decision your team needs to make. We agree on the examples, scoring rules, and what would cause you to hold a release or revise a training task. You get the results, the cases behind the scores, and a checklist for the next run.

[Download editable proposal and vendor templates (ZIP)](https://sciencetostartup.com/consulting/consulting-proposal-and-vendor-templates.zip)

The download includes a fixed-fee statement of work, a one-page qualifications sheet, and an onboarding form. Adapt the scope and acceptance criteria to your buyer. The onboarding form records how the parties will share project data.

 [Research on AI data suppliers](https://sciencetostartup.com/research/state-of-ai-data-labs/)

## Project inquiries

Tell me what your team is trying to decide and which workflow you want to test. A short description is enough for the first conversation.

Email [musa@sciencetostartup.com](mailto:musa@sciencetostartup.com?subject=ScienceToStartup%20project%20inquiry).
