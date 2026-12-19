import json, re, sys, pandas as pd
nb=json.load(open('v2/out/Simplification_SLR/ats_search_screening.ipynb'))
src=''.join(nb['cells'][10]['source'])
defs=src.split("MANUAL_FIXES")[0]          # LANGS, PARADIGM, DOMAIN, AUDIENCE, EVAL, has()
loop=src.split("for s in studies:")[1].split("save(studies")[0]
ns={'re':re}; exec(defs,ns)
I=pd.read_csv('merge/out/fulltext/Database_arm_included_648.csv')
N=pd.read_pickle('merge/new_screened.pkl').set_index('nid')
studies=[dict(key=r.nid, arm='Database', year=int(r.year), title=r.title, abstract=str(N.abstract.get(r.nid,'') or ''),
              venue=r.venue, doi=r.doi) for r in I.itertuples()]
ns['studies']=studies; ns['MANUAL_FIXES']={}
exec("for s in studies:"+loop, ns)
for s in studies:
    t=(s['title']+' '+s['abstract']).lower()
    s['llm_application']= ('LLM' in s['paradigm']) and bool(re.search(r'readab|patient|plain[- ]language|health literacy|reading level|grade level|lay', t)) and not ({'Resource','Shared task'} & set(s['contrib']))
json.dump(studies,open('zot/coded648_auto.json','w'),ensure_ascii=False)
from collections import Counter
for f in ['gran','contrib','paradigm','domain','audience','eval']:
    print(f, Counter(x for s in studies for x in s[f]).most_common(9))
print('discourse',sum(s['discourse'] for s in studies),'entity',sum(s['entity'] for s in studies),'llm_app',sum(s['llm_application'] for s in studies),'nolang',sum(not s['langs'] for s in studies))
