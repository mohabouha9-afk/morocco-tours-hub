# Morocco in October post, 2026-12-28. Takes the Sahara things-to-do post as shell. Run once, never again after text fixes.
import re,json,os,sys
from PIL import Image
F='blog/morocco-in-october.html';SRC='blog/things-to-do-sahara-desert-morocco.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='dune-camp-aerial-evening-hero.webp';HALT='White tents of a desert camp among orange dunes, a good stop in Morocco in October'
TITLE='Morocco in October: Weather in Early and Late October'
H1='Morocco in October: Weather and Best Dates'
DESC='Morocco in October is warm and mostly dry. Compare early and late October in Marrakech, Fes, the coast and the Sahara, then pick your dates.'
M3='tours/3-days-desert-tour-marrakech-to-merzouga.html';M7='tours/7-days-morocco-tour.html';T8='tours/8-day-morocco-tour-from-tangier.html';F4='tours/4-day-fes-to-tangier-via-chefchaouen.html';E3='tours/3-day-marrakech-essaouira-tour.html';AT='tours/marrakech-atlas-mountains-day-trip.html'
BT='blog/best-time-to-visit-morocco.html';BS='blog/best-time-to-visit-sahara-desert.html';WR='blog/what-to-wear-in-morocco.html';PK='blog/what-to-pack-for-morocco.html';KD='blog/morocco-travel-guide-families.html'
OM='https://open-meteo.com/en/docs/historical-weather-api';HE='https://en.hespress.com/147070-flash-floods-kill-at-least-two-across-southern-morocco-as-roads-and-vehicles-are-swept-away.html';WA='https://en.walaw.press/articles/flash_floods_batter_morocco_s_high_atlas_leaving_al_haouz_reeling_and_imlil_temporarily_cut_off/GPWLMLXGWQGG';MM='https://www.marocmeteo.ma/fr/vigilance/generale';EN='https://schooltermdates.com/october-half-term-2027/';FR='https://www.service-public.gouv.fr/particuliers/vosdroits/F31952?lang=fr';LM='https://lematin.ma/nation/fete-de-lunite-le-31-octobre-inscrit-parmi-les-jours-feries/324527/amp';DF='https://lematin.ma/regions/erfoud-accueille-la-15e-edition-du-sidattes-du-28-octobre-au-1er-novembre/371239';NV='https://aa.usno.navy.mil/data/MoonPhases';TH='https://travelhealthpro.org.uk/country/154/morocco'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
x=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
def p(*s):return f'<p>{s[0]}</p>' if len(s)==1 else '<p class="m-paras">'+' '.join(f'<span>{z}</span>' for z in s)+'</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
note=lambda b,t:f'<div class="note-callout" role="note"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg><div><b>{b}</b><p>{t}</p></div></div>'
B=[
p('Yes, October is a good time to visit Morocco. Days are warm, most of them are dry, and the cities, the mountains and the desert all work in the same trip.','The two halves of the month are not the same. Early October still feels like summer in Marrakech. By the end of the month the days are cooler, and the north gets more rain.'),
p('For our desert tours, October is our first choice of the whole year. Here is how to pick your dates.'),
h2('weather','Morocco Weather in October: Early or Late?'),
p('Come in the first half for Fes, Chefchaouen and the beach. Come in the second half for Marrakech and the Sahara.'),
T(['Place','1 to 15 October','16 to 31 October','Better half'],[
['Marrakech','32 / 17 °C, 1 rain day','28 / 14 °C, 2 rain days','Late, for cooler walks'],
['Fes','31 / 17 °C, 1 rain day','26 / 14 °C, 4 rain days','Early, for dry days'],
['Chefchaouen','27 / 15 °C, 2 rain days','23 / 13 °C, 5 rain days','Early, for dry days'],
['Merzouga (Sahara)','31 / 18 °C, almost no rain','28 / 15 °C, 1 rain day','Late, for mild afternoons'],
['Essaouira','25 / 18 °C, 1 rain day','24 / 17 °C, 2 rain days','Both'],
['Agadir','28 / 20 °C, 1 rain day','26 / 19 °C, 2 rain days','Early, for the beach'],
['Imlil (High Atlas)','23 / 12 °C, 2 rain days','20 / 9 °C, 3 rain days','Early, for warmer evenings']]),
p(f'The figures are average day highs and night lows for 2016 to 2025, from the {x(OM,"Open-Meteo weather archive")}.','An average hides the odd day. In those ten years, one October day in Marrakech reached 40 °C, and one night fell to 7 °C.'),
p('So plan by the average, and leave room for a surprise. In early October, keep 13:00 to 16:00 for lunch, a museum or the pool.'),
h2('where-to-go','Where to Go in Morocco in October'),
p('Start in the north and finish in the south. You get the north before most of the rain, and the desert when it is cooler.'),
UL('<strong>1 to 10 October: Fes, Chefchaouen and Tangier.</strong> Our '+a(F4,'4-day tour from Fes to Tangier')+' sleeps in Chefchaouen, from €485 per person.',
'<strong>Around the middle of the month: the whole country.</strong> The '+a(T8,'8-day tour from Tangier')+' goes north first, then to the dunes and Marrakech, from €1,065.',
'<strong>16 to 31 October: Marrakech and the Sahara.</strong> The '+a(M7,'7-day tour from Marrakech to Fes')+' joins them with Fes, from €920. Bring a rain jacket for the last days.',
'<strong>Any week: Essaouira.</strong> The wind is often softer than in summer. Our '+a(E3,'3-day trip from Marrakech')+' starts from €340.'),
p('For the other months, see the '+a(BT,'best time to visit Morocco')+' by region.'),
h2('sahara','The Sahara Desert in October'),
p('October gives you warm sand, mild nights and usually less wind than spring. In Merzouga, expect about 31 °C at the start of the month and 28 °C at the end.','Nights drop to about 15 °C in late October. Camps give you blankets, and a jacket is enough for dinner outside.'),
fig('sahara-dunes-night-sky-fig.webp','Stars above orange dunes at night in the Moroccan Sahara'),
p('The date also changes your evening. In Merzouga the sun sets at 18:01 on 1 October, 17:44 on the 15th and 17:28 on the 31st.','A late arrival means you miss the camel ride at sunset. So do not try to drive from Marrakech in one day.'),
p('On our '+a(M3,'3-day tour from Marrakech to Merzouga')+' you sleep in the Dades Valley first. The next day you have time for the canyon and still ride at sunset. It starts from €340.'),
p(f'For the darkest sky, come close to the {x(NV,"new moon")}: 30 September or 29 October in 2027. The full moon is on 15 October, when the dunes are bright all night.'),
p('Every other month in the dunes is in our guide to the '+a(BS,'best time to visit the Sahara')+'.'),
h2('rain-floods','Rain and Floods in October'),
p('Most October trips see little rain. But a storm in the mountains can fill a dry river in minutes and close a road.'),
p(f'It happened in 2026. Around 9 and 10 October, {x(HE,"flash floods in the south")} killed at least two people and hit the road between Ouarzazate and Agdz.',f'The {x(WA,"road to Imlil")} was cut for several hours on 10 October, then opened again in stages.'),
p('Here is how to keep a storm from spoiling your trip:'),
UL(f'<strong>Look at the {x(MM,"official weather warnings")}</strong> each morning. Orange or red on your route means wait or change the plan.',
'<strong>Never cross moving water,</strong> on foot or by car. Wait for it to go down.',
'<strong>Sleep in your departure city</strong> the night before your flight. Do not come back from the desert on the same day.',
'<strong>Do the mountains early in the trip.</strong> If a road closes, you still have days to move the visit.'),
p('On our '+a(AT,'Atlas Mountains day trip')+' we check the Imlil road that morning. If it is closed, we shorten the walk, or you choose a new date or a refund.'),
h2('what-to-wear','What to Wear in Morocco in October'),
p('Pack for summer days and spring evenings. The later you come, the more the evening layer matters.'),
UL('<strong>Early October:</strong> loose cotton or linen, a sun hat and one thin jumper.',
'<strong>Late October:</strong> the same clothes, plus long trousers and a proper jacket for the evening.',
'<strong>Fes and Chefchaouen after the 15th:</strong> a rain jacket and shoes that grip on wet stone.',
'<strong>Imlil at any date:</strong> a fleece. Late October nights are about 9 °C.'),
p('For the dress code and the camel ride, read '+a(WR,'what to wear in Morocco')+'. For the rest of the bag, use our '+a(PK,'packing list')+'.'),
h2('dates-2027','October 2027 Dates to Know'),
p('The last week is the one to book first. English and French schools are on holiday at the same time.'),
T(['When','What','What to do'],[
['23 October to 8 November',x(FR,'French school holidays'),'Book riads and the desert camp early'],
['25 to 29 October',x(EN,'Half-term in most of England'),'Fix flights first, then the route'],
['Late October','Erfoud date fair, 2027 dates not announced','Book rooms near Erfoud early'],
['31 October',x(LM,'Unity Day')+', a new public holiday','Banks and offices close. It is a Sunday']]),
p(f'In 2026 the {x(DF,"date fair")} ran from 28 October to 1 November. Even without the fair, the markets in Erfoud and Rissani sell fresh dates in autumn.'),
p('Coming with children at half-term? Our '+a(KD,'guide to Morocco with kids')+' has the drives and the ages that suit them.'),
h2('october-or-november','October or November?'),
p('Choose October for warm evenings, the beach and the mountains. Choose November for cooler walks and fewer people, after the school holidays.'),
T(['','October','November'],[
['Marrakech, day / night','30 / 16 °C','24 / 10 °C'],
['Fes, rain days','6','7'],
['Merzouga, day / night','29 / 17 °C','23 / 10 °C'],
['Sunset in Merzouga, mid-month','17:44','About 17:20'],
['Best for','A first trip to every region','Marrakech, the desert and quiet camps']]),
p('If you feel the cold at night, take October. If you do not like heat, late October is the best of both.'),
]
FAQ=[
('Can you swim in Morocco in October?','Yes. Agadir is the best choice, with a sea of about 20 °C. That is fine for a swim, but cool if you stay in long. Swim where there is a lifeguard, and follow the flags.'),
('Are there mosquitoes in Morocco in October?','There can be, above all on warm evenings. Bring a repellent, and wear long sleeves after sunset. UK travel health advice is to avoid insect bites day and night.'),
('What time does it get dark in Morocco in October?','In Marrakech the sun sets at 18:16 on 1 October and 17:43 on the 31st. It is dark about half an hour later, so plan viewpoints before 17:30.'),
('Is Morocco busy in October?','Yes, it is one of the popular months. Good riads and desert camps fill early. For quieter days, avoid the last week and visit the big sights when they open.'),
('Does the clock change in Morocco in October?','No. Since September 2026 Morocco stays on GMT all year. The UK changes its clocks on 31 October 2027. Until then, Morocco is one hour behind the UK.'),
]
FH,FI='FAQ: Morocco in October','october-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+f'\n        <p class="dt-acc__note">Bite advice: {x(TH,"TravelHealthPro, Morocco")}.</p>\n      </section>'
TOC.append((FI,FH))
rd=lambda f:open(f,encoding='utf8',newline='').read()
s=rd(SRC).replace('\r\n','\n')
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl);assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
for u in set(re.findall(r'href="\.\./([^"#]+)"',art)):assert os.path.exists(u),u
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
asd=re.search(r'<aside>.*?</aside>',s,re.S)[0]
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S);assert len(uls)==2
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S)[0]
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(M3,'3-Day Tour to Merzouga'),(M7,'7-Day Tour, Marrakech to Fes'),(T8,'8-Day Tour from Tangier')]))
asd=asd.replace(uls[1],rel(uls[1],[(BT,'Best Time to Visit Morocco'),(BS,'Best Time for the Sahara'),(WR,'What to Wear in Morocco')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
OH='merzouga-orange-dunes-shadow-hero.webp'
sub(r'<img src="/assets/images/'+re.escape(OH)+r'"[^>]*>',f'<img src="/{I}{HERO}" alt="{HALT}" width="1500" height="1000" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}tafraoute-painted-rocks-banner.webp" alt="Blue and pink painted rocks near Tafraoute in the Anti-Atlas" width="1300" height="867" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 22 July 2026 · Updated 28 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your October Trip to Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Tell us your dates and how many days you have. We answer with a route that fits that week of October and a clear price.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=old['description']
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'morocco in october, weather in morocco in october, is october a good time to visit morocco, morocco october or november, what to wear in morocco in october',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-07-22',dateModified='2026-12-28',mainEntityOfPage=url)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
s=head+body
sub(r'(<nav class="breadcrumb">.*?<span class="sep">›</span>)<span>Things to Do</span></nav>',lambda k:k[1]+'<span>Best Time</span></nav>')
sub(r'<span class="article__cat">Things to Do</span>','<span class="article__cat">Best Time</span>')
for w in('things-to-do','Things to Do','Sahara Desert, Morocco: What','2026-03-12','12 March'):print(w,s.count(w))
out={F:s}
b=rd('blog.html');k=b.index('href="'+F+'"');e=b.index('</article>',k);c=b[k:e]
c2=re.sub(r'<img src="/assets/images/camel-silhouette-dune-ridge\.jpg"[^>]*>',f'<img src="/{I}{HERO}" alt="White tents of a desert camp among orange dunes" width="1500" height="1000" loading="lazy">',c)
c2=re.sub(r'(<h3 class="htour__title">)[^<]*',lambda m:m[1]+H1,c2)
c2=re.sub(r'(<p class="htour__desc">)[^<]*(</p>)',lambda m:m[1]+'Early or late October? Real temperatures and rain days for seven places, sunset times, the 2027 dates to know and what to pack.'+m[2],c2)
assert HERO in c2 and 'seven places' in c2;out['blog.html']=b[:k]+c2+b[e:]
m=rd('sitemap.xml');o=url+'</loc><lastmod>2026-11-09';assert m.count(o)==1;out['sitemap.xml']=m.replace(o,url+'</loc><lastmod>2026-12-28')
def crop(src,dst,w,h,cy=.5,q=80):
    im=Image.open(I+src).convert('RGB')
    W,H=im.size;r=w/h
    if W/H>r:nw=int(H*r);im=im.crop(((W-nw)//2,0,(W-nw)//2+nw,H))
    else:nh=int(W/r);t=int((H-nh)*cy);im=im.crop((0,t,W,t+nh))
    im=im.resize((w,h),Image.LANCZOS)
    while 1:
        im.save(I+dst,'WEBP',quality=q,method=6)
        if os.path.getsize(I+dst)<(195000 if 'hero' in dst else 145000):break
        q-=5
    print(dst,os.path.getsize(I+dst),q)
for d in (HERO,'sahara-dunes-night-sky-fig.webp','tafraoute-painted-rocks-banner.webp'):assert not os.path.exists(I+d),d
crop('luxury-camp-aerial.webp',HERO,1500,1000);crop('cta-stars.jpg','sahara-dunes-night-sky-fig.webp',900,600,cy=.95);crop('tafraoute-painted-rocks-pexels.jpg','tafraoute-painted-rocks-banner.webp',1300,867)
for f,t in out.items():open(f,'w',encoding='utf8',newline='').write(t)
print('written',list(out),len(TITLE),len(DESC))
for q,z in FAQ:print(len(z.split()),q)
