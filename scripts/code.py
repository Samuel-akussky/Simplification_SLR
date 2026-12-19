import json,re
H=[r for r in json.load(open('acl_screened.json')) if r.get('elig')=='OK']
J=json.load(open('journal_arm.json'))
S=[]
for r in H:
    S.append(dict(key=r['url'],arm='ACL',year=r['year'],title=r['title'],abstract=r['abstract'],authors=r['authors'],venue=r['booktitle'] or r.get('journal',''),coll=r['coll'],doi=r['doi'],pages=r['pages'],bibkey=r['bibkey']))
for j in J:
    S.append(dict(key=j['key'],arm='Journal',year=j['year'],title=j['title'],abstract=j['abstract'],authors=j['authors'],venue=j['venue'],coll='journal',doi=j['doi'],pages=j['pages'],bibkey=j['key']))
def has(t,p): return bool(re.search(p,t,re.I))
LANGS={'English':r'\benglish\b|newsela|wikilarge|turkcorpus|asset\b','German':r'german|deutsch|leichte sprache|einfache','French':r'french|français','Spanish':r'spanish|español','Italian':r'italian','Portuguese':r'portuguese|brazil','Japanese':r'japanese','Chinese':r'chinese|mandarin|cantonese','Arabic':r'arabic','Russian':r'russian','Swedish':r'swedish','Basque':r'basque','Dutch':r'dutch','Urdu':r'urdu','Finnish':r'finnish','Estonian':r'estonian','Lithuanian':r'lithuanian','Catalan':r'catalan','Slovene':r'slovene|slovenian','Hungarian':r'hungarian','Romanian':r'romanian','Korean':r'korean','Hindi/Indic':r'hindi|\bindic\b|bengali|indian languages|sinhala|tamil|telugu|marathi','Maltese':r'maltese','Vietnamese':r'vietnamese','Ukrainian':r'ukrainian','Czech':r'czech','Turkish':r'turkish','Danish':r'danish','Greek':r'greek'}
for s in S:
    t=(s['title']+' '+s['abstract']).lower(); ti=s['title'].lower()
    # granularity
    g=[]
    if has(t,r'lexical simplification|lexical substitution|substitute generation|complex word|substitution ranking|multi-word lexical|lexical simplifier|synonym'): g.append('Lexical')
    if has(t,r'sentence simplification|sentence-level|split and rephrase|sentence splitting|syntactic simplification|sentence pairs|aligned sentences|turkcorpus|wikilarge|asset\b'): g.append('Sentence')
    if has(t,r'document[- ]level|paragraph[- ]level|multi-paragraph|document simplification|long text|long document|whole document|discourse[- ]level|section-level|across sentences|cross-sentence|document context'): g.append('Document')
    if not g: g.append('Sentence' if has(t,r'sentence') else 'Unspecified')
    s['gran']=g
    # contribution
    c=[]
    if has(ti,r'shared task') : c.append('Shared task')
    if has(t,r'\b(corpus|dataset|data set|resource|benchmark|lexicon|annotat)'): c.append('Resource')
    if has(t,r'\b(metric|evaluation|evaluating|human evaluation|meta-evaluation|assess(ing|ment) of|quality estimation|reproduc)'): c.append('Evaluation')
    if has(t,r'\b(we propose|we present a (new|novel) (method|model|approach|framework)|model|approach|method|framework|system|pipeline)\b'): c.append('Method')
    if has(t,r'\b(tool|platform|application|web|plugin|editor|interface|app)\b'): c.append('Tool')
    s['contrib']=c or ['Other']
    # paradigm
    p=[]
    if has(t,r'rule[- ]based|hand[- ]crafted rules|handcrafted|linguistic rules|transformation rules|dependency rules|simplification rules|set of rules|rules-based'): p.append('Rule-based')
    if has(t,r'statistical machine translation|phrase-based|pb-smt|moses|\bsmt\b'): p.append('SMT')
    if has(t,r'sequence[- ]to[- ]sequence|seq2seq|encoder[- ]decoder|lstm|recurrent|neural machine translation|\bnmt\b|attention'): p.append('Neural seq2seq')
    if has(t,r'\bbert\b|bart|\bt5\b|mt5|mbart|roberta|pre-?trained (language )?model|plm|transformer|fine-?tun'): p.append('Pretrained LM')
    if has(t,r'\bgpt|chatgpt|llama|large language model|\bllms?\b|\bprompt(s|ing|-based| learning| engineering)?\b|in-context|instruction[- ]tun|mistral|qwen|gemma|claude|flan'): p.append('LLM')
    if has(t,r'reinforcement learning|\brl\b|\breward|policy optimi|\bdpo\b|\bppo\b|\bgrpo\b|preference optimi'): p.append('RL / preference')
    if has(t,r'edit-based|edit operations?|text editing|editing (model|operations)|by tagging|edit spans|levenshtein|non-autoregressive|explicit edit|edit-constrained'): p.append('Edit-based')
    if has(t,r'unsupervised|without parallel|no parallel|mined paraphrase|paraphrase mining|pseudo-parallel|comparable corpora'): p.append('Unsupervised / weakly sup.')
    if has(t,r'control token|controllable|control(led|ling) (the )?(output|complexity|simplification)|grade[- ]level|reading level|cefr|readability[- ]controlled|target (readability|level|audience)|grade-specific|proficiency'): p.append('Controllable')
    s['paradigm']=p
    # domain
    d=[]
    for k,pat in {'Medical/health':r'medical|clinical|health|biomedical|patient|radiology|drug|cardiology|disease|mental health|aphasia','Legal/administrative':r'legal|law|administrative|government|public administration|contract|municipal|democra|e-participation|ombudsman|admissions','Scientific':r'scientific|science|scholarly|academic','News':r'news|newsela','Education/L2':r'learner|l2\b|second language|non-native|cefr|education|school|children|student','Wikipedia/general':r'wikipedia|wikilarge|wiki'}.items():
        if has(t,pat): d.append(k)
    s['domain']=d
    a=[]
    for k,pat in {'Children':r'child','L2 learners / non-native':r'non-native|learner|l2\b|second language|cefr|foreign','Cognitive/intellectual disability':r'cognitive (disab|impair)|intellectual disab|easy[- ]to[- ]read|easy read|leichte|autis|aphasia|language disorder','Dyslexia/reading difficulty':r'dyslex|reading difficult|poor readers|low vision','Deaf/hard of hearing':r'deaf|hard[- ]of[- ]hearing|sign language','Low literacy / lay public':r'low literacy|laypeople|lay (people|readers|audience)|general public|health literacy|non-expert|plain language|patient'}.items():
        if has(t,pat): a.append(k)
    s['audience']=a
    s['langs']=[k for k,pat in LANGS.items() if has(t,pat)]
    if not s['langs'] and s['arm']=='ACL': s['langs']=['English (implicit)']
    s['multiling']=has(t,r'multilingual|cross-lingual|many languages|multiple languages')
    s['discourse']=has(t,r'coreferen|anaphor|entity|entities|discourse|coheren|cohesion|rst\b|rhetorical|connective|referring expression')
    s['entity']=has(t,r'coreferen|anaphor|\bentit|referring expression|pronoun')
    ev=[]
    for k,pat in {'SARI':r'\bsari\b','D-SARI':r'd-sari','BLEU':r'\bbleu\b','FKGL/readability formulas':r'fkgl|flesch|readability formula|readability score|readability metric','BERTScore':r'bertscore','LENS/learned metrics':r'\blens\b|learned metric|learnable metric|sle\b|referee|siera','Human evaluation':r'human (evaluation|judg|assessment|annotat|rating)|manual evaluation|crowd|participants|user study|eye[- ]track|comprehension','Factuality/faithfulness':r'factual|faithful|hallucinat|meaning preserv|information loss|overgeneration'}.items():
        if has(t,pat): ev.append(k)
    s['eval']=ev
json.dump(S,open('studies.json','w'))
print(len(S))
