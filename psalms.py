from collections import Counter,defaultdict
import csv,re
from expand import load_lex,types,part,pair,align,structural,code,relations

def sources(book,root):
    chapters=defaultdict(list)
    for verse in root.iterfind('.//{*}verse'):
        _,c,n=verse.get('osisID').split('.')
        assert int(n)==len(chapters[int(c)])+1
        words=[]
        for w in verse.findall('{*}w'):
            m=re.search(r'\d+',w.get('lemma'))
            words.append(dict(id=w.get('id'),lemma=w.get('lemma'),morph=w.get('morph',''),
                              he=w.text.replace('/',''),strong='H'+m.group() if m else ''))
        chapters[int(c)].append(words)
    rows={}
    for ch in book['chapters']:
        c=ch['chapter']
        offset=len(chapters[c])-len(ch['verses'])+(c==13)
        assert offset in range(3)
        for v in ch['verses']:
            n=v['verse']
            mt=min(n+offset,len(chapters[c]))
            text=v['text'].strip()
            body=text
            words=chapters[c][mt-1]
            if n==1 and offset:
                marker={45:'Es wallt',54:'Gott, durch deinen',63:'Gott, du bist',13:'Bis wann'}.get(c)
                body=text[text.index(marker):] if marker else text.split('. ')[-1]
            if c==13:
                if n==5:words=words[:6]
                if n==6:
                    words=words[6:]
                    body=re.sub(r'^\(H13:5\) ','',text)
            rows[c,n]=(mt,body,words,text)
    assert len(rows)==2461
    return rows

def manual_links(spec,A,B,words,right_words=None):
    links=[]
    for item in spec.split(';'):
        indices,labels=item.split(' ',1)
        i,t,j=re.split('([!~=:])',indices)
        def pick(s,side,label,source):
            out=[]
            for piece in s.split(','):
                a,*b=map(int,piece.split('-'))
                out.extend(source[a-1:b[0] if b else a])
            assert out and all(x in side for x in out),(item,side)
            return part(label,out)
        a,b=labels.split('/')
        links.append(pair(pick(i,A,a,words),pick(j,B,b,right_words or words),relations[t]))
    return links

def split(text,words):
    # Atnach oder Ole we-Jored als möglicher Einschnitt im poetischen Akzentsystem.
    stops=[i for i,w in enumerate(words,1) if '֑' in w['he'] and 2<=i<=len(words)-2]
    if not stops:
        stops=[i for i,w in enumerate(words,1) if '֫' in w['he'] and 2<=i<=len(words)-2]
    if not stops:return
    i=stops[0]
    left=i/len(words)
    candidates=[]
    for m in re.finditer(r'(?<=[,;:!?.]) +| (?=(?:und|aber|denn|noch|oder|sondern|also|als auch) )',text):
        a,b=text[:m.start()],text[m.end():]
        if min(len(a.split()),len(b.split()))<2 or b.startswith(('Sela','-','o Gott,','Jehova,')):continue
        diff=abs(len(a.split())/len(text.split())-left)
        if diff>.175:continue
        score=diff+(0 if a[-1] in ';:!?.' else .045 if a[-1]==',' else .115)
        if b.startswith(('und ','noch ','aber ','denn ','sondern ')):score-=.055
        if re.match(r'^(der|die|das|welche|welcher|welches|daß|wenn) ',b):score+=.075
        candidates.append((score,a,b))
    if candidates:
        score,a,b=min(candidates)
        if re.search(r'[;.!?] Jehova,$',a):
            a,b=a[:-8].strip(),'Jehova, '+b
        if score<.205:return i,a,b

def rule(a,b,links):
    if re.match('(?:aber|sondern|doch) ',b,re.I) or any(p['art']=='Gegensatz' for p in links):return 'g'
    if re.match('denn |weil ',b,re.I):return 'b'
    if re.match('wie |gleichwie ',a,re.I) and re.match('so |also ',b,re.I):return 'v'
    if any(p['art']=='Ähnlichkeit' for p in links):return 's'
    if links and all(p['art']=='Wiederholung' for p in links):return 'w'
    return 'e'

def describe(t,links):
    reason={'s':'Verwandte Ausdrücke verbinden beide Aussagen.','e':'Das zweite Glied führt die Aussage des ersten weiter.',
            'g':'Das zweite Glied setzt einen Gegenakzent zum ersten.','b':'Die zweite Aussage begründet die erste.',
            'v':'Das erste Bild veranschaulicht die zweite Aussage.','w':'Ein wiederholter Ausdruck verbindet beide Glieder.'}[t]
    for p in links:
        if p['art']!='Wiederholung':
            return reason+' '+p['art']+' im Kontext von „'+p['a']['glosse']+'“ und „'+p['b']['glosse']+'“.'
    return reason

def add_psalms(data,book,root):
    rows=sources(book,root)
    load_lex('psalm-lexikon.txt')
    types['w']='Wiederholung'
    index=defaultdict(list)
    manual={}
    for line in open('psalm-details.txt'):
        k,*parts=line.strip().split('|')
        manual[tuple(map(int,k.split('.')))]=parts
    crosses={}
    for line in open('psalm-paare.txt'):
        k,t,note=line.strip().split(' ',2)
        c,n,*end=map(int,re.split('[.-]',k))
        crosses[c,n]=(end[0] if end else n+1,t,note)
    for r in data:
        if r['mt'].startswith('Ps.'):
            c,n,*end=map(int,re.findall(r'\d+',r['stelle']))
            for v in [n]+end:index[c,v].append(r['mt'])
    def add(c,n,end,a,b,A,B,t,note,links,method,conf):
        mt='Ps.'+str(c)+'.'+str(rows[c,n][0])
        if end:mt+='–'+str(rows[c,end][0])
        if c==13 and n in (5,6):mt+='a' if n==5 else 'b'
        for v in [n]+([end] if end else []):index[c,v].append(mt)
        for p in links:
            p.setdefault('ebene','Wortgruppe' if max(len(p[s]['wort']) for s in 'ab')>1 else 'Wort')
        main=pair(part('Teil A',A),part('Teil B',B),types[t])
        main['ebene']='Fragment'
        data.append(dict(mt=mt,stelle=f'Psalm {c},{n}'+('–'+str(end) if end else ''),a=a,b=b,
                    typ=types[t],grund=note,sicherheit=conf,methode=method,paare=links+[main]))
    for (c,n),(mt,text,words,raw) in rows.items():
        if (c,n) in crosses:
            end,t,note=crosses[c,n]
            _,b,B,_=rows[c,end]
            add(c,n,end,text,b,words,B,t,note,align(words,B,''),'Verspaar','mittel')
        if (c,n) in manual:
            cut,marker,t,note,spec=manual[c,n]
            i=int(cut)
            j=text.index(marker,1)
            A,B=words[:i],words[i:]
            links=manual_links(spec,A,B,words)
            add(c,n,0,text[:j].strip(),text[j:],A,B,t,note,links,'Einzelanalyse','hoch')
            continue
        if any('–' not in k for k in index[c,n]):continue
        if n==1 and re.match('Dem Vorsänger|Ein (?:Psalm|Gebet|Lied|Stufenlied|Gedicht|Maskil|Lob)|Von (?:David|den Söhnen)|Für Salomo',text):
            continue
        res=split(text,words)
        if not res:continue
        i,a,b=res
        A,B=words[:i],words[i:]
        links=align(A,B,'')
        t=rule(a,b,links)
        note=describe(t,links)
        conf='mittel' if links else 'niedrig'
        structural(A,B,links)
        if not links and not (b.startswith(('und ','noch ','aber ','sondern ','denn ')) or a.endswith((';','!','?'))):continue
        add(c,n,0,a,b,A,B,t,note,links,'Regelgestützt',conf)
    with open('data/psalmen-verse.csv','w',encoding='utf-8-sig',newline='') as f:
        out=csv.writer(f,delimiter=';')
        out.writerow(['Elb1905','MT','Elberfelder 1905','Zuordnungen'])
        for (c,n),(m,_,_,text) in rows.items():
            out.writerow([f'Psalm {c},{n}',f'Ps.{c}.{m}',text,', '.join(index[c,n]) or 'Kein Paar ausgewiesen'])
    print('Psalmverse mit Paar',sum(bool(v) for v in index.values()),'fehlende Psalmen',set(range(1,151))-{c for (c,n),v in index.items() if v})
