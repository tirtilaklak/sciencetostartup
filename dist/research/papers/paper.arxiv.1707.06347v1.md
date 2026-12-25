---
title: "Proximal Policy Optimization Algorithms (arXiv 1707.06347v1)"
description: "Proximal Policy Optimization Algorithms (arXiv 1707.06347v1): On 49 Atari games with metrics averaged over three trials, PPO wins 30 games by average…"
canonical: "https://sciencetostartup.com/research/papers/paper.arxiv.1707.06347v1/"
url: "https://sciencetostartup.com/research/papers/paper.arxiv.1707.06347v1/"
last-updated: "2026-11-10"
---

# Proximal Policy Optimization Algorithms (arXiv 1707.06347v1)

Approved evidence



paper.arxiv.1707.06347v1

Prepared 15 Nov 2026  Evidence snapshot 12 Nov 2026  Report research-2026-11-12.1  Evidence research-2026-11-11.candidate.1

## Evidence & scope

Pinned paper methods, results, limitations and essential appendix passages received separate source-content AI reviews. This is bounded substantive review, not cover-to-cover reading, proof certification, experiment reproduction or a raw-data audit. Exact per-role page scopes remain in the review provenance.

**Review depth**

full source

**Disposition**

included

**arxiv_version**

[1707.06347v1](https://arxiv.org/abs/1707.06347v1)

## Approved findings

Approved evidence · As of 10 Nov 2026

[Proximal Policy Optimization Algorithms (arXiv 1707.06347v1)](https://sciencetostartup.com/research/papers/paper.arxiv.1707.06347v1/) · evaluates on: On 49 Atari games with metrics averaged over three trials, PPO wins 30 games by average reward across training and 19 by average reward over the final 100 episodes; ACER wins 18 and 28 respectively.

Permanent record ID: [cohort2.claim.ppo.atari-metric](https://sciencetostartup.com/research/data/assertions/5/#assertion-cohort2.claim.ppo.atari-metric)

- Game-win counts depend on the specified metric and compared A2C/ACER implementations.
- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific paper report; no experiment or dataset record inspection was reproduced by this author.

Source records

- [Proximal Policy Optimization Algorithms](https://sciencetostartup.com/research/data/sources/c/#source-cohort2.source.ppo.atari-metric) Locator: Physical PDF p8; 6.4; Table 2; excerpt at physical p8, pdftotext-layout line 12 (1-based).

  > 49 games

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  252814bd-ad13-49ab-92d2-a5ce7eb7a170
- Author: pass · 9 Nov 2026
  sts-paper-cohort2-author-revision002-faa01c3b-48ab-4404-b988-087d7efec0ad
- Source verifier: pass · 9 Nov 2026
  sts-paper-cohort2-source-verifier-revision002-7980168c-29ea-4faa-a251-93374ad75153

Approved evidence · As of 10 Nov 2026

[Proximal Policy Optimization Algorithms (arXiv 1707.06347v1)](https://sciencetostartup.com/research/papers/paper.arxiv.1707.06347v1/) · paper method: PPO proposes a surrogate that takes the minimum of an unclipped probability-ratio advantage term and its clipped counterpart, removing incentive for some excessively large policy updates.

Permanent record ID: [cohort2.claim.ppo.clipped-surrogate](https://sciencetostartup.com/research/data/assertions/0/#assertion-cohort2.claim.ppo.clipped-surrogate)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific paper report; no experiment or dataset record inspection was reproduced by this author.

Source records

- [Proximal Policy Optimization Algorithms](https://sciencetostartup.com/research/data/sources/0/#source-cohort2.source.ppo.clipped-surrogate) Locator: Physical PDF p3; 3; Equation 7; excerpt at physical p3, pdftotext-layout line 1 (1-based).

  > Clipped Surrogate Objective

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  252814bd-ad13-49ab-92d2-a5ce7eb7a170
- Author: pass · 9 Nov 2026
  sts-paper-cohort2-author-revision002-faa01c3b-48ab-4404-b988-087d7efec0ad
- Source verifier: pass · 9 Nov 2026
  sts-paper-cohort2-source-verifier-revision002-7980168c-29ea-4faa-a251-93374ad75153

Approved evidence · As of 10 Nov 2026

[Proximal Policy Optimization Algorithms (arXiv 1707.06347v1)](https://sciencetostartup.com/research/papers/paper.arxiv.1707.06347v1/) · evaluates on: The continuous-control surrogate comparison uses seven Gym MuJoCo -v1 tasks, one million timesteps per run, three random seeds per task, and a normalized aggregate over 21 runs.

Permanent record ID: [cohort2.claim.ppo.continuous-population](https://sciencetostartup.com/research/data/assertions/4/#assertion-cohort2.claim.ppo.continuous-population)

- This describes the historical paper setup, not current Gymnasium benchmarks.
- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific paper report; no experiment or dataset record inspection was reproduced by this author.

Source records

- [Proximal Policy Optimization Algorithms](https://sciencetostartup.com/research/data/sources/5/#source-cohort2.source.ppo.continuous-population) Locator: Physical PDF p6; 6.1; Table 1 and footnote 2; excerpt at physical p6, pdftotext-layout line 14 (1-based).

  > all 7 environments

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  252814bd-ad13-49ab-92d2-a5ce7eb7a170
- Author: pass · 9 Nov 2026
  sts-paper-cohort2-author-revision002-faa01c3b-48ab-4404-b988-087d7efec0ad
- Source verifier: pass · 9 Nov 2026
  sts-paper-cohort2-source-verifier-revision002-7980168c-29ea-4faa-a251-93374ad75153

Approved evidence · As of 10 Nov 2026

[Proximal Policy Optimization Algorithms (arXiv 1707.06347v1)](https://sciencetostartup.com/research/papers/paper.arxiv.1707.06347v1/) · paper method: The actor-critic PPO algorithm collects rollout data from parallel actors, computes advantage estimates, then optimizes a surrogate on those samples for multiple minibatch epochs.

Permanent record ID: [cohort2.claim.ppo.minibatch-reuse](https://sciencetostartup.com/research/data/assertions/c/#assertion-cohort2.claim.ppo.minibatch-reuse)

- This assertion originated as an author proposal; separate review receipts determine its current status.
- Version-specific paper report; no experiment or dataset record inspection was reproduced by this author.

Source records

- [Proximal Policy Optimization Algorithms](https://sciencetostartup.com/research/data/sources/a/#source-cohort2.source.ppo.minibatch-reuse) Locator: Physical PDF p5; 5; Algorithm 1; excerpt at physical p5, pdftotext-layout line 29 (1-based).

  > K epochs

**AI review receipts**

- Adversarial: pass · 9 Nov 2026
  252814bd-ad13-49ab-92d2-a5ce7eb7a170
- Author: pass · 9 Nov 2026
  sts-paper-cohort2-author-revision002-faa01c3b-48ab-4404-b988-087d7efec0ad
- Source verifier: pass · 9 Nov 2026
  sts-paper-cohort2-source-verifier-revision002-7980168c-29ea-4faa-a251-93374ad75153

Approved evidence · As of 10 Nov 2026

[Proximal Policy Optimization Algorithms (arXiv 1707.06347v1)](https://sciencetostartup.com/research/papers/paper.arxiv.1707.06347v1/) version of [Proximal Policy Optimization Algorithms](https://sciencetostartup.com/research/papers/paper.arxiv.1707.06347/).

Permanent record ID: [identity.claim.paper.arxiv.1707.06347](https://sciencetostartup.com/research/data/assertions/c/#assertion-identity.claim.paper.arxiv.1707.06347)

- Identity is limited to the inspected paper manifestation and its existing logical work. This relationship establishes no new methods, results, experiment, affiliation, supplier contribution or corpus finding.

Source records

- [Proximal Policy Optimization Algorithms](https://sciencetostartup.com/research/data/sources/d/#source-identity.source.paper.arxiv.1707.06347) Locator: Physical PDF p1; pdftotext -layout identity/title context lines \[\[1, 4\], \[8, 11\]\]; excerpt anchor p1 line 9. Raw PDF SHA-256 c4f1b8b8b2e2a976c2cae67c05a347dac44ae6e63eebed9a66bfb0241bd45c93.

  > arXiv:1707.06347v1 \[cs.LG\] 20 Jul 2017

**AI review receipts**

- Adversarial: pass · 10 Nov 2026
  identity-bridge-adversarial:ec3ca38d-15e7-45f2-bacc-7d375ce768e4
- Author: pass · 10 Nov 2026
  identity-bridge-author:b456cf01-2c93-4cdb-91ba-686b83c0e318
- Source verifier: pass · 10 Nov 2026
  identity-bridge-verification:bfea61ab-13a6-461b-a6c9-27bf3075e0ab

## Connected evidence

- [Proximal Policy Optimization Algorithms](https://sciencetostartup.com/research/data/sources/c/#source-cohort2.source.ppo.atari-metric)
- [Proximal Policy Optimization Algorithms](https://sciencetostartup.com/research/data/sources/0/#source-cohort2.source.ppo.clipped-surrogate)
- [Proximal Policy Optimization Algorithms](https://sciencetostartup.com/research/data/sources/5/#source-cohort2.source.ppo.continuous-population)
- [Proximal Policy Optimization Algorithms](https://sciencetostartup.com/research/data/sources/a/#source-cohort2.source.ppo.minibatch-reuse)
- [Proximal Policy Optimization Algorithms](https://sciencetostartup.com/research/data/sources/d/#source-identity.source.paper.arxiv.1707.06347)

**Request a correction**

[Continue to private email](https://sciencetostartup.com/method/?correction=paper.arxiv.1707.06347v1&edition=research-2026-11-12.1&record=%2Fresearch%2Fpapers%2Fpaper.arxiv.1707.06347v1%2F&title=Proximal%20Policy%20Optimization%20Algorithms%20%28arXiv%201707.06347v1%29#corrections)

Copy the draft below before continuing to email.

**Copy the email draft**

SubjectMessage

[Start a public GitHub correction](https://github.com/tirtilaklak/sciencetostartup/issues/new?template=correction.yml&target=research-2026-11-12.1%20%C2%B7%20paper.arxiv.1707.06347v1%20%C2%B7%20https%3A%2F%2Fsciencetostartup.com%2Fresearch%2Fpapers%2Fpaper.arxiv.1707.06347v1%2F%20%C2%B7%20Proximal%20Policy%20Optimization%20Algorithms%20%28arXiv%201707.06347v1%29) · GitHub requires sign-in.

## Read this record carefully

Approval applies to a specific assertion and its qualifications. It does not imply provider endorsement, commercial quality, or a contribution to another artifact.

### Recorded taxonomy

Candidate taxonomy remains provisional.

**Modality**

text

**Workflow**

research
