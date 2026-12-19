import pandas as pd, json, re, unicodedata
A=pd.read_pickle('all.pkl')
def nt(t):
    t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower()
    t=re.sub(r'<[^>]+>|\$[^$]*\$','',t); t=re.sub(r'[^a-z0-9]+',' ',t).strip()
    return t
A['nt']=A.title.map(nt); A['yr']=pd.to_numeric(A.year,errors='coerce')
# union-find
par=list(range(len(A)))
def f(i):
    while par[i]!=i: par[i]=par[par[i]]; i=par[i]
    return i
def u(i,j):
    a,b=f(i),f(j)
    if a!=b: par[max(a,b)]=min(a,b)
first={}
for i,d in enumerate(A.doi):
    if d:
        if d in first: u(i,first[d])
        else: first[d]=i
tk={}
for i,(t,y) in enumerate(zip(A.nt,A.yr)):
    if len(t)<25: continue  # too short/generic titles: rely on DOI only
    for yy in (y-1,y,y+1):
        k=(t,yy)
        if k in tk: u(i,tk[k])
    tk[(t,y)]=i
A['cluster']=[f(i) for i in range(len(A))]
# ACL arm: 1,019 Anthology records + 8 journal-arm studies
H=json.load(open('/home/claude/rec/ats_slr_work/acl_screened.json'))
J=json.load(open('/home/claude/rec/ats_slr_work/journal_arm.json'))
acl_doi={}; acl_t={}
for h in H:
    d=(h.get('doi') or '').lower() or ('10.18653/v1/'+h['id']).lower()
    acl_doi[d]=h['id']; acl_doi[('10.18653/v1/'+h['id']).lower()]=h['id']
    acl_t[(nt(h['title']),int(h['year']))]=h['id']
for j in J:
    (acl_doi.__setitem__(j['doi'].lower(),'journal:'+j['key']) if j.get('doi') else None); acl_t[(nt(j['title']),int(j['year']))]='journal:'+j['key']
def match(g):
    for d in g.doi:
        if d and d in acl_doi: return acl_doi[d]
    for t,y in zip(g.nt,g.yr):
        if len(t)>=25:
            for yy in (y-1,y,y+1):
                if (t,yy) in acl_t: return acl_t[(t,yy)]
    return ''
rows=[]
prio={'Scopus':0,'ScienceDirect':1,'IEEE Xplore':2,'ACM':3,'SpringerLink':4,'Taylor & Francis':5}
for c,g in A.groupby('cluster',sort=False):
    g=g.assign(p=g.db.map(prio),la=g.abstract.str.len()).sort_values(['la','p'],ascending=[False,True])
    b=g.iloc[0].copy()
    for col in ['doi','keywords','venue','authors','abstract']:
        if not b[col]:
            v=g[g[col]!=''][col]
            if len(v): b[col]=v.iloc[0]
    b['databases']='; '.join(sorted(set(g.db),key=lambda x:prio[x])); b['n_db']=g.db.nunique(); b['n_rows']=len(g)
    b['db_ids']='; '.join(g.db_id); b['acl_arm_match']=match(g)
    b['pls_flag']='yes' if (g.note=='PLS').any() else ''
    rows.append(b)
U=pd.DataFrame(rows).drop(columns=['p','la','cluster','note','db','db_id'])
U.to_pickle('unique.pkl')
print('rows',len(A),'unique',len(U),'dups removed',len(A)-len(U))
print('matched to ACL arm',(U.acl_arm_match!='').sum(),' of which journal arm',U.acl_arm_match.str.startswith('journal').sum())
new=U[U.acl_arm_match=='']; print('new records',len(new))
print('n_db',U.n_db.value_counts().sort_index().to_dict())
print('new without abstract',(new.abstract=='').sum(), new[new.abstract==''].databases.value_counts().head(6).to_dict())
print('within-db dup rows',(U.n_rows>U.n_db).sum())
