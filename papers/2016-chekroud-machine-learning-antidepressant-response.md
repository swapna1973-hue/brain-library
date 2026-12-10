---
title: "Cross-trial prediction of treatment outcome in depression: a machine learning approach"
authors: Chekroud AM, Zotti RJ, Shehzad Z, et al.; Corlett PR (senior)
journal: Lancet Psychiatry
year: 2016
doi: 10.1016/S2215-0366(15)00471-X
pmid: 26803397
study_type: Machine learning model development with external validation in an independent trial
tags: [machine-learning, depression, treatment-response, precision-psychiatry, antidepressants]
status: reviewed
---

## In one line
A machine learning model trained on STAR*D data predicted remission with citalopram modestly better than chance and held up, partially, in an independent trial.

## What they did
Using 164 patient-reportable variables from level 1 of STAR*D (4,041 patients), the authors identified 25 predictors and trained a model to predict remission after 12 weeks of citalopram, then validated it in the escitalopram arm of the COMED trial.

## What they found
- Internal cross-validated accuracy was 64.6%, and external accuracy in COMED's escitalopram group was 59.6%.
- The model also predicted outcomes in an escitalopram-bupropion group (59.7%) but not in a venlafaxine-mirtazapine group (51.4%).

## Limits
- Accuracy only modestly above chance, so it is far from ready to guide individual prescribing.
- Built from trial participants, who differ from real-world patients.

## Why it matters (Swapna's take)
This was one of the earliest and most careful attempts to bring machine learning to the very ordinary question of which antidepressant a patient should start, and its value lies as much in its honesty as in its results. An accuracy around 60% in an external trial is a real signal but a modest one, and the authors' own later work showed how fragile such models can be across contexts. For patients, the hope of precision psychiatry is real; for clinicians, this paper is a reminder that we are still mostly at the stage of learning how to measure, not yet of knowing whom to treat with what.
