import re, json, sys
DOC=r'\b(reports?|documents?|pems?|patient education materials?|education(al)? materials?|abstracts?|articles?|consent forms?|discharge (summar\w+|notes?|documents?)|clinical notes?|guidelines|stories|story|textbooks?|web ?pages?|websites?|handouts?|leaflets?|letters?|book|novels?|paragraphs?|passages?|full texts?|whole texts?|long texts?|documents?|decisions|judgements?|judgments?|contracts?|polic(y|ies)|disclosures?|regulations|news articles?|coursebooks?|reading (texts|materials)|instructions|summaries)\b'
LEX=r'\b(difficult (terms|words)|complex (terms|words)|terminology|jargon (detection|explanation)|term explanation|definitions?|glossary|lexical)\b'
def g2(s):
    t=(s['title']+' '+s['abstract']).lower()
    if re.search(DOC,t): return 'Document'
    if re.search(LEX,t): return 'Lexical'
    return 'Unspecified'
if __name__=='__main__':
    S=json.load(open(sys.argv[1]))
    from collections import Counter
    out={s['key']:g2(s) for s in S if s['gran']==['Unspecified']}
    print(Counter(out.values()))
    json.dump(out,open(sys.argv[2],'w'))
