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

ps=rows('psalmen-verse')
assert len(ps)==len({v['Elb1905'] for v in ps})==2461
P=[r for r in data if r['mt'].startswith('Ps.')]
assert set(range(1,151))=={int(r['mt'].split('.')[1]) for r in P}
names,compact=json.loads(Path('data/suche.json').read_text())
assert len(compact)==len(data)
assert all(k==r['mt'] for k,r in zip((v['mt'] for v in compact),data))
lookup={v['Elb1905']:v for v in ps}
for r in P:
    c,n,*end=map(int,re.findall(r'\d+',r['stelle']))
    a=lookup[f'Psalm {c},{n}']
    assert r['mt'] in a['Zuordnungen']
    if end:
        b=lookup[f'Psalm {c},{end[0]}']
        assert r['mt'] in b['Zuordnungen'] and a['Elberfelder 1905'].endswith(r['a']) and b['Elberfelder 1905'].endswith(r['b'])
    else:
        assert a['Elberfelder 1905'].endswith(r['a']+' '+r['b']),r['mt']
    for p in r['paare']:
        if p['ebene'] in ('Wort','Wortgruppe'):
            for s in 'ab':
                assert all(w['strong'] in names for w in p[s]['wort'] if w['strong'])
    fr=[p for p in r['paare'] if p['ebene']=='Fragment']
    if fr:
        for s in 'ab':
            assert all(w in fr[0][s]['wort'] for p in r['paare'] for w in p[s]['wort'])
assert {r['stelle']:r['mt'] for r in P}['Psalm 51,10']=='Ps.51.12'
print(len(P),collections.Counter(r['sicherheit'] for r in P),collections.Counter(r['methode'] for r in P),len(names))
print(collections.Counter(p['ebene'] for r in P for p in r['paare']))

job=rows('hiob-verse')
assert len(job)==len({v['Elb1905'] for v in job})==1070
J=[r for r in data if r['mt'].startswith('Job.')]
assert {int(r['stelle'].split(',')[0][5:]) for r in J if r['methode']=='Einzelanalyse'}==set(range(1,43))
lookup={v['Elb1905']:v for v in job}
assert lookup['Hiob 41,1']['MT']=='Job.40.25'
assert lookup['Hiob 41,9']['MT']=='Job.41.1'
for r in J:
    c,n,*end=map(int,re.findall(r'\d+',r['stelle']))
    v=lookup[f'Hiob {c},{n}']
    assert r['mt'] in v['Zuordnungen']
    text=v['Elberfelder 1905']
    if end:
        v=lookup[f'Hiob {c},{end[0]}']
        assert r['mt'] in v['Zuordnungen']
        text+=' '+v['Elberfelder 1905']
    assert r['a']+' '+r['b'] in text,r['mt']
    main=r['paare'][-1]
    assert main['ebene']=='Fragment'
    for p in r['paare'][:-1]:
        for s in 'ab':
            assert all(w in main[s]['wort'] for w in p[s]['wort']),r['mt']
            if p['ebene']!='Form':assert all(w['strong'] in names for w in p[s]['wort'] if w['strong'])
        if p['art']=='Wiederholung':
            assert [w['strong'] for w in p['a']['wort']]==[w['strong'] for w in p['b']['wort']]
used={k for r in compact for _,level,a,b in r['pairs'] if level in ['Wort','Wortgruppe'] and all(any(w[0] for w in u[1]) for u in [a,b]) for u in [a,b] for k,f in u[1] if k}
print(len(J),collections.Counter(p['ebene'] for r in J for p in r['paare']),len(used))

isa=rows('jesaja-verse')
assert len(isa)==len({v['Elb1905'] for v in isa})==1292
I=[r for r in data if r['mt'].startswith('Isa.')]
assert {int(r['stelle'].split(',')[0][7:]) for r in I if r['methode']=='Einzelanalyse'}==set(range(1,67))
lookup={v['Elb1905']:v for v in isa}
for k,mt in [('9,1','8.23'),('9,6','9.5'),('63,19','63.19a'),('64,1','63.19b'),('64,12','64.11')]:
    assert lookup['Jesaja '+k]['MT']=='Isa.'+mt
for r in I:
    c,n,*end=map(int,re.findall(r'\d+',r['stelle']))
    v=lookup[f'Jesaja {c},{n}']
    assert r['mt'] in v['Zuordnungen']
    text=v['Elberfelder 1905']
    if end:
        v=lookup[f'Jesaja {c},{end[0]}']
        assert r['mt'] in v['Zuordnungen']
        text+=' '+v['Elberfelder 1905']
    assert r['a'] in text and r['b'] in text[text.index(r['a'])+len(r['a']):],r['mt']
    main=r['paare'][-1]
    assert main['ebene']=='Fragment'
    for p in r['paare'][:-1]:
        for s in 'ab':
            assert all(w in main[s]['wort'] for w in p[s]['wort']),r['mt']
            if p['ebene']!='Form':assert all(w['strong'] in names for w in p[s]['wort'] if w['strong'])
        if p['art']=='Wiederholung':
            assert [w['strong'] for w in p['a']['wort']]==[w['strong'] for w in p['b']['wort']],r['mt']
print(len(I),collections.Counter(p['ebene'] for r in I for p in r['paare']),collections.Counter((r['methode'],r['sicherheit']) for r in I))

lam=rows('klagelieder-verse')
lookup={v['Elb1905']:v for v in lam}
assert len(lam)==len(lookup)==154
L=[r for r in data if r['mt'].startswith('Lam.')]
assert {int(r['mt'].split('.')[1]) for r in L}==set(range(1,6))
for r in L:
    c,n,*end=map(int,re.findall(r'\d+',r['stelle']))
    v=lookup[f'Klagelieder {c},{n}']
    assert r['mt'] in v['Zuordnungen']
    text=v['Elberfelder 1905']
    if end:
        v=lookup[f'Klagelieder {c},{end[0]}']
        assert r['mt'] in v['Zuordnungen']
        text+=' '+v['Elberfelder 1905']
    assert r['a'] in text and r['b'] in text[text.index(r['a'])+len(r['a']):],r['mt']
    main=r['paare'][-1]
    assert main['ebene']=='Fragment'
    for p in r['paare'][:-1]:
        for s in 'ab':
            assert all(w in main[s]['wort'] for w in p[s]['wort']),r['mt']
            if p['ebene']!='Form':assert all(w['strong'] in names for w in p[s]['wort'] if w['strong'])
        if p['art']=='Wiederholung':
            assert [w['strong'] for w in p['a']['wort']]==[w['strong'] for w in p['b']['wort']],r['mt']
print(len(L),sum('–' in r['mt'] for r in L),collections.Counter(r['sicherheit'] for r in L),collections.Counter(p['ebene'] for r in L for p in r['paare']),len(used))

for code,title,count,chapters in [('Song','Hohelied',117,8),('Amos','Amos',146,9),('Hos','Hosea',197,14),('Mic','Micha',105,7),
                                 ('Jer','Jeremia',1364,52),('Hab','Habakuk',56,3),('Eccl','Prediger',222,12),
                                 ('Joel','Joel',73,3),('Nah','Nahum',47,3),('Zeph','Zephanja',53,3),
                                 ('Obad','Obadja',21,1),('Jonah','Jona',48,4),('Zech','Sacharja',211,14),
                                 ('Hag','Haggai',38,2),('Mal','Maleachi',55,4),('Ezek','Hesekiel',1273,48),
                                 ('Deut','5. Mose',959,34),('Exod','2. Mose',1213,40),('2Sam','2. Samuel',695,24),
                                 ('Gen', '1. Mose', 1533, 50),
                                 ('Lev', '3. Mose', 859, 27),
                                 ('Num', '4. Mose', 1288, 36),
                                 ('Josh', 'Josua', 658, 24),
                                 ('Judg', 'Richter', 618, 21),
                                 ('Ruth', 'Rut', 85, 4),
                                 ('1Sam', '1. Samuel', 810, 31),
                                 ('1Kgs', '1. Könige', 816, 22),
                                 ('2Kgs', '2. Könige', 719, 25),
                                 ('1Chr', '1. Chronik', 942, 29),
                                 ('2Chr', '2. Chronik', 822, 36),
                                 ('Ezra', 'Esra', 280, 10),
                                 ('Neh', 'Nehemia', 406, 13),
                                 ('Esth', 'Ester', 167, 10),
                                 ('Dan', 'Daniel', 357, 12)]:
    verses=rows(title.lower().replace('. ','-')+'-verse')
    lookup={v['Elb1905']:v for v in verses}
    assert len(lookup)==len({v['MT'] for v in verses})==count
    records=[r for r in data if r['mt'].startswith(code+'.')]
    assert {int(v.split(',')[0].split()[-1]) for v in lookup}==set(range(1,chapters+1))
    assert records
    if code not in ('Jer','Deut','Exod','2Sam') + ('Gen', 'Lev', 'Num', 'Josh', 'Judg', 'Ruth', '1Sam', '1Kgs', '2Kgs', '1Chr', '2Chr', 'Ezra', 'Neh', 'Esth', 'Dan'):
        assert {int(r['stelle'].split(',')[0].split()[-1]) for r in records}==set(range(1,chapters+1))
    for r in records:
        c,n,*tail=map(int,re.findall(r'\d+',r['stelle'][len(title):]))
        vs=[lookup[f'{title} {c},{v}'] for v in [n,*tail]]
        assert all(r['mt'] in v['Zuordnungen'].split(', ') for v in vs)
        assert r['mt'].split('–')[0].rstrip('ab')==vs[0]['MT']
        if tail:assert r['mt'].split('–')[1]==vs[-1]['MT'].split('.')[-1]
        text=vs[0]['Elberfelder 1905']
        assert r['a'] in text and r['b'] in (vs[-1]['Elberfelder 1905'] if tail else text[text.index(r['a'])+len(r['a']):]),r['mt']
        main=r['paare'][-1]
        assert main['ebene']=='Fragment'
        for p in r['paare'][:-1]:
            for s in 'ab':
                assert all(w in main[s]['wort'] for w in p[s]['wort']),r['mt']
                if p['ebene']!='Form':assert all(w['strong'] in names for w in p[s]['wort'] if w['strong'])
            if p['art']=='Wiederholung':
                assert [w['strong'] for w in p['a']['wort']]==[w['strong'] for w in p['b']['wort']],r['mt']
    print(title,len(records))
assert sum(r['typ']=='Zahlenfolge' and r['mt'].startswith('Amos.') for r in data)==8

byref={r['mt']:r for r in data}
for n in range(2,9):
    for suffix in 'ab':
        r=byref[f'Eccl.3.{n}{suffix}']
        assert any(p['art']=='Gegensatz' for p in r['paare'][:-1])
for key,stelle in [('Jer.9.22','Jeremia 9,23'),('Eccl.5.1','Prediger 5,2'),('Eccl.6.12','Prediger 6,12')]:
    assert byref[key]['stelle']==stelle

for key,stelle in [('Joel.3.1','Joel 2,28'),('Joel.4.10','Joel 3,10'),('Nah.2.1a','Nahum 1,15'),('Nah.2.10','Nahum 2,9'),('Zeph.3.14–17','Zephanja 3,14–17')]:
    assert byref[key]['stelle']==stelle
assert any(p['a']['wort'][0]['strong']=='H2472' and p['b']['wort'][0]['strong']=='H2384'
           for p in byref['Joel.3.1']['paare'][:-1])

for key,stelle in [('Obad.1.15a','Obadja 1,15'),('Jonah.2.3','Jona 2,2'),('Jonah.2.5–8','Jona 2,4–7'),
                   ('Zech.2.2–4','Sacharja 1,19–21'),('Zech.2.9','Sacharja 2,5'),('Zech.3.4','Sacharja 3,4')]:
    assert byref[key]['stelle']==stelle
assert any(p['a']['wort'][0]['strong']=='H6030' and p['b']['wort'][0]['strong']=='H8085'
           for p in byref['Jonah.2.3']['paare'][:-1])

for key,stelle in [('Mal.3.24','Maleachi 4,6'),('Ezek.21.15','Hesekiel 21,10'),('Ezek.21.31a','Hesekiel 21,26')]:
    assert byref[key]['stelle']==stelle
for book,ref,mt in [('hesekiel','Hesekiel 20,45','Ezek.21.1'),('maleachi','Maleachi 4,1','Mal.3.19')]:
    assert next(v['MT'] for v in rows(book+'-verse') if v['Elb1905']==ref)==mt
for key in ('Ezek.18.31','Ezek.36.26a','Ezek.11.19a'):
    assert any([p[s]['wort'][0]['strong'] for s in 'ab']==['H3820','H7307'] for p in byref[key]['paare'][:-1])

for key,stelle in [('Deut.32.1','5. Mose 32,1'),('Exod.15.13','2. Mose 15,13'),('2Sam.19.1','2. Samuel 18,33')]:
    assert byref[key]['stelle']==stelle

# Alle Bücher und beide Zählungen, auch an nicht deckungsgleichen Versgrenzen.
stand=rows('stand')
assert len(stand)==len({r['mt'].split('.')[0] for r in data})==39
assert sum(int(v['Verse']) for v in stand)==23145
suggestions=rows('sichtung')
assert len(suggestions)==sum(int(v['Weitere Prüfvorschläge']) for v in stand)
for v in stand:
    book=v['Buch']
    assigned={(r['stelle'].split(',')[0],n) for r in data if r['mt'].startswith(book+'.')
              for n in r['stelle'].split(',')[1].split('–')}
    assert len(assigned)==int(v['Verse mit Zuordnung']),book
    for s in suggestions:
        if s['MT'].startswith(book+'.'):
            assert s['Vorschlag A'] and s['Vorschlag B']
            assert (s['Stelle'].split(',')[0],s['Stelle'].split(',')[-1]) not in assigned
for file,ref,mt in [
        ('4-mose','4. Mose 26,1','Num.25.19 + Num.26.1'),
        ('1-samuel','1. Samuel 20,42','1Sam.20.42 + 1Sam.21.1'),
        ('1-könige','1. Könige 22,43','1Kgs.22.43 + 1Kgs.22.44'),
        ('2-könige','2. Könige 12,1','2Kgs.12.2'),
        ('1-chronik','1. Chronik 12,4','1Chr.12.4 + 1Chr.12.5'),
        ('nehemia','Nehemia 7,68',''),('nehemia','Nehemia 7,69','Neh.7.68'),
        ('daniel','Daniel 4,3','Dan.3.33')]:
    assert next(v['MT'] for v in rows(file+'-verse') if v['Elb1905']==ref)==mt
assert any(p['art']=='Entsprechung' and [p[s]['wort'][0]['strong'] for s in 'ab']==['H3556','H7626']
           for p in byref['Num.24.17b']['paare'])

audit=rows('pruefung')
checked={r['MT'] for r in audit}
assert len(audit)==len(checked)==311
assert checked.isdisjoint(r['MT'] for r in suggestions)
approved={r['MT'] for r in audit if r['Entscheidung']=='Aufgenommen'}
assert len(approved)==111
assert approved=={l.split('|')[0] for l in Path('at-auswahl.txt').read_text().splitlines()}
lookup={r['mt']:r for r in data}
originals={v['MT']:v for path in Path('data').glob('*verse.csv') for v in rows(path.stem) if v['MT'] in checked}
for r in audit:
    k=r['MT']
    assert originals[k]['Elb1905']==r['Stelle']
    assert originals[k]['Elberfelder 1905']==r['Vorschlag A']+' '+r['Vorschlag B']
    assert r['Grund']
    if k in approved:
        assert [r['Teil A'],r['Teil B'],r['Grund']]==[lookup[k][x] for x in ('a','b','grund')]
        for p in lookup[k]['paare'][:-1]:
            left,right=([w['strong'] for w in p[s]['wort']] for s in 'ab')
            assert all(left+right) and (left==right)==(p['art']=='Wiederholung'),k
    else:
        assert r['Entscheidung']=='Nicht aufgenommen' and originals[k]['Zuordnungen']=='Kein Paar ausgewiesen'
for s in stand:
    keys={k for k in checked if k.startswith(s['Buch']+'.')}
    assert int(s['Geprüft'])==len(keys)
    assert int(s['Aufgenommen'])==len(keys & approved)
    assert int(s['Nicht aufgenommen'])==len(keys - approved)
assert any(p['art']=='Gegensatz' and [p[s]['wort'][0]['strong'] for s in 'ab']==['H216','H2822']
           for p in lookup['Gen.1.5']['paare'])
assert lookup['Jer.9.16']['stelle']=='Jeremia 9,17'
