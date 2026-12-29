import sys
import re,json,csv,zipfile,xml.etree.ElementTree as ET
z=zipfile.ZipFile(sys.argv[1])
b=json.load(open(sys.argv[2]))['books']
vs={}
for k in ['Ps','Prov']:
 for v in ET.fromstring(z.read(''+z.namelist()[0]+'wlc/'+k+'.xml')).iterfind('.//{*}verse'):
  vs[v.get('osisID')]=[dict(id=w.get('id'),he=w.text.replace('/',''),lemma=w.get('lemma'),strong='H'+re.search(r'\d+',w.get('lemma')).group()) for w in v.findall('{*}w') if re.search(r'\d+',w.get('lemma'))]
D=[]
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
 D.append(r)
from expand import expand
books=[]
for code,title,i,count in [('Song','Hohelied',21,117),('Amos','Amos',29,146),('Hos','Hosea',27,197),('Mic','Micha',32,105),
                           ('Jer','Jeremia',23,1364),('Hab','Habakuk',34,56),('Eccl','Prediger',20,222),
                           ('Joel','Joel',28,73),('Nah','Nahum',33,47),('Zeph','Zephanja',35,53),
                           ('Obad','Obadja',30,21),('Jonah','Jona',31,48),('Zech','Sacharja',37,211),
                           ('Hag','Haggai',36,38),('Mal','Maleachi',38,55),('Ezek','Hesekiel',25,1273),
                           ('Deut','5. Mose',4,959),('Exod','2. Mose',1,1213),('2Sam','2. Samuel',9,695),
                           ('Gen', '1. Mose', 0, 1533),
                           ('Lev', '3. Mose', 2, 859),
                           ('Num', '4. Mose', 3, 1288),
                           ('Josh', 'Josua', 5, 658),
                           ('Judg', 'Richter', 6, 618),
                           ('Ruth', 'Rut', 7, 85),
                           ('1Sam', '1. Samuel', 8, 810),
                           ('1Kgs', '1. Könige', 10, 816),
                           ('2Kgs', '2. Könige', 11, 719),
                           ('1Chr', '1. Chronik', 12, 942),
                           ('2Chr', '2. Chronik', 13, 822),
                           ('Ezra', 'Esra', 14, 280),
                           ('Neh', 'Nehemia', 15, 406),
                           ('Esth', 'Ester', 16, 167),
                           ('Dan', 'Daniel', 26, 357)]:
    root=ET.fromstring(z.read(z.namelist()[0]+'wlc/'+code+'.xml'))
    books.append((code,title,count,b[i],root))
expand(D,b[19],ET.fromstring(z.read(z.namelist()[0]+'wlc/Prov.xml')),b[18],ET.fromstring(z.read(z.namelist()[0]+'wlc/Ps.xml')),b[17],ET.fromstring(z.read(z.namelist()[0]+'wlc/Job.xml')),b[22],ET.fromstring(z.read(z.namelist()[0]+'wlc/Isa.xml')),b[24],ET.fromstring(z.read(z.namelist()[0]+'wlc/Lam.xml')),books)
from wordindex import build
build(D)

from sichtung import scan
scan(z,D)
