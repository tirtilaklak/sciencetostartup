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
