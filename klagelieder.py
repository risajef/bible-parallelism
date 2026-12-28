"""Einzelanalysen aus Klagelieder. Wortpositionen der Verspaare beginnen je Vers bei 1."""
import csv,re
from collections import defaultdict
from expand import types,part,pair
from jesaja import excerpt
from psalms import manual_links

def add_lam(data,book,root):
    heb={}
    for v in root.iterfind('.//{*}verse'):
        key=tuple(map(int,v.get('osisID').split('.')[1:]))
        heb[key]=[]
        for w in v.findall('{*}w'):
            m=re.search(r'\d+',w.get('lemma'))
            heb[key].append(dict(id=w.get('id'),lemma=w.get('lemma'),morph=w.get('morph',''),
                                 he=w.text.replace('/',''),strong='H'+m.group() if m else ''))
    de={(c['chapter'],v['verse']):v['text'].strip() for c in book['chapters'] for v in c['verses']}
    assert len(de)==154 and de.keys()==heb.keys()
    index=defaultdict(list)
    def add(c,n,a,b,A,B,t,note,links,end=None):
        key=f'Lam.{c}.{n}'
        if end:
            key+='–'+str(end)
            index[c,end].append(key)
        index[c,n].append(key)
        for p in links:
            p['ebene']='Wortgruppe' if max(len(p[s]['wort']) for s in 'ab')>1 else 'Wort'
        fragment=pair(part('Teil A',A),part('Teil B',B),types[t])
        fragment['ebene']='Fragment'
        conf='mittel' if t in 'efbp' or end and t!='w' else 'hoch'
        data.append(dict(mt=key,stelle=f'Klagelieder {c},{n}'+('–'+str(end) if end else ''),a=a,b=b,
                         typ=types[t],grund=note,sicherheit=conf,methode='Einzelanalyse',paare=links+[fragment]))
    for line in open('klagelieder.txt'):
        key,*items=line.strip().split('|')
        c,n=map(int,key.split('.'))
        try:add(c,n,*excerpt(de[c,n],heb[c,n],items))
        except Exception:
            print(key,de[c,n])
            raise
    for line in open('klagelieder-paare.txt'):
        key,t,note,spec=line.strip().split('|')
        c,n,end=map(int,re.split('[.-]',key))
        A,B=heb[c,n],heb[c,end]
        links=manual_links(spec,A,B,A,B)
        add(c,n,de[c,n],de[c,end],A,B,t,note,links,end)
    with open('data/klagelieder-verse.csv','w',encoding='utf-8-sig',newline='') as f:
        out=csv.writer(f,delimiter=';')
        out.writerow(['Elb1905','MT','Elberfelder 1905','Zuordnungen'])
        for (c,n),text in de.items():
            out.writerow([f'Klagelieder {c},{n}',f'Lam.{c}.{n}',text,', '.join(index[c,n]) or 'Kein Paar ausgewiesen'])
    print('Ohne Paar',[k for k,v in index.items() if not v])
