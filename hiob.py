"""Elberfelder 1905, Job. The two versifications diverge at the Leviathan speech."""
import csv,re
from collections import defaultdict
from expand import align,structural,pair,part,load_lex,types
from psalms import manual_links,split,rule,describe

def mt(c,n):
    if c==41:
        return (40,n+24) if n<=8 else (41,n-8)
    return c,n

def add_job(data,book,root):
    load_lex('hiob-lexikon.txt')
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
    assert len(de)==len(heb)==1070 and [mt(*k) for k in de]==list(heb)
    manual={}
    for line in open('hiob-details.txt'):
        key,*items=line.strip().split('|')
        manual[tuple(map(int,key.split('.')))]=items
    index=defaultdict(list)
    def add(c,n,a,b,A,B,t,note,links,method,conf,end=None):
        mc,mn=mt(c,n)
        key=f'Job.{mc}.{mn}'
        if end:
            assert mt(c,end)[0]==mc
            key+='–'+str(mt(c,end)[1])
            index[c,end].append(key)
        index[c,n].append(key)
        for p in links:
            p.setdefault('ebene','Wortgruppe' if max(len(p[s]['wort']) for s in 'ab')>1 else 'Wort')
        fragment=pair(part('Teil A',A),part('Teil B',B),types[t])
        fragment['ebene']='Fragment'
        data.append(dict(mt=key,stelle=f'Hiob {c},{n}'+('–'+str(end) if end else ''),a=a,b=b,
                         typ=types[t],grund=note,sicherheit=conf,methode=method,paare=links+[fragment]))
    for (c,n),text in de.items():
        words=heb[mt(c,n)]
        if (c,n) in manual:
            cut,marker,t,note,spec=manual[c,n]
            i=int(cut)
            j=text.index(marker,1)
            a,b=text[:j].strip(),text[j:]
            A,B=words[:i],words[i:]
            if (c,n)==(1,21):
                a=a.split('; ')[1]
                A=words[8:i]
                b=b.split(',')[0]
                B=words[i:12]
            if (c,n)==(2,10):
                a=a.split('. ')[1]
                A=words[6:i]
                b=b.split('?')[0]+'?'
                B=words[i:16]
            if (c,n)==(38,7):
                a=a.split(', als ')[1]
            links=manual_links(spec,A,B,words)
            add(c,n,a,b,A,B,t,note,links,'Einzelanalyse','hoch')
            continue
        if (c,n) in [(36,27),(36,28)] or c<3 or c==42 and n>=7 or (c,n)==(38,6) or text.endswith('sprach:'):continue
        res=split(text,words)
        if not res:continue
        i,a,b=res
        A,B=words[:i],words[i:]
        links=align(A,B,'')
        t=rule(a,b,links)
        note=describe(t,links)
        conf='mittel' if links else 'niedrig'
        structural(A,B,links)
        if not links and not (b.lower().startswith(('und ','noch ','aber ','sondern ','oder ')) or a.endswith(('?',';','!'))):continue
        add(c,n,a,b,A,B,t,note,links,'Regelgestützt',conf)
    for line in open('hiob-paare.txt'):
        key,t,note=line.strip().split(' ',2)
        c,n,*e=map(int,re.split('[.-]',key))
        end=e[0] if e else n+1
        A,B=heb[mt(c,n)],heb[mt(c,end)]
        left,right=de[c,n],de[c,end]
        if (c,n)==(36,27):
            left+=' träufeln sie als Regen,'
            right=right.split(', ',1)[1]
        add(c,n,left,right,A,B,t,note,align(A,B,''),'Verspaar','mittel',end)
    with open('data/hiob-verse.csv','w',encoding='utf-8-sig',newline='') as f:
        out=csv.writer(f,delimiter=';')
        out.writerow(['Elb1905','MT','Elberfelder 1905','Zuordnungen'])
        for (c,n),text in de.items():
            mc,mn=mt(c,n)
            refs=f'Job.{mc}.{mn}'
            if (c,n)==(36,27):refs='Job.36.27a'
            if (c,n)==(36,28):refs='Job.36.27b und Job.36.28'
            if (c,n)==(38,6):refs='Job.38.6a'
            if (c,n)==(38,7):refs='Job.38.6b und Job.38.7'
            out.writerow([f'Hiob {c},{n}',refs,text,', '.join(index[c,n]) or 'Kein Paar ausgewiesen'])
    print('Hiob mit Paar',sum(map(bool,index.values())))
