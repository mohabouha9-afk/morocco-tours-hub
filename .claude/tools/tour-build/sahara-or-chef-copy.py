# Sahara desert or Chefchaouen (NEW post), 2026-12-29. Shell: Fly into Casablanca or Marrakech. Run once, never again.
# Usage: python sahara-or-chef-copy.py --len | python sahara-or-chef-copy.py (build), then: node .claude/tools/route-map.mjs blog/sahara-desert-or-chefchaouen.html chef-sahara
import re,json,os,sys
from PIL import Image
F='blog/sahara-desert-or-chefchaouen.html';SRC='blog/fly-into-casablanca-or-marrakech.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='chefchaouen-town-hillside-hero.webp';HW,HH=1500,1000
OH='marrakech-airport-terminal-hero.webp'
HALT='Chefchaouen on its green hillside, the northern choice in Sahara desert or Chefchaouen'
TITLE='Sahara Desert or Chefchaouen? How to Choose by Days'
H1='Sahara Desert or Chefchaouen, or Both?'
DESC='Sahara desert or Chefchaouen? With 5 or 6 days, choose one. For both, plan a week or more. Compare hours by road, weather and the best route.'
T7='tours/7-day-morocco-tour-tangier-to-marrakech.html';C7='tours/7-day-morocco-tour-from-casablanca.html';M8='tours/8-day-marrakech-to-casablanca-tour.html'
M10='tours/10-day-marrakech-to-casablanca-tour.html';T5='tours/5-day-morocco-tour-tangier-to-marrakech.html';TF5='tours/5-day-tangier-chefchaouen-fes-tour.html'
F3='tours/3-day-fes-chefchaouen-volubilis-tour.html';FD='tours/fes-to-chefchaouen-day-trip.html';TD1='tours/tangier-to-chefchaouen-day-trip.html'
M3='tours/3-days-desert-tour-marrakech-to-merzouga.html';MF='tours/3-day-marrakech-to-fes-desert-tour.html';FM3='tours/3-day-fes-to-merzouga-desert-tour.html'
FT='tours/morocco-tours-from-fes.html';AG='destinations/agafay.html';CH='destinations/chefchaouen.html'
SW='blog/is-the-sahara-desert-worth-it.html';TC='blog/best-things-to-do-in-chefchaouen.html';FI2=SRC
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
p=lambda t:f'<p>{t}</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
X=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
B=[
p('With 5 or 6 days in Morocco, most people should choose one. Take the Sahara if you land in Marrakech. Take Chefchaouen if you land in Tangier or Fes.'),
p('For both, plan 7 days or more and travel one way, with Fes in the middle. On our 7-day tour from Tangier, you sleep in the blue town first and reach the dunes on day 4.'),
h2('by-days','Sahara or Chefchaouen by Number of Days'),
p('Count only full days in Morocco, without the flights. Then find your line:'),
T(['Full days','You land in','Our advice','A trip that fits'],[
['3 or 4','Marrakech','Neither. Both are too far',a(AG,'Agafay desert')+', 40 minutes away'],
['3 or 4','Fes or Tangier','Chefchaouen',a(F3,'3 days from Fes')+', from €340'],
['5 or 6','Marrakech','The Sahara',a(M3,'3-day Merzouga tour')+', from €340'],
['5 or 6','Tangier','Chefchaouen and Fes',a(TF5,'5 days, Tangier to Fes')+', from €630'],
['6','Fes','Both, three days each',a(FT,'Tours from Fes')+', one price'],
['7','Tangier or Casablanca','Both, one way',a(T7,'7 days from Tangier')+', from €920'],
['8 or 9','Marrakech','Both, desert first',a(M8,'8 days to Casablanca')+', from €1,065'],
['10 or more','Marrakech','Both, with slow days',a(M10,'10 days to Casablanca')+', from €1,355']]),
p('Prices are per person, without flights. Landing in Casablanca with a week? Our '+a(C7,'7-day tour from Casablanca')+' also includes both, from €920.'),
p('No ticket yet? Then you can still choose the airport that suits the trip. See '+a(FI2,'Casablanca or Marrakech airport')+' before you pay.'),
h2('road-hours','Hours on the Road for Each Choice'),
p('The desert is the long drive. Chefchaouen adds much less, as long as it lies on your way and not at the end of a return trip.'),
T(['Trip','Total by car','Longest day'],[
['Chefchaouen from Tangier, 1 day','4.5 to 5 h','4.5 to 5 h'],
['Chefchaouen from Fes, 1 day','About 7 h','About 7 h'],
['Chefchaouen from Fes, 1 night','About 8.5 h','About 4.5 h'],
['Sahara, Marrakech to Fes, 3 days','19 to 22 h','8 to 9 h'],
['Both, Tangier to Marrakech, 7 days','About 26.5 h','About 8 h'],
['Both, Marrakech to Casablanca, 8 days','About 32 h','About 8 h']]),
p('These are the hours we plan on our own tours. They are time on the road, spread over the day with stops for photos, coffee and lunch.'),
p('Is 8 hours in a car too much for you? Keep to the north. No day on the 3-day Chefchaouen tour goes over 4.5 hours.'),
h2('choose-sahara','When to Choose the Sahara Desert'),
p('Choose the Sahara if you come to Morocco for high dunes, a camel ride at sunset and a night in a camp. Nothing in the north replaces that.'),
UL('<strong>It fits you if</strong> you have 5 days or more, you start in Marrakech, and you enjoy a road with many stops.',
'<strong>It also fits</strong> a first trip. The drive crosses the High Atlas, Aït Ben Haddou and the Todra Gorge, so the road is part of the visit.',
'<strong>Skip it if</strong> long drives make you ill, or if you come in July or August and suffer in the heat.'),
p('Do you have a sore back or little time? Read '+a(SW,'who should skip the Sahara')+' first. It names shorter deserts closer to Marrakech.'),
fig('erg-chebbi-high-dune-caravan-fig.webp','Camel caravan below the high dunes of Erg Chebbi, near Merzouga'),
h2('choose-chefchaouen','When to Choose Chefchaouen'),
p('Choose Chefchaouen if you want to slow down. It is a small mountain town. You walk, sit on the square and take photos of blue lanes.'),
UL('<strong>It fits you if</strong> you land in Tangier or Fes, or come by ferry from Spain.',
'<strong>It also fits</strong> summer trips. The hills are about 9 °C cooler than the dunes in July.',
'<strong>Skip it if</strong> you want palaces, big souks or a full list of sights. Give those days to Fes.'),
p('Afraid of crowds? Day visitors fill the main lanes from late morning. Sleep there one night, and before 9 am you have the steps almost to yourself.'),
p('Only one day free? Go from '+a(TD1,'Tangier')+' or from '+a(FD,'Fes')+'. You get about 5 hours in town from Tangier, and 4 to 5 from Fes.'),
p('The last hour from Fes is winding. If you get car-sick, ask us for the front seat.'),
fig('chefchaouen-wide-blue-steps-fig.webp','Wide steps between blue and white houses in the old town of Chefchaouen'),
h2('both','Chefchaouen and the Sahara in One Trip'),
p('Travel in one line, not in a circle. The map shows the 7-day route: Tangier, Chefchaouen, Fes, Merzouga, Marrakech.'),
'<div class="dt-map"></div>',
UL('<strong>6 days, from Fes.</strong> Take three days for Chefchaouen and Fes, then three for the dunes and back. We join '+a(F3,'the northern tour')+' and '+a(FM3,'the desert tour')+' in one price.',
'<strong>7 days, Tangier to Marrakech.</strong> One night in Chefchaouen, two in Fes and two in Merzouga. This is the route we suggest for one week.',
'<strong>8 days, Marrakech to Casablanca.</strong> The desert comes first. Then you rest for two nights in the blue town.'),
p('There is also a '+a(T5,'5-day tour from Tangier')+', from €630. Be honest with yourself here: Chefchaouen is only a lunch stop on it, and four days have 5 to 8 hours of road.'),
p('On the 7-day route, day 3 has no driving. Keep it that way. It is your rest between the hills and the longest day, Fes to Merzouga.'),
h2('chefchaouen-to-merzouga','From Chefchaouen to Merzouga'),
p('Do not do this in one day. Fes lies in between. It is 3.5 hours of driving to Fes, then 8 to 9 more on the road to the dunes.'),
p('That is about 12 hours. You would pass the cedar forest and the Ziz Valley in a hurry. You would also reach Merzouga in the dark, too late for the sunset camel ride.'),
p('Sleep in Fes for one night at least, and better for two. We leave Chefchaouen after breakfast and stop at Roman Volubilis and Meknes on the way.'),
fig('volubilis-ruins-fes-road-fig.webp','Roman ruins of Volubilis under a dark sky, a stop between Chefchaouen and Fes'),
h2('weather','Weather in Chefchaouen and Merzouga by Month'),
p('The two places often have opposite weather. The north is green because it rains. The desert is dry, with cold winter nights and very hot summers.'),
T(['Month','Chefchaouen','Merzouga','Better choice'],[
['January','15 / 5 °C, 9 rain days','18 / 4 °C, 1 rain day','Sahara, with warm layers'],
['April','20 / 9 °C, 10 rain days','29 / 15 °C, 1 rain day','Both. Bring a rain jacket'],
['July','33 / 19 °C, dry','42 / 28 °C, dry','Chefchaouen'],
['October','25 / 13 °C, 7 rain days','29 / 17 °C, 1 rain day','Both']]),
p('The figures are average day highs and night lows for 2016 to 2025, from the '+X('https://open-meteo.com/en/docs/historical-weather-api','Open-Meteo weather archive')+'. A rain day has 1 mm or more.'),
p('A rain day is rarely wet from morning to night. If rain comes on your tour, we change the order of the visits and allow more time for the mountain road.'),
h2('what-to-drop','What to Drop If You Are Short of Days'),
p('Many plans fail because they keep every place and lose the nights. Cut in this order:'),
UL('<strong>First, extra city days.</strong> Casablanca and Rabat can be short stops on the road.',
'<strong>Then the second night in the desert or in Chefchaouen.</strong> One good night in each is better than none.',
'<strong>Then one of the two.</strong> Going back to Marrakech? Drop Chefchaouen. Going home from Tangier? Drop the Sahara.'),
p('Do not cut Fes to save a day. Without it, the two longest parts of the trip come one after the other.'),
p('Still not sure? Look at '+a(TC,'what to do in Chefchaouen')+' and ask one question: would you give up a night in the dunes for it?'),
]
FAQ=[
('Which one is better with small children?','Chefchaouen. The drives are shorter and no cars enter the lanes. Bring a baby carrier, because the old town has many steps.'),
('Which one is easier without a tour?','Chefchaouen. Buses go there from Tangier in about 2.5 hours and from Fes in 4 to 5. Merzouga is a night bus away from Fes.'),
('Is Agafay a good replacement for the Sahara?','Only for a short trip. Agafay has bare stone hills and camps, but no sand dunes. It is about 40 minutes from Marrakech.'),
('Which should come first, the desert or Chefchaouen?','Start with the one closer to your landing airport. If you are free to choose, do the desert first and rest in Chefchaouen after.'),
('Which one costs less?','Chefchaouen. A private day trip starts from €90 per person from Tangier. The 3-day Sahara tour starts from €340.'),
]
FH,FI='Sahara and Chefchaouen Trip FAQ','sahara-chefchaouen-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(T7,'7-Day Tangier to Marrakech Tour'),(MF,'3-Day Marrakech to Fes Desert Tour'),(F3,'3-Day Fes and Chefchaouen Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(SW,'Is the Sahara Desert Worth It?'),(TC,'Things to Do in Chefchaouen'),(FI2,'Fly into Casablanca or Marrakech')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Ask Us Which One Fits Your Days'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates and the airports you use. We tell you if both fit, and which one to keep if they do not.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'sahara desert or chefchaouen, chefchaouen and sahara desert, chefchaouen or merzouga, chefchaouen to merzouga, how many days for chefchaouen and sahara',head)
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
r1('numberOfItems":74','numberOfItems":75');r1('These 74 guides','These 75 guides');r1('All articles</span><b>74</b>','All articles</span><b>75</b>');r1('Planning &amp; Practical</span><b>15</b>','Planning &amp; Practical</span><b>16</b>');r1('Search 74 articles','Search 75 articles')
li=re.search(r'\{[^{}]*"position":74,[^{}]*\}',b)[0]
nw=re.sub(r'"name":"[^"]*"',f'"name":"{H1}"',li.replace('"position":74','"position":75')).replace('blog/fly-into-casablanca-or-marrakech.html',F);assert nw.count(F)==1
r1(li,li+','+nw)
k=b.index('id="planning-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'Compare the days, the hours by road and the weather, and see the route that joins both.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/blog/fly-into-casablanca-or-marrakech.html</loc><lastmod>2026-12-29</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace('blog/fly-into-casablanca-or-marrakech.html',F))
def crop(src,dst,top,w,h,q):
    im=Image.open(src).convert('RGB');W,H=im.size;nh=int(W/1.5);t=min(int(H*top),H-nh)
    im.crop((0,t,W,t+nh)).resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
# Final hero: Unsplash HwVqKzc7qf0 (Youssef Mubarak), cropped by hand after the build. The line below made a temporary one
crop(I+'chefchaouen-sunset-panorama.jpg',HERO,.25,1500,1000,72)
crop(I+'erg-chebbi-camel-caravan-big-dune.jpg','erg-chebbi-high-dune-caravan-fig.webp',.42,900,600,74)
crop(I+'chefchaouen-blue-steps.jpg','chefchaouen-wide-blue-steps-fig.webp',.3,900,600,70)
crop(I+'volubilis-basilica-moulay-idriss.jpg','volubilis-ruins-fes-road-fig.webp',0,900,600,72)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
print(len(TITLE),len(DESC),'left:',re.findall(r'.{30}(?:[Aa]irport or|fly-into|Fly into).{30}',s)[:12])
