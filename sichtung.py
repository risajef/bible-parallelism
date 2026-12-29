"""Zusätzlicher Suchlauf für bisher unbelegte Verse, getrennt vom Wortindex."""
import csv, re
from pathlib import Path
from xml.etree import ElementTree
from expand import align
from psalms import split

def scan(z):
    rows=[]
    report=[]
    for path in sorted(Path('data').glob('*verse.csv')):
        with path.open(encoding='utf-8-sig') as f:
            verses=list(csv.DictReader(f,delimiter=';'))
        code=verses[0]['MT'].split('.')[0]
        root=ElementTree.fromstring(z.read(z.namelist()[0]+'wlc/'+code+'.xml'))
        heb={v.get('osisID'):v for v in root.iterfind('.//{*}verse')}
        found=covered=0
        for v in verses:
            if v['Zuordnungen']!='Kein Paar ausgewiesen':
                covered+=1
                continue
            key=v['MT']
            if key not in heb or len(heb[key].findall('{*}w'))>22:continue
            words=[]
            for w in heb[key].findall('{*}w'):
                m=re.search(r'\d+',w.get('lemma'))
                words.append(dict(id=w.get('id'),lemma=w.get('lemma'),he=w.text,strong='H'+m.group() if m else ''))
            result=split(v['Elberfelder 1905'],words)
            if not result:continue
            i,a,b=result
            links=[p for p in align(words[:i],words[i:],'') if p['art']!='Wiederholung' or
                   p['a']['wort'][0]['strong'] not in {'H3068','H559','H3808','H408','H3541','H5002','H1696','H4100','H3651','H310','H1115','H1157','H3966'}]
            if len(links)<2 or all(p['art']=='Wiederholung' for p in links):continue
            def label(p,s):
                return p[s]['wort'][0]['strong']
            hints=', '.join(f"{label(p,'a')} / {label(p,'b')}" for p in links)
            rows.append([v.get('Elb1905',key),key,a,b,hints])
            found+=1
        report.append([code,len(verses),covered,found])
    for file,header,items in [
        ('sichtung',['Stelle','MT','Vorschlag A','Vorschlag B','Strong-Paare zur Prüfung'],rows),
        ('stand',['Buch','Verse','Verse mit Zuordnung','Weitere Prüfvorschläge'],report)]:
        with open('data/'+file+'.csv','w',encoding='utf-8-sig',newline='') as f:
            w=csv.writer(f,delimiter=';')
            w.writerow(header)
            w.writerows(items)
