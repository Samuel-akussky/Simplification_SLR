import sys, os, re, json, glob
import xml.etree.ElementTree as ET
root=sys.argv[1]; out=sys.argv[2]
def text(e):
    return re.sub(r'\s+',' ',''.join(e.itertext())).strip() if e is not None else ''
recs=[]
for f in glob.glob(os.path.join(root,'*.xml')):
    coll=os.path.basename(f)[:-4]
    try: t=ET.parse(f)
    except Exception as ex: print('ERR',f,ex); continue
    for vol in t.getroot().iter('volume'):
        meta=vol.find('meta'); 
        year=text(meta.find('year')) if meta is not None else ''
        booktitle=text(meta.find('booktitle')) if meta is not None else ''
        venue=text(meta.find('venue')) if meta is not None else ''
        vid=vol.get('id')
        for p in vol.iter('paper'):
            pid=p.get('id')
            y=text(p.find('year')) or year
            try: yi=int(y)
            except: continue
            if yi<2015: continue
            authors=[]
            for a in p.findall('author'):
                fn=text(a.find('first')); ln=text(a.find('last')); authors.append((fn,ln))
            doi=text(p.find('doi'))
            if coll[0].isdigit():
                aid=f"{coll}.{vid}.{pid}"
            else:
                aid=f"{coll}-{vid}{pid.zfill(3 if len(vid)==1 else 2)}"
            recs.append(dict(id=aid,coll=coll,year=yi,title=text(p.find('title')),abstract=text(p.find('abstract')),
                 authors=authors,booktitle=booktitle,venues=[v.text for v in vol.findall('.//venue')] or [venue],doi=doi,
                 pages=text(p.find('pages')),url=aid,bibkey=text(p.find('bibkey')),journal=text(meta.find('journal-title')) if meta is not None else '',volume=text(meta.find('journal-volume')) if meta is not None else ''))
json.dump(recs,open(out,'w'))
print(len(recs))
