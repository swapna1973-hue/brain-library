---
title: "Illusory generalizability of clinical prediction models"
authors: Chekroud AM, Hawrilenko M, Loho H, et al.; Paulus M (senior)
journal: Science
year: 2024
doi: 10.1126/science.adg8538
pmid: 38207039
study_type: Cross-trial machine learning analysis
tags: [machine-learning, generalizability, schizophrenia, treatment-response, prediction-models]
status: reviewed
---

## In one line
Machine learning models that predicted antipsychotic outcomes with high accuracy within one trial performed no better than chance in other trials.

## What they did
The authors trained models to predict outcomes in several independent clinical trials of antipsychotic medication for schizophrenia, then tested each model on trials it had not seen, including models trained on pooled data from the remaining trials.

## What they found
- Models were highly accurate within the trial used to develop them.
- Out of sample, they performed no better than chance, and pooling data across trials did not improve prediction in the left-out trial.
- The authors conclude that treatment-outcome models in schizophrenia are highly context-dependent.

## Limits
- Clinical trial data in one condition; other data types or conditions may behave differently.
- A short report in a fast-moving field.

## Why it matters (Swapna's take)
This short paper in Science is one of the most important cautionary results in psychiatric AI, and I find its title perfect: the generalizability we see in a single dataset can be an illusion. When even pooling several trials fails to predict the next one, we have to ask whether we are measuring something about the patients or something about the particular study, site and moment. It is a strong argument for demanding external validation in genuinely independent populations before any prediction tool touches clinical care, and a useful corrective to the confidence that often accompanies impressive internal results.
