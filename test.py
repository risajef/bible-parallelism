"""Prüft Exporte und Referenzen nach dem Build."""
import json,csv,collections,re
from pathlib import Path

def rows(name):
    with open('data/'+name+'.csv',encoding='utf-8-sig') as f:
        return list(csv.DictReader(f,delimiter=';'))

data=json.loads(Path('data/parallelismen.json').read_text())
verses=rows('verse')
assert len(verses)==len(set(v['MT'] for v in verses))==915
refs={v['MT']:v['Elberfelder 1905'] for v in verses}
assert len(data)==len({r['mt'] for r in data})
assert len(rows('parallelismen'))==sum(len(r['paare']) for r in data)
prov=[r for r in data if r['mt'].startswith('Prov.')]
assert {int(r['mt'].split('.')[1]) for r in prov}==set(range(1,32))
for r in prov:
    key,*end=r['mt'].split('–')
    if end:
        assert r['a']==refs[key] and r['b']==refs[key.rsplit('.',1)[0]+'.'+end[0]]
    else:
        assert r['a']+' '+r['b']==refs[key],key
    fr=[p for p in r['paare'] if p['ebene']=='Fragment']
    for p in r['paare']:
        for side in 'ab':
            for w in p[side]['wort']:
                assert not w['strong'] or re.fullmatch('H[0-9]+',w['strong'])
                if fr:assert w in fr[0][side]['wort'],(key,p[side])
for field in ['methode','sicherheit']:
    print(collections.Counter(r[field] for r in prov))
print(collections.Counter(p['ebene'] for r in prov for p in r['paare']))
print(len(prov),sum('–' in r['mt'] for r in prov),len(set(w['strong'] for r in prov for p in r['paare'] for s in 'ab' for w in p[s]['wort'] if w['strong'])))
