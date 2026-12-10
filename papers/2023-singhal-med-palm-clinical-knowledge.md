---
title: "Large language models encode clinical knowledge"
authors: Singhal K, Azizi S, Tu T, et al.; Natarajan V (senior)
journal: Nature
year: 2023
doi: 10.1038/s41586-023-06291-2
pmid: 37438534
study_type: Model development and benchmark evaluation with human evaluation
tags: [llm, benchmarks, clinical-knowledge, med-palm, evaluation]
status: reviewed
---

## In one line
Google's Med-PaLM work showed that large language models could pass medical exam-style questions, while careful human evaluation revealed they still fell short of clinicians.

## What they did
The authors built MultiMedQA, combining six medical question-answering datasets with a new set of consumer health searches, and evaluated PaLM, Flan-PaLM and an instruction-prompt-tuned Med-PaLM using both automated scoring and a clinician-led framework covering factuality, reasoning, harm and bias.

## What they found
- Flan-PaLM reached 67.6% on US licensing exam-style questions, more than 17 points above the previous best.
- Human evaluation exposed important gaps; Med-PaLM improved on them but remained inferior to clinicians.
- Comprehension, recall and reasoning improved with model scale and instruction prompt tuning.

## Limits
- Exam questions and curated answers are not clinical encounters.
- Models have advanced far beyond these versions since 2023.

## Why it matters (Swapna's take)
This paper marked the moment large language models entered medicine's mainstream conversation, and what I value in it, despite the excitement it generated, is the authors' own insistence on human evaluation alongside benchmark scores. Passing a multiple-choice exam is a striking demonstration of knowledge recall, but it says little about taking a history from a frightened patient, weighing ambiguity or recognizing what is not being said. For psychiatry, the evaluation framework, which examines possible harm and bias as well as accuracy, is the more lasting contribution than any headline number.
