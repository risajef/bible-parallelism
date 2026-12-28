import sys
import re,json,csv,zipfile,xml.etree.ElementTree as ET
z=zipfile.ZipFile(sys.argv[1])
b=json.load(open(sys.argv[2]))['books']
vs={}
for k in ['Ps','Prov']:
 for v in ET.fromstring(z.read(''+z.namelist()[0]+'wlc/'+k+'.xml')).iterfind('.//{*}verse'):
  vs[v.get('osisID')]=[dict(id=w.get('id'),he=w.text.replace('/',''),lemma=w.get('lemma'),strong='H'+re.search(r'\d+',w.get('lemma')).group()) for w in v.findall('{*}w') if re.search(r'\d+',w.get('lemma'))]
D=[]
with open('data/parallelismen.csv','w',newline='',encoding='utf-8-sig') as f:
 out=csv.writer(f,delimiter=';')
 out.writerow('MT Elb1905 Teil_A Teil_B Typ Erklärung Sicherheit Beziehung A Strong_A Hebräisch_A B Strong_B Hebräisch_B'.split())
 for line in open('analyse.txt'):
  ref,split,typ,note,links=line.strip().split('|')
  k,c,n=ref.split('.')
  m=int(n)-(c=='19')
  v=b[19 if k=='Prov' else 18]['chapters'][int(c)-1]['verses']
  t=v[m-1]['text'].strip()
  if c=='19' and m==1:t=t[t.index('Die Himmel'):]
  a=vs[ref];d=a
  label=('Sprüche ' if k=='Prov' else 'Psalm ')+c+','+str(m)
  if split.startswith('+'):
   A,B=t,v[m]['text'].strip()
   d=vs['Ps.1.4'];ref+='–4';label+='–4'
  else:
   p=t.index(split);A,B=t[:p].strip(),t[p:]
  conf='mittel' if ref in ['Prov.10.6','Prov.10.10','Prov.10.22','Ps.1.3–4'] else 'hoch'
  r=dict(mt=ref,stelle=label,a=A,b=B,typ=typ,grund=note,sicherheit=conf,paare=[])
  for link in links.split(';'):
   ij,gloss=link.split(' ',1)
   i,rel,j=re.split('([=!~:+>])',ij)
   def part(x,w,g):
    tokens=[]
    for y in x.split(','):
     if y=='0':continue
     l=list(map(int,y.split('-')))
     tokens.extend(w[l[0]-1:l[-1]])
     assert len(w)>=l[-1],ref
    return dict(glosse=g,wort=tokens)
   x,y=gloss.split('/')
   L,R=part(i,a,x),part(j,d,y)
   name=dict(zip('=!~:+>',['Wiederholung','Gegensatz','Entsprechung','Ähnlichkeit','Zusatz','Ellipse']))[rel]
   r['paare'].append(dict(a=L,b=R,art=name))
   out.writerow([ref,label,A,B,typ,note,conf,name]+[s for u in [L,R] for s in [u['glosse'],*[' '.join(w[key] for w in u['wort']) for key in ['strong','he']]]])
  D.append(r)
json.dump(D,open('data/parallelismen.json','w'),ensure_ascii=False,indent=2)
print(len(D),sum(len(r['paare']) for r in D))
