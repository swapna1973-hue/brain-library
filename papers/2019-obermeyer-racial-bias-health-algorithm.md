---
title: "Dissecting racial bias in an algorithm used to manage the health of populations"
authors: Obermeyer Z, Powers B, Vogeli C, Mullainathan S
journal: Science
year: 2019
doi: 10.1126/science.aax2342
pmid: 31649194
study_type: Observational analysis of a commercial algorithm
tags: [ai, bias, equity, race, population-health]
status: reviewed
---

## In one line
A widely used commercial algorithm was racially biased because it predicted health care costs rather than illness, so Black patients had to be sicker to be flagged for extra help.

## What they did
The authors analyzed a commercial risk algorithm, typical of tools used across US health systems to identify patients for care management, comparing risk scores with markers of actual illness among Black and White patients.

## What they found
- At the same risk score, Black patients were considerably sicker than White patients.
- Correcting the bias would raise the share of Black patients receiving additional help from 17.7% to 46.5%.
- The bias arose because less money is spent on Black patients with the same needs, owing to unequal access, so cost was a biased proxy for health.

## Limits
- One algorithm and one health system's data, although the mechanism generalizes.
- The analysis concerns race; other dimensions of inequity were not examined.

## Why it matters (Swapna's take)
This is the paper I reach for when someone assumes that an algorithm is fair because it does not use race as an input. The bias here came from a choice that looked sensible on a spreadsheet, predicting cost, and quietly encoded every inequity in who gets access to care. Mental health is especially vulnerable to this, because our 'labels', such as utilization, diagnoses and even who is referred, are shaped by stigma and unequal access, and any tool trained on them will inherit those distortions unless someone with clinical and social insight asks what the target really measures.
