import pandas as pd, re, json, html
def clean(x): return re.sub(r'\s+',' ',html.unescape(str(x or ''))).strip()
def ndoi(x):
    x=str(x or '').lower().strip()
    x=re.sub(r'^https?://(dx\.)?doi\.org/','',x); return x
R=[]
# Scopus
d=pd.read_csv('/home/claude/sc/Scopus_combined_harmonised.csv',dtype=str,keep_default_na=False)
for r in d.itertuples(index=False):
    ab=r.Abstract if r.Abstract!='[No abstract available]' else ''
    R.append(dict(db='Scopus',db_id=r.record_id,title=r.Title,abstract=ab,keywords='; '.join(x for x in [r._14,r._15] if x),year=r.Year,venue=r._6,doi=r.DOI,doc_type=r._16,authors=r.Authors,note=('PLS' if r.plain_language_summary_in_abstract=='yes' else '')))
# SpringerLink
d=pd.read_csv('/home/claude/spr4/SpringerLink_Pass1-Pass2_harmonised.csv',dtype=str,keep_default_na=False)
for r in d.to_dict('records'):
    R.append(dict(db='SpringerLink',db_id=r['record_id'],title=r['Item Title'],abstract='',keywords='',year=r['Publication Year'],venue=r['Publication Title'],doi=r['Item DOI'],doc_type=r['Content Type'],authors=r['Authors'],note=r['found_by']))
# IEEE
d=pd.read_csv('/home/claude/ieee/IEEE_IE1-IE7_harmonised.csv',dtype=str,keep_default_na=False)
for r in d.to_dict('records'):
    R.append(dict(db='IEEE Xplore',db_id=r['record_id'],title=r['Document Title'],abstract=r['Abstract'],keywords='; '.join(x for x in [r['Author Keywords'],r['IEEE Terms']] if x),year=r['Publication Year'],venue=r['Publication Title'],doi=r['DOI'],doc_type=r['content_type'],authors=r['Authors'],note=r['found_by']))
# ScienceDirect
d=pd.read_csv('/home/claude/sd2/ScienceDirect_SD1-SD8_harmonised.csv',dtype=str,keep_default_na=False)
for r in d.to_dict('records'):
    R.append(dict(db='ScienceDirect',db_id=r['record_id'],title=r['title'],abstract=r['abstract'],keywords=r['keywords'],year=r['year'],venue=r['journal'],doi=r['doi'],doc_type=r['content_type'],authors=r['author'],note=r['found_by']))
# T&F
d=pd.read_csv('/home/claude/tf/TaylorFrancis_TF1-TF4_harmonised.csv',dtype=str,keep_default_na=False)
for r in d.to_dict('records'):
    R.append(dict(db='Taylor & Francis',db_id=r['record_id'],title=r['Article title'],abstract='',keywords='',year=r['online_year'],venue=r['Journal title'],doi=r['DOI'],doc_type='Journal article',authors=r['Authors'],note=r['found_by']))
# ACM
d=pd.read_csv('/home/claude/acm/ACM_harmonised.csv',dtype=str,keep_default_na=False)
for r in d[d.kept=='yes'].to_dict('records'):
    R.append(dict(db='ACM',db_id=r['record_id'],title=r['title'],abstract=r['abstract'],keywords=r['keywords'],year=r['year'],venue=r['venue'],doi=r['doi'],doc_type=r['content_type'],authors=r['author'],note=''))
A=pd.DataFrame(R)
for c in A.columns: A[c]=A[c].map(clean)
A['doi']=A['doi'].map(ndoi)
A['abstract']=A['abstract'].str.replace(r'^abstract\s+','',regex=True,case=False)
A.to_pickle('all.pkl')
print(len(A)); print(A.db.value_counts().to_dict())
print('no abstract by db',A[A.abstract==''].db.value_counts().to_dict())
print('no doi by db',A[A.doi==''].db.value_counts().to_dict())
