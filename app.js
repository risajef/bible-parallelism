'use strict'
const $=id=>document.getElementById(id)
const nt=new URLSearchParams(location.search).has('nt')
const alphabet=nt?'G':'H'
const norm=s=>s.toLowerCase().replaceAll('ß','ss').replace(/[\u0591-\u05c7]/g,'').normalize('NFD').replace(/(\p{Script=Greek})\p{M}*/gu,'$1').normalize('NFC').replaceAll('ς','σ')
const plural=(n,a,b)=>n+' '+(n===1?a:b)
const heb=words=>$('he').checked?(nt?' <bdi lang="grc" dir="ltr">':' <bdi lang="he" dir="rtl">')+words.map(w=>w[1]).join(' ')+'</bdi>':''
const tag=k=>'<span class="tag">'+k+'</span>'
const codes=u=>u[1].map(w=>w[0]).filter(Boolean)
const lexical=p=>['Wort','Wortgruppe'].includes(p[1])&&codes(p[2]).length&&codes(p[3]).length
let names,rows,view='words',chosen=nt?'G5457':'H6666',limit=20,groups=[],options=[]
const index=new Map(),forms=new Map(),lemmas=new Map()
function prepare(){
 for(const r of rows){
  const book=r.key.split('.')[0],c=r.stelle.match(/(\d+),/)[1]
  r.book=book;r.chap=book+'.'+c
  r.refs=r.stelle.split(',')[1].split('–')
  for(const p of r.pairs){
   if(!lexical(p))continue
   for(const i of [2,3]){
    const from=p[i],to=p[5-i]
    for(const [k,form,lemma] of from[1]){
     if(!k)continue
     if(!index.has(k)){index.set(k,[]);forms.set(k,new Set())}
     forms.get(k).add(form)
     if(lemma)lemmas.set(k,lemma)
     index.get(k).push({r,from,to,art:p[0],group:p[1]==='Wortgruppe',p})
    }
   }
  }
 }
}
function choose(k){
 if(k[0]!==alphabet){location.hash='wort/'+k;return}
 if(!index.has(k))return
 chosen=k
 $('query').value=names[k]+' · '+k
 $('options').hidden=true
 $('rel').value=''
 $('chapter').value=''
 $('book').value=''
 chapters()
 $('conf').value=$('range').value=''
 location.hash='wort/'+k
 setView('words')
}
function suggest(all=false){
 const s=all?'':norm($('query').value.trim()).replace(/^([hg])0+(\d+)$/,'$1$2')
 if(/^[hg]\d+$/.test(s)&&s[0].toUpperCase()!==alphabet){
  options=[s.toUpperCase()]
  $('options').innerHTML='<button type="button" data-code="'+options[0]+'">'+options[0]+' im '+(nt?'Alten':'Neuen')+' Testament suchen</button>'
  $('options').hidden=false
  return
 }
 const rank=k=>k.toLowerCase()===s||norm(names[k])===s||(s&&norm(lemmas.get(k)||"")===s)?0:norm(names[k]).startsWith(s)?1:2
 options=[...index.keys()].filter(k=>!s||norm(names[k]).includes(s)||k.toLowerCase().includes(s)||norm(lemmas.get(k)||"").includes(s)||[...forms.get(k)].some(f=>norm(f).includes(s)))
 options.sort((a,b)=>rank(a)-rank(b)||names[a].localeCompare(names[b],'de')||Number(a.slice(1))-Number(b.slice(1)))
 $('options').innerHTML=options.map(k=>'<button type="button" data-code="'+k+'"><span>'+names[k]+heb([['',lemmas.get(k)||[...forms.get(k)][0]]])+'</span>'+tag(k)+'</button>').join('')||'<p>Kein zugeordnetes Wort. <button type="button" id="fulltext">Im Bibeltext suchen</button></p>'
 $('options').scrollTop=0
 $('options').hidden=false
}
const oldBooks=[
 ['Gen', '1. Mose', 50, '1.533', '1mose|1mos|gen|genesis'],
 ['Lev', '3. Mose', 27, '859', '3mose|3mos|lev|levitikus'],
 ['Num', '4. Mose', 36, '1.288', '4mose|4mos|num|numeri'],
 ['Josh', 'Josua', 24, '658', 'josua|josh|jos'],
 ['Judg', 'Richter', 21, '618', 'richter|ri|judg'],
 ['Ruth', 'Rut', 4, '85', 'rut|ruth|rt'],
 ['1Sam', '1. Samuel', 31, '810', '1samuel|1sam'],
 ['1Kgs', '1. Könige', 22, '816', '1könige|1kön|1koen|1kgs'],
 ['2Kgs', '2. Könige', 25, '719', '2könige|2kön|2koen|2kgs'],
 ['1Chr', '1. Chronik', 29, '942', '1chronik|1chr'],
 ['2Chr', '2. Chronik', 36, '822', '2chronik|2chr'],
 ['Ezra', 'Esra', 10, '280', 'esra|ezra|esr'],
 ['Neh', 'Nehemia', 13, '406', 'nehemia|neh'],
 ['Esth', 'Ester', 10, '167', 'ester|esther|est|esth'],
 ['Dan', 'Daniel', 12, '357', 'daniel|dan'],

 ['Deut','5. Mose',34,'959','5mose|5mos|deut|dtn|deuteronomium'],
 ['Exod','2. Mose',40,'1.213','2mose|2mos|exod|ex|exodus'],
 ['2Sam','2. Samuel',24,'695','2samuel|2sam'],
 ['Hag','Haggai',2,'38','haggai|hag'],
 ['Mal','Maleachi',4,'55','maleachi|mal'],
 ['Ezek','Hesekiel',48,'1.273','hesekiel|hes|ezechiel|ezekiel|ezek|ez'],
 ['Obad','Obadja',1,'21','obadja|obad|ob'],
 ['Jonah','Jona',4,'48','jona|jonah|jon'],
 ['Zech','Sacharja',14,'211','sacharja|sach|zech'],
 ['Joel','Joel',3,'73','joel|joe|jl'],
 ['Nah','Nahum',3,'47','nahum|nah'],
 ['Zeph','Zephanja',3,'53','zephanja|zefanja|zeph|zef'],
 ['Jer','Jeremia',52,'1.364','jeremia|jer'],
 ['Hab','Habakuk',3,'56','habakuk|hab'],
 ['Eccl','Prediger',12,'222','prediger|pred|kohelet|koh|eccl'],
 ['Song','Hohelied',8,'117','hohelied|hoheslied|hld|song'],
 ['Amos','Amos',9,'146','amos|am'],
 ['Hos','Hosea',14,'197','hosea|hos'],
 ['Mic','Micha',7,'105','micha|mich|mic|mi'],
 ['Lam','Klagelieder',5,'154','klagelieder|klagl|klag|klgl|lam'],
 ['Isa','Jesaja',66,'1.292','jesaja|jes|isa'],
 ['Job','Hiob',42,'1.070','hiob|job'],
 ['Ps','Psalmen',150,'2.461','psalmen|psalm|ps'],
 ['Prov','Sprüche',31,'915','sprüche|spr'],
 ]
const books=nt?[
  ["Mat", "Matthäus", 28, "1.071", "matthäus|mat|mt|matt|matthaeus"],
  ["Mrk", "Markus", 16, "678", "markus|mrk|mk|mark"],
  ["Luk", "Lukas", 24, "1.151", "lukas|luk|lk"],
  ["Jhn", "Johannes", 21, "879", "johannes|jhn|joh|john"],
  ["Act", "Apostelgeschichte", 28, "1.007", "apostelgeschichte|act|apg|acts"],
  ["Rom", "Römer", 16, "433", "römer|rom|röm|roem|roemer"],
  ["1Co", "1. Korinther", 16, "437", "1korinther|1co|1kor"],
  ["2Co", "2. Korinther", 13, "257", "2korinther|2co|2kor"],
  ["Gal", "Galater", 6, "149", "galater|gal"],
  ["Eph", "Epheser", 6, "155", "epheser|eph"],
  ["Php", "Philipper", 4, "104", "philipper|php|phil"],
  ["Col", "Kolosser", 4, "95", "kolosser|col|kol"],
  ["1Th", "1. Thessalonicher", 5, "89", "1thessalonicher|1th|1thess|1thes"],
  ["2Th", "2. Thessalonicher", 3, "47", "2thessalonicher|2th|2thess|2thes"],
  ["1Ti", "1. Timotheus", 6, "113", "1timotheus|1ti|1tim"],
  ["2Ti", "2. Timotheus", 4, "83", "2timotheus|2ti|2tim"],
  ["Tit", "Titus", 3, "46", "titus|tit"],
  ["Phm", "Philemon", 1, "25", "philemon|phm|phlm"],
  ["Heb", "Hebräer", 13, "303", "hebräer|heb|hebr|hebraeer"],
  ["Jas", "Jakobus", 5, "108", "jakobus|jas|jak"],
  ["1Pe", "1. Petrus", 5, "105", "1petrus|1pe|1petr|1pet"],
  ["2Pe", "2. Petrus", 3, "61", "2petrus|2pe|2petr|2pet"],
  ["1Jn", "1. Johannes", 5, "105", "1johannes|1jn|1joh"],
  ["2Jn", "2. Johannes", 1, "13", "2johannes|2jn|2joh"],
  ["3Jn", "3. Johannes", 1, "14", "3johannes|3jn|3joh"],
  ["Jud", "Judas", 1, "25", "judas|jud"],
  ["Rev", "Offenbarung", 22, "404", "offenbarung|rev|offb|off"]
]:oldBooks
if(nt){
 document.title='Parallelismen im Neuen Testament'
 $('book').length=1
 for(const [id,name] of books)$('book').add(new Option(name,id))
 $('scope').textContent='Neues Testament · 27 Bücher'
 $('original').textContent='Griechisch anzeigen'
 $('passage').placeholder='Johannes 6,35 oder 1. Korinther 15,43'
 $('words').querySelector('.examples').innerHTML=Object.entries({G5457:'Licht',G26:'Liebe',G25:'lieben',G4102:'Glaube',G4151:'Geist',G1343:'Gerechtigkeit',G2222:'Leben'}).map(([k,v])=>'<button data-code="'+k+'">'+v+'</button>').join('')
 $('plan-scope').textContent='Neues Testament'
 $('bookcount').textContent='27 von 27 Büchern erfasst'
 $('method').textContent='Alle Verspositionen der Elberfelder 1905 sind verzeichnet. Die Auswahl der Parallelismen ist vorläufig. Die griechischen Formen folgen der Markierung für Westcott und Hort in TAGNT. Bei 17 Verspositionen fehlt eine entsprechende Lesart. Die Stellensuche verwendet die deutsche Verszählung.'
 $('downloads').innerHTML='<a href="data/nt/stand.csv">Stand je Buch · CSV</a><a href="data/nt/pruefung.csv">Prüfbericht zu 478 Vorschlägen · CSV</a>'
 $('review-info').textContent='Alle 478 Vorschläge wurden einzeln durch KI geprüft. 299 sind im Wortregister enthalten, 179 blieben außerhalb der Auswahl. Der Bericht enthält die Gründe und die gewählten Satzteile.'
 $('exports').innerHTML='<a href="data/nt/parallelismen.json">NT · JSON</a><a href="data/nt/parallelismen.csv">NT · CSV</a><a href="data/nt/verse.csv">Alle NT-Verse · CSV</a>'
}
$(nt?'nt':'at').setAttribute('aria-current','page')
const canon='Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal'.split(' ')
if(!nt)books.sort(([a],[b])=>canon.indexOf(a)-canon.indexOf(b))
for(const [code] of books)$('book').append($('book').querySelector('option[value="'+code+'"]'))
const aliases=new Map(books.flatMap(([id,,,,forms])=>forms.split('|').map(name=>[name,id])))
function chapters(){
 const b=$('book').value
 $('chapter').innerHTML='<option value="">Alle Kapitel</option>'
 for(const [id,name,count] of books){
  if(!b||id===b)for(let i=1;i<=count;i++)$('chapter').add(new Option((id==='Ps'?'Psalm':name)+' '+i,id+'.'+i))
 }
}
function setView(v){
 view=v
 const suffix=v==='words'?'':'#'+v
 $('nt').href='?nt'+suffix
 $('at').href=location.pathname+suffix
 for(const btn of document.querySelectorAll('[data-view]'))btn.classList.toggle('active',btn.dataset.view===v)
 for(const id of ['words','verses','plan'])$(id).hidden=id!==v
 $('filters').hidden=$('result').hidden=v==='plan'
 $('levelbox').hidden=v!=='verses'
 const rel=$('rel')
 rel.innerHTML='<option value="">Alle Arten</option>'
 const kinds=new Set()
 for(const r of rows)for(const p of r.pairs)if(v==='verses'||lexical(p))kinds.add(p[0])
 for(const kind of [...kinds].sort())rel.add(new Option(kind,kind))
 limit=20;render()
}
function passes(r){
 const c=$('conf').value
 return (!$('book').value||$('book').value===r.book)&&(!$('chapter').value||$('chapter').value===r.chap)&&
 (!c||(c==='plus'?r.sicherheit!=='niedrig':r.sicherheit===c))&&
 (!$('range').value||Number($('range').value)===Number(r.refs.length>1))
}
function label(u){
 const k=codes(u)
 if(u[0]==='gleiches Lemma')return names[k[0]]||'Wiederholung'
 return u[0].replaceAll('Haß','Hass')
}
function pairHTML(p){
 const side=u=>'<span>'+label(u)+heb(u[1])+'<br>'+codes(u).map(k=>index.has(k)?'<button data-code="'+k+'">'+tag(k)+'</button>':tag(k)).join(' ')+'</span>'
 return '<div class="pair">'+side(p[2])+'<small>'+p[0]+'<br>'+p[1]+'</small>'+side(p[3])+'</div>'
}
function citation(r){
 return '<div class="name">'+r.stelle.replace(/^(.*?,)(\d+)–(\d+)$/,(m,p,a,b)=>+b>+a+1?p+a+' und '+b:m)+'</div><small>'+r.typ+' · '+r.sicherheit+' · '+r.methode+(nt?' · TAGNT · ':' · MT ')+r.key.replace(/^(.*\.)(\d+)–(\d+)$/,(m,p,a,b)=>+b>+a+1?p+a+' und '+b:m)+'</small><blockquote><div>'+r.a+'</div><div>'+r.b+'</div></blockquote><p>'+r.grund+'</p>'
}
function wordView(){
 const grouped=new Map(),seen=new Set()
 for(const hit of index.get(chosen)){
  const {r,art,from,to,group}=hit
  if(!passes(r)||($('rel').value&&art!==$('rel').value))continue
  const key=art+'|'+(group?codes(from).join(',')+'|':'')+codes(to).join(',')
  if(!grouped.has(key))grouped.set(key,{art,to,from,group,refs:new Map()})
  grouped.get(key).refs.set(r.key,hit)
  seen.add(r.key)
 }
 groups=[...grouped.values()].sort((a,b)=>b.refs.size-a.refs.size||label(a.to).localeCompare(label(b.to),'de'))
 let html='<div class="title"><h2>'+names[chosen]+'</h2>'+tag(chosen)+heb([['',lemmas.get(chosen)||[...forms.get(chosen)][0]]])+'</div>'
 html+='<div class="muted">'+plural(groups.length,'Zuordnung','Zuordnungen')+' · '+plural(seen.size,'Belegstelle','Belegstellen')+'</div>'
 if(!groups.length)html+='<p>Keine Wortbeziehung mit diesen Filtern. <button id="clear">Filter löschen</button></p>'
 for(const art of ['Gegensatz','Ähnlichkeit','Entsprechung','Wiederholung']){
  const list=groups.filter(g=>g.art===art)
  if(!list.length)continue
  html+='<h3>'+art+' <small>('+list.length+')</small></h3><div class="cluster">'
  for(const g of list){
   const k=codes(g.to),id=groups.indexOf(g)
   const title=g.group?label(g.to):names[k[0]]
   const left=g.group?'<small>Wortgruppe · '+label(g.from)+' → </small>':''
   html+='<div class="group"><div class="entry"><div class="unit">'+left+(k.length===1&&k[0]!==chosen?'<button data-code="'+k[0]+'">'+title+'</button>':'<b>'+title+'</b>')+k.map(tag).join('')+heb(g.to[1])+'</div><button class="next" data-open="'+id+'" aria-controls="e'+id+'" aria-expanded="false">'+plural(g.refs.size,'Beleg','Belege')+'</button></div><div hidden id="e'+id+'"></div></div>'
  }
  html+='</div>'
 }
 html+='<p class="muted">Wort wählen, um weiterzusuchen. „Belege“ öffnet die Verse. Wortgruppen gelten als Ganzes. Sicherheit und Zuordnung sind vorläufig.</p><button id="occurrences">Alle Stellen mit '+chosen+' ansehen →</button>'
 $('result').innerHTML=html
}
function verseView(){
 const s=norm($('passage').value.trim()).replace(/^([hg])0+(\d+)$/,'$1$2'),match=/^(?:([1-5]?[a-zäöü]+)\.?\s*)?(\d+)(?:[,.:]\s*(\d+))?$/.exec(s.replace(/^([1-5])\.?\s*(?=[a-zäöü])/,'$1'))
 const ref=match&&(!match[1]||aliases.has(match[1]))?match:null
 if(ref&&ref[1]&&books.some(([id,,n])=>id===aliases.get(ref[1])&&n===1)&&!ref[3]){
  ref[3]=ref[2]
  ref[2]='1'
 }
 let count=0,html=''
 for(const r of rows){
  if(!passes(r))continue
  if(ref&&((ref[1]&&r.book!==aliases.get(ref[1]))||r.chap!==r.book+'.'+ref[2]||(ref[3]&&!r.refs.includes(ref[3]))))continue
  const pairs=r.pairs.filter(p=>{
   const lv=$('level').value
   if(lv&&(lv==='lex'?!['Wort','Wortgruppe'].includes(p[1]):p[1]!==lv))return false
   if($('rel').value&&p[0]!==$('rel').value)return false
   if(!s||ref)return true
   if(/^[hg]\d+$/.test(s))return codes(p[2]).concat(codes(p[3])).includes(s.toUpperCase())
   return norm([r.stelle,r.key,r.a,r.b,label(p[2]),label(p[3]),...p[2][1].concat(p[3][1]).map(w=>w[1])].join(' ')).includes(s)
  })
  if(!pairs.length||++count>limit)continue
  const fr=pairs.filter(p=>p[1]==='Fragment')
  html+='<article class="card">'+citation(r)+pairs.filter(p=>p[1]!=='Fragment').map(pairHTML).join('')+(fr.length?'<details><summary>Strong-Nummern beider Teile</summary>'+fr.map(pairHTML).join('')+'</details>':'')+'</article>'
 }
 $('result').innerHTML='<p>'+count+' Treffer</p>'+html+(count>limit?'<button id="more">Weitere Treffer</button>':'')
}
function render(){if(view==='words')wordView();if(view==='verses')verseView()}
function clearFilters(){
 for(const id of ['book','rel','range','conf','level'])$(id).value=''
 chapters();limit=20;render()
}
function route(){
 const h=location.hash.slice(1)
 const k=h.split('/')[1]
 if(/^wort\/[GH]\d+$/.test(h)&&k[0]!==alphabet){
  location.replace(location.pathname+(nt?'':'?nt')+'#'+h)
  return
 }
 if(h.startsWith('wort/')&&index.has(k)&&chosen!==k){choose(k);return}
 if(/^wort\/[GH]\d+$/.test(h)&&!index.has(k)){
  setView('words')
  $('query').value=k
  $('result').textContent='Für '+k+' liegt noch keine Wortzuordnung vor.'
  return
 }
 $('query').value=names[chosen]+' · '+chosen
 setView(['plan','verses'].includes(h)?h:'words')
}
document.addEventListener('click',ev=>{
 const btn=ev.target.closest('button')
 if(!ev.target.closest('#lookup')&&index.has(chosen)){$('options').hidden=true;$('query').value=names[chosen]+' · '+chosen}
 if(!btn)return
 const {code,view:v,open}=btn.dataset
 if(code){choose(code);$('query').scrollIntoView({block:'center'});return}
 if(v){$('query').value=names[chosen]+' · '+chosen;location.hash=v==='words'?'wort/'+chosen:v;return}
 if(open!==undefined){
  const box=$('e'+open)
  box.hidden=!box.hidden
  btn.setAttribute('aria-expanded',String(!box.hidden))
  if(!box.hidden)box.innerHTML=[...groups[open].refs.values()].map(({r,p})=>'<div class="evidence">'+citation(r)+pairHTML(p)+'</div>').join('')
 }
 if(btn.id==='browse'){if($('options').hidden)suggest(true);else $('options').hidden=true}
 if(btn.id==='reset'||btn.id==='clear')clearFilters()
 if(btn.id==='more'){limit+=20;render()}
 if(btn.id==='occurrences'||btn.id==='fulltext'){
  $('passage').value=btn.id==='fulltext'?$('query').value:chosen
  $('options').hidden=true;location.hash='verses';clearFilters();scrollTo(0,0)
 }
})
$('query').onfocus=()=>{$('query').select()}
$('query').oninput=()=>suggest()
$('query').onkeydown=e=>{
 if(e.key==='Escape'){e.preventDefault();$('options').hidden=true;$('query').value=names[chosen]+' · '+chosen}
 if(e.key==='ArrowDown'){e.preventDefault();if($('options').hidden)suggest(true);$('options').querySelector('button')?.focus()}
}
$('lookup').onsubmit=e=>{e.preventDefault();if(!$('options').hidden&&options.length)choose(options[0])}
$('filters').onchange=e=>{if(e.target.id==='book')chapters();limit=20;render()}
$('passage').oninput=()=>{limit=20;render()}
fetch((nt?'data/nt/':'data/')+'suche.json?v=at311').then(res=>res.json()).then(data=>{
 ;[names,rows]=data
 for(const r of rows)r.key=nt?r.ref:r.mt
 prepare();chapters()
 const covered=rs=>new Set(rs.flatMap(r=>r.refs.map(n=>r.chap+'.'+n))).size
 const fmt=n=>n.toLocaleString('de-DE')
 const total=books.reduce((sum,[,,,v])=>sum+Number(v.replace('.','')),0)
 $('coverage').textContent=fmt(covered(rows))+' von '+fmt(total)+' Versen mit mindestens einer Zuordnung · '+fmt(rows.length)+' Analysen · '+fmt(index.size)+' Strong-Nummern'
 $('totals').innerHTML=books.map(([k,title,ch,v])=>{
 const amount=ch+(k==='Ps'?' Psalmen':' Kapitel')+' · '+v+' Verse'
 const rs=rows.filter(r=>r.book===k)
 return '<div><b>'+title+'</b><br>'+amount+' · '+fmt(covered(rs))+' mit Zuordnung'+'<br>'+rs.length+' Kandidaten · '+rs.filter(r=>r.refs.length>1).length+' versübergreifend · '+rs.filter(r=>r.methode==='Einzelanalyse').length+' Einzelanalysen<br><small>Sicherheit '+['hoch','mittel','niedrig'].map(x=>x+' '+rs.filter(r=>r.sicherheit===x).length).join(' · ')+'</small></div>'
 }).join('')
 $('query').placeholder=index.size+(nt?' Wörter · Deutsch, Griechisch oder G-Nummer':' Wörter · Deutsch oder Strong-Nummer');
 $('loading').hidden=true;document.querySelector('main').hidden=false
 window.onhashchange=route;route()
}).catch(e=>{$('loading').hidden=false;$('loading').textContent='Daten konnten nicht geladen werden.';console.error(e)})
