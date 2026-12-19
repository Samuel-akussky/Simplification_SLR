import pandas as pd, re, collections
U=pd.read_pickle('unique.pkl')
TASK = re.compile(r'\b(text|sentence|lexical|syntactic|document|paragraph|discourse|medical|clinical|biomedical|legal|automatic|neural|controllable|unsupervised|multilingual|scientific|cross-lingual|elaborative)[- ](level )?simplification\b|\bsimplif\w* (of|for) (texts?|sentences?|documents?|medical|legal|scientific|news|administrative)|easy[- ]to[- ]read|easy (language|read|german|french|finnish)|plain language|leichte sprache|simple language|split and rephrase|sentence splitting|lexical substitution|readability[- ]controlled|grade[- ]specific|cefr')
UNIT_RE = r'(text|sentence|lexical|syntactic|document|paragraph|discourse|language|linguistic|reading|readab|word|vocabular|medical|legal|scientific|clinical|automat|neural)\w*'
def r1_db(r):
    t, a = r['title'].lower(), r['abstract'].lower()
    if re.search(r'\b(review|survey|state of the art|scoping|meta-analysis)\b', t): return 'E4'
    if re.search(r'lay summar|plain language summar', t + ' ' + a) and 'simplif' not in t: return 'E7'
    if re.search(r'(readability (assessment|formula|prediction)|complex word identification|lexical complexity prediction)', t) and 'simplif' not in t: return 'E2'
    near_ = re.search(UNIT_RE + r'\W+(?:\w+\W+){0,2}?simplif|simplif\w*\W+(?:\w+\W+){0,2}?' + UNIT_RE, t + ' ' + a)
    if not TASK.search(t + ' ' + a) and not near_: return 'E1'
    return 'INC' if r['abstract'] else 'INC-needs-abstract'
N=U[U.acl_arm_match==''].copy()
N['r1']=[r1_db(r) for r in N.to_dict('records')]
print(N.r1.value_counts().to_dict())
print(pd.crosstab(N.databases.str.split('; ').str[0],N.r1))
N['anthology_doi']=N.doi.str.startswith('10.18653').map({True:'yes',False:''})
print('anthology DOI among new',(N.anthology_doi=='yes').sum(), N[N.anthology_doi=='yes'].r1.value_counts().to_dict())
N.to_pickle('new_r1.pkl')
