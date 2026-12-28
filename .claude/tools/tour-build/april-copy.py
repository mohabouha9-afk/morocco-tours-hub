# Morocco in April post, 2026-12-28. Takes the October post as shell. Run once, never again after text fixes.
import re,json,os,sys
from PIL import Image
F='blog/morocco-in-april.html';SRC='blog/morocco-in-october.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='lalla-takerkoust-sunset.jpg';HALT='Sunset over Lalla Takerkoust lake near Marrakech, an easy evening trip in Morocco in April'
TITLE='Morocco in April: Weather, Best Weeks and Where to Go'
H1='Morocco in April: Weather and Where to Go'
DESC='Morocco in April is warm and green, with snow still on the high peaks. See the weather by region, the best weeks of 2027, and how to plan for wind.'
M3='tours/3-days-desert-tour-marrakech-to-merzouga.html';M7='tours/7-days-morocco-tour.html';OU='tours/marrakech-ourika-valley-day-trip.html';OZ='tours/marrakech-to-ouzoud-waterfalls-day-trip.html';AT='tours/marrakech-atlas-mountains-day-trip.html';TK='tours/toubkal-2-day-trek-from-marrakech.html';AG='tours/marrakech-agafay-desert-day-trip.html'
BT='blog/best-time-to-visit-morocco.html';BS='blog/best-time-to-visit-sahara-desert.html';WR='blog/what-to-wear-in-morocco.html';CH='blog/best-things-to-do-in-chefchaouen.html';OC='blog/morocco-in-october.html'
OM='https://open-meteo.com/en/docs/historical-weather-api';NV='https://aa.usno.navy.mil/data/MoonPhases';TH='https://travelhealthpro.org.uk/country/154/morocco'
KE='https://www.kent.gov.uk/education-and-children/schools/term-dates';FR='https://www.service-public.gouv.fr/particuliers/actualites/A18563';NY='https://schools.nyc.gov/calendar/2026-2027-school-year-calendar';MD='https://marathondessables.com/en/event/mds-legendary-2027';GX='https://gitexafrica.com/why-visit';LB='https://www.lebrief.ma/alerte-meteo-vent-pluies-et-neige-de-jeudi-a-dimanche-100147724/';RO='https://www.sun-trails.com/morocco-travel-blog/rose-festival-morocco/'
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
p('Yes, April is a good time to visit Morocco. Marrakech is about 26 °C by day, the valleys are green and the Sahara is warm but not yet very hot.','April asks for a little planning too. The north still gets rain, the dunes can be windy, and snow stays on the highest peaks.'),
p('So we plan April by region first, then by week. Here is how to do both.'),
h2('weather','Weather in Morocco in April by Region'),
p('Marrakech, Agadir and the desert are warm and mostly dry. Fes, Chefchaouen and the mountains are greener because they get more rain.'),
T(['Place','Day / night','Rain days','Plan for'],[
['Marrakech','26 / 12 °C','5','Long walks, a jacket at night'],
['Fes','24 / 11 °C','8','Museums on a wet morning'],
['Chefchaouen','20 / 9 °C','10','A rain jacket every day'],
['Merzouga (Sahara)','29 / 15 °C','1','Wind on the dunes'],
['Essaouira','21 / 15 °C','5','A windproof layer'],
['Agadir','24 / 15 °C','2','Sun, but a cool sea'],
['Imlil (High Atlas)','17 / 6 °C','11','Mornings outside, a fleece']]),
p(f'These are averages for 2016 to 2025 from the {x(OM,"Open-Meteo weather archive")}. A rain day has at least 1 mm.','The second half of April is only 1 to 2 °C warmer than the first. So choose your week for the crowds and the moon, not for the heat.'),
p('A single day can still surprise you. In those ten years, one April day in Marrakech reached 41 °C, and one night fell to 5 °C.'),
h2('where-to-go','Best Places to Visit in Morocco in April'),
p('Start with the places that are better now than later in the year: the green valleys and waterfalls near Marrakech. Then add the desert before the summer heat.'),
UL('<strong>Ourika Valley.</strong> Mountain snow feeds the river, so the water is cold. Our '+a(OU,'Ourika day trip')+' starts from €70 per person. If storms make the river unsafe, you choose a new date or a refund.',
'<strong>Ouzoud Waterfalls.</strong> The water is strong in spring and drops from July. The '+a(OZ,'Ouzoud day trip')+' starts from €95.',
'<strong>The Sahara.</strong> The '+a(M3,'3-day tour from Marrakech to Merzouga')+' starts from €340. In May the dunes are already about 33 °C by day.',
'<strong>Chefchaouen.</strong> The hills are green, and the rain comes and goes. See '+a(CH,'what to do in Chefchaouen')+' and keep one flexible day.'),
fig('ourika-valley-river-village-fig.webp','River and green trees below a village in the Ourika Valley near Marrakech'),
p('For one week, we like to start in the south and finish in Fes. Our '+a(M7,'7-day tour from Marrakech to Fes')+' does this through the desert, from €920.'),
h2('sahara-wind','Sahara Wind in April'),
p('April is a beautiful month in the dunes, and also a windy one. Merzouga gets gusts of 50 km/h or more on about 11 days in April. In October it is about 3 days.'),
p('That does not mean 11 lost days. Strong wind often lasts a few hours. But it can lift sand just when you want your sunset ride, so give yourself choices:'),
UL('<strong>Change how you reach the camp.</strong> On our tours a 4×4 can take you in place of the camel. You can also ride one way only.',
'<strong>Stay two nights</strong> if the dunes are the reason for your trip. You get two sunsets and two sunrises.',
'<strong>Carry a long scarf and a zip bag.</strong> The scarf covers your mouth and nose. The bag keeps sand out of your phone.',
'<strong>Choose Agafay</strong> if blowing sand worries you. It is a stone desert without big dunes, close to Marrakech. The '+a(AG,'Agafay day trip')+' starts from €65.'),
fig('dune-ridge-blue-sky-fig.webp','Traveller standing on an orange dune ridge under a clear blue sky in Morocco'),
p('For wind and heat in the other months, read the '+a(BS,'best time to visit the Sahara Desert')+'.'),
h2('atlas-snow','Snow in the Atlas Mountains in April'),
p('You can wear a T-shirt in Marrakech and see white peaks behind the city. The snow is high up, and most of it lies far above the villages.'),
UL('<strong>To see the snow:</strong> take our '+a(AT,'Atlas Mountains day trip')+' to Imlil, from €70. You walk between villages with the high peaks above you. We cannot promise snow on the path.',
'<strong>To climb Toubkal:</strong> expect snow or ice on the upper path. You need crampons, an ice axe and some mountain experience. We check the conditions with you before the '+a(TK,'2-day Toubkal trek')+'.',
'<strong>First time on snow?</strong> Choose Imlil in April and keep the summit for summer or early autumn.'),
p(f'Late snow can fall lower too. In April 2026, an {x(LB,"official weather alert")} forecast 10 to 20 cm above 1,800 m. The road from Marrakech to the desert crosses the Tichka pass, at 2,260 m.','So check the forecast the evening before. Keep your last night in the city you fly from.'),
h2('best-week','Which Week of April 2027 Should You Choose?'),
p('Our pick is 12 to 21 April. Many English schools are back, and the days are a little warmer than at the start of the month.'),
T(['Dates','What happens','Good for'],[
['1 to 11 April',f'{x(KE,"School holidays")} in much of England. {x(MD,"Marathon des Sables")} in the south, 4 to 10 April. New moon on the 6th','Families, and dark skies for stars'],
['12 to 21 April','Many English schools are back. Full moon on the 20th','Couples and first trips. Bright dunes at night near the 20th'],
['22 to 30 April',f'{x(NY,"New York City school break")}. {x(GX,"GITEX Africa")} in Marrakech, 26 to 28 April. First roses','Warmer evenings. Book Marrakech early']]),
p(f'Easter Sunday is early in 2027, on 28 March. {x(FR,"French school holidays")} run in three zones from 3 April to 3 May, so no week is empty.','Term dates change from one English council to the next, so check yours. Moon dates come from the '+x(NV,'US Naval Observatory')+'.'),
p(f'Coming for the roses? {x(RO,"The harvest")} near Kelaat M’Gouna starts in late April and runs to mid-May. The festival is in May. For full fields, choose early May.'),
h2('what-to-wear','What to Wear in Morocco in April'),
p('Pack light clothes for the day and one warm layer for the night. The gap between them is about 14 °C in Marrakech and in the desert.'),
UL('<strong>Cities:</strong> a T-shirt, light trousers and a jacket for dinner on a roof terrace.',
'<strong>North:</strong> a rain jacket and shoes that do not slip on wet steps.',
'<strong>Desert:</strong> long sleeves, closed shoes and sunglasses against the sand. Add a jumper for the camp.',
'<strong>Mountains:</strong> a fleece, a windproof jacket and walking shoes.'),
p('Our guide to '+a(WR,'what to wear in Morocco')+' covers the dress code too.'),
h2('april-or-may','April or May?'),
p('Choose April for the desert, green valleys and snowy views. Choose May for Fes, Chefchaouen and mountain walks, with less rain and warmer nights.'),
T(['','April','May'],[
['Marrakech, day / night','26 / 12 °C','30 / 15 °C'],
['Merzouga, day / night','29 / 15 °C','33 / 20 °C'],
['Fes, rain days','8','5'],
['Imlil, rain days','11','8'],
['Best for','The Sahara, Ourika, Ouzoud','The north, the Atlas, the rose festival']]),
p('If you can only travel in autumn, compare it with '+a(OC,'Morocco in October')+'. For the whole year, see the '+a(BT,'best time to visit Morocco')+'.'),
]
FAQ=[
('Is Morocco busy in April?','Yes, it is a popular month. Good riads and desert camps fill first, so book those before the rest. In the cities, visit the big sights when they open.'),
('Can you swim in Morocco in April?','Yes, but the sea is cool. In Agadir it is about 17 to 18 °C, so many people prefer a pool. Riad pools are often unheated, so ask before you book.'),
('Is Ramadan in April in 2027?','No. Ramadan 2027 should end around 9 March, depending on the moon. Cafés and restaurants keep their normal hours in April.'),
('What is the time difference between the UK and Morocco in April?','Morocco is one hour behind the UK. Morocco now stays on GMT all year, and the UK is on summer time from 28 March 2027.'),
('Are there mosquitoes in Morocco in April?','There can be some, mostly on warm evenings. Bring a repellent and cover your arms after sunset. UK health advice is to avoid bites day and night.'),
]
FH,FI='FAQ: Morocco in April','april-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(M3,'3-Day Tour to Merzouga'),(M7,'7-Day Tour, Marrakech to Fes'),(OU,'Ourika Valley Day Trip')]))
asd=asd.replace(uls[1],rel(uls[1],[(BT,'Best Time to Visit Morocco'),(BS,'Best Time for the Sahara'),(OC,'Morocco in October')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
OH='ait-ben-haddou-riverbank-hero.webp'
sub(r'<img src="/assets/images/'+re.escape(OH)+r'"[^>]*>',f'<img src="/{I}{HERO}" alt="{HALT}" width="1200" height="800" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}dades-green-valley-kasbah-banner.webp" alt="Old kasbah above green trees and fields in the Dades Valley" width="1300" height="867" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 15 July 2026 · Updated 28 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your April Trip to Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Tell us your dates and how many days you have. We answer with a route that fits your week in April and a clear price.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=old['description']
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'morocco in april, weather in morocco in april, is april a good time to visit morocco, what to wear in morocco in april, morocco april or may',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-07-15',dateModified='2026-12-28',mainEntityOfPage=url)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
s=head+body
for w in('october','October','2026-07-22','22 July'):print(w,s.count(w))
out={F:s}
b=rd('blog.html');k=b.index('href="'+F+'"');e=b.index('</article>',k);c=b[k:e]
c2=re.sub(r'(<img src="/assets/images/[^"]*" alt=")[^"]*',lambda m:m[1]+'Sunset over Lalla Takerkoust lake near Marrakech',c)
c2=re.sub(r'(<h3 class="htour__title">)[^<]*',lambda m:m[1]+H1,c2)
c2=re.sub(r'(<p class="htour__desc">)[^<]*(</p>)',lambda m:m[1]+'Real temperatures and rain days for seven places, wind in the Sahara, snow in the Atlas and the best week of April 2027.'+m[2],c2)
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
for d in('ourika-valley-river-village-fig.webp','dune-ridge-blue-sky-fig.webp','dades-green-valley-kasbah-banner.webp'):assert not os.path.exists(I+d),d
crop('ourika-valley-village.jpg','ourika-valley-river-village-fig.webp',900,600,cy=.75);crop('dune-ridge-solo.jpg','dune-ridge-blue-sky-fig.webp',900,600,cy=.45);crop('dades-valley-green.jpg','dades-green-valley-kasbah-banner.webp',1300,867)
for f,t in out.items():open(f,'w',encoding='utf8',newline='').write(t)
print('written',list(out),len(TITLE),len(DESC))
for q,z in FAQ:print(len(z.split()),q)
