---
title: "Reading the public data"
description: "Anonymous access to company records, work records and published feeds."
canonical: "https://sciencetostartup.com/auth.md"
---

# Reading the public data

Read these resources with an ordinary HTTPS GET. The site serves them without a sign-in, API key or authorization header.

## Companies and work

- [Current company records](https://sciencetostartup.com/current-companies.json) include company IDs, reviewed facts and source URLs. The [company reading index](https://sciencetostartup.com/companies/llms.txt) explains how to find a profile.
- [Work records](https://sciencetostartup.com/work-routes.json) contain published pay and eligibility terms. The employer’s own listing gives current availability.

## Published updates

- [Daily index](https://sciencetostartup.com/daily/index.json) lists dated snapshots. Use the snapshot URL to retrieve the items for a particular date, or subscribe to the [Daily RSS feed](https://sciencetostartup.com/daily/feed.xml).
- [Research editions](https://sciencetostartup.com/research/atom.xml) and [accepted corrections](https://sciencetostartup.com/research/corrections/feed.xml) have separate feeds.
- The [RSS feed index](https://sciencetostartup.com/schemamap.xml) lists the feeds in XML.

The [catalog of data endpoints](https://sciencetostartup.com/.well-known/api-catalog) lists the public collections and feeds available in this snapshot. To suggest a change, use the [correction process](https://sciencetostartup.com/method/#corrections).
