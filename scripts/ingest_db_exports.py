"""Ingest Web of Science / Scopus / ScienceDirect / SpringerLink exports, deduplicate against the
ACL Anthology set, and pre-screen with the Reviewer 1 rules.
Usage: python3 ingest_db_exports.py <exports_dir> <acl_screened.json> <out_dir>
Accepted files: WoS plain text (*.txt, tagged), WoS/any BibTeX (*.bib), Scopus CSV (*scopus*.csv),
ScienceDirect/any RIS (*.ris), SpringerLink CSV (*springer*.csv; has no abstracts -> flagged)."""
import sys, os, re, csv, json, glob
from collections import Counter
src, aclf, out = sys.argv[1:4]
def norm_title(t): return re.sub(r'[^a-z0-9]+', ' ', (t or '').lower()).strip()
def norm_doi(d): return (d or '').lower().replace('https://doi.org/', '').strip()
recs = []
def add(db, title, abstract, year, doi, authors, venue, dtype='', lang=''):
    try: year = int(str(year)[:4])
    except: year = None
    recs.append(dict(db=db, title=(title or '').strip(), abstract=(abstract or '').strip(), year=year,
                     doi=norm_doi(doi), authors=authors, venue=venue, dtype=dtype, lang=lang))
def parse_tagged(path, db, tagmap, sep_end):
    cur, last = {}, None
    for line in open(path, encoding='utf-8-sig', errors='replace'):
        line = line.rstrip('\n')
        if re.match(sep_end, line):
            if cur: add(db, cur.get('TI'), cur.get('AB'), cur.get('PY'), cur.get('DI'), cur.get('AU'), cur.get('SO'), cur.get('DT',''), cur.get('LA',''))
            cur, last = {}, None; continue
        m = re.match(r'^([A-Z][A-Z0-9])\s{1,2}(?:-\s)?(.*)$', line)
        if m and m.group(1) in tagmap:
            last = tagmap[m.group(1)]; v = m.group(2)
            cur[last] = (cur.get(last, '') + ('; ' if last == 'AU' and last in cur else ' ') + v).strip()
        elif line.startswith('   ') and last:
            cur[last] += ' ' + line.strip()
for f in glob.glob(os.path.join(src, '*.txt')):
    parse_tagged(f, 'WoS', {k: k for k in ['TI','AB','PY','DI','AU','SO','DT','LA']}, r'^ER\s*$')
for f in glob.glob(os.path.join(src, '*.ris')):
    ris = {'TI':'TI','T1':'TI','AB':'AB','N2':'AB','PY':'PY','Y1':'PY','DO':'DI','AU':'AU','A1':'AU','T2':'SO','JO':'SO','JF':'SO','TY':'DT','LA':'LA'}
    parse_tagged(f, 'ScienceDirect' if 'sciencedirect' in f.lower() or 'sd' in os.path.basename(f).lower() else 'RIS', ris, r'^ER\s+-')
for f in glob.glob(os.path.join(src, '*.bib')):
    txt = open(f, encoding='utf-8', errors='replace').read()
    for e in re.split(r'\n@', txt):
        g = lambda k: (re.search(k + r'\s*=\s*[{"](.+?)[}"],?\s*\n', e, re.S | re.I) or [None, ''])[1]
        add('WoS' if 'wos' in f.lower() else 'BibTeX', g('title'), g('abstract'), g('year'), g('doi'), g('author'), g('journal') or g('booktitle'))
for f in glob.glob(os.path.join(src, '*.csv')):
    rows = list(csv.DictReader(open(f, encoding='utf-8-sig', errors='replace')))
    if not rows: continue
    k = rows[0].keys()
    if 'Item Title' in k:   # SpringerLink
        for r in rows: add('SpringerLink', r['Item Title'], '', r.get('Publication Year'), r.get('Item DOI'), r.get('Authors'), r.get('Publication Title'), r.get('Content Type',''))
    else:                   # Scopus
        for r in rows: add('Scopus', r.get('Title'), r.get('Abstract'), r.get('Year'), r.get('DOI'), r.get('Authors'), r.get('Source title'), r.get('Document Type',''), r.get('Language of Original Document',''))
print('records loaded', len(recs), Counter(r['db'] for r in recs))
# dedupe: against Anthology first, then within databases (DOI, then title+year)
acl = json.load(open(aclf))
acl_doi = {norm_doi(r['doi']): r for r in acl if r.get('doi')}
acl_ty = {(norm_title(r['title']), r['year']): r for r in acl}
seen_doi, seen_ty, uniq, dup_acl, dup_db = {}, {}, [], 0, 0
for r in recs:
    ty = (norm_title(r['title']), r['year'])
    if (r['doi'] and r['doi'] in acl_doi) or ty in acl_ty: dup_acl += 1; continue
    if (r['doi'] and r['doi'] in seen_doi) or ty in seen_ty:
        keep = seen_doi.get(r['doi']) or seen_ty.get(ty); dup_db += 1; keep['also_in'] += ',' + r['db']
        if len(r['abstract']) > len(keep['abstract']): keep['abstract'] = r['abstract']
        for fld in ('venue', 'lang', 'dtype', 'authors'):
            if not keep.get(fld) and r.get(fld): keep[fld] = r[fld]
        continue
    r['also_in'] = r['db']; uniq.append(r)
    if r['doi']: seen_doi[r['doi']] = r
    seen_ty[ty] = r
print(f'duplicates of Anthology records: {dup_acl}; duplicates across databases: {dup_db}; unique new: {len(uniq)}')
# Reviewer 1 rule pass (same rules as Anthology screening; see r1_rules.py)
TASK = re.compile(r'(text|sentence|lexical|syntactic|document|paragraph|discourse|medical|clinical|biomedical|legal|automatic|neural|controllable|unsupervised|multilingual|scientific|cross-lingual|elaborative)[- ](level )?simplification|simplif\w* (of|for) (texts?|sentences?|documents?)|easy[- ]to[- ]read|easy (language|read)|plain language|leichte sprache|simple language|split and rephrase|sentence splitting|lexical substitution|readability[- ]controlled|cefr', re.I)
def r1(r):
    t, a = r['title'].lower(), r['abstract'].lower()
    if r['year'] and not (2015 <= r['year'] <= 2026): return 'X-year'
    if r['lang'] and 'english' not in r['lang'].lower(): return 'X-lang'
    if re.search(r'\b(review|survey|state of the art|scoping|meta-analysis)\b', t): return 'E4'
    if re.search(r'lay summar|plain language summar', t + ' ' + a) and 'simplif' not in t: return 'E7'
    if re.search(r'(readability (assessment|formula|prediction)|complex word identification|lexical complexity prediction)', t) and 'simplif' not in t: return 'E2'
    UNIT = r'(text|sentence|lexical|syntactic|document|paragraph|discourse|language|linguistic|reading|readab|word|vocabular|medical|legal|scientific|clinical|automat|neural)\w*'
    near = re.search(UNIT + r'\W+(?:\w+\W+){0,2}?simplif|simplif\w*\W+(?:\w+\W+){0,2}?' + UNIT, t + ' ' + a)
    if not TASK.search(t + ' ' + a) and not near: return 'E1'
    return 'INC' if r['abstract'] else 'INC-needs-abstract'
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, 'db_screening_sheet.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['db', 'also_in', 'year', 'doi', 'title', 'venue', 'doc_type', 'abstract', 'reviewer1_rule', 'reviewer2_manual', 'final'])
    for r in uniq: w.writerow([r['db'], r['also_in'], r['year'], r['doi'], r['title'], r['venue'], r['dtype'], r['abstract'], r1(r), '', ''])
print('Reviewer 1 decisions:', Counter(r1(r) for r in uniq))
