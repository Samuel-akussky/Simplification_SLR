import json,re
H=json.load(open('acl_hits.json'))
TASK=re.compile(r'\b(text|sentence|lexical|syntactic|document|paragraph|discourse|medical|clinical|biomedical|legal|automatic|neural|controllable|unsupervised|multilingual|scientific|cross-lingual|elaborative)[- ](level )?simplification\b|\bsimplif\w* (of|for) (texts?|sentences?|documents?|medical|legal|scientific|news|administrative)|easy[- ]to[- ]read|easy (language|read|german|french|finnish)|plain language|leichte sprache|simple language|split and rephrase|sentence splitting|lexical substitution|readability[- ]controlled|grade[- ]specific|cefr')
SIMP_T=re.compile(r'simplif|simple|easy|plain language|split|readab|lexical substitution')
R1={}
for i,r in enumerate(H):
    t=r['title'].lower(); a=r['abstract'].lower(); ta=t+' '+a
    code=None
    if re.search(r'\b(tutorial|book review)\b',t) or t.startswith('book review'): code='E3'
    elif re.search(r'\b(survey|state of the art|état de l.art|review of|ethical considerations|where are we now)\b',t) and 'reproduc' not in t: code='E4'
    elif re.search(r'lay summar|plain language summar|plain english summar|biolaysumm|science journalism|minute generation',ta) and not re.search(r'simplif',t): code='E7'
    elif re.search(r'(complex word identification|lexical complexity prediction|readability (assessment|estimation|prediction|measures?|scoring|predictors)|difficulty (assessment|estimation|annotation)|complexity (assessment|estimation|prediction|detection|lexicon)|word complexity|reading time|text complexity)',t) and not re.search(r'simplif\w*|substitut|pipeline',t.replace('for text simplification','').replace('towards vietnamese text simplification','')) : code='E2'
    elif re.search(r'eye[- ]?tracking|oculom|reading behavio|processing effort|ebook',t) and not re.search(r'generation|automatic',t): code='E5'
    elif not TASK.search(ta) and not re.search(r'simplif\w*',t): code='E1'
    elif re.search(r'simplified (chinese|subgraph|topic|graph|knowledge|isolation|approach|validation|multimodal|stance|clause|annotations?)|simplifying (task|annotation|semantic annotations|outcomes|template)|simpler text-to-sql|schema simplification|simplified abugidas',t): code='E1'
    R1[i]=code or 'INC'
json.dump(R1,open('r1.json','w'))
from collections import Counter; print(Counter(R1.values()))
