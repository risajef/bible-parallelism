"""Regressionstests für die NT-Daten und die Zuordnung der Versgrenzen."""
import json,csv,re
from pathlib import Path
from nt import codes,out

def read_csv(file):
    with (out/(file+'.csv')).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f,delimiter=';'))

def read(file):
    return json.loads((out/(file+'.json')).read_text())

verses={r['ID']:r for r in read_csv('verse')}
stats=read_csv('stand')
records=read('parallelismen')
lookup={r['ref']:r for r in records}
names,compact=read('suche')
assert len(verses)==7957 and len(read_csv('verse'))==7957
assert [s['Buch'] for s in stats]==codes
assert len(records)==len(lookup)==len(compact)
assert sum(len(r['paare']) for r in records)==len(read_csv('parallelismen'))
assert names==read('woerter') and all(re.fullmatch('G[1-9][0-9]*',k) for k in names)
assert sum(v['TAGNT']=='Keine WH-Zuordnung' for v in verses.values())==17
assert 'Luk.1.46' in verses['Luk.1.47']['TAGNT']
assert '2Co.13.13[' in verses['2Co.13.14']['TAGNT']
assert '3Jn.1.15' in verses['3Jn.1.14']['TAGNT']
assert 'Rev.12.18' in verses['Rev.13.1']['TAGNT']
assert '1Co.13.7' in verses['1Co.13.6']['TAGNT']
used=set()
for r,short in zip(records,compact):
    assert short['ref']==r['ref']
    key,*end=r['ref'].rstrip('ab').split('–')
    last=key.rsplit('.',1)[0]+'.'+end[0] if end else key
    assert r['stelle']==verses[key]['Elb1905']+('–'+end[0] if end else '')
    assert r['a'] in verses[key]['Elberfelder 1905']
    rest=verses[last]['Elberfelder 1905']
    if key==last:rest=rest.split(r['a'],1)[-1]
    assert r['b'] in rest
    assert len(r['paare'])==len(short['pairs'])>=2
    frag=r['paare'][-1]
    assert frag['ebene']=='Fragment'
    for s,ref in [('a',key),('b',last)]:
        assert r['ref'] in verses[ref]['Zuordnungen'].split(', ')
        for word in frag[s]['wort']:
            assert word['id'].split('#')[0] in verses[ref]['TAGNT'].split(' + ')
            assert word['gr'] and word['strong'].startswith('G')
    for p in r['paare'][:-1]:
        tags=[]
        for s in 'ab':
            assert all(w in frag[s]['wort'] for w in p[s]['wort'])
            tags.append([w['strong'] for w in p[s]['wort']])
            used.update(tags[-1])
        assert (tags[0]==tags[1])==(p['art']=='Wiederholung'),r['ref']
assert used==set(names)
for s in stats:
    book=s['Buch']+'.'
    vs=[v for k,v in verses.items() if k.startswith(book)]
    assert int(s['Verse'])==len(vs)
    assert int(s['Verse mit Zuordnung'])==sum(bool(v['Zuordnungen']) for v in vs)>0
    assert int(s['Analysen'])==sum(r.startswith(book) for r in lookup)>0
for v in read_csv('sichtung'):
    assert not verses[v['ID']]['Zuordnungen']
    assert v['Vorschlag A']+' '+v['Vorschlag B']==verses[v['ID']]['Elberfelder 1905']
assert [lookup['Luk.1.47']['paare'][0][s]['wort'][0]['strong'] for s in 'ab']==['G5590','G4151']
assert [lookup['Jas.2.26']['paare'][1][s]['wort'][0]['strong'] for s in 'ab']==['G4151','G2041']
print('NT',len(verses),len(records),len(names))

report=read_csv('pruefung')
reviewed={r['ID'] for r in report}
assert len(report)==len(reviewed)==478
assert reviewed.isdisjoint(r['ID'] for r in read_csv('sichtung'))
approved={r['ID'] for r in report if r['Entscheidung']=='Aufgenommen'}
assert len(approved)==299
assert approved=={line.split('|')[0] for line in Path('nt-auswahl.txt').read_text().splitlines()}
for r in report:
    key=r['ID']
    assert r['Vorschlag A']+' '+r['Vorschlag B']==verses[key]['Elberfelder 1905']
    assert r['Grund']
    if key in approved:
        assert [r['Teil A'],r['Teil B'],r['Grund']]==[lookup[key][x] for x in ('a','b','grund')]
    else:
        assert r['Entscheidung']=='Nicht aufgenommen' and not verses[key]['Zuordnungen']
for s in stats:
    keys={k for k in reviewed if k.startswith(s['Buch']+'.')}
    assert int(s['Geprüft'])==len(keys)
    assert int(s['Aufgenommen'])==len(keys & approved)
    assert int(s['Nicht aufgenommen'])==len(keys - approved)
assert any([[w['strong'] for w in p[s]['wort']] for s in 'ab']==[['G4653'],['G4639','G2288']]
           for p in lookup['Mat.4.16']['paare'])
assert any([p[s]['glosse'] for s in 'ab']==['Frucht','Milch'] for p in lookup['1Co.9.7']['paare'])
