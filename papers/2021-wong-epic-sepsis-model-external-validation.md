---
title: "External Validation of a Widely Implemented Proprietary Sepsis Prediction Model in Hospitalized Patients"
authors: Wong A, Otles E, Donnelly JP, et al.; Singh K (senior)
journal: JAMA Intern Med
year: 2021
doi: 10.1001/jamainternmed.2021.2626
pmid: 34152373
study_type: Retrospective external validation cohort (38,455 hospitalizations)
tags: [ai, prediction-models, external-validation, sepsis, alert-fatigue]
status: reviewed
---

## In one line
When independently validated, a proprietary sepsis model used in hundreds of US hospitals performed poorly, missing two-thirds of sepsis cases while generating a heavy burden of alerts.

## What they did
Investigators at Michigan Medicine externally validated the Epic Sepsis Model in 27,697 adults across 38,455 hospitalizations, comparing its predictions with sepsis defined by CDC and ICD criteria and with usual clinical care.

## What they found
- Discrimination was poor (AUC 0.63), far below the developer's reported performance.
- It missed 1,709 of 2,552 sepsis cases (67%) while alerting on 18% of all hospitalized patients.
- It identified only 183 patients with sepsis whom clinicians had not already treated promptly with antibiotics.

## Limits
- A single academic health system and one alert threshold.
- Sepsis definitions vary, which affects any validation.

## Why it matters (Swapna's take)
Few studies illustrate the gap between marketing claims and real-world performance as starkly as this one, and it should be required reading for anyone deciding which AI tools a hospital deploys. A model that alerts on almost one in five patients and still misses most cases does not merely fail to help; it trains clinicians to ignore alerts, which is its own kind of harm. The broader lesson for psychiatry, where suicide and violence prediction tools are increasingly marketed, is to insist on independent external validation in our own population before a vendor's number shapes clinical care.
