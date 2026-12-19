# PRISMA 2020 counts (Figure 1 of the paper)

## Identification

| Source | Records |
|---|---:|
| ACL Anthology (commit 37f8244b, retrieved 20 November 2026) | 1,019 |
| Publisher platforms (20 November 2026, unique) | 26 |
| Bibliographic databases after filters | 13,438 |
| – Scopus (15 Dec 2026) | 9,813 |
| – SpringerLink (11–12 Dec 2026) | 2,230 |
| – IEEE Xplore (10–11 Dec 2026) | 476 |
| – ACM Digital Library (15 Dec 2026) | 463 |
| – ScienceDirect (12 Dec 2026) | 393 |
| – Taylor & Francis Online (13 Dec 2026) | 63 |
| **Total identified** | **14,483** |

## ACL Anthology arm

| Stage | Records |
|---|---:|
| Screened (two independent passes, κ = 0.775) | 1,019 |
| Excluded at screening | 546 |
| Assessed for eligibility | 473 |
| Excluded at eligibility | 20 |
| **Included** | **453** |

## Publisher-platform arm

| Stage | Records |
|---|---:|
| Screened | 26 |
| Excluded at screening | 9 |
| Sought for retrieval | 17 |
| Not retrieved (metadata unverifiable) | 9 |
| Assessed for eligibility | 8 |
| Excluded under E8 | 1 |
| **Included** | **7** |

## Database arm

| Stage | Records |
|---|---:|
| Records after filters | 13,438 |
| Duplicates across databases removed | 1,238 |
| Already held in the other two arms | 495 |
| Screened | 11,705 |
| Excluded at screening (8,803 by the rule, 2,125 on reading) | 10,928 |
| Assessed for eligibility (376 on full text, 401 on abstract) | 777 |
| Excluded at eligibility | 129 |
| Excluded during coding (E1) | 2 |
| **Included** | **646** |

Exclusions at eligibility: E8 90, E4 10 (including seven textbook chapters), E7 9, E1 6, X-short 6, duplicate report of an included Anthology study 5, E3 3. The two studies excluded during coding are coded E1 in `D3_eligibility_log.csv`.

## Total

**1,106 included studies** = 453 (Anthology) + 7 (publisher platforms) + 646 (databases).

## Protocol amendment (E8, 17 December 2026)

Exclusion criterion E8 was added after title and abstract screening of the database records: applied use of a general-purpose chatbot or LLM to rewrite texts in a specific domain, evaluated only with readability formulas and/or expert ratings of accuracy or quality, with no contribution to ATS methods, resources or evaluation. Studies were kept if they compared prompting strategies systematically, developed or adapted a method, pipeline or tool, built a dataset or resource, measured meaning preservation or fidelity against the source, or tested comprehension or perceived understanding with lay or target readers. The criterion was applied to all arms and removed 91 studies (90 database records and one publisher-platform study). See `E8_recheck_anthology_and_publisher_arms.csv` and Section 3.2 of the paper.
