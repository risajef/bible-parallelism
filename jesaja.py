"""Jesaja. Stellen im deutschen Text und in der OSHB getrennt führen."""
import csv,re
from collections import defaultdict
from expand import align,structural,pair,part,load_lex,types
from psalms import manual_links,rule,describe,split

def mt(c,n):
    if c==9:return (8,23) if n==1 else (9,n-1)
    if c==64:return (63,19) if n==1 else (64,n-1)
    return c,n

def excerpt(text,words,items):
    bounds,markers,t,note,spec=items
    nums=list(map(int,bounds.split(':')))
    if len(nums)==1:
        start,cut,end=1,nums[0],len(words)
        markers='~'+markers
    else:start,cut,end=nums
    begin,middle,*stop=markers.split('~')
    i=text.index(begin)
    j=text.index(middle,i+len(begin))
    k=text.index(stop[0],j+len(middle)) if stop else len(text)
    a,b=text[i:j].strip(' ,;'),text[j:k].strip()
    A,B=words[start-1:cut],words[cut:end]
    assert a and b and end<=len(words),text
    return a,b,A,B,t,note,manual_links(spec,A,B,words)

def reviewed_at():
    with open('at-auswahl.txt') as f:
        return {key:items for key,*items in (line.strip().split('|') for line in f)}

def add_isaiah(data,book,root):
    load_lex('jesaja-lexikon.txt')
    heb={}
    for v in root.iterfind('.//{*}verse'):
        key=tuple(map(int,v.get('osisID').split('.')[1:]))
        heb[key]=[]
        for w in v.findall('{*}w'):
            m=re.search(r'\d+',w.get('lemma'))
            heb[key].append(dict(id=w.get('id'),lemma=w.get('lemma'),morph=w.get('morph',''),
                                 he=w.text.replace('/',''),strong='H'+m.group() if m else ''))
    de={(c['chapter'],v['verse']):re.sub(r'^\(H\d+:\d+\)\s*','',v['text'].strip())
        for c in book['chapters'] for v in c['verses']}
    assert len(de)==1292 and len(heb)==1291 and {mt(*k) for k in de}==set(heb)
    mapped={k:heb[mt(*k)] for k in de}
    mapped[63,19]=heb[63,19][:9]
    mapped[64,1]=heb[63,19][9:]
    mapped[8,21]=heb[8,21][:-2]
    mapped[8,22]=heb[8,21][-2:]+heb[8,22]
    def ref(c,n):
        mc,mn=mt(c,n)
        suffix={(63,19):'a',(64,1):'b',(8,21):'a',(8,22):''}.get((c,n),'')
        return f'Isa.{mc}.{mn}'+suffix
    reviewed=reviewed_at()
    manual={}
    for line in open('jesaja-details.txt'):
        key,*items=line.strip().split('|')
        manual[tuple(map(int,key.split('.')))]=items
    index=defaultdict(list)
    def add(c,n,a,b,A,B,t,note,links,method,conf,end=None):
        key="Isa.8.21b–22a" if (c,n)==(8,22) else ref(c,n)
        if end:
            assert mt(c,n)[0]==mt(c,end)[0]
            key+='–'+str(mt(c,end)[1])
            index[c,end].append(key)
        index[c,n].append(key)
        for p in links:
            p.setdefault('ebene','Wortgruppe' if max(len(p[s]['wort']) for s in 'ab')>1 else 'Wort')
        fragment=pair(part('Teil A',A),part('Teil B',B),types[t])
        fragment['ebene']='Fragment'
        data.append(dict(mt=key,stelle=f'Jesaja {c},{n}'+('–'+str(end) if end else ''),a=a,b=b,
                         typ=types[t],grund=note,sicherheit=conf,methode=method,paare=links+[fragment]))
    for (c,n),text in de.items():
        words=mapped[c,n]
        if ref(c,n) in reviewed:
            add(c,n,*excerpt(text,words,reviewed[ref(c,n)]),'Einzelanalyse','mittel')
            continue
        if (c,n) in manual:
            try:add(c,n,*excerpt(text,words,manual[c,n]),'Einzelanalyse','hoch')
            except Exception:
                print('Prüfen',c,n,text)
                raise
            continue
        # Erzählprosa und Datierungen aus dem automatischen Durchlauf ausschließen.
        if c in (36,39) or (c==37 and not 16<=n<=35) or (c==38 and not 10<=n<=20):continue
        if (c,n) in [(1,1),(2,1),(6,1),(8,21),(8,22),(9,1),(13,1),(10,23),(20,1),(20,2),(64,1)]:continue
        if text.startswith(('Und es geschah','Im Jahre','Und Jehova sprach','Und das Wort Jehovas','Und es wird geschehen')):continue
        res=split(text,words)
        if not res:continue
        i,a,b=res
        A,B=words[:i],words[i:]
        links=align(A,B,'')
        t=rule(a,b,links)
        note=describe(t,links)
        conf='mittel' if links else 'niedrig'
        structural(A,B,links)
        # Bei langen Versen reicht ein Satzzeichen als Hinweis nicht aus.
        if not links and (len(words)>15 or not (b.lower().startswith(('und ','noch ','aber ','sondern ','oder ')) or a.endswith(('?',';','!')))):continue
        if len(words)>19 and conf=='niedrig' and len(links)<2:continue
        add(c,n,a,b,A,B,t,note,links,'Regelgestützt',conf)
    for line in open('jesaja-paare.txt'):
        key,t,note=line.strip().split(' ',2)
        c,n,*e=map(int,re.split('[.-]',key))
        end=e[0] if e else n+1
        A,B=mapped[c,n],mapped[c,end]
        add(c,n,de[c,n],de[c,end],A,B,t,note,align(A,B,''),'Verspaar','mittel',end)
    with open('data/jesaja-verse.csv','w',encoding='utf-8-sig',newline='') as f:
        out=csv.writer(f,delimiter=';')
        out.writerow(['Elb1905','MT','Elberfelder 1905','Zuordnungen'])
        for (c,n),text in de.items():
            refs='Isa.8.21b und Isa.8.22' if (c,n)==(8,22) else ref(c,n)
            out.writerow([f'Jesaja {c},{n}',refs,text,', '.join(index[c,n]) or 'Kein Paar ausgewiesen'])
    print('Jesaja mit Paar',sum(map(bool,index.values())))
