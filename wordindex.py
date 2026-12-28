"""Build a bilingual lookup for genuine links. Keep word groups intact."""
from collections import Counter,defaultdict
import re,json

def build(data):
    labels=defaultdict(Counter)
    for f in ['wortfelder.txt','psalm-lexikon.txt','hiob-lexikon.txt','jesaja-lexikon.txt','glossen.txt']:
        for k,v in re.findall(r'(\d+)=([^\s]+)',open(f).read()):
            labels['H'+k][v.replace('_',' ')]+=100 if f=='glossen.txt' else 2
    used=set()
    for r in data:
        for p in r['paare']:
            if p['ebene'] not in ('Wort','Wortgruppe'):continue
            for s in 'ab':
                u=p[s]
                for w in u['wort']:
                    k=w['strong']
                    if not k:continue
                    used.add(k)
                    if len(u['wort'])==1 and u['glosse'] not in ('gleiches Lemma','–'):
                        labels[k][u['glosse']]+=1
    missing=[k for k in used if not labels[k]]
    assert not missing,missing
    table={k:labels[k].most_common(1)[0][0] for k in sorted(used,key=lambda x:int(x[1:]))}
    json.dump(table,open('data/woerter.json','w'),ensure_ascii=False,indent=2)
    # Keep a compact copy for the browser. Full morphology and IDs remain in the export.
    def side(u):
        return [u['glosse'],[[w['strong'],w['he']] for w in u['wort']]]
    result=[]
    for r in data:
        row={k:v for k,v in r.items() if k!='paare'}
        row['pairs']=[[p['art'],p['ebene'],side(p['a']),side(p['b'])] for p in r['paare']]
        result.append(row)
    json.dump([table,result],open('data/suche.json','w'),ensure_ascii=False,separators=(',',':'))
