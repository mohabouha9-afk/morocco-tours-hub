# Morocco in June (NEW post), 2026-12-28. Takes the May post as shell. Run once, never again.
import re,json,os
from PIL import Image
F='blog/morocco-in-june.html';SRC='blog/morocco-in-may.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='atlantic-coast-cliffs-june-hero.webp';HW,HH=1500,1000
HALT='Green cliffs above the Atlantic waves on the coast south of Agadir, a cool place in Morocco in June'
TITLE='Morocco in June: Is It Too Hot? Where to Go by Week'
H1='Morocco in June: Heat by Week and Where to Go'
DESC='In June, Merzouga averages 38 °C and Essaouira 24 °C. See why early June suits the desert, when to choose the coast, and how to plan a hot day.'
D4='tours/4-day-marrakech-to-merzouga-desert-tour.html';CO='tours/7-day-coastal-morocco-tour-from-marrakech.html';NO='tours/7-day-northern-morocco-tour.html'
E3='tours/3-day-marrakech-essaouira-tour.html';AT='tours/marrakech-atlas-mountains-day-trip.html';LX='tours/merzouga-luxury-desert-camp.html'
BM='blog/best-time-to-visit-morocco.html';BS='blog/best-time-to-visit-sahara-desert.html';MAY='blog/morocco-in-may.html';CP='blog/luxury-vs-standard-desert-camp.html';WW='blog/what-to-wear-in-morocco.html';ES='destinations/essaouira.html'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
x=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
def p(*s):return f'<p>{s[0]}</p>' if len(s)==1 else '<p class="m-paras">'+' '.join(f'<span>{z}</span>' for z in s)+'</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
B=[
p('Morocco in June is a good trip if you choose the place by the week. Until about 10 June you can still enjoy the desert. After 20 June, go to the coast, the Atlas or the north.',
  'In summer our camels leave at about 18:00, more than two hours later than in winter. The sun decides the timetable, and this guide shows you how to use it.'),
h2('weather','Morocco Weather in June, Early and Late'),
p('The coast hardly changes during the month. Inland, the last ten days are 2 to 3 degrees hotter than the first ten.'),
T(['Day / night','1 to 10 June','21 to 30 June','Plan for'],[
['Essaouira','23 / 17 °C','25 / 19 °C','Walks and a windproof jacket'],
['Agadir','25 / 17 °C','26 / 18 °C','Beach, with misty mornings'],
['Tangier','26 / 17 °C','28 / 19 °C','City walks and sea views'],
['Imlil (Atlas)','23 / 11 °C','26 / 14 °C','Village walks, a warm layer'],
['Chefchaouen','27 / 14 °C','30 / 17 °C','Lanes early, river at noon'],
['Fes','31 / 17 °C','34 / 19 °C','The medina before lunch'],
['Marrakech','33 / 17 °C','35 / 19 °C','Early sights, a pool'],
['Merzouga (Sahara)','37 / 23 °C','40 / 25 °C','Sunrise and sunset only']]),
p('These are our averages for 2016 to 2025, from the '+x('https://open-meteo.com/en/docs/historical-weather-api','Open-Meteo weather archive')+'. Look at the forecast five days before you travel, because a hot spell can add 8 to 10 degrees inland.'),
p('Rain is rare in the south and on the coast. Imlil still gets about five wet days in June, and Chefchaouen three or four, so pack a light rain jacket for the hills.'),
h2('sahara-heat','Is the Sahara Too Hot in June?'),
p('In early June, no, if you accept a slow midday. In late June, yes, for most people. The number of very hot days shows the difference:'),
T(['Merzouga in June','Days of 38 °C or more','Our advice'],[
['1 to 10 June','About 3 in 10','Go, for one night in a camp'],
['11 to 20 June','About 5 in 10','Go only with air conditioning at night'],
['21 to 30 June','About 9 in 10','Choose the coast, or come back in October']]),
p('The night is the real question. Many visitors plan for the hot afternoon and forget that they also have to sleep.',
  'A simple tent has no cooling. '+a(LX,'Our luxury camp in Merzouga')+' has air conditioning at night. We confirm it in writing before you pay, with any extra cost.'),
p('Some camps close for part of the summer. Ask which camp is open on your date, and what cools the tent. Our comparison of '+a(CP,'luxury and standard desert camps')+' has the full list of questions.'),
fig('merzouga-luxury-camp-lanterns-june-fig.webp','Luxury camp near Merzouga at night, with lanterns along the carpet between the tents'),
h2('hour-by-hour','A June Day and Night in Merzouga, Hour by Hour'),
p('In June the sun rises at about 05:10 and sets at about 19:20. These are average temperatures outside, in the shade. A closed tent can feel hotter.'),
T(['Time','Early June','Late June','What to do'],[
['05:00','24 °C','26 °C','Climb the nearest dune for sunrise'],
['08:00','28 °C','30 °C','Breakfast, then leave the sand'],
['12:00','35 °C','38 °C','Pool, lunch, or a cool car'],
['16:00','37 °C','40 °C','Stay inside. This is the peak'],
['18:00','36 °C','39 °C','Camels leave, or take the 4×4'],
['20:00','33 °C','36 °C','Dinner outside, after sunset'],
['22:00','31 °C','34 °C','Too hot to sleep for many people'],
['02:00','27 °C','29 °C','The first cooler hours']]),
p('So the best part of a June day is before breakfast. Go to bed early, get up at 04:45, and keep the afternoon free for a nap.'),
p('Is the ride too much in the heat? Tell us, even on the same day. A 4×4 can take you to the camp in place of the camel.'),
p('Do not walk barefoot in the dunes in the afternoon. The sand is much hotter than the air. Carry at least two litres of water each for a day by the dunes.'),
h2('best-places','Best Places to Visit in Morocco in June'),
p('Pick one of these four if you want to be outside all day:'),
UL('<strong>Essaouira</strong> is the coolest city, about 24 °C. The wind is strong, with gusts of 50 km/h on about 19 days. It is a place for walks, fish and kitesurfing, not for lying on the sand.',
'<strong>Agadir and Taghazout</strong> are better for the beach. Mornings can be misty, so keep the sand for the afternoon.',
'<strong>Imlil and the High Atlas</strong> are about 10 degrees cooler than Marrakech. It is an easy day out: our '+a(AT,'Atlas Mountains day trip')+' starts from €70 per person.',
'<strong>Tangier and Chefchaouen</strong> suit people who like towns and hills. Near Chefchaouen, the Akchour river is a cool walk for a hot noon.'),
fig('akchour-gorge-fig.webp','Green gorge of Akchour near Chefchaouen, a cool river walk for a hot June day'),
h2('routes','Two June Routes: Desert Early, Coast or North Late'),
p('First look at your dates. Then choose the route that puts you in the right place on those days:'),
T(['Private tour','Best dates','Nights','Longest drive','From, per person'],[
[a(D4,'4 days, Marrakech to Merzouga'),'1 to 10 June','Dades, desert camp, Ouarzazate','6 to 7 h','€485'],
[a(CO,'7 days on the Atlantic coast'),'Any week, best after 20 June','Essaouira, Imsouane, Taghazout, Agadir','3 h','€920'],
[a(NO,'7 days in the north'),'Any week','Tangier, Chefchaouen, Fes','4.5 h','€920']]),
p('The desert tour has long drives, and in June that helps you. You cross the hottest hours in a car with air conditioning, and reach Merzouga late in the day.'),
p('The coast tour has short drives and no hot city after the first morning. The northern tour ends with two nights in Fes, so keep that medina walk for the morning.'),
p('Do you have only three days in late June? See Marrakech early, then sleep by the sea on the '+a(E3,'3-day Marrakech and Essaouira tour')+', from €340.'),
h2('marrakech-fes','Marrakech and Fes in the June Heat'),
p('Both cities work in June if you split the day in two. In Marrakech it is about 22 °C at 08:00 and 33 °C at 14:00.'),
UL('<strong>08:00 to 11:30:</strong> palaces, gardens and souks. Start with the place that has the longest queue.',
'<strong>12:00 to 17:00:</strong> lunch, a pool, a hammam or your room.',
'<strong>After 18:00:</strong> the medina again, and dinner on a roof.'),
p('One year is not like another. Marrakech had no day of 38 °C in June 2018, and 12 of them in June 2017. Book a room with air conditioning, even for the first week.'),
h2('festivals','June 2027 Festivals and Crowds'),
p('The big date is the '+x('https://en.yabiladi.com/articles/details/197611/gnaoua-festival-wraps-27th-edition.html','Gnaoua festival in Essaouira')+', from 24 to 26 June 2027. The town fills up, so book your riad months before. If you want a quiet '+a(ES,'Essaouira')+', come earlier in the month.'),
p('The Fes Festival of World Sacred Music was on 4 to 7 June in 2026, but in May the year before. The 2027 dates are not announced. Do not buy a flight for it yet.'),
p('Eid al-Adha is in the middle of May in 2027. So shops and transport should be back to normal in June.'),
h2('who-should-avoid','Who Should Avoid the Desert in June'),
p('We would not send these travellers to the dunes in June, even in the first week:'),
UL('Babies and small children.','Older travellers who do not sleep well in the heat.','Pregnant women.','Anyone with a heart, kidney or breathing problem. Ask your doctor first.'),
p('For them, the coast is a real holiday and not a second choice. If the Sahara is the dream, move the trip. '+a(BS,'The best months for the Sahara')+' are March, April, October and November.'),
p('Everyone should know the signs of heat exhaustion, such as headache, dizziness and feeling sick. The '+x('https://www.nhs.uk/conditions/heat-exhaustion-heatstroke/','NHS page on heat exhaustion')+' explains what to do.'),
]
FAQ=[
('Can you swim in Morocco in June?','Yes, but the Atlantic stays fresh, about 19 to 21 °C near Agadir in summer. Swim where there is a lifeguard, because currents can be strong. For warm water, choose a hotel pool.'),
('Are there mosquitoes in Morocco in June?','You may meet some in the evening, mostly near rivers, gardens and pools. Pack a repellent, and ask your riad for a room with a net or air conditioning.'),
('What should I wear in Morocco in June?','Loose linen or cotton that covers your shoulders and knees, a hat and closed shoes for the sand. Add a windproof jacket for Essaouira and a jumper for the Atlas.'),
('Is June or September better for Morocco?','For the desert, late September. Merzouga is about 35 °C in September and 38 °C in June. For Marrakech the two are equal. For long, light evenings, choose June.'),
('Is May or July better if we cannot come in June?','May, for almost every route. In July, Merzouga passes 40 °C and Marrakech is close to it. Only the coast stays the same.'),
]
FH,FI='FAQ: Morocco in June','june-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+'\n      </section>'
TOC.append((FI,FH))
assert not os.path.exists(F),'already built'
rd=lambda f:open(f,encoding='utf8',newline='').read()
s=rd(SRC).replace('\r\n','\n')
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
asd=asd.replace(uls[0],rel(uls[0],[(CO,'7-Day Coastal Morocco Tour'),(NO,'7-Day Northern Morocco Tour'),(D4,'4-Day Marrakech to Merzouga Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(BM,'Best Time to Visit Morocco'),(MAY,'Morocco in May'),(WW,'What to Wear in Morocco')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
OH='kelaat-mgouna-kasbah-green-valley-hero.webp'
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}essaouira-sea-walls-dusk.webp" alt="Sea walls of Essaouira at dusk" width="1920" height="1280" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your June Trip to Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your June dates and who is travelling. We tell you honestly if the desert fits that week, and send a route with a clear price.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'morocco in june, how hot is morocco in june, morocco in early june, morocco in late june, sahara desert in june, best places to visit in morocco in june',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-12-28',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
s=head+body
# every shared-file edit is prepared and asserted before anything is written
b=rd('blog.html');nl='\r\n' if '\r\n' in b else '\n';b=b.replace('\r\n','\n')
def r1(o,n):
    global b
    assert b.count(o)==1,(o,b.count(o));b=b.replace(o,n)
r1('numberOfItems":67','numberOfItems":68');r1('These 67 guides','These 68 guides');r1('All articles</span><b>67</b>','All articles</span><b>68</b>');r1('Search 67 articles','Search 68 articles')
m=re.search(r'(When to (?:Go|Visit)[^<]*</span><b>)(\d+)(</b>)',b);assert m;print('category count',m[2]);b=b[:m.start()]+m[1]+str(int(m[2])+1)+m[3]+b[m.end():]
li=re.search(r'\{[^{}]*"position":67,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":68,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('href="blog/morocco-in-may.html"',b.index('</head>'));i=b.rindex('<li>',0,k);j=b.index('</li>',k)+5
c=b[i:j]
c=c.replace(SRC,F)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="Green cliffs above the Atlantic south of Agadir" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'Early or late June? See the desert heat hour by hour, the cooler places, and which route fits your dates.'+z[2],c)
b=b[:j]+'\n        '+c+b[j:]
sm=rd('sitemap.xml');ml='\r\n' if '\r\n' in sm else '\n'
o='  <url><loc>https://moroccotourshub.com/blog/morocco-in-may.html</loc><lastmod>2026-12-28</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert sm.count(o)==1
L=[(BM,'June to August is too hot for most people.','June to August is too hot for most people, but the first days of <a href="../'+F+'">June in Morocco</a> can still work.'),
(MAY,'leave the middle of the day free.</p>','leave the middle of the day free. Coming a little later? See <a href="../'+F+'">Morocco in June</a>, week by week.</p>'),
(BS,'<li><strong>About 05:10 in June:</strong> sunrise on the dunes. This is the coolest part of the day.</li>','<li><strong>About 05:10 in June:</strong> sunrise on the dunes. This is the coolest part of the day. Here is <a href="../'+F+'">a June day in Merzouga, hour by hour</a>.</li>'),
(ES,'24 to 26 June 2027, so book your riad early.','24 to 26 June 2027, so book your riad early. Our guide to <a class="sdh-link" href="../'+F+'">Morocco in June</a> has the weather for those days.')]
W=[]
for f,o1,n1 in L:
    t=rd(f);assert t.count(o1)==1,(f,t.count(o1));W.append((f,t.replace(o1,n1)))
def crop(src,dst,w,h,cy,q):
    im=Image.open(I+src).convert('RGB');W0,H0=im.size;nh=int(W0*h/w);t=int((H0-nh)*cy)
    im.crop((0,t,W0,t+nh)).resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
crop('tiznit-coast-cliffs.jpg',HERO,1500,1000,.6,70)
crop('luxury-camp-night.jpg','merzouga-luxury-camp-lanterns-june-fig.webp',900,600,0,72)
wr=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
wr(F,s);wr('blog.html',b.replace('\n',nl));wr('sitemap.xml',sm.replace(o,o+ml+o.replace(SRC,F)))
for f,t in W:wr(f,t)
print(len(TITLE),len(DESC),'left:',re.findall(r'.{30}\bMay\b.{20}',s))
