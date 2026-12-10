---
title: "Development and Validation of a Deep Learning Algorithm for Detection of Diabetic Retinopathy in Retinal Fundus Photographs"
authors: Gulshan V, Peng L, Coram M, et al.; Webster DR (senior)
journal: JAMA
year: 2016
doi: 10.1001/jama.2016.17216
pmid: 27898976
study_type: Algorithm development and validation study
tags: [ai, deep-learning, diagnostic-accuracy, ophthalmology, imaging]
status: reviewed
---

## In one line
A deep learning algorithm trained on 128,000 retinal photographs detected referable diabetic retinopathy with ophthalmologist-level sensitivity and specificity.

## What they did
A convolutional neural network was trained on 128,175 retinal images graded by 54 ophthalmologists and residents, then validated on two separate datasets (EyePACS-1 and Messidor-2) graded by panels of board-certified ophthalmologists.

## What they found
- AUC was 0.99 on both validation sets.
- At a high-specificity setting, sensitivity was 87-90% with 98% specificity; at a high-sensitivity setting, sensitivity was 96-98% with 93-94% specificity.

## Limits
- Retrospective images; it did not test whether using the algorithm improves care or outcomes.
- The reference standard was expert consensus on photographs rather than clinical examination.

## Why it matters (Swapna's take)
This paper is a landmark because it showed, convincingly and early, that deep learning could match specialists on a well-defined visual task, and it shaped much of the optimism that followed. I use it in teaching for a less obvious reason: the authors themselves noted that excellent accuracy on curated images says nothing yet about real clinics or patient outcomes, which is the gap that so many later AI tools have fallen into. Psychiatry rarely has a task as cleanly defined as grading a retinal photograph, and that contrast helps explain why our field has been slower and why it should remain more cautious.
