==============================================================================
SIMPLIFYING WHOLE TEXTS: A SYSTEMATIC REVIEW OF DOCUMENT-LEVEL,
DISCOURSE-AWARE AND ENTITY-AWARE TEXT SIMPLIFICATION
Code, data and supplementary material
==============================================================================

Authors
-------
Samuel Adu-Gyimah, Najim Ussiph, Yaw Marfo Missah, Michael Asante,
Prince Clement Addo, Joshua Caleb Dagadu

Corresponding author: Samuel Adu-Gyimah (sagyimah@usted.com)
Repository:           https://github.com/Samuel-akussky/Simplification_SLR
Archived copy (DOI):  https://doi.org/10.5281/zenodo.25432917
Version:              2.0 (December 2026)


1. ABOUT THIS REPOSITORY
------------------------
This repository holds the code and data behind the systematic review named
above. The review follows PRISMA 2020 and covers automatic text
simplification (ATS) research published from 2015 to 2026, with a focus
on work that goes beyond the single sentence: document-level
simplification, the handling of discourse and coherence, and the
treatment of entities and reference.

The review has three search arms:

  - ACL Anthology: the full metadata at a fixed commit (1,019 records
    retrieved). Two independent screening passes (Cohen's kappa = 0.775).
    453 studies included.
  - Publisher platforms: a targeted search (26 unique records).
    7 studies included.
  - Bibliographic databases: Scopus, SpringerLink, IEEE Xplore, the ACM
    Digital Library, ScienceDirect and Taylor & Francis Online
    (13,438 records after filters; 11,705 screened after deduplication).
    646 studies included.

In total, 14,483 records were identified and 1,106 studies were
included. Full counts are in database_arm/PRISMA_counts.md.

Web of Science was planned but is not available through the authors'
institution; IEEE Xplore, the ACM Digital Library and Taylor & Francis
Online were searched in its place.


2. CONTENTS
-----------
README.txt                     This file.
LICENSE                        MIT Licence (code).
LICENSE-DATA                   CC BY 4.0 (data and results).

ats_search_screening.ipynb
    The Anthology-arm pipeline in one Jupyter notebook: download, search,
    both screening passes, agreement, eligibility, rule-based coding,
    validation and a self-check. Start here to reproduce the Anthology
    arm (see section 5).

ats-search-screening.log
    Log of a full run of the notebook.

S1_screening_log.csv
    Anthology and publisher-platform arms: one row per screened record
    (1,045 rows), with both reviewers' decisions, the final screening
    decision, the eligibility outcome and whether the study was included
    (460 included).

S2_included_studies_coded.csv
    All 1,106 included studies with their coded characteristics.
    Columns: id, arm (ACL / Journal / Database), source, year,
    first_author, title, venue, doi, granularity, contribution, paradigm,
    languages, multilingual, domain, audience, discourse_mentioned,
    entity_reference, evaluation, llm_application, assessed_on.
    "General / not applicable" and "Not reported" mean that no indicator
    term matched in the title or abstract.

database_search_strings.md
    The search strings for every platform, with field tags, filters,
    search dates and hit counts (Appendix A of the paper).

database_arm/
    PRISMA_counts.md
        Counts for every box of the PRISMA flow diagram, and the text of
        the protocol amendment (exclusion criterion E8).
    D1_deduplication_log.csv
        All 13,438 database records (database, record_id, title, year,
        doi, doc_type) with their outcome: "screened" (the copy kept),
        "duplicate (merged)" or "already in Anthology/publisher arm", and
        the ID it was merged into.
    D2_screening_log.csv
        The 11,705 screened records with the decision at each step: the
        rule (reviewer1_rule), the manual reading (r2_manual), the 10%
        verification sample (in_verification_sample, r2_verification),
        the two rescue passes (r2_rescue, r2_rescue2) and the final
        title/abstract decision.
    D2_screening_report.md
        Flow, agreement and miss-rate figures for the screening step.
    D3_eligibility_log.csv
        The 777 records assessed for eligibility, with the basis of the
        assessment (full text or abstract), page count where known, the
        decision and the reason.
    D4_coding_verification_sample_60.csv
        The random sample of 60 database-arm studies (seed 20261217)
        whose codes were checked by the first author, with the
        agreement marks and comments.
    D4_coding_agreement_60.csv
        Agreement and kappa per field for that sample.
    E8_recheck_anthology_and_publisher_arms.csv
        Result of applying E8 to the studies already included in the
        other two arms (one study excluded).

scripts/
    Stand-alone Python scripts for the Anthology arm:
      parse_acl.py                        parse Anthology XML metadata
      search.py                           Boolean search, title + abstract
      r1_rules.py                         Reviewer 1, rule-based screening
      r2_exclusions.py                    Reviewer 2, manual decisions
      code.py                             coding of included studies
      search_logic_recall_validation.py   recall test of the database
                                          search logic (399/403 = 99.0%)
      ingest_db_exports.py                generic importer for database
                                          exports
scripts/database_arm/
    The working scripts used for the database arm:
      load.py      reads the harmonised exports of the six databases
      dedup.py     deduplication by DOI, then normalised title with
                   year +/- 1, and matching against the other two arms
      r1.py        Reviewer 1 keyword rule
      code648.py   runs the notebook's coding rules on the database-arm
                   studies and adds the llm_application flag
      gran2.py     keyword pass used before the hand re-coding of
                   granularity
    These scripts point to local file paths and to the harmonised
    exports, which are not redistributed (section 6). They document what
    was done; edit the paths to run them on your own exports.

S3_search_and_screening_scripts.zip
    The Anthology-arm scripts/ folder as a single archive.

results/
    Intermediate JSON files written by the notebook for the Anthology
    and publisher-platform arms (abstracts removed).


3. EXCLUSION CODES
------------------
  E1  Off-topic, or simplification of something other than natural-
      language text (includes de novo LLM generation with no source text)
  E2  Complexity or readability assessment only, with no simplification
  E3  Not a research report (tutorial, book review, project description)
  E4  Secondary study or position paper
  E5  Human-only or reader-behaviour study with no automatic system
  E7  Primary task is (lay) summarisation
  E8  Applied use of a general-purpose chatbot or LLM to rewrite domain
      texts, evaluated only with readability formulas and/or expert
      ratings (added by protocol amendment on 17 December 2026; see
      database_arm/PRISMA_counts.md)
  X-lang   Paper not written in English
  X-short  Paper shorter than four pages
  DUP      Duplicate report of a study already included


4. HOW THE DATABASE ARM WAS SCREENED AND CODED
----------------------------------------------
  1. Deduplication across the six databases, and removal of records
     already held in the other two arms (D1).
  2. Reviewer 1: a keyword rule over titles, abstracts and keywords,
     stricter than the Anthology-arm rule. Passed 2,779, excluded 8,926.
  3. Reviewer 2: manual reading of all 2,779 records passed by the rule.
     Included 654.
  4. A random 10% sample of the rule's exclusions (893 records) was
     read: 27 eligible records were found (3.0%). Two rescue passes
     aimed at the missed wording recovered 90 and 24 records. With
     overlaps removed, 777 records went to eligibility (D2).
  5. Eligibility: 376 records were assessed on full text and 401 on
     title and abstract. 646 studies were included (D3).
  6. Coding: the notebook's rules were applied to titles and abstracts;
     granularity was re-coded by hand where the rules could not decide,
     and every entity-reference flag was checked by reading. The first
     author verified a random sample of 60 studies (D4).

Records exported without an abstract were screened on title alone
(1,986 excluded records, 1,953 of them from SpringerLink).

Agreement between the rule and the manual reading (kappa = 0.11) is not
an inter-rater agreement: the rule is deliberately over-inclusive. The
coding agreement on the 60-study sample is a verification agreement, not
independent double coding. The paper (Sections 3.5, 3.6 and 6.4) sets
out these limitations.


5. HOW TO REPRODUCE THE ANTHOLOGY ARM
-------------------------------------
Requirements
  - Python 3.9 or later with Jupyter (the notebook uses only the
    standard library)
  - git
  - An internet connection and about 200 MB of free disk space

Steps
  1. Clone or download this repository.
  2. Open ats_search_screening.ipynb in Jupyter, JupyterLab, Google Colab
     or Kaggle.
  3. Choose "Restart & Run All". The cells must run in order.
  4. The notebook downloads the ACL Anthology metadata at commit
     37f8244b23f7647a84173868f26bb0f52fb2cb77 (19 November 2026).
  5. A full run takes about 1.5 minutes. The final cell prints PASS or
     FAIL for each reproduction check (records retrieved 1,019; kappa
     0.775; excluded at screening 546; Anthology studies included 453;
     search-logic recall 399/403).

The notebook reproduces the automated pipeline as it stood before two
later steps, so two of its checks differ from the paper's final figures:
  - It reports 461 studies included in the Anthology and publisher-
    platform arms. Applying E8 removed one publisher-platform study,
    leaving 460 (S1_screening_log.csv).
  - Its document-level count (49) comes from the coding rules alone. The
    hand re-coding of granularity described in section 4 raised this to
    101 for these two arms. S2_included_studies_coded.csv holds the
    final codes.

The Anthology commit is fixed on purpose. A newer version will contain
papers added after the search, and the counts will no longer match.


6. FILES NOT INCLUDED
---------------------
  - Raw and harmonised database exports. The providers' terms of use do
    not allow them to be redistributed. To repeat the database search,
    run the strings in database_search_strings.md; results will depend
    on the search date and your institution's subscriptions.
  - Abstracts and full texts of the reviewed studies. They belong to
    their authors and publishers. The logs list IDs, titles, metadata
    and decisions only.
  - acl_2015plus.json (about 137 MB), the parsed Anthology metadata. It
    is larger than GitHub's file limit and is rebuilt by the notebook.
  - The manuscript itself.


7. LICENCE
----------
  Code (the notebook and everything in scripts/):  MIT Licence
                                                   (see LICENSE)
  Data and results (CSV, JSON, Markdown files):    Creative Commons
                                                   Attribution 4.0
                                                   (CC BY 4.0;
                                                   see LICENSE-DATA)

ACL Anthology metadata is used under the terms set by the ACL Anthology.
Titles and bibliographic details of the reviewed studies belong to their
respective authors and publishers.


8. HOW TO CITE
--------------
If you use this code or data, please cite the paper:

  Adu-Gyimah, S., Ussiph, N., Missah, Y. M., Asante, M., Addo, P. C., &
  Dagadu, J. C. (2026). Simplifying whole texts: A systematic review of
  document-level, discourse-aware and entity-aware text simplification.
  [Journal name, volume(issue), pages]. [DOI]

and this repository:

  Adu-Gyimah, S., et al. (2026). Code and data for "Simplifying whole
  texts" (Version 2.0) [Data set and software]. Zenodo.
  https://doi.org/10.5281/zenodo.25432917


9. USE OF GENERATIVE AI
-----------------------
As stated in the paper, an AI assistant (Claude, Anthropic) was used under
the authors' direction. In the Anthology arm it helped patch the code and
carried out one of the two screening passes. In the database arm it
harmonised and deduplicated the exports, applied the screening rule,
carried out the manual screening reading, the verification sample and the
rescue passes, assessed eligibility and coded study characteristics. It
also drafted text. The first author checked a random sample of 60
database-arm codes. The authors reviewed the outputs and take full
responsibility for them.


10. CONTACT
-----------
Questions, corrections or problems with the code: please open an issue on
this repository or e-mail the corresponding author.
==============================================================================
