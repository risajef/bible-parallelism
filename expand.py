import re,json,csv
from pathlib import Path
from collections import Counter
types=dict(s='Ähnlichkeit',p='Präzisierung',g='Gegensatz',e='Ergänzung',f='Folge',b='Begründung',v='Vergleich',k='Steigerung',n='Zahlenfolge')
relations={'!':'Gegensatz',':':'Ähnlichkeit','~':'Entsprechung','=':'Wiederholung'}
lex={}
def load_lex(path):
 for line in open(path):
    typ,rest=line.strip().split(' ',1)
    groups=[{int(p.split('=')[0]):p.split('=')[1].replace('_',' ') for p in side.split()} for side in rest.split(' | ')]
    for x,a in groups[0].items():
        for y,b in groups[-1].items():
            if x!=y:
                lex.setdefault((x,y),(typ,a,b))
                lex.setdefault((y,x),(typ,b,a))
load_lex('wortfelder.txt')
# Bei diesen Versen fehlt der Atnach oder die untersuchte Zäsur liegt an anderer Stelle.
cuts={'1.21':3,'2.11':3,'3.15':3,'7.7':2,'8.13':4,'8.23':2,'8.33':3,'13.20':4,'16.19':5,'22.3':4,'22.25':3,'24.10':3,'28.8':4,'25.13':4,'20.12':4,'31.7':3,'1.22':5,'1.27':3,'4.5':2,'6.10':2,'6.13':2,'6.14':2,'6.17':2,'6.22':3,'6.23':3,'7.12':2,'8.16':4,'23.29':6,'23.35':3,'24.12':11,'24.31':4,'24.33':2,'30.14':3,'30.17':6,'30.19':7,'31.2':2,'31.12':2,'17.15':2}
def code(w):
    return int(w['strong'][1:]) if w['strong'] else 0
def part(s,words):
    return dict(glosse=s,wort=words)
def pair(a,b,art):
    return dict(a=a,b=b,art=art)
def align(A,B,ref):
    used=set()
    result=[]
    def append(x,y,t,a,b):
        if x['id'] in used or y['id'] in used:return
        used.update([x['id'],y['id']])
        result.append(pair(part(a,[x]),part(b,[y]),relations[t]))
    for x in A:
        for y in B:
            i=code(x)
            if i and i==code(y) and x['lemma'].split('/')[-1]==y['lemma'].split('/')[-1] and i not in (853,854,413,5921,3588,834,5704,4480,1931,1992,518,589,859,3605,1571,3651,589,6440,2007,1961,637,369):
                append(x,y,'=','gleiches Lemma','gleiches Lemma')
    for t in '!:~':
        for x in A:
            for y in B:
                z=lex.get((code(x),code(y)))
                if z and z[0]==t:append(x,y,*z)
    return result
def explain(t,links):
    base={'s':'B formuliert den Gedanken von A mit verwandten Ausdrücken neu.',
          'p':'B bestimmt die Aussage von A genauer.',
          'e':'B fügt dem ersten Gedanken einen weiteren Aspekt hinzu.',
          'g':'B stellt der ersten Aussage eine gegensätzliche Situation oder Bewertung gegenüber.',
          'f':'B nennt die Folge oder das erwartete Ergebnis von A.',
          'b':'B gibt einen Grund für die erste Aussage an.',
          'k':'B verstärkt die erste Aussage in Umfang oder Wirkung.',
          'v':'Die beiden Glieder veranschaulichen einander durch einen Vergleich.',
          'n':'Die zweite Zahl erhöht die erste um eins und leitet die Aufzählung ein.'}[t]
    for z in sorted(links,key=lambda z:z['art']=='Wiederholung'):
        a,b=z['a']['glosse'],z['b']['glosse']
        if z['art']=='Wiederholung':
            return base+' Das wiederholte Lemma '+z['a']['wort'][0]['strong']+' verbindet beide Glieder.'
        return base+' '+{'Gegensatz':f'„{a}“ und „{b}“ bilden einen Kontrast.','Ähnlichkeit':f'„{a}“ und „{b}“ greifen ein ähnliches Bedeutungsfeld auf.','Entsprechung':f'„{a}“ und „{b}“ nehmen vergleichbare Rollen ein.'}[z['art']]
    return base
details={line.split('|')[0]:line.strip().split('|')[1:] for line in open('details.txt')}
def special(ref,A,B):
    note,items=details[ref]
    result=[]
    def segment(n,words,gloss):
        lo,*hi=map(int,n.split('-'))
        seq=words[lo-1:hi[0] if hi else lo]
        assert seq and (not hi or hi[0]<=len(words)),(ref,n)
        return part(gloss,seq)
    for item in items.split(';'):
        ij,gloss=item.split(' ',1)
        l,t,r=re.split('([=:!~])',ij)
        a,b=gloss.split('/')
        result.append(pair(segment(l,A,a),segment(r,B,b),relations[t]))
    return note,result

def structural(A,B,links):
    used={w['id'] for p in links for side in 'ab' for w in p[side]['wort']}
    def pos(w):
        parts=w['morph'][1:].split('/')
        return next((p[0] for p in parts if p and p[0] in 'VNA'),'')
    left,right=[[w for w in side if pos(w) and w['strong']] for side in (A,B)]
    def pattern(words):
        return ''.join(map(pos,words))
    names={'V':'Verb','N':'Nomen','A':'Adjektiv'}
    candidates=[]
    if len(left)==len(right) and len(left)>=2 and pattern(left)==pattern(right):
        candidates=list(zip(left,right))
    else:
        for tag in names:
            x,y=[[w for w in side if pos(w)==tag] for side in (left,right)]
            if len(x)==len(y)==1:candidates.append((x[0],y[0]))
    for x,y in candidates:
        if x['id'] in used or y['id'] in used:continue
        name=names[pos(x)]
        item=pair(part(name,[x]),part(name,[y]),'Gleiche Wortart')
        item['ebene']='Form'
        links.append(item)

def expand(D,book,root,psbook,psroot,jobbook,jobroot,isabook,isaroot,lambook,lamroot,books):
    german={f"{c['chapter']}.{v['verse']}":v['text'].strip() for c in book['chapters'] for v in c['verses']}
    heb={}
    for v in root.iterfind('.//{*}verse'):
        key=v.get('osisID')[5:]
        heb[key]=[]
        for w in v.findall('{*}w'):
            m=re.search(r'\d+',w.get('lemma'))
            heb[key].append(dict(morph=w.get('morph',''),id=w.get('id'),he=w.text.replace('/',''),lemma=w.get('lemma'),strong='H'+m.group() if m else ''))
    assert len(heb)==915 and heb.keys()==german.keys()
    for r in D:r['methode']='Einzelanalyse'
    def add(key,t,left,right,A,B,end='',grund=''):
        assert A and B and left and right,key
        ref=key+end
        links=align(A,B,ref)
        if ref=='26.4–5':
            links=[pair(part('Antworte nicht',A[:2]),part('Antworte',B[:1]),'Gegensatz')]+[p for p in links if code(p['a']['wort'][0])!=6030]
        if ref in details:
            grund,links=special(ref,A,B if end else A+B)
        main=pair(part('Teil A',A),part('Teil B',B),types[t])
        main['ebene']='Fragment'
        for p in links:p['ebene']='Wortgruppe' if max(len(p[s]['wort']) for s in 'ab')>1 else 'Wort'
        confidence='hoch' if ref in details else ('mittel' if links or grund else 'niedrig')
        note=grund or explain(t,links)
        if ref not in details and not end:
            structural(A,B,links)
        D.append(dict(mt='Prov.'+ref,stelle='Sprüche '+ref.replace('.',','),a=left,b=right,typ=types[t],
                      grund=note,sicherheit=confidence,
                      methode='Einzelanalyse' if ref in details else ('Verspaar' if end else 'Regelgestützt'),paare=links+[main]))
    skipped=set()
    for line in open('glieder.txt'):
        c,*items=line.split()
        assert len(items)==len(book['chapters'][int(c)-1]['verses']),c
        for n,x in enumerate(items,1):
            key=f'{c}.{n}'
            if x=='-':
                skipped.add(key)
                continue
            text=german[key]
            if '@' in x:
                i=text.index(' '+x[2:].replace('_',' ')+' ')+1
            else:i=list(re.finditer('[,;:!?] ',text))[int(x[1:] or 1)-1].end()
            words=heb[key]
            j=cuts.get(key) or next(h for h,w in enumerate(words,1) if '֑' in w['he'])
            add(key,x[0],text[:i].strip(),text[i:],words[:j],words[j:])
    for line in open('verse.txt'):
        key,t,note=line.strip().split(' ',2)
        c,n=key.split('.')
        start,_,stop=n.partition('–')
        key=c+'.'+start
        nxt=c+'.'+(stop or str(int(start)+1))
        add(key,t,german[key],german[nxt],heb[key],heb[nxt],'–'+nxt.split('.')[1],note)
    index={k:[] for k in german}
    for r in D:
        for p in r['paare']:p.setdefault('ebene','Wortgruppe' if max(len(p[s]['wort']) for s in 'ab')>1 else 'Wort')
        if r['mt'].startswith('Prov.'):
            key,*tail=r['mt'][5:].split('–')
            index[key].append(r['mt'])
            if tail:index[key.split('.')[0]+'.'+tail[0]].append(r['mt'])
    from psalms import add_psalms
    add_psalms(D,psbook,psroot)
    from hiob import add_job
    add_job(D,jobbook,jobroot)
    from jesaja import add_isaiah
    add_isaiah(D,isabook,isaroot)
    from klagelieder import add_lam
    add_lam(D,lambook,lamroot)
    from poetry import add_book
    for args in books:add_book(D,*args)
    assert len(D)==len(set(r['mt'] for r in D))
    D.sort(key=lambda r:(r['mt'].startswith('Ps'),*map(int,re.findall(r'\d+',r['mt']))))
    with open('data/verse.csv','w',encoding='utf-8-sig',newline='') as f:
        out=csv.writer(f,delimiter=';')
        out.writerow(['MT','Elberfelder 1905','Zuordnungen'])
        for k,v in index.items():out.writerow(['Prov.'+k,german[k],', '.join(v) or 'Kein Paar ausgewiesen'])
    print('Verse mit Paar',sum(map(bool,index.values())),Counter(r['typ'] for r in D))
    with open('data/parallelismen.csv','w',encoding='utf-8-sig',newline='') as f:
        out=csv.writer(f,delimiter=';')
        out.writerow('MT Elb1905 Teil_A Teil_B Typ Erklärung Sicherheit Beziehung A Strong_A Hebräisch_A B Strong_B Hebräisch_B Ebene Methode'.split())
        for r in D:
            for p in r['paare']:
                out.writerow([r[k] for k in 'mt stelle a b typ grund sicherheit'.split()]+[p['art']]+[s for u in [p['a'],p['b']] for s in [u['glosse'],*[' '.join(w[key] for w in u['wort']) for key in ['strong','he']]]]+[p['ebene'],r['methode']])
    json.dump(D,open('data/parallelismen.json','w'),ensure_ascii=False,indent=2)
