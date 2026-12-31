# Rabat to the Sahara desert (NEW post), 2026-12-31. Shell: Tangier to the Sahara. Run once, never again.
# Usage, from the project root: python .claude/tools/tour-build/rabat-sahara-copy.py --len (lengths only), then without --len (build)
import re,json,os,sys
from PIL import Image
F='blog/rabat-to-sahara-desert.html';SRC='blog/tangier-to-sahara-desert.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='rabat-to-sahara-desert-night-dunes-hero.webp';HW,HH=1500,1000
HALT='Orange Sahara desert dunes under the stars, reached from Rabat by road or by plane'
TITLE='Rabat to the Sahara Desert: Road, Flight and Days Needed'
H1='How to Get from Rabat to the Sahara Desert'
DESC='Rabat to the Sahara desert is about 600 km, 9 hours by road. See what works in 3, 4 or 5 days, the direct flight few guides mention, and the night bus.'
RR='tours/3-day-desert-tour-rabat-merzouga-rabat.html';RM='tours/3-day-desert-tour-rabat-merzouga-marrakech.html'
ER='tours/3-day-errachidia-to-merzouga-desert-tour.html';F3='tours/3-day-fes-to-marrakech-desert-tour.html';F4='tours/4-day-fes-to-marrakech-desert-tour.html'
FM='blog/fes-to-merzouga-where-to-stop.html';TK='blog/tizi-n-tichka-pass-closed.html';WO='blog/is-the-sahara-desert-worth-it.html'
HC='blog/merzouga-hotel-or-camp.html';RH='destinations/rabat.html'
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
p('Merzouga, the nearest high dunes, is about 600 km from Rabat. The road takes about 9 hours with stops, so you need 3 days at least. A direct flight also leaves Rabat for the desert side twice a week, and few people know it.'),
p('On our tours from Rabat, we leave at 06:30. You have lunch in Midelt, and a camel takes you into the dunes before dark. It is one long day, then two shorter ones.'),
h2('how-far','How Far Is the Sahara Desert from Rabat?'),
p('Rabat to Merzouga is about 600 km. The first part, to Meknes, is motorway. Then the road climbs to Ifrane and Azrou, crosses a high plateau to Midelt, and follows the Ziz Valley down to the sand.'),
p('A map app shows about 8 and a half hours, without one stop. With coffee, lunch and photos, count 9 hours or a little more. For a driver who does not know the road, it is a tiring day.'),
p('So Rabat to Merzouga and back in one day is not possible. One way in a day works if you leave early and somebody else drives. If you drive yourself, sleep in Midelt.'),
fig('rabat-skyline-before-desert-trip-fig.webp','Rooftops and the base of the Mohammed VI Tower beside Rabat, at the start of the road to the Sahara desert'),
h2('how-many-days','Rabat to the Sahara by Number of Days'),
p('Three days is the shortest trip we sell from Rabat. With four, you start in Fes, and the long first day is one hour shorter. With five, you also have a full day in the medina.'),
T(['Full days','Best plan','From'],[
['1 or 2','No Sahara. See Meknes and Volubilis, or Fes by train','–'],
['3, by road','Rabat, one camp night, then Rabat or Marrakech','€340'],
['3, by plane','Fly on Wednesday, two nights at the dunes, back on Friday','€340 + flights'],
['4','Train to Fes, then 3 days to Marrakech','€340 + train and hotel'],
['5','Train to Fes, a day in the medina, then 3 days to Marrakech','€340 + train and hotel']]),
p('Prices are per person for private tours. Count full days only. If you land in Rabat at noon, that day does not count.'),
p('For 4 or 5 days, use the '+a(F3,'3-day desert tour from Fes to Marrakech')+'. If you have one more day, take the '+a(F4,'4-day version')+', from €485 per person.'),
note('Not sure about so much road?','Two long drives for one night in the sand is not for everyone. Read '+a(WO,'is the Sahara desert worth it')+' before you book.'),
h2('direct-flight','Direct Flight from Rabat to Errachidia'),
p('Yes, there is one. Royal Air Maroc flies from Rabat-Salé to Errachidia in about 1 hour 25 minutes. In December 2026 the timetables show it on Wednesday and Friday, early in the morning.'),
p('From Errachidia airport, Merzouga is 125 km away, about 2 hours by car. So you can have breakfast in Rabat and lunch next to the dunes. The plane flies back the same morning.'),
T(['Day','What you do','Night'],[
['Wednesday','Early flight, drive to Merzouga, camel ride at sunset','Desert camp'],
['Thursday','Dunes at sunrise, then a 4×4 day with nomads and Khamlia','Hotel by the dunes'],
['Friday','Leave at about 06:30 for the flight to Rabat','Home']]),
p('<strong>Sleep in the camp first.</strong> On Friday you must leave early, and in winter it is still dark. If the camp is your last night, you miss the sunrise. That is the reason to be there on Wednesday.'),
p('Our '+a(ER,'3-day tour from Errachidia airport')+' starts at €340 per person, without the flights. It normally puts the hotel first. Tell us you fly from Rabat, and ask for a plan around your flight.'),
UL('<strong>Check your dates first.</strong> Two flights a week is not much, and the days can change. Look on the '+X('https://www.royalairmaroc.com/en_ma/flights-from-rabat-to-errachidia','Royal Air Maroc website')+' before you book a hotel.',
'<strong>Book the car too.</strong> No bus to Merzouga waits at the airport. A driver should be there when you land.',
'<strong>No flight on your day?</strong> Fly one way only. Go out by plane, then finish by road in Fes or Marrakech.'),
h2('train-and-bus','Rabat to Merzouga by Train and Night Bus'),
p('This is the cheapest way, about 275 to 415 MAD. No train goes to the desert, and we found no direct bus from Rabat to Merzouga. You change in Fes or in Meknes.'),
T(['Way','Time','Price'],[
['Train to Fes, then the night bus','About 13 h with the wait','275 to 415 MAD'],
['Bus to Meknes, then a second bus','About 12 h','270 to 390 MAD'],
['Private car','About 9 h','In the tour price']]),
p('We prefer the change in Fes. Trains from Rabat are frequent and take 2.5 to 3 hours. Take one after lunch. You have time for dinner in Fes before the bus leaves, at about 20:30.'),
p('In Meknes there is only one bus a day to Merzouga. If your first bus is late, you wait until the next day. In Fes you can at least use that day well.'),
p('The night bus reaches Merzouga between 05:00 and 06:15. It is dark, and in winter it is cold. Write to your hotel before you leave and ask two things: can they meet you, and is a room free so early?'),
note('Is the night bus right for you?','You save money and a hotel night, but you miss the cedar forest and the Ziz Valley. See '+a(FM,'night bus or day drive from Fes')+'.'),
h2('way-back','Return to Rabat or Finish in Marrakech?'),
p('Finish in Marrakech, unless your flight leaves from Rabat. The drive is no longer, and every hour of it is new. You see the Todra Gorge, the Dades Valley and Aït Ben Haddou.'),
T(['','Back to Rabat','On to Marrakech'],[
['Road, day 1','About 9 h','About 9 h'],
['Road, day 2','About 4.5 h','About 5 h'],
['Road, day 3','About 6.5 h','About 6 h'],
['Second night','Midelt','Dades Valley'],
['You also see','Meknes and Volubilis','Todra Gorge, Aït Ben Haddou'],
['From','€340','€340']]),
p('The '+a(RM,'3-day tour from Rabat to Marrakech')+' is the better one for a first trip. If you still need Rabat at the end, a direct train brings you back in about 4 hours.'),
p('Do you live in Rabat, or is your suitcase in a hotel there? Then take the '+a(RR,'3-day round trip from Rabat')+'. The way home goes through the Roman town of Volubilis, not only along the road you know.'),
fig('volubilis-arch-rabat-desert-return-fig.webp','Roman arch of Caracalla at Volubilis, a stop on the way back from the Sahara desert to Rabat'),
h2('winter','Snow on the Road from Rabat to Merzouga'),
p('Snow can close the road between Azrou and Midelt. It happened in December 2025 and again in January 2026. Snowploughs open it again, but you can lose some hours or, in a bad storm, a few days.'),
UL('<strong>The day before:</strong> call the road line, 05 37 71 17 17. It answers day and night.',
'<strong>In December and January:</strong> sunset in Merzouga is at about 17:15. We may leave Rabat a little before 06:30, so you still ride at sunset.',
'<strong>After the tour:</strong> keep one free day before a flight home. Do not fly on the same evening in midwinter.'),
p('If you finish in Marrakech, there is a second high pass. Our post on the '+a(TK,'Tizi n’Tichka pass in snow')+' explains the other roads.'),
fig('ifrane-snow-rabat-to-merzouga-fig.webp','House with a steep tiled roof in the snow in Ifrane, on the road from Rabat to Merzouga'),
]
FAQ=[
('Is there a desert closer to Rabat?','No. Near Rabat you find beaches and forest. The stone desert of Agafay is close to Marrakech, but it has no high dunes.'),
('Can we leave for the desert straight from Rabat airport?','After a morning landing, you can reach Fes or Midelt that day, not the dunes. After a later flight, sleep in Rabat first.'),
('Should we skip Rabat to have more time in the desert?','With 3 or 4 days, yes, if your flight can land in Fes or Errachidia. With a week, one night in Rabat is a calm start.'),
('Can we stop in Fes on the way?','Yes, but add a night. Fes is about 2.5 hours from Rabat, and one hour in the medina is not enough. The next day you drive to the dunes.'),
('Is the first day too long for children?','For small children, yes. Ask for a night in Midelt, and the 9 hours become two short days. Bring snacks, because lunch can be late.'),
]
FH,FI='Rabat to Sahara Desert FAQ','rabat-sahara-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(RM,'3-Day Tour Rabat to Marrakech'),(RR,'3-Day Round Trip from Rabat'),(ER,'3-Day Tour from Errachidia')]))
asd=asd.replace(uls[1],rel(uls[1],[(FM,'Fes to Merzouga: Where to Stop'),(HC,'Merzouga: Hotel or Camp'),(WO,'Is the Sahara Desert Worth It')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Desert Trip from Rabat'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates and the city you fly home from. We tell you if the road or the plane is better for you.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'rabat to sahara desert, rabat to merzouga, how to get to merzouga from rabat, rabat to merzouga bus, rabat to merzouga flight, sahara desert tour from rabat',head)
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
r1('numberOfItems":82','numberOfItems":83');r1('These 82 guides','These 83 guides');r1('All articles</span><b>82</b>','All articles</span><b>83</b>');r1('Sahara Desert</span><b>16</b>','Sahara Desert</span><b>17</b>');r1('Search 82 articles','Search 83 articles')
li=re.search(r'\{[^{}]*"position":82,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":83,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('id="sahara-desert-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'The road, the direct flight and the night bus compared, with the best plan for 3, 4 or 5 days.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/'+SRC+'</loc><lastmod>2026-12-31</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace(SRC,F))
def box(src,dst,b,w,h,q):
    im=Image.open(I+src).convert('RGB').crop(b).resize((w,h),Image.LANCZOS);im.save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
box('cta-stars.jpg',HERO,(0,682,1170,1462),HW,HH,80)
box('rabat-mohammed-vi-tower.jpg','rabat-skyline-before-desert-trip-fig.webp',(0,409,720,889),900,600,76)
box('volubilis-arch-of-caracalla-banner.webp','volubilis-arch-rabat-desert-return-fig.webp',(0,0,1200,800),900,600,76)
box('ifrane-house-snow.jpg','ifrane-snow-rabat-to-merzouga-fig.webp',(0,60,1200,860),900,600,74)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
print('left:',re.findall(r'.{30}(?:Tangier|tangier|ferry|Spain).{30}',s[s.index('<h1>'):s.index('</article>')])[:8],re.findall(r'.{20}tangier-to-sahara.{20}',s)[:5])
