---
title: "Reading ScienceToStartup"
description: "How to find supplier evidence, check published pay and cite a research edition."
canonical: "https://sciencetostartup.com/agents.md"
---

# Reading ScienceToStartup

## When to use this

Use this guide to compare AI data suppliers, check the terms of paid training work or trace a research finding to its source. The pages and downloads below are public. You can read them with an ordinary HTTPS GET.

For a paper, dataset or company page, remove the final slash from the page URL and append `.md`. For example, [the Scale AI profile in Markdown](https://sciencetostartup.com/company/scale_ai.md) carries the same dated source links as its HTML page. To read the homepage, request [index.md](https://sciencetostartup.com/index.md).

## Search the guide

On the [homepage](https://sciencetostartup.com/), browsers that support WebMCP offer three read-only tools.

- Use `search_guide` with `{"query":"Snorkel AI"}` to find up to seven matching pages.
- Use `browse_guide` with `{"url":"/research/","offset":0}` to list a section’s published pages.
- Use `read_guide_page` with `{"url":"/research/papers/paper.arxiv.2212.10560/","offset":0}` to read the paper record and its sources. A URL with a fragment reads the containing page.

For another batch of children or the next part of a long document, pass the returned `nextOffset` as `offset` with the same URL. Stop when `nextOffset` is null. If the browser doesn’t offer these tools, use Browse on the homepage or follow the [public reading index](https://sciencetostartup.com/llms.txt).

## Check a company claim

Find the supplier in the [company directory](https://sciencetostartup.com/companies/) and follow the claim’s source link. When quoting revenue, keep the reporting period and say whether the figure covers the whole company or one business. Attribute estimates and company-reported figures to their source. The [methods page](https://sciencetostartup.com/method/#method-notes) explains the evidence labels.

## Look up paid work

Start with the [paid work listings](https://sciencetostartup.com/work/). For a data file, use the [work records (JSON)](https://sciencetostartup.com/work-routes.json). Read the pay unit and any conditions attached to a rate. A program-wide range may cover several roles. Follow the employer’s link to check whether the role is open and who can apply.

## Cite a finding

Use the [research index](https://sciencetostartup.com/research/llms.txt) to find the report and its data. Follow the finding’s source ID to the original evidence. Include the edition you used and check the [corrections record](https://sciencetostartup.com/research/corrections/) for later changes.

## Find a dated update

The [Daily scan index (JSON)](https://sciencetostartup.com/daily/index.json) lists published snapshots by date. Follow a snapshot URL to read its selected items. Each item links to the source for the development it describes.

## SRE and Incident Diagnosis

### What a Mitigation Pass Tells Us About Diagnosis

Working paper by Musa Emin Ozdem · 27 December 2026 · Version 1.1

An agent passes the mitigation check after its initial diagnosis fails. Is it safe to resume the rollout?

Two hotel faults account for 39 of 63 attempts that passed both checks. Among passing mitigations on the other eleven faults, the share with a failed diagnosis is lower in two later comparisons. The reason remains open.

#### Read the study

- [Abstract](https://sciencetostartup.com/research/sre-incident-diagnosis/)
- [Research paper (PDF)](https://sciencetostartup.com/research/sre-incident-diagnosis/paper.pdf)
- [Companion essay](https://musaeminozdem.com/writing/the-next-twenty-customers)
- [Zenodo record](https://doi.org/10.5281/zenodo.25703136)
- [Summary in Markdown](https://sciencetostartup.com/research/sre-incident-diagnosis/paper.md)
- [BibTeX](https://sciencetostartup.com/research/sre-incident-diagnosis/citation.bib)

#### Check the results

- [Interactive exercise](https://sciencetostartup.com/research/sre-incident-diagnosis/demo/)
- [Dataset](https://huggingface.co/datasets/muse26/sregym-mitigation-bounds)
- [Software v0.3.0](https://github.com/tirtilaklak/sre-incident-diagnosis/tree/06e3b0d9ce57fed551535dd7cdca1867de5f24d0)
- [GitHub repository](https://github.com/tirtilaklak/sre-incident-diagnosis)
- [Dataset metadata](https://sciencetostartup.com/research/sre-incident-diagnosis/dataset.jsonld)

[Report a replication](https://github.com/tirtilaklak/sre-incident-diagnosis/issues/new). Omit private logs. [Read the discussion](https://github.com/tirtilaklak/sre-incident-diagnosis/issues).

## Long Horizon Coding

### When the Pass Count Holds

Working paper by Musa Emin Ozdem · 26 December 2026

A coding agent passed 595 tests. After its next edit, it passed 595 again. Did the same tests pass?

In 75 of 345 SWE-CI runs where the capped pass count never fell, a previously passing test failed. In 73 of those runs, every affected test passed again by the end.

#### Read the study

- [Abstract](https://sciencetostartup.com/research/when-the-pass-count-holds/)
- [Research paper (PDF)](https://sciencetostartup.com/research/when-the-pass-count-holds/paper.pdf)
- [Companion essay](https://musaeminozdem.com/writing/which-test-failed)
- [Zenodo record](https://doi.org/10.5281/zenodo.25675714)

#### Check the results

- [Interactive demo](https://sciencetostartup.com/research/when-the-pass-count-holds/demo/)
- [Dataset](https://sciencetostartup.com/research/when-the-pass-count-holds/data/)
- [GitHub repository](https://github.com/tirtilaklak/long-horizon-coding)
- [SWE-CI patches](https://github.com/tirtilaklak/long-horizon-coding/tree/main/benchmark/swe-ci)

[Report a replication](https://github.com/tirtilaklak/long-horizon-coding/issues/new?template=replication.yml). Omit private logs. [Read the discussion](https://github.com/tirtilaklak/long-horizon-coding/issues).

## Recursive self-improvement

### What the First Attempt Decides in RSIBench

Working paper by Musa Emin Ozdem · 28 December 2026 · Version 1.1

Round nine and round thirty both scored 73.33%. With all tasks counted, that means 11 passes in 15 attempts and 33 in 45. Which one still had a chance?

Nine proposals stopped early. Assume 15 fully scored tasks, a fixed history after round four and a screen based only on three or more paired losses. Switching the saved attempt could reopen all nine evaluations or none.

#### Read the study

- [Abstract](https://sciencetostartup.com/research/recursive-self-improvement/)
- [Research paper (PDF)](https://sciencetostartup.com/research/recursive-self-improvement/paper.pdf)
- [Companion essay](https://musaeminozdem.com/writing/the-first-column)
- [Zenodo record](https://doi.org/10.5281/zenodo.25708582)
- [Summary in Markdown](https://sciencetostartup.com/research/recursive-self-improvement/paper.md)
- [BibTeX](https://sciencetostartup.com/research/recursive-self-improvement/citation.bib)

#### Check the results

- [Interactive exercise](https://sciencetostartup.com/research/recursive-self-improvement/demo/)
- [Dataset](https://huggingface.co/datasets/muse26/rsibench-first-attempt)
- [Software v1.1.0](https://github.com/tirtilaklak/rsibench-first-attempt/tree/48562483a08a23dd65ee87c350b2477d744b45a2)
- [GitHub repository](https://github.com/tirtilaklak/rsibench-first-attempt)
- [Dataset metadata](https://sciencetostartup.com/research/recursive-self-improvement/dataset.jsonld)

[Report a replication](https://github.com/tirtilaklak/rsibench-first-attempt/issues/new?template=decision.yml). Omit private logs. [Read the discussion](https://github.com/tirtilaklak/rsibench-first-attempt/issues).
