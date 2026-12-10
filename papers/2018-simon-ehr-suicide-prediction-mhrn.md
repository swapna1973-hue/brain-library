---
title: "Predicting Suicide Attempts and Suicide Deaths Following Outpatient Visits Using Electronic Health Records"
authors: Simon GE, Johnson E, Lawrence JM, et al.; Shortreed SM (senior)
journal: Am J Psychiatry
year: 2018
doi: 10.1176/appi.ajp.2018.17101167
pmid: 29792051
study_type: Model development and validation in seven health systems (about 20 million visits)
tags: [suicide-risk, prediction-models, electronic-health-records, primary-care, phq-9]
status: reviewed
---

## In one line
Models built from health records and routine depression questionnaires across seven US health systems predicted suicide attempts and deaths in the 90 days after outpatient visits far better than existing tools.

## What they did
Nearly 3 million patients aged 13 and older made over 10 million specialty mental health visits and over 9 million primary care visits with mental health diagnoses (2009-2015). Using 313 predictors from up to five years of records, including PHQ-9 responses, LASSO logistic regression models were developed in 65% of visits and validated in the remaining 35%.

## What they found
- C-statistics were about 0.85 for suicide attempt and 0.83-0.86 for suicide death.
- In mental health specialty care, visits in the top 5% of risk accounted for 43% of suicide attempts and 48% of suicide deaths within 90 days.
- Among patients in the top 5%, 5.4% attempted suicide and 0.26% died by suicide within 90 days.

## Limits
- Even in the highest-risk group, the large majority of patients did not attempt or die by suicide, so positive predictive value is low.
- Integrated health systems with rich data; performance may differ elsewhere, and it may change over time.

## Why it matters (Swapna's take)
This is among the most rigorous suicide prediction work we have, and I respect it for being built on routinely collected data, including the PHQ-9 item about thoughts of death, rather than exotic inputs. The numbers that matter clinically, though, are the absolute ones: even in the top 5%, roughly one in two hundred patients died by suicide within 90 days, which means a flag should prompt a careful, compassionate check-in rather than alarm or coercion. Used well, a model like this helps a busy system decide where to look more closely; used badly, it labels people, and I think we have to design for the first and guard against the second.
