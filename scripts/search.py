import json,re,sys
R=json.load(open('acl_2015plus.json'))
def ta(r): return (r['title']+' '+r['abstract']).lower()
S1=re.compile(r'\bsimplif(y|ied|ies|ying|ication|ications|ier|iers)\b')
CTX=re.compile(r'\b(text|texts|sentence|sentences|document|documents|lexical|syntactic|readab\w*|reading|plain language|paragraph|discourse|corpus|corpora|wikipedia|newsela|accessib\w*|easy[- ]to[- ]read|easy language|leichte sprache)\b')
NEG=re.compile(r'\b(model simplification|graph simplification|simplified chinese|query simplification|program simplification|network simplification|equation simplification|math simplification)\b')
ENT=re.compile(r'\b(entity track\w*|tracking entit\w*|entity[- ]centric|entity coherence|entity[- ]based coherence|entity grid|entity[- ]aware|entity chains?|coreference)\b')
GEN=re.compile(r'\b(simplif\w*|plain language|readab\w*|lay summar\w*|text generation|document generation|rewrit\w*)\b')
hits={}
for r in R:
    t=ta(r); key=r['url'] or r['id']
    s1 = bool(S1.search(t) and CTX.search(t))
    s2 = bool(ENT.search(t) and GEN.search(t))
    if s1 or s2:
        r['strand']=('A' if s1 else '')+('B' if s2 else '')
        r['neg']=bool(NEG.search(t)) and not ('text simplification' in t)
        hits[key]=r
print(len(hits))
from collections import Counter
print(Counter(r['strand'] for r in hits.values()))
print(Counter(r['year'] for r in hits.values()))
print(sum(1 for r in hits.values() if not r['abstract']),'without abstract')
json.dump(list(hits.values()),open('acl_hits.json','w'))
