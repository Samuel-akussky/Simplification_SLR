DATABASE SEARCH STRINGS - Automatic Text Simplification SLR (PRISMA 2020)
Prepared 20 Nov 2026; revised 8, 13 and 15 Dec 2026. Shared logic: ((S OR P) AND C) OR (E AND C) OR R -- recall 399/403 (99.0%) on the ACL Anthology gold set.
Revised Scopus string (A.5): recall 397/403 (98.5%) with the same test (notebook Step 11b).
Web of Science was not available through the authors' institution; IEEE Xplore, the ACM Digital Library and Taylor & Francis Online (A.4) were searched instead.
For each run record: platform, editions or collection, date, exact string, hits before and after filters.

### A.4 IEEE Xplore, ACM Digital Library and Taylor & Francis Online

Web of Science was not available through the authors’ institution. IEEE Xplore, the ACM Digital Library and Taylor & Francis Online were searched in its place. IEEE Xplore holds IEEE and IET journals and conference papers; the ACM Guide to Computing Literature indexes computing literature from ACM and other publishers; Taylor & Francis Online holds the publisher’s journals, including human–computer interaction, health communication, accessibility and translation-studies titles in which simplification work appears.

**A.4.1 IEEE Xplore (IEEE/IET Electronic Library).** Use *Advanced Search* → *Command Search*. Each term must carry its field name, operators must be in capitals, and the platform caps the number of search terms per clause (words inside a phrase count separately) and the number of wildcards. The logic is therefore split into seven queries in the **All Metadata** field (title, abstract and index terms). Run each query separately with Year = 2015–2026 and Content type = Conferences, Journals and Early Access Articles, record its hit count, and export the results as CSV.

```
IE1  "All Metadata":"text simplification" OR "All Metadata":"sentence simplification" OR "All Metadata":"lexical simplification" OR "All Metadata":"syntactic simplification" OR "All Metadata":"document simplification" OR "All Metadata":"document-level simplification" OR "All Metadata":"discourse simplification" OR "All Metadata":"paragraph simplification"

IE2  "All Metadata":"automatic simplification" OR "All Metadata":"automated simplification" OR "All Metadata":"neural simplification" OR "All Metadata":"controllable simplification" OR "All Metadata":"elaborative simplification" OR "All Metadata":"simplified text" OR "All Metadata":"text simplifier" OR "All Metadata":"simplifying text"

IE3  "All Metadata":"medical text simplification" OR "All Metadata":"clinical text simplification" OR "All Metadata":"biomedical text simplification" OR "All Metadata":"legal text simplification" OR "All Metadata":"scientific text simplification"

IE4  ("All Metadata":"plain language" OR "All Metadata":"easy-to-read" OR "All Metadata":"easy language" OR "All Metadata":"easy read" OR "All Metadata":"simplified language" OR "All Metadata":"simple language") AND ("All Metadata":"language model*" OR "All Metadata":"natural language processing" OR "All Metadata":automat* OR "All Metadata":neural OR "All Metadata":LLM OR "All Metadata":ChatGPT)

IE5  "All Metadata":"split and rephrase" OR "All Metadata":"sentence splitting" OR "All Metadata":"lexical substitution" OR "All Metadata":"readability-controlled" OR "All Metadata":"readability control" OR "All Metadata":"text adaptation" OR "All Metadata":"intralingual translation" OR "All Metadata":"leichte sprache"

IE6  ("All Metadata":coreference OR "All Metadata":anaphora OR "All Metadata":"entity coherence" OR "All Metadata":"entity grid" OR "All Metadata":"discourse coherence") AND ("All Metadata":simplification OR "All Metadata":"plain language" OR "All Metadata":readability)

IE7  "All Metadata":readability AND ("All Metadata":rewrit* OR "All Metadata":paraphras* OR "All Metadata":simplif*) AND ("All Metadata":"language model*" OR "All Metadata":LLM OR "All Metadata":GPT OR "All Metadata":ChatGPT)
```

**A.4.2 Taylor & Francis Online (tandfonline.com).** Use *Advanced Search*. Quotation marks search an exact phrase; AND, OR and NOT must be in capitals and are applied in the order NOT, AND, OR, so brackets are kept as written; a wildcard cannot start a word and is ignored inside a quoted phrase. The "Anywhere" field searches full text and is not used. Each query is run twice, once in the **Publication Title** field (the article title) and once in the **Abstract** field, because joining the two fields in one search applies AND between them. Set Publication date = 01/01/2015 to 12/31/2026 and, on the results page, Article Type = Research Article (and Review Article where offered). Record each run's hit count with a screenshot of the query line and the selected filters, and export the results.

```
TF1  "text simplification" OR "sentence simplification" OR "lexical simplification"
     OR "syntactic simplification" OR "document simplification" OR "document-level simplification"
     OR "discourse simplification" OR "paragraph simplification" OR "simplified text"
     OR "simplified texts" OR "text simplifier" OR "automatic simplification"
     OR "automated simplification" OR "neural simplification" OR "controllable simplification"
     OR "elaborative simplification" OR "medical text simplification" OR "split and rephrase"
     OR "sentence splitting" OR "lexical substitution" OR "readability-controlled"
     OR "intralingual translation" OR "text adaptation"

TF2  ("plain language" OR "easy-to-read" OR "easy language" OR "easy read"
     OR "simplified language" OR "simple language" OR "leichte sprache")
     AND (automat* OR computational OR "natural language processing" OR NLP
     OR "language model" OR "language models" OR LLM* OR GPT* OR ChatGPT OR neural
     OR "machine learning" OR "deep learning" OR "machine translation" OR corpus OR corpora)

TF3  (coreference OR anaphora OR "entity coherence" OR "entity grid" OR "discourse coherence")
     AND (simplif* OR readability OR "plain language")

TF4  readability AND (rewrit* OR paraphras* OR simplif*)
     AND ("language model" OR "language models" OR LLM* OR GPT* OR ChatGPT)
```

Searched 13 December 2026. Hits (Publication Title / Abstract), 2015–2026: TF1 15 / 31 and TF2 abstract 20 (Research Article filter applied); TF2 title 2; TF3 0 / 0; TF4 0 / 9. The TF2 title run offered no Research Article option (its two records are a review and a plain-language summary; the summary is removed), and the TF4 abstract run was filtered by date only, its nine records all being research articles. After merging the runs: 63 unique records. The results CSV export holds no abstracts; abstracts are retrieved by DOI for screening.

**A.4.3 ACM Digital Library.** Use *Advanced Search* with *Search items from* = **The ACM Guide to Computing Literature**, and *Publication Date* = 2015–2026. Run any search, choose *Edit Search* → *View Query Syntax*, and replace the text in *Edit Query* with the query below (one line). Wildcards are not used inside phrases.

```
Title:("text simplification" OR "sentence simplification" OR "lexical simplification" OR "syntactic simplification"
  OR "document simplification" OR "document-level simplification" OR "discourse simplification" OR "simplified text"
  OR "text simplifier" OR "automatic simplification" OR "controllable simplification" OR "plain language"
  OR "easy-to-read" OR "easy language" OR "simplified language" OR "split and rephrase" OR "sentence splitting"
  OR "lexical substitution" OR "readability-controlled" OR "readability control" OR "text adaptation"
  OR "intralingual translation"
  OR ((coreference OR anaphora OR "entity coherence" OR "entity grid") AND (simplification OR readability)))
OR Abstract:("text simplification" OR "sentence simplification" OR "lexical simplification" OR "syntactic simplification"
  OR "document simplification" OR "document-level simplification" OR "discourse simplification" OR "simplified text"
  OR "text simplifier" OR "automatic simplification" OR "controllable simplification" OR "plain language"
  OR "easy-to-read" OR "easy language" OR "simplified language" OR "split and rephrase" OR "sentence splitting"
  OR "lexical substitution" OR "readability-controlled" OR "readability control" OR "text adaptation"
  OR "intralingual translation"
  OR ((coreference OR anaphora OR "entity coherence" OR "entity grid") AND (simplification OR readability)))
OR Keyword:("text simplification" OR "sentence simplification" OR "lexical simplification" OR "syntactic simplification"
  OR "document simplification" OR "document-level simplification" OR "discourse simplification" OR "simplified text"
  OR "text simplifier" OR "automatic simplification" OR "controllable simplification" OR "plain language"
  OR "easy-to-read" OR "easy language" OR "simplified language" OR "split and rephrase" OR "sentence splitting"
  OR "lexical substitution" OR "readability-controlled" OR "readability control" OR "text adaptation"
  OR "intralingual translation"
  OR ((coreference OR anaphora OR "entity coherence" OR "entity grid") AND (simplification OR readability)))
```

Searched 15 December 2026: 779 hits, all exported (BibTeX). ACM's Content Type filter covers only ACM-published items, so it was not used; instead books (295), doctoral theses (20) and one book chapter were removed by record type, leaving 463 records (312 conference papers, 151 journal articles).

### A.5 Scopus (Elsevier)

Use **Advanced document search**. Scopus covers Elsevier, Springer Nature, Taylor & Francis and most ACL volumes, so it is the main source for deduplication. Scopus applies OR before AND, so each strand is kept in its own brackets. Filters are applied in the results panel: Year 2015–2026; Document type = Article, Conference paper, Review, Book chapter; Language = English.

The search was revised twice. A first version on 30 November 2026 returned about 41,000 records: the terms *word\**, *complexity* and *definition\** near *simplif\**, and *complexity* with *reduc\**, *improv\** or *modif\** in the readability strand, matched engineering and clinical literature and were removed. In the second version, strand 1 still returned 17,324 filtered records, mostly from journals that print a "Plain Language Summary" in every abstract (for example Functional Ecology, People and Nature, Epilepsia Open), because the broad computational block (model\*, system\*, evaluat\*) did not exclude them. Strand 1 was therefore split: 1a keeps the proximity terms with the broad block, and 1b requires a strictly computational term for the plain-language phrases. On the 403 included Anthology studies with abstracts, the final logic retrieves 397 (98.5%), against 399 (99.0%) for the shared logic in A.3 (notebook Step 11b).

```
( TITLE-ABS-KEY ( ( text* OR sentence* OR lexical* OR syntactic* OR document* OR paragraph* OR discourse
    OR vocabular* OR language OR linguistic* OR readab* OR automat* OR neural OR controllable OR medical
    OR legal OR scientific OR biomedical OR clinical OR elaborat* OR translat* ) W/2 simplif* )
  AND TITLE-ABS-KEY ( automat* OR computational OR "natural language processing" OR nlp OR "language model*"
    OR llm* OR gpt* OR chatgpt OR neural OR "machine learning" OR "deep learning" OR transformer*
    OR "sequence-to-sequence" OR seq2seq OR "machine translation" OR algorithm* OR corpus OR corpora
    OR dataset* OR generat* OR bert OR bart OR t5 OR finetun* OR "fine-tuning" OR "fine-tuned" OR prompt*
    OR system* OR model* OR metric* OR evaluat* OR benchmark* OR "shared task" OR framework* OR tool*
    OR software OR pipeline* OR annotat* OR computer* OR "artificial intelligence" OR cefr ) )
OR ( TITLE-ABS-KEY ( "plain language" OR "easy-to-read" OR "easy read" OR "easy language" OR "leichte sprache"
    OR "einfache sprache" OR "simple language" OR "simplified language" OR "split and rephrase"
    OR "sentence splitting" OR "lexical substitution" OR "readability-controlled" OR "text adaptation"
    OR "intralingual translation" )
  AND TITLE-ABS-KEY ( automat* OR computational OR "natural language processing" OR nlp OR "language model*"
    OR llm* OR gpt* OR chatgpt OR neural OR "machine learning" OR "deep learning" OR transformer*
    OR "sequence-to-sequence" OR seq2seq OR "machine translation" OR corpus OR corpora OR dataset*
    OR annotat* OR bert OR bart OR t5 OR finetun* OR "fine-tuning" OR "fine-tuned" OR prompt*
    OR "shared task" OR "artificial intelligence" ) )
OR ( TITLE-ABS-KEY ( ( coreferen* OR anaphor* OR "entity track*" OR "entity-centric" OR "entity-aware"
    OR "entity coherence" OR "entity grid" OR "discourse coheren*" )
  AND ( simplif* OR "plain language" OR "easy-to-read" OR readab* )
  AND ( automat* OR computational OR "natural language processing" OR nlp OR "language model*" OR llm*
    OR neural OR generat* OR corpus OR model* ) ) )
OR ( TITLE-ABS-KEY ( ( readab* W/3 ( control* OR target* OR adjust* OR improv* OR enhanc* ) )
  AND ( "language model*" OR llm* OR gpt* OR chatgpt OR rewrit* OR paraphras* ) ) )
AND PUBYEAR > 2014 AND PUBYEAR < 2027
```

Searched 15 December 2026. Hits before / after filters: strand 1a 7,596 / 6,919; strand 1b 2,835 / 2,552; strand 2 84 / 71; strand 3 767 / 714; combined 10,790 / 9,813 (all English). Subject areas of the combined set: Computer Science 4,563; Medicine 2,475; Engineering 2,228; Social Sciences 1,592; Mathematics 1,297; other areas fewer. No subject area was excluded at the search stage. Exported as CSV with abstracts, author keywords, index keywords and DOIs.

### A.6 ScienceDirect (Elsevier full-text platform)

ScienceDirect allows **no truncation** (it stems automatically), **no proximity operators**, and **at most eight Boolean connectors per field**. The logic is therefore split into eight queries (Table A1). Use *Advanced search* and type each query in the **Title, abstract or author-specified keywords** field only. Do not use the *Find articles with these terms* box, which searches the full text. Set Years = 2015–2026 and Article type = Research articles, Review articles and Book chapters. Run the eight queries separately and record the hit count of each.

| # | Query (Title, abstract or keywords field) |
| --- | --- |
| SD1 | "text simplification" OR "sentence simplification" OR "lexical simplification" OR "syntactic simplification" OR "document simplification" OR "paragraph simplification" OR "discourse simplification" OR "simplified text" |
| SD2 | "automatic simplification" OR "automated simplification" OR "neural simplification" OR "controllable simplification" OR "elaborative simplification" OR "medical text simplification" OR "legal text simplification" OR "scientific text simplification" |
| SD3 | "simplification of texts" OR "simplifying text" OR "text simplifier" OR "readability-controlled" OR "split and rephrase" OR "sentence splitting" OR "lexical substitution" OR "simplified language" |
| SD4 | ("plain language" OR "easy-to-read" OR "easy read" OR "easy language" OR "simple language") AND ("language model" OR "natural language processing" OR automatic) |
| SD5 | ("plain language" OR "easy-to-read" OR "easy language" OR "simplified language") AND (generation OR ChatGPT OR GPT OR "machine translation") |
| SD6 | ("leichte sprache" OR "einfache sprache" OR "intralingual translation" OR "text adaptation") AND (automatic OR "language model" OR "natural language processing") |
| SD7 | (coreference OR anaphora OR "entity coherence" OR "entity grid") AND (simplification OR "plain language" OR readability) |
| SD8 | ("readability control" OR "readability-controlled" OR "controlling readability" OR "target readability" OR "readability level") AND ("language model" OR generation OR rewriting) |

*Table A1. ScienceDirect query set (each query has at most eight connectors).*

**Export.** ScienceDirect exports one results page at a time. Set the page to 100 results, select all, export as RIS, and repeat for every page until the number of exported records equals the hit count. Name the files by query and page (SD1_p1.ris, SD1_p2.ris and so on). As a check, every exported record should contain at least one query term in its title, abstract or keywords; if many do not, the query was run in the wrong field.

### A.7 SpringerLink (Springer Nature)

SpringerLink searches **full text by default**, which inflates hit counts. Two complementary passes are used.

**Pass 1 (title field, high precision).** Use *Advanced search*, field **“where the title contains”**, one phrase per run: “text simplification”; “sentence simplification”; “lexical simplification”; “document simplification”; “document-level simplification”; “syntactic simplification”; “medical text simplification”; “plain language”; “easy-to-read”; “easy language”; “simplified language”; “simplifying text”; “simplification of texts”. Set the date range to 2015–2026.

**Pass 2 (Boolean, full text, filtered).** Main search box:

```
("text simplification" OR "sentence simplification" OR "lexical simplification" OR "document-level simplification"
 OR "document simplification" OR "syntactic simplification" OR "automatic simplification" OR "plain language generation"
 OR "easy-to-read" OR "easy language" OR "simplified language" OR "split and rephrase")
AND ("natural language processing" OR "language model" OR "large language model" OR neural OR corpus OR dataset)
```

Filters: Content type = Article, Conference Paper, Chapter; Discipline = Computer Science, Linguistics, Medicine & Public Health, Education; Language = English; date 2015–2026. Apply the date filter before exporting and check that it took effect, since the export lists each record’s year. Record the hit count shown for each Pass 1 phrase and for Pass 2. The CSV export holds at most 1,000 records and has no abstracts: if a pass returns more than 1,000, split it by year range and export each part. Pass 2 matches full text, so screen its records on title and abstract and expect a high exclusion rate.

### A.8 Export, deduplication and reporting (PRISMA-S)

1. **Exports.** For each database, record the platform, editions or collection, search date, exact string and hit count before and after filters. Export full records with abstracts and keywords where the platform allows: IEEE Xplore as CSV; ACM Digital Library as BibTeX; Taylor & Francis Online as CSV (search-results export); Scopus as CSV including abstracts, keywords and DOIs; ScienceDirect as RIS; SpringerLink as CSV. Export in batches if the platform requires it, and check that the number of exported records matches the hit count.
2. **Deduplication.** Order: exact DOI match, then normalised title (lower-cased, punctuation stripped) plus year, then manual check of near-matches. Anthology records take precedence.
3. **Screening.** Every non-duplicate record goes through the same two-pass screening and adjudication protocol (Section 3.5). Records that duplicate the Anthology keep their original decisions.
4. **Supplementary searching.** Backward citation searching of the included studies and forward citation searching in Google Scholar for the 20 most-cited included studies, documented separately in the flow diagram.
