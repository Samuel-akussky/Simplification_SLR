# Database arm: deduplication and title/abstract screening

Search period 2015–2026. Screening done 15 December 2026.

## 1. Flow of records (for the PRISMA 2020 diagram)

| Stage | Records |
|---|---:|
| Records exported after database filters (Scopus 9,813; SpringerLink 2,230; IEEE Xplore 476; ACM DL 463; ScienceDirect 393; T&F Online 63) | 13,438 |
| Duplicates removed across the six databases (DOI, then normalised title with year ±1) | 1,238 |
| Unique database records | 12,200 |
| Already held in the ACL Anthology arm (487) or the journal arm (8), so not screened again | 495 |
| **New records screened** | **11,705** |
| Passed by Reviewer 1 (stricter rule) | 2,779 |
| Excluded by Reviewer 1 | 8,926 |
| Included by Reviewer 2 after reading all 2,779 | 654 |
| Rule exclusions recovered: 10% verification sample (893 read) | 27 |
| Rule exclusions recovered: two targeted rescue passes (141 + 72 read) | 114 |
| **Records passed to full-text eligibility** (overlaps removed) | **777** |

Reviewer 2 exclusions with a coded reason, out of the 2,779: E1 = 41, E2 = 8, E3 = 2, E4 = 16, E5 = 12, E7 = 2. The other 2,044 were clearly off-topic from the title alone, for example mesh simplification, simplified neural networks, or simplified Chinese questionnaires. They are coded E1 in the PRISMA figure.

Of the 777 records, 30 still have no abstract. Most are SpringerLink chapters. They go to full text in any case.

## 2. Agreement and how well the rule works

| | Reviewer 2: include | Reviewer 2: exclude |
|---|---:|---:|
| Rule: include (all 2,779 read) | 654 | 2,125 |
| Rule: exclude (893 sampled) | 27 | 866 |

- Raw agreement on the 3,672 records screened by both: 0.41. Cohen's κ = 0.11.
- This low κ is expected and shouldn't be reported as inter-rater agreement. Reviewer 1 is a deliberately over-inclusive keyword rule, not a second human judge.
- The verification sample puts the rule's miss rate at 3.0% of its exclusions, which is about 270 records. Almost all the misses were 2023–2026 clinical studies that used ChatGPT or other LLMs to "improve the readability" of patient materials or radiology reports without using the word "simplification".
- The two rescue passes targeted exactly that wording and recovered 114 records. Most of the expected misses are now covered. The rest are a limitation of the database arm.


## 3. Files and reproducibility

- `D2_screening_log.csv` holds all 11,705 records with the decision at each step: `reviewer1_rule`, `r2_manual`, `in_verification_sample` and `r2_verification`, `r2_rescue` and `r2_rescue2`, and `title_abstract_decision`.
- The 10% verification sample was drawn with pandas `sample(random_state=20261215)`, so it can be reproduced.
- Abstracts were not retrieved for records exported without one (decision of 16 December 2026). 1,986 excluded records, 1,953 of them from SpringerLink, were therefore screened on title alone. Every record that passed screening went to eligibility, whether or not it had an abstract.
