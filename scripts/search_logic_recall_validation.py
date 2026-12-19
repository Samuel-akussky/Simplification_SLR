import json,re
S=json.load(open('studies.json'))
H=json.load(open('acl_screened.json'))
excl=[r for r in H if r['screen']!='INC']
def toks(t): return re.findall(r"[a-z0-9]+(?:[-'][a-z0-9]+)*",t.lower())
def near(t,A,B,n):
    w=toks(t)
    ia=[i for i,x in enumerate(w) if any(re.fullmatch(a,x) for a in A)]
    ib=[i for i,x in enumerate(w) if any(re.fullmatch(b,x) for b in B)]
    return any(abs(i-j)<=n+1 and i!=j for i in ia for j in ib)
def ph(t,p): return re.search(p,t.lower()) is not None
UNIT=[r'texts?',r'sentences?',r'lexical(ly)?',r'syntactic(al)?(ly)?',r'documents?',r'paragraphs?',r'discourse',r'words?',r'vocabular\w*',r'language',r'linguistic',r'readab\w*',r'automat\w*',r'neural',r'controllable',r'medical',r'legal',r'scientific',r'biomedical',r'clinical',r'elaborat\w*',r'translat\w*',r'complexity',r'definition\w*']
SIMP=[r'simplif\w*']
PHRASES=r'plain[- ]language|easy[- ]to[- ]read|easy[- ]read|easy language|leichte sprache|einfache sprache|simple language|simplified language|split[- ]and[- ]rephrase|sentence splitting|lexical substitution|readability[- ]controlled|text adaptation|intralingual translation'
COMP=r'automat\w*|computational|natural language processing|\bnlp\b|language models?|\bllms?\b|\bgpt|chatgpt|neural|machine learning|deep learning|transformers?|sequence[- ]to[- ]sequence|seq2seq|machine translation|algorithm\w*|corpus|corpora|dataset\w*|generat\w*|\bbert\b|\bt5\b|bart|fine[- ]tun\w*|prompt\w*|system|model\w*|metric\w*|evaluat\w*|benchmark\w*|shared task|framework\w*|tool\w*|software|pipeline\w*|annotat\w*|computer\w*|artificial intelligence|\bai\b|cefr|machine[- ]generated|metric\w*'
ENT=r'coreferen\w*|anaphor\w*|entity track\w*|entity[- ]centric|entity[- ]aware|entity coherence|entity grid|discourse coheren\w*'
def q(t):
    a=near(t,UNIT,SIMP,2) or ph(t,r'\bsimplif\w* (of|for) (texts?|sentences?|documents?)')
    b=ph(t,PHRASES)
    c=ph(t,COMP)
    e=ph(t,ENT) and ph(t,r'simplif\w*|plain[- ]language|easy[- ]to[- ]read|readab\w*')
    r=near(t,[r'readab\w*',r'complexity'],[r'control\w*',r'improv\w*',r'enhanc\w*',r'target\w*',r'adjust\w*',r'modif\w*',r'reduc\w*'],3) and ph(t,r'generat\w*|rewrit\w*|language models?|\bllms?\b|\bgpt|chatgpt|paraphras\w*')
    return ((a or b) and c) or (e and c) or r
def txt(s): return s['title']+' '+s['abstract']
inc=[s for s in S if s['arm']=='ACL' and s['abstract']]
hit=[s for s in inc if q(txt(s))]
print('recall on included with abstracts',len(hit),'/',len(inc), round(len(hit)/len(inc),3))
miss=[s for s in inc if not q(txt(s))]
for s in miss[:40]: print('MISS',s['year'],s['title'][:90])
ex=[r for r in excl if r['abstract']]
print('excluded retrieved (precision proxy)',sum(q(r['title']+' '+r['abstract']) for r in ex),'/',len(ex))
