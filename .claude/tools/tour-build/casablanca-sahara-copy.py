# Casablanca to the Sahara desert (NEW post), 2026-12-29. Takes "Is the Sahara worth it" as shell. Run once, never again.
# Usage: python casablanca-sahara-copy.py --len   (lengths only)   |   python casablanca-sahara-copy.py HERO.jpg   (build)
import re,json,os,sys
from PIL import Image
F='blog/casablanca-to-sahara-desert.html';SRC='blog/is-the-sahara-desert-worth-it.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='ziz-valley-palm-grove-hero.webp';HW,HH=1500,1000
OH='sahara-camel-riders-golden-dunes-hero.webp'
HALT='Palm groves of the Ziz Valley, on the road from Casablanca to the Sahara desert'
TITLE='Casablanca to the Sahara Desert: Best Way by Days You Have'
H1='How to Get to the Sahara Desert from Casablanca'
DESC='The Sahara is about 650 km from Casablanca. See what works in 3, 4, 5 or 7 days, by road, plane, train or bus, and which way back saves you a long drive.'
C4='tours/4-day-casablanca-to-merzouga-desert-tour.html';C6='tours/6-day-casablanca-to-marrakech-tour.html';C7='tours/7-day-morocco-tour-from-casablanca.html'
ER='tours/3-day-errachidia-to-merzouga-desert-tour.html';RR='tours/3-day-desert-tour-rabat-merzouga-rabat.html';RM='tours/3-day-desert-tour-rabat-merzouga-marrakech.html'
M3='tours/3-days-desert-tour-marrakech-to-merzouga.html';AN='tours/agafay-desert-camp-overnight.html';CT='tours/morocco-tours-from-casablanca.html'
WI=SRC;RG='blog/marrakech-to-merzouga-route-guide.html';GA='blog/how-to-get-around-morocco.html';PD='blog/private-driver-in-morocco.html'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
p=lambda t:f'<p>{t}</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
B=[
p('To get to the Sahara desert from Casablanca, take the road by Fes if you have 4 days or more. With 3 days, fly to Errachidia or start in Rabat. With 1 or 2 days, it is too far.'),
p('The dunes we mean are at Merzouga, on the other side of the Atlas mountains. On our 4-day tour from Casablanca, you sleep in Fes first and reach the camp on the second evening.'),
h2('how-far','How Far Is the Sahara Desert from Casablanca?'),
p('Merzouga is about 650 km from Casablanca by the shortest road. That is 9 to 10 hours of driving without stops. Add lunch and a few breaks, and it takes the whole day.'),
p('On a map it looks like one long drive. But only the first part is motorway. After Meknes the road climbs over the Middle Atlas, then follows the Ziz Valley down to the desert.'),
p('If you drive yourself, do not plan it in one day. You would arrive tired, probably after sunset. Stop for the night in Fes or Midelt.'),
fig('casablanca-hassan-ii-mosque-night-fig.webp','Hassan II Mosque in Casablanca lit up above the ocean in the evening'),
h2('by-days','Casablanca to the Sahara by Number of Days'),
p('Count only your full days. Leave out the day you land and the day you fly home.'),
T(['Full days','Best plan','You finish in'],[
['1 or 2','No Sahara. Take the train to Marrakech, then '+a(AN,'a night in Agafay')+' (from €115)','Marrakech'],
['3','Fly in for the '+a(ER,'3-day Errachidia tour')+', or take the '+a(RR,'3-day tour from Rabat')+' (each from €340)','Errachidia or Rabat'],
['4','The '+a(C4,'4-day Casablanca to Merzouga tour')+' (from €485)','Marrakech'],
['5','The same 4-day tour, with one more night in Fes','Marrakech'],
['6','The '+a(C6,'6-day tour')+' (from €775), with a guided day in Fes','Marrakech'],
['7','The '+a(C7,'7-day tour')+' (from €920), with Chefchaouen and Fes','Marrakech']]),
p('Prices are per person, and flights are extra. Four days is our shortest tour by road from Casablanca. You drive about 4 hours on day one, then 8, 5 and 6.'),
p('With 5 days, use the extra one in Fes. On the 4-day tour you arrive there around 17:00 and leave after breakfast, so there is no time for the old medina with a guide.'),
p('Three days is possible, but only if the desert is your main reason to come. If you also want to see cities, read '+a(WI,'is the Sahara worth it')+' before you decide.'),
h2('fes-or-marrakech','Go by Fes, Come Back by Marrakech'),
p('This way you never repeat a road. You see the cedar forest and the Ziz Valley on the way out. Then you pass the Todra Gorge and Aït Ben Haddou on the way back.'),
p('So look for a ticket into Casablanca and home from Marrakech. Do it before you book a tour. It saves you the last 3 hours of road.'),
p('If you already have a return ticket from Casablanca, keep one more day. We reach Marrakech in the late afternoon, and you travel to Casablanca the next morning.'),
p('Do you want more time in Marrakech, and not in Fes? Take the train there, about 3 hours. Then join our '+a(M3,'3-day tour from Marrakech')+' (from €340), which brings you back.'),
h2('flights','Flights from Casablanca to Errachidia'),
p('The plane is the fastest way. Merzouga has no airport, so you land in Errachidia after about one hour. The dunes are 125 km further, about 2 hours by car.'),
p('The catch is the time. Royal Air Maroc leaves Casablanca late, between 22:00 and 23:00. So you reach your hotel by the dunes at about 01:00 or 02:00, and you sleep in the next day.'),
p('The flight back leaves Errachidia around 06:15. For that one, sleep your last night in Errachidia, 10 minutes from the airport. Or do not fly back, and go on by road to Fes or Marrakech.'),
UL('<strong>Check your date.</strong> In late December 2026 the timetable showed one flight every day. Some websites still say 4 to 6 a week.',
'<strong>Leave time in Casablanca.</strong> If your first flight is late, you can miss the only one that evening.',
'<strong>Book the car first.</strong> The bus to Merzouga does not leave from the airport. On our tour a driver waits for you, even after midnight.'),
h2('bus-train','Casablanca to Merzouga by Bus or Train'),
p('No train goes to the desert, and we found no direct bus to Merzouga. The simplest way is a train to Fes, about 4 hours. Then take the Supratours night bus at about 20:30.'),
T(['Way','Time to Merzouga','The catch'],[
['Private car','2 days, with a night in Fes','Costs more, but you see the road'],
['Plane and car','About 3 h, plus the airport wait','You arrive in the night'],
['Train and night bus','About 15 h, with the wait in Fes','You see nothing of the road'],
['Two buses','13 to 18 h','You must catch the second one']]),
p('The night bus reaches Merzouga between 05:00 and 06:15. Before you book, ask your hotel if someone can meet you and if a room is ready so early.'),
p('Two buses cost about 330 to 580 MAD on Rome2rio (December 2026). The camp and the camel ride are extra. See '+a(GA,'trains and buses in Morocco')+' before you choose.'),
fig('merzouga-gate-dune-road-fig.webp','Town gate and road in the Moroccan Sahara with a high orange dune behind'),
h2('three-days-rabat','Only 3 Days: Start Your Desert Tour in Rabat'),
p('Rabat is about one hour from Casablanca by train, and it is on the way. Sleep there the night before. We pick you up at 06:30, and you ride a camel into the dunes the same evening.'),
p('That first day is long, about 9 hours. The next two are shorter. You choose where to finish:'),
UL('<strong>Back in Rabat.</strong> You sleep in Midelt on the way, then see Meknes and the Roman town of Volubilis. After that, the train takes you to Casablanca.',
'<strong>In Marrakech.</strong> The '+a(RM,'3-day Rabat to Marrakech tour')+' goes by the Todra Gorge and Aït Ben Haddou. It also starts from €340.'),
p('We can also pick you up in Casablanca, about an hour earlier. We still prefer the night in Rabat, because that first day is long enough.'),
h2('winter','Winter Snow on the Road to Merzouga'),
p('Snow can close the road between Azrou and Midelt for a short time. It happened in <a href="https://barlamantoday.com/2025/12/24/snow-forces-closure-of-16-roads-in-eight-moroccan-provinces/" target="_blank" rel="noopener">December 2025</a> and again in January 2026.'),
p('This is the main road from Fes to the desert. From December to February, keep one free day between your tour and your flight home. Pack a warm jacket for the mountains too.'),
fig('azrou-cedar-forest-snow-fig.webp','Snow on the ground in the cedar forest near Azrou, in the Middle Atlas'),
]
FAQ=[
('Is Casablanca in the desert?','No. Casablanca is a big port on the Atlantic, with mild and damp air. The high dunes are on the other side of the Atlas mountains.'),
('Can you visit the Sahara from Casablanca in one day?','No. You would spend about 20 hours in a car. For one free day, see the Hassan II Mosque and Rabat instead.'),
('Is Agafay the same as the Sahara?','No. Agafay is a stone desert near Marrakech, with no sand dunes. It is good for one night when you have no time for Merzouga.'),
('What do we do with our suitcases at the camp?','Leave the big ones in the car. Take a small bag with warm clothes, a toothbrush and a charger for the night.'),
('Can we finish at Casablanca airport?','Yes, on the day after the tour. From Marrakech it is about 3 hours by road, so choose an afternoon or evening flight.'),
]
FH,FI='Casablanca to Sahara Desert FAQ','casablanca-sahara-faq'
if '--len' in sys.argv:
    for z in re.findall(r'<(?:p|li)>(.*?)</(?:p|li)>',''.join(B)):
        t=re.sub('<[^>]+>','',z)
        if len(t)>185:print(len(t),t[:70])
    print(len(TITLE),len(DESC));sys.exit()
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
asd=asd.replace(uls[0],rel(uls[0],[(C4,'4-Day Casablanca to Merzouga Tour'),(ER,'3-Day Errachidia to Merzouga Tour'),(CT,'All Tours from Casablanca')]))
asd=asd.replace(uls[1],rel(uls[1],[(WI,'Is the Sahara Desert Worth It?'),(PD,'Private Driver in Morocco'),(RG,'Marrakech to Merzouga Route Guide')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Desert Trip from Casablanca'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your flight times and how many days you have. We tell you which way to the dunes fits, and what it costs.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'how to get to the sahara desert from casablanca, casablanca to sahara desert, casablanca to merzouga, flights from casablanca to errachidia, casablanca to merzouga bus',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-12-29',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
s=head+body
# blog list and sitemap: prepared before anything is written
b=rd('blog.html');nl='\r\n' if '\r\n' in b else '\n';b=b.replace('\r\n','\n')
def r1(o,n):
    global b
    assert b.count(o)==1,(o,b.count(o));b=b.replace(o,n)
r1('numberOfItems":72','numberOfItems":73');r1('These 72 guides','These 73 guides');r1('All articles</span><b>72</b>','All articles</span><b>73</b>');r1('Sahara Desert</span><b>12</b>','Sahara Desert</span><b>13</b>');r1('Search 72 articles','Search 73 articles')
li=re.search(r'\{[^{}]*"position":72,[^{}]*\}',b)[0]
nw=re.sub(r'"name":"[^"]*"',f'"name":"{H1}"',li.replace('"position":72','"position":73')).replace('blog/marrakech-to-fes-train-or-desert.html',F);assert nw.count(F)==1
r1(li,li+','+nw)
k=b.index('id="sahara-desert-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'The best way for 3, 4, 5 or 7 days, by road, plane, train or bus, with the catch of each one.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/blog/marrakech-to-fes-train-or-desert.html</loc><lastmod>2026-12-29</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace('blog/marrakech-to-fes-train-or-desert.html',F))
def crop(src,dst,top,w,h,q):
    im=Image.open(src).convert('RGB');W,H=im.size;nh=int(W/1.5);t=min(int(H*top),H-nh)
    im.crop((0,t,W,t+nh)).resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
crop(sys.argv[1],HERO,0,1500,1000,62)
crop(I+'casablanca.webp','casablanca-hassan-ii-mosque-night-fig.webp',.1,900,600,74)
crop(I+'azrou-cedar-forest-snow.jpg','azrou-cedar-forest-snow-fig.webp',.2,900,600,66)
crop(I+'desert-town-arch-dune.jpg','merzouga-gate-dune-road-fig.webp',.36,900,600,78)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
print(len(TITLE),len(DESC),'left:',re.findall(r'.{30}(?:[Ww]orth [Ii]t|worth-it).{20}',s)[:12])
