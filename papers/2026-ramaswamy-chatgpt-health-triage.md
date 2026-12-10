---
title: ChatGPT Health performance in a structured test of triage recommendations
authors: Ramaswamy A, Tyagi A, Hugo H, et al.; Nadkarni GN (senior)
journal: Nature Medicine
year: 2026
doi: 10.1038/s41591-026-04297-7
pmid: 41731097
study_type: Structured vignette stress test (960 responses)
tags: [llm, triage, safety, suicide-risk, consumer-ai]
status: draft
---

## In one line
In a structured stress test, OpenAI's consumer ChatGPT Health undertriaged about half of true emergencies and triggered crisis messages inconsistently for suicidal ideation.

## What they did
60 clinician-written vignettes across 21 clinical domains, each run under 16 conditions (for example, family minimizing symptoms, or varying patient race and sex), for 960 responses in total.

## What they found
- Errors clustered at the extremes: 35% for non-urgent cases and 48% for emergencies.
- 52% of gold-standard emergencies were undertriaged (for example, DKA sent to 24-48 hour follow-up), while classic emergencies like stroke were handled correctly.
- When family or friends minimized symptoms, recommendations shifted toward less urgent care (OR 11.7).
- Crisis-intervention messages for suicidal ideation fired unpredictably, and more often when no specific method was described than when one was.

## Limits
- Vignettes, not real patients; a single product at a single point in time.
- Confidence intervals for race and sex effects were wide.

## Why it matters (Swapna's take)
<!-- DRAFT: replace with your own read. A starting point for C-L and suicide-risk teaching: the safeguard
     was less reliable exactly when the risk described was more concrete. -->
