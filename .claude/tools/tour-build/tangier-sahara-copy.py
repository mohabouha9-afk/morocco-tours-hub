# Tangier to the Sahara desert (NEW post), 2026-12-31. Shell: Agadir to the Sahara. Run once, never again.
# Usage, from the project root: python .claude/tools/tour-build/tangier-sahara-copy.py --len (lengths only), then without --len (build)
import re,json,os,sys
from PIL import Image
F='blog/tangier-to-sahara-desert.html';SRC='blog/agadir-to-sahara-desert.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='tangier-to-sahara-desert-dunes-hero.webp';HW,HH=1500,1000
HALT='High orange dunes at Merzouga, the Sahara desert reached by road from Tangier'
TITLE='Tangier to the Sahara Desert: Ferry, Route and Days Needed'
H1='How to Get from Tangier to the Sahara Desert'
DESC='Tangier to the Sahara desert is about 770 km. See how many days you need, which ferry to take, and when to start in Fes or finish in Marrakech.'
T5='tours/5-day-morocco-tour-tangier-to-marrakech.html';T7='tours/7-day-morocco-tour-tangier-to-marrakech.html';T14='tours/14-day-tangier-to-tangier-tour.html'
TS='tours/5-day-morocco-student-tour-from-tangier.html';F3='tours/3-day-fes-to-marrakech-desert-tour.html';F2='tours/2-day-fes-to-marrakech-desert-tour.html'
LS='tours/morocco-tours-from-tangier.html';DC='tours/tangier-to-chefchaouen-day-trip.html'
FM='blog/fes-to-merzouga-where-to-stop.html';SC='blog/sahara-desert-or-chefchaouen.html';FL='blog/flight-after-desert-tour.html'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
p=lambda t:f'<p>{t}</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
note=lambda b,t:f'<div class="note-callout" role="note"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg><div><b>{b}</b><p>{t}</p></div></div>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
X=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
B=[
p('From Tangier to the Sahara desert at Merzouga is about 770 km, by Chefchaouen and Fes. Plan 5 days at least, and 7 if you can. With 4 days, take the train to Fes and start your desert tour there.'),
p('On our 5-day tour, you can step off the ferry from Spain in the morning and sleep in Fes that night. The next evening you are in a desert camp. It works, but those two days are full.'),
h2('how-far','How Far Is the Sahara Desert from Tangier?'),
p('It is about 14 hours of driving to Merzouga by our route. That is two full days, never one. The road crosses the Rif hills first, then the Middle Atlas, then the dry Ziz Valley.'),
T(['Part of the road','Distance','Driving'],[
['Tangier to Chefchaouen','110 km','2 to 2.5 h'],
['Chefchaouen to Fes','195 km','About 4 h'],
['Fes to Merzouga','470 km','About 8 h']]),
p('Without Chefchaouen, a map app shows about 12 hours. You save two hours and lose the blue town. You still need a night on the way, so we keep the stop.'),
p('The night belongs in Fes. It splits the road in the best place, and you wake up ready for the long day. For the second part, read '+a(FM,'where to stop between Fes and Merzouga')+'.'),
fig('chefchaouen-sunset-tangier-desert-route-fig.webp','Blue houses of Chefchaouen at sunset, the first stop on the road from Tangier to the Sahara desert'),
h2('how-many-days','Tangier to the Sahara by Number of Days'),
p('Five days is the shortest trip we advise by road. Seven days is the one most guests choose, because Fes and Merzouga get two nights each. Find your number here:'),
T(['You have','Best plan','You finish in','From'],[
['1 to 3 days','Stay in the north','Tangier or Fes','–'],
['4 days','Train to Fes, then a 3-day desert tour','Marrakech','€340 + train'],
['5 days','Chefchaouen stop, Fes, one camp night','Marrakech','€630'],
['7 days','Chefchaouen, Fes and two nights at the dunes','Marrakech','€920'],
['14 days','A full loop with the coast','Tangier','€1,935']]),
p('Prices are per person for private tours. These are the road hours on our '+a(T5,'5-day tour from Tangier to Marrakech')+':'),
T(['Day','Route','On the road'],[
['1','Tangier, Chefchaouen, Fes','About 6 h'],
['2','Fes to Merzouga','About 8 h'],
['3','Merzouga, Todra Gorge, Dades','About 5 h'],
['4','Dades, Aït Ben Haddou, Marrakech','About 6 h'],
['5','Free day in Marrakech','None']]),
p('Is that too much car for you? Take the '+a(T7,'7-day tour from Tangier')+'. The long day stays, but you rest in Fes before it and at the dunes after it.'),
note('Desert or blue town?','With less than a week, you may have to choose. We compare both in '+a(SC,'Sahara desert or Chefchaouen')+'.'),
h2('ferry-from-spain','Coming from Spain: Which Ferry to Take'),
p('Take a morning ferry from Tarifa if you can. It docks at Tanger Ville, in the city, after about one hour. You can be on the road to Chefchaouen soon after passport control.'),
T(['','From Tarifa','From Algeciras'],[
['Port','Tanger Ville, in the city','Tanger Med, on the coast to the east'],
['At sea','About 1 h','About 1 h 30'],
['To Tangier city','You are there','About 45 min by road'],
['Good to know','Strong wind can stop it','Bigger ships, safer choice in wind']]),
fig('tangier-kasbah-sea-ferry-arrival-fig.webp','Old kasbah walls of Tangier above the sea, near the port where the Tarifa ferry arrives'),
p('<strong>Watch the clock.</strong> Morocco is 1 hour behind Spain in winter and 2 hours behind in summer. A one-hour crossing at 09:00 in January lands at 09:00 in Morocco. You lose that time going back.'),
UL('<strong>Morning ferry:</strong> start the same day. You have time for lunch in Chefchaouen and reach Fes in the evening.',
'<strong>Ferry running late:</strong> your driver waits at the port. We shorten the Chefchaouen stop, not the night in Fes.',
'<strong>Evening ferry or flight:</strong> sleep in Tangier and leave the next morning. The Rif road is better by day.'),
p('Send us the port name and the sailing time before you cross. We meet guests at both ports, with your name on a sign. So you do not need to look for a taxi.'),
note('Wind on the day you cross?','Do not wait for hours in Tarifa. Ask about the ships from Algeciras, then tell us the new port. We change the pick-up.'),
h2('train-and-bus','Tangier to Merzouga by Train and Night Bus'),
p('This is the cheap way, and it takes about 16 hours. No train goes to Merzouga, and we found no direct bus from Tangier. You take a train to Fes, then the night bus to the dunes.'),
T(['Step','Time','Price'],[
['Train to Fes, change in Kenitra','About 3 h 30','About 120 to 170 MAD'],
['Night bus to Merzouga','9 to 10 h, leaves about 20:30','190 to 290 MAD'],
['Total','Arrive 05:00 to 06:15','About 310 to 460 MAD']]),
p('Leave Tangier by early afternoon. Then a late train does not cost you the bus. Check the train on the '+X('https://www.oncf-voyages.ma/','ONCF website')+' and the bus with Supratours, because the times change.'),
p('Did you miss the bus? Sleep in Fes and use the next day for the medina. The next night bus leaves the following evening. Do not take a taxi through the night to save one day.'),
p('The bus arrives before sunrise. Ask your hotel to meet you and to let you rest. The camp, the camels and the way out of Merzouga are not included, so book them before you go.'),
h2('three-or-four-days','Only 3 or 4 Days: Start Your Desert Tour in Fes'),
p('With 4 days, do not drive from Tangier. Take the train to Fes on day 1 and sleep there. The next morning, begin the '+a(F3,'3-day desert tour from Fes to Marrakech')+', from €340 per person.'),
p('You see the same dunes and the same camp. You miss Chefchaouen, but an early train gives you half a day in Fes. You also spend 3.5 hours on a train and not 6 in a car.'),
p('With 3 days, we would keep the desert for another trip. The '+a(F2,'2-day tour from Fes')+' exists, but its second day has about 10 hours on the road. That is a lot after a ferry.'),
p('A better 3-day plan is one night in Chefchaouen and one in Fes. You see two very different towns, and no day has more than about 4 hours in the car.'),
fig('ifrane-lake-fes-to-desert-road-fig.webp','Green lake near Ifrane in the Middle Atlas, on the road from Fes to the Sahara desert'),
h2('way-back','End in Marrakech or Return to Tangier?'),
p('End in Marrakech if you can. You cross the High Atlas and see Aït Ben Haddou, and you never drive the same road twice. Going back to Tangier by Fes costs two more long days.'),
UL('<strong>Flights not booked yet:</strong> buy a one-way ferry and fly home from Marrakech. This is the easiest plan.',
'<strong>Car or hotel waiting in Spain:</strong> take the train from Marrakech to Tangier. It needs 5 to 7 hours, with one change.',
'<strong>Two weeks free:</strong> take the '+a(T14,'14-day loop from Tangier')+'. Its last drive is only about 2.5 hours.'),
p('Student groups can do the whole loop in 5 days. Our '+a(TS,'student trip from the Tangier ferry')+' drives back from Marrakech on day 5. That is about 570 km, so we aim for an evening crossing.'),
p('Do not book the last ferry of the day if you must be in Spain that night. Wind or traffic can take it from you. If you fly, see our advice on a '+a(FL,'flight after a desert tour')+'.'),
p('For a first trip, we suggest the '+a(T7,'7-day tour from Tangier to Marrakech')+', from €920 per person. You can compare all our routes on '+a(LS,'Morocco tours from Tangier')+'.'),
]
FAQ=[
('Can we visit the Sahara from Tangier in one day?','No. The dunes are two days away by road. With one free day, visit Chefchaouen or Asilah and come back in the evening.'),
('Can we fly from Tangier to the desert?','Not directly. Flights go through Casablanca to Errachidia, about 2 hours from the dunes by road. Check the wait in Casablanca first.'),
('Can we drive to Merzouga ourselves?','Yes, the road is paved. Rent the car in Morocco, sleep in Fes and drive only by day. Ask about the fee if you leave the car in Marrakech.'),
('What happens to our suitcases on the camp night?','They stay in the car, or go to the camp by 4×4. Pack one small bag with a warm layer, a torch and what you need for the morning.'),
('How long should we stay in Tangier before the desert?','One night is enough for the medina and the kasbah. Add a second one if you want Cap Spartel and a slow day by the sea.'),
]
FH,FI='Tangier to Sahara Desert FAQ','tangier-sahara-faq'
if '--len' in sys.argv:
    for z in re.findall(r'<(?:p|li|td)>(.*?)</(?:p|li|td)>',''.join(B)):
        t=re.sub('<[^>]+>','',z)
        if len(t)>185:print(len(t),t[:70])
    for q,z in FAQ:
        if len(z)>150:print('faq',len(z),q)
    print(len(TITLE),len(DESC));sys.exit()
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+'\n      </section>'
TOC.append((FI,FH))
assert not os.path.exists(F),'already built'
rd=lambda f:open(f,encoding='utf8',newline='').read()
s=rd(SRC).replace('\r\n','\n')
OH=re.search(r'<div class="page-hero__bg"><img src="/assets/images/([^"]+)"',s)[1]
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl);assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
for u in set(re.findall(r'href="\.\./([^"#]+)',art)):assert os.path.exists(u),u
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
asd=re.search(r'<aside>.*?</aside>',s,re.S)[0]
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S);assert len(uls)==2
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S)[0]
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(T7,'7-Day Tour from Tangier'),(T5,'5-Day Tour from Tangier'),(F3,'3-Day Desert Tour from Fes')]))
asd=asd.replace(uls[1],rel(uls[1],[(FM,'Fes to Merzouga: Where to Stop'),(SC,'Sahara Desert or Chefchaouen'),(FL,'Flight After a Desert Tour')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Desert Trip from Tangier'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your ferry or flight time and the number of days you have. We tell you if the desert fits, and where to start.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'tangier to sahara desert, how far is the sahara desert from tangier, tangier to merzouga, how to get from tangier to merzouga, tangier to merzouga train',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-12-31',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
head=re.sub(r'(<meta property="og:image" content=")[^"]*',lambda z:z[1]+U+I+HERO,head)
s=head+body
# blog list and sitemap: prepared before anything is written
b=rd('blog.html');nl='\r\n' if '\r\n' in b else '\n';b=b.replace('\r\n','\n')
def r1(o,n):
    global b
    assert b.count(o)==1,(o,b.count(o));b=b.replace(o,n)
r1('numberOfItems":80','numberOfItems":81');r1('These 80 guides','These 81 guides');r1('All articles</span><b>80</b>','All articles</span><b>81</b>');r1('Sahara Desert</span><b>15</b>','Sahara Desert</span><b>16</b>');r1('Search 80 articles','Search 81 articles')
li=re.search(r'\{[^{}]*"position":80,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":81,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('id="sahara-desert-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'How far it is, which ferry to take from Spain, and the best plan for 4, 5 or 7 days.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/'+SRC+'</loc><lastmod>2026-12-31</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace(SRC,F))
def box(src,dst,b,w,h,q):
    im=Image.open(I+src).convert('RGB').crop(b).resize((w,h),Image.LANCZOS);im.save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
box('merzouga-dunes.webp',HERO,(1260,240,2240,893),HW,HH,80)
box('chefchaouen-sunset-panorama.jpg','chefchaouen-sunset-tangier-desert-route-fig.webp',(0,279,1034,968),900,600,74)
box('tangier-kasbah-walls-sea.jpg','tangier-kasbah-sea-ferry-arrival-fig.webp',(0,850,1600,1917),900,600,74)
box('dayet-aoua-lake-ifrane.jpg','ifrane-lake-fes-to-desert-road-fig.webp',(0,0,1600,1067),900,600,72)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
print('left:',re.findall(r'.{30}(?:Agadir|agadir|Taroudant).{30}',s[s.index('<h1>'):s.index('</article>')])[:8],re.findall(r'.{20}agadir-to-sahara.{20}',s)[:5])
