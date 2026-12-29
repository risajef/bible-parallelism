"""Neues Testament. Elberfelder 1905 und TAGNT mit WH-Markierung."""
import csv, json, re, hashlib, sys, unicodedata
from pathlib import Path
from collections import defaultdict, Counter
from expand import types, part, pair
from psalms import manual_links
from jesaja import excerpt

codes='Mat Mrk Luk Jhn Act Rom 1Co 2Co Gal Eph Php Col 1Th 2Th 1Ti 2Ti Tit Phm Heb Jas 1Pe 2Pe 1Jn 2Jn 3Jn Jud Rev'.split()
out=Path('data/nt')
files={'Mat-Jhn':'d4c0c820fdf9f2b450c9f96ce6103d6875028affd2e44094d753f1329ca1fd85',
       'Act-Rev':'122040eeeaeba50d6abbf67b39cacaff687211bda69b080e5d53927c830d9968'}
variant_lemmas={'G4653':'σκοτία','G5342':'φέρω','G1909':'ἐπί','G5399':'φοβέω','G302':'ἄν',
    'G1325':'δίδωμι','G3768':'οὔπω','G142':'αἴρω','G1519':'εἰς','G3588':'ὁ','G225':'ἀλήθεια',
    'G3956':'πᾶς','G191':'ἀκούω','G1537':'ἐκ','G1398':'δουλεύω','G3303':'μέν','G3767':'οὖν',
    'G1065':'γέ','G266':'ἁμαρτία','G846':'αὐτός','G165':'αἰών'}

def sources(elb,folder,reviewed=()):
    books=json.load(open(elb))['books'][39:66]
    de={f"{code}.{c['chapter']}.{v['verse']}":re.sub(r'\(G\d+:\d+\)\s*','',v['text']).strip()
        for code,b in zip(codes,books) for c in b['chapters'] for v in c['verses']}
    gr=defaultdict(list)
    for file,digest in files.items():
        path=Path(folder)/(file+'.txt')
        assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
        for line in path.open():
            x=line.split('\t')
            if len(x)<12:continue
            editions=x[5].split('+')
            primary='WH' in editions
            if not primary and 'WH' not in x[5]+x[6]:continue
            m=re.match(r'\w+\.\d+\.\d+',x[0])
            if not m:continue
            key=m[0]
            if not primary and key not in reviewed:continue
            if not primary and not any(re.fullmatch(r'WH[»«]\d+',e) for e in editions):
                # Bei abweichender Wortwahl nennt TAGNT die WH-Lesart im Variantenfeld.
                for variant in x[6].split(' ¦ '):
                    reading,sep,versions=variant.partition(' in: ')
                    if not sep or 'WH' not in versions.split('+'):continue
                    forms,_,tags=reading.rpartition(' - ')
                    forms=forms.split(' (')[0].split()
                    tags=tags.split(' + ')
                    assert len(forms)==len(tags),(key,variant)
                    for form,tag in zip(forms,tags):
                        strong,morph=tag.split('=')
                        number='G'+str(int(re.match(r'G(\d+)',strong)[1]))
                        gr[key].append(dict(id=x[0],gr=unicodedata.normalize('NFC',form),
                            lemma=variant_lemmas[number],morph=morph,strong=number,quelle='TAGNT-Variante WH'))
                    break
                continue
            if key=='2Co.13.12' and '[13.13]' in x[0]:key='2Co.13.13'
            elif key=='2Co.13.13':key='2Co.13.14'
            elif key=='3Jn.1.15':key='3Jn.1.14'
            elif key=='Rev.12.18':key='Rev.13.1'
            assert key in de,key
            form=unicodedata.normalize('NFC',x[1].split(' (')[0].strip('.,··;:¶[]“”!? '))
            gr[key].append(dict(id=x[0],gr=form,lemma=x[4].split('=')[0],morph=x[3].partition('=')[2],
                                strong='G'+str(int(re.match(r'G(\d+)',x[11])[1]))))
    return books,de,gr

def align_refs(gr):
    # Deutsche Versgrenzen innerhalb von TAGNT-Einheiten
    for a,b,n in [('Php.2.7','Php.2.8',10),('Luk.1.46','Luk.1.47',3)]:
        gr[b]=gr[a][n:]+gr[b];gr[a]=gr[a][:n]
    for a,b,n in [("1Co.13.6","1Co.13.7",2),("Eph.5.13","Eph.5.14",6),("Col.3.9","Col.3.10",4),
                  ("1Jn.2.13","1Jn.2.14",7)]:
        gr[a]+=gr[b][:n];gr[b]=gr[b][n:]

def analyses(de,gr):
    types['w']='Wiederholung'
    for line in (Path('nt-stellen.txt').read_text()+'\n'+Path('nt-auswahl.txt').read_text()).splitlines():
        if not line:continue
        name,*items=line.split('|')
        key,*end=name.rstrip('ab').split('-')
        try:
            if end:
                other=key.rsplit('.',1)[0]+'.'+end[0]
                A,B=gr[key],gr[other]
                a,b=de[key],de[other]
                t,note,spec=items
                links=manual_links(spec,A,B,A,B)
            else:
                a,b,A,B,t,note,links=excerpt(de[key],gr[key],items)
        except Exception:
            print(name,de[key],len(gr[key]))
            raise
        for p in links:
            p['ebene']='Wortgruppe' if max(len(p[s]['wort']) for s in 'ab')>1 else 'Wort'
            same=[w['strong'] for w in p['a']['wort']]==[w['strong'] for w in p['b']['wort']]
            assert same==(p['art']=='Wiederholung'),name
        yield name,a,b,A,B,t,note,links

def save_csv(file,header,rows):
    with (out/(file+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f,delimiter=';')
        w.writerow(header)
        w.writerows(rows)

def save_json(file,data):
    (out/(file+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

def candidates(words,text):
    # Nur Prüfliste. Mindestens zwei wiederholte Inhaltswörter an einer Zäsur.
    def content(side):
        return {w['strong'] for w in side if w['morph'].startswith(('V-','N-','A-'))
                and w['strong'] not in {'G1510','G3004','G1096','G3956','G3778'}}
    best=None
    for m in re.finditer(r'(?<=[;,:.!?]) +| (?=(?:und|aber|sondern|so|denn) )',text):
        a,b=text[:m.start()],text[m.end():]
        if min(len(a.split()),len(b.split()))<3:continue
        ratio=len(a.split())/len(text.split())
        if not .23<=ratio<=.77:continue
        for i in range(3,len(words)-2):
            diff=abs(i/len(words)-ratio)
            if diff>.10:continue
            repeated=content(words[:i])&content(words[i:])
            if len(repeated)<2:continue
            score=len(repeated)-diff+(.15 if a.endswith(';') else 0)
            if not best or best[0]<score:best=(score,a,b,', '.join(sorted(repeated)))
    return best

def build(elb,folder):
    out.mkdir(exist_ok=True)
    with open('nt-pruefung.csv',encoding='utf-8-sig') as f:
        header,*decisions=csv.reader(f,delimiter=';')
    done={r[1] for r in decisions}
    approved={r[1] for r in decisions if r[-1]=='a'}
    assert len(done)==len(decisions)
    assert approved=={line.split('|')[0] for line in Path('nt-auswahl.txt').read_text().splitlines()}
    books,de,gr=sources(elb,folder,approved)
    align_refs(gr)
    titles={k:v['name'] for k,v in zip(codes,books)}
    def ref(key):
        book,c,n=key.split('.')
        return f'{titles[book]} {c},{n}'
    records=[]
    index=defaultdict(list)
    labels=defaultdict(Counter)
    labels_extra={'G5460':'hell / licht','G4639':'Schatten','G3588':'der / die / das','G5259':'unter','G2906':'Geschrei','G4192':'Schmerz','G5315':'essen','G2573':'gut','G2776':'Haupt','G1137':'Ecke','G1849':'Vollmacht',
                  'G4567':'Satan','G4995':'Besonnenheit','G5485':'Gnade','G5590':'Leben / Seele',
                  'G26':'Liebe','G622':'verlieren / umkommen','G4151':'Geist','G25':'lieben','G4102':'Glaube'}
    for name,a,b,A,B,t,note,links in analyses(de,gr):
        key,*end=name.rstrip('ab').split('-')
        name=name.replace('-','–')
        index[key].append(name)
        if end:index[key.rsplit('.',1)[0]+'.'+end[0]].append(name)
        for p in links:
            for s in 'ab':
                u=p[s]
                for w in u['wort']:
                    variants=labels[w['strong']]
                    if len(u['wort'])==1:variants[u['glosse']]+=1
        frag=pair(part('Teil A',A),part('Teil B',B),types[t])
        frag['ebene']='Fragment'
        records.append(dict(ref=name,stelle=ref(key)+('–'+end[0] if end else ''),a=a,b=b,
            typ=types[t],grund=note,sicherheit='mittel',methode='Verspaar' if end else 'Einzelanalyse',paare=links+[frag]))
    names={}
    for k,v in sorted(labels.items(),key=lambda kv:int(kv[0][1:])):
        assert v or k in labels_extra,k
        names[k]=labels_extra[k] if k in labels_extra else v.most_common(1)[0][0]
    records.sort(key=lambda r:(codes.index(r['ref'].split('.')[0]),*map(int,re.findall(r'\d+',r['ref'].split('.',1)[1]))))
    save_json('parallelismen',records)
    save_json('woerter',names)
    def side(u):
        return [u['glosse'],[[w['strong'],w['gr'],w['lemma']] for w in u['wort']]]
    compact=[]
    pairs=[]
    for r in records:
        row={k:v for k,v in r.items() if k!='paare'}
        row['pairs']=[]
        for p in r['paare']:
            row['pairs'].append([p['art'],p['ebene'],side(p['a']),side(p['b'])])
            cells=[r['stelle'],r['ref'],r['a'],r['b'],r['typ'],p['ebene'],p['art']]
            for s in 'ab':
                u=p[s]
                cells.extend([u['glosse'],' '.join(w['gr'] for w in u['wort']),' '.join(w['strong'] for w in u['wort'])])
            pairs.append(cells+[r['grund']])
        compact.append(row)
    save_json('suche',[names,compact])
    save_csv('parallelismen',['Stelle','ID','Teil A','Teil B','Parallelismus','Ebene','Beziehung',
             'Deutsch A','Griechisch A','Strong A','Deutsch B','Griechisch B','Strong B','Begründung'],pairs)
    stats=[]
    pending=[]
    verses=[]
    for code,book in zip(codes,books):
        keys=[k for k in de if k.startswith(code+'.')]
        start=len(pending)
        for key in keys:
            words=gr.get(key,[])
            ids=list(dict.fromkeys(w['id'].split('#')[0] for w in words))
            verses.append([ref(key),key,' + '.join(ids) or 'Keine WH-Zuordnung',de[key],', '.join(index[key])])
            if key not in done and not index[key] and words:
                match=candidates(words,de[key])
                if match:pending.append([ref(key),key,*match[1:]])
        stats.append([code,book['name'],len(book['chapters']),len(keys),sum(bool(index[k]) for k in keys),
                      sum(r['ref'].startswith(code+'.') for r in records),len(pending)-start])
        reviewed={k for k in keys if k in done}
        stats[-1].extend([len(reviewed),len(reviewed & approved),len(reviewed - approved)])
    reasons={
        'liste':'Aufzählung oder feste Formel ohne hinreichend deutliches paralleles Aussagenpaar.',
        'bericht':'Die Wiederholung verbindet Teile eines Berichts oder einer Beschreibung. Ein eigenständiges Aussagenpaar ist unsicher.',
        'rede':'Die Wiederholung erklärt sich durch die Aufnahme einer Äußerung im Dialog oder Bericht.',
        'logik':'Die Wiederholung führt den Gedankengang fort. Ein paralleler Aufbau der Aussagen ist zu unsicher.'}
    report=[]
    by_id={r['ref']:r for r in records}
    for place,key,x,y,strong,choice in decisions:
        assert place==ref(key) and x+' '+y==de[key],key
        assert bool(index[key])==(choice=='a'),key
        r=by_id.get(key)
        reason=r['grund'] if r else reasons[choice]
        if key.startswith('Mat.1.') and not r:reason='Wiederkehrende Zeugungsformel im Stammbaum.'
        report.append([place,key,x,y,strong,'Aufgenommen' if r else 'Nicht aufgenommen',
                       reason,r['a'] if r else '',r['b'] if r else ''])
    save_csv('pruefung',header[:-1]+['Entscheidung','Grund','Teil A','Teil B'],report)
    save_csv('verse',['Elb1905','ID','TAGNT','Elberfelder 1905','Zuordnungen'],verses)
    save_csv('stand',['Buch','Titel','Kapitel','Verse','Verse mit Zuordnung','Analysen','Prüfvorschläge','Geprüft','Aufgenommen','Nicht aufgenommen'],stats)
    save_csv('sichtung',['Stelle','ID','Vorschlag A','Vorschlag B','Wiederholte Strong-Nummern'],pending)
    print(len(de),len(records),len(names),len(pending),sum(r[4] for r in stats),Counter(p['ebene'] for r in records for p in r['paare']))

if __name__=='__main__':
    build(sys.argv[1],sys.argv[2])
