"""Poetische Texte und Propheten. Die Elberfelder Referenz führt die Suche."""
import csv,re
from collections import defaultdict
from expand import types,part,pair,align,structural
from jesaja import excerpt,reviewed_at
from psalms import manual_links,split,rule,describe

def add_book(data,code,title,count,book,root):
    heb={}
    for v in root.iterfind('.//{*}verse'):
        key=v.get('osisID')
        heb[key]=[]
        for w in v.findall('{*}w'):
            m=re.search(r'\d+',w.get('lemma'))
            heb[key].append(dict(id=w.get('id'),lemma=w.get('lemma'),morph=w.get('morph',''),
                                 he=w.text.replace('/',''),strong='H'+m.group() if m else ''))
    de={(c['chapter'],v['verse']):v['text'].strip() for c in book['chapters'] for v in c['verses']}
    assert len(de)==count
    # Mehrere MT-Verse in einem deutschen Vers. Neh 7,68 fehlt in der OSHB.
    groups=[[key] for key in heb]
    for first in {'Num':['Num.25.19'],'1Sam':['1Sam.20.42'],
                  '1Kgs':['1Kgs.22.43'],'1Chr':['1Chr.12.4']}.get(code,[]):
        j=groups.index([first])
        groups[j].extend(groups.pop(j+1))
    if code=='Neh':groups.insert(groups.index(['Neh.7.68']),[])
    assert len(groups)==count
    refs={k:' + '.join(group) for k,group in zip(de,groups)}
    for group in groups:
        if len(group)!=1:heb[' + '.join(group)]=[w for key in group for w in heb[key]]
    for k,text in de.items():
        marker=re.match(r'^\(H(\d+):(\d+)\)\s*',text)
        if marker:
            # In Prediger 6,12 steht irrtümlich H6:11, obwohl beide Texte
            # dieselbe Frage in Vers 12 haben.
            if (code,k) not in [('Eccl',(6,12)),('2Kgs',(12,1))]:
                assert refs[k]==f'{code}.{marker[1]}.{marker[2]}',(k,refs[k],text)
            de[k]=text[marker.end():]
        if code in ('Num','1Sam','1Kgs','2Kgs'):de[k]=re.sub(r'\(H\d+:\d+\)\s*','',de[k])
    index=defaultdict(list)
    def add(k,a,b,A,B,t,note,links,method,conf,end=None,suffix=''):
        key=refs[k]+suffix
        if code=='Amos' and k==(2,6) and t=='n':key+='a'
        if end:
            assert refs[k].rsplit('.',1)[0]==refs[end].rsplit('.',1)[0]
            key+='–'+refs[end].split('.')[-1]
            index[end].append(key)
        index[k].append(key)
        for p in links:
            p.setdefault('ebene','Wortgruppe' if max(len(p[s]['wort']) for s in 'ab')>1 else 'Wort')
        fragment=pair(part('Teil A',A),part('Teil B',B),types[t])
        fragment['ebene']='Fragment'
        data.append(dict(mt=key,stelle=f'{title} {k[0]},{k[1]}'+('–'+str(end[1]) if end else ''),a=a,b=b,
                         typ=types[t],grund=note,sicherheit=conf,methode=method,paare=links+[fragment]))
    for line in open(title.lower().replace('. ','-')+'.txt'):
        name,*items=line.strip().split('|')
        suffix=name[-1] if name[-1] in 'ab' else ''
        name=name.rstrip('ab')
        c,n,*tail=map(int,re.split('[.-]',name))
        k=c,n
        A=heb[refs[k]]
        if tail:
            end=c,tail[0]
            B=heb[refs[end]]
            t,note,spec=items
            add(k,de[k],de[end],A,B,t,note,manual_links(spec,A,B,A,B) if spec else [],'Verspaar','mittel',end)
        else:
            try:add(k,*excerpt(de[k],A,items),'Einzelanalyse','hoch',suffix=suffix)
            except Exception:
                print(title,k,de[k])
                raise
    # Nach Sichtung verworfene Treffer, u.a. Redeeinleitungen, reine
    # Erzählfolgen und Formeln ohne korrespondierende Glieder (MT).
    skip={
        'Joel':'1.15 2.19 4.12', 'Nah':'1.14', 'Zeph':'1.7 2.5 2.7',
        'Jer':'1.2 1.7 3.1 4.16 5.15 6.17 7.2 7.11 7.13 7.30 11.7 11.16 15.4 16.14 16.15 18.3 18.10 19.3 19.9 21.13 22.1 23.2 23.7 25.29 31.34 33.14 48.35 50.25 51.61',
        'Eccl':'1.17 2.15 4.3 6.9 8.16',
        'Hab':'2.2',
        'Song':'2.10 3.3 4.4 6.6 7.14',
        'Amos':'1.4 1.7 1.10 1.12 2.2 2.5 3.1 3.7 3.9 4.5 4.8 4.11 5.27 6.10 7.1 7.3 7.6 7.8 8.2 8.7 9.12',
        'Hos':'2.22 4.1 8.2 12.6 14.2',
        'Mic':'6.1'
    }
    reviewed=reviewed_at()
    for k,text in de.items():
        if refs[k] in reviewed:
            add(k,*excerpt(text,heb[refs[k]],reviewed[refs[k]]),'Einzelanalyse','mittel')
            continue
        if code in ('Gen', 'Lev', 'Num', 'Josh', 'Judg', 'Ruth', '1Sam', '1Kgs', '2Kgs', '1Chr', '2Chr', 'Ezra', 'Neh', 'Esth', 'Dan'):continue
        if refs[k].split('.',1)[1] in skip.get(code,'').split():continue
        words=heb[refs[k]]
        if code=='Amos' and 'Wegen drei Freveltaten' in text:
            j=8 if k==(1,13) else 7
            items=[f'4:{j}:{j+2}','Wegen drei~und wegen vier~ werde','n',
                   'Die Zahlenfolge steigert den Vorwurf. Das zweite Glied setzt „Freveltaten“ voraus.',
                   f'5~{j+2} drei/vier']
            add(k,*excerpt(text,words,items),'Einzelanalyse','hoch')
        if any('–' not in key for key in index[k]) or k==(1,1):continue
        if code=='Amos' and k[0]==7 and 10<=k[1]<=17:continue
        if code=='Hos' and k[0] in (1,3):continue
        if code in ('Obad','Jonah','Zech','Hag','Mal','Ezek','Deut','Exod','2Sam'):continue
        if code=='Jer':
            c,n=k
            if c in (26,27,28,29,32,34,35,36,37,38,39,40,41,42,43,44,45,52):continue
            if text.startswith(('Und es geschah','Und das Wort','Das Wort','So spricht Jehova','Und Jehova sprach','Im Jahre')):continue
        result=split(text,words)
        if not result:continue
        i,a,b=result
        A,B=words[:i],words[i:]
        links=align(A,B,'')
        if code in ('Jer','Eccl','Hab','Joel','Nah','Zeph'):
            links=[p for p in links if p['art']!='Wiederholung' or p['a']['wort'][0]['strong'] not in ('H3068','H559','H3808','H408','H3541','H5002','H1696','H4100','H3651','H310','H1115','H1157','H3966')]
            if not links or (len(words)>19 and len(links)<2):continue
        t=rule(a,b,links)
        note=describe(t,links)
        conf='mittel' if links else 'niedrig'
        structural(A,B,links)
        if conf=='niedrig' and (len(words)>16 or not links):continue
        add(k,a,b,A,B,t,note,links,'Regelgestützt',conf)
    with open('data/'+title.lower().replace('. ','-')+'-verse.csv','w',encoding='utf-8-sig',newline='') as f:
        out=csv.writer(f,delimiter=';')
        out.writerow(['Elb1905','MT','Elberfelder 1905','Zuordnungen'])
        for (c,n),text in de.items():
            k=c,n
            out.writerow([f'{title} {c},{n}',refs[k],text,', '.join(index[k]) or 'Kein Paar ausgewiesen'])
    print(title,'mit Paar',sum(map(bool,index.values())))
