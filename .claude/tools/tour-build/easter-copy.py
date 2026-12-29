# Morocco at Easter (NEW post), 2026-12-29. Shell: Morocco in June. Run once, never again.
# Usage: python easter-copy.py --len | python easter-copy.py (build)
import re,json,os,sys
from PIL import Image
F='blog/morocco-at-easter.html';SRC='blog/morocco-in-june.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='marrakech-rooftops-atlas-easter-hero.webp';HW,HH=1500,1000;OH='atlantic-coast-cliffs-june-hero.webp'
HALT='Marrakech rooftops and the Koutoubia with the Atlas Mountains behind, a view of Morocco at Easter'
TITLE='Morocco at Easter 2027: Weather, Crowds and Best Dates';H1=TITLE
DESC='Easter in Morocco falls on 28 March 2027. Expect about 24 °C in Marrakech and cool desert nights. See the busiest days, what is open and where to go.'
E3='tours/3-day-marrakech-essaouira-tour.html';F3='tours/3-day-fes-to-merzouga-desert-tour.html';ER='tours/4-day-errachidia-to-merzouga-desert-tour.html'
M4='tours/4-day-marrakech-to-merzouga-desert-tour.html'
M5='tours/5-day-marrakech-to-fes-sahara-desert-tour.html';M7='tours/7-days-morocco-tour.html';C10='tours/10-days-morocco-journey.html';T5='tours/5-day-morocco-tour-tangier-to-marrakech.html'
HM='honeymoon-in-morocco.html#easter';AP='blog/morocco-in-april.html';KD='blog/sahara-desert-with-kids.html';FAM='blog/morocco-travel-guide-families.html'
CP='blog/sleeping-in-a-sahara-desert-camp.html';BM='blog/best-time-to-visit-morocco.html';WW='blog/what-to-wear-in-morocco.html';RG='blog/marrakech-to-merzouga-route-guide.html'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
X=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
p=lambda t:f'<p>{t}</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows,c=''):
    return f'<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table{c}"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
note=lambda b,t:f'<div class="note-callout" role="note"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg><div><b>{b}</b><p>{t}</p></div></div>'
B=[
p('Yes, Morocco at Easter is a good idea. Easter Sunday is 28 March 2027, more than two weeks after Ramadan. Days are mild in the cities and warm in the desert.'),
p('The busy week is 20 to 29 March. Spain, Ireland and much of Germany have school holidays then, and so does Morocco. If you can, start your tour on 30 March.'),
h2('busiest-days','Which Days Are Busiest at Easter 2027?'),
p('Expect the most company from 20 to 29 March, when several school breaks meet. Moroccan families travel in that week too.'),
T(['Where','School break in 2027','What it means for you'],[
['Morocco',X('https://fr.le360.ma/vacances-jours-feries-maroc/','21 to 28 March'),'Local families are travelling too'],
['Spain (Madrid)','19 to 29 March','Tangier is only a ferry away for them'],
['Ireland','About 20 March to 4 April','Check the last day with your school'],
['Germany, most states',X('https://www.kalenderpedia.de/ferien/osterferien-2027.html','22 March to 2 or 3 April'),'A few states start later'],
['England, many councils',X('https://www.peterborough.gov.uk/schools-and-education/term-dates','26 March to 11 April'),'Leeds is off later, from 5 to 16 April'],
['France, by zone',X('https://www.service-public.gouv.fr/particuliers/actualites/A18563','3 April to 3 May'),'Three zones, three sets of dates'],
['New York City',X('https://schools.nyc.gov/calendar/2026-2027-school-year-calendar','22 to 30 April'),'Too late for Easter']]),
p('With an English school break, 30 March to 9 April is our choice. Moroccan and Spanish children are back at school, and the desert nights are a little warmer.'),
p('Must you travel in the busy week? Book the desert camp and the riads as soon as you have your flights. Then see the big sights when they open.'),
note('Free to choose any week?',f'Our guide to {a(AP,"Morocco in April")} compares the weeks after Easter.'),
h2('weather','Easter Weather in Morocco by Region'),
p('Plan for spring by day and winter by night. The desert is the warmest place in the afternoon. The north is green, cooler and more often wet.'),
T(['Place','Day / night','Rain days in 16','Best use of the day'],[
['Marrakech','24 / 10 °C','3 to 4','Gardens and souks, dinner indoors'],
['Fes','21 / 9 °C','4','Medina walk with a rain jacket'],
['Chefchaouen','17 / 7 °C','6','Blue lanes between two showers'],
['Merzouga','26 / 12 °C','1','Dunes early and late'],
['Essaouira','20 / 13 °C','3 to 4','Ramparts and port, a windproof layer'],
['Agadir','23 / 14 °C','2','Beach walks more than swimming'],
['Imlil, High Atlas','15 / 4 °C','5','Village walk, back before dark']]),
p('These are averages for 20 March to 4 April in 2016 to 2025, from the '+X('https://open-meteo.com/en/docs/historical-weather-api','Open-Meteo weather archive')+'. A rain day has 1 mm or more.'),
p('Single days can be very different. In those ten years, Marrakech had one day of 36 °C and one night of 1 °C. So pack a warm layer, even with a sunny forecast.'),
h2('what-is-open','Is Everything Open at Easter in Morocco?'),
p('Yes. Easter is not a public holiday in Morocco. Good Friday and Easter Monday are normal working days, so shops, banks and trains run as usual.'),
p('Ramadan should end around 9 March, depending on the moon. By Easter, cafés and restaurants are back to their normal hours.'),
p('Do you want to go to church? These are the usual Sunday times on the '+X('https://dioceserabat.org/horaires-des-messes/','website of the diocese')+':'),
UL('<strong>Marrakech:</strong> 10:30 in French and 12:30 in English.',
'<strong>Casablanca, Notre-Dame de Lourdes:</strong> 09:00 and 11:00.',
'<strong>Fes:</strong> 10:30.',
'<strong>Essaouira:</strong> 11:00.'),
p('The Easter 2027 times were not online in December 2026, so check again in the week before. There is no church near the dunes. Plan Easter Sunday in a city.'),
fig('jemaa-el-fnaa-evening-easter-fig.webp','Food stalls and crowds on Jemaa el-Fnaa in Marrakech in the evening'),
h2('sahara','The Sahara Desert at Easter: Heat, Cold Nights and Stars'),
p('Easter is one of the easiest times for the dunes. In these two weeks, the hottest day of the last ten years in Merzouga was 33 °C.'),
p('The night is the surprise. It is about 12 °C on average, and one night fell to 3 °C. Bring a jacket and a hat, and ask for an extra blanket at dinner.'),
p('Do you feel the cold? Ask us for a tent with a heater. Our luxury camp in Merzouga has one.'),
UL('<strong>Sunset on Easter Sunday:</strong> 18:32 in Merzouga. The camel ride takes about an hour, so aim to arrive by 17:00.',
'<strong>Sunrise:</strong> 06:10. You leave your bed in the dark.',
'<strong>Moon:</strong> full on 22 March. For moonlight on the dunes, come between the 20th and the 24th.',
'<strong>Stars:</strong> from 27 March the moon rises around midnight or later. The sky is fully dark from about 20:00.'),
p('Wind is the weak point of spring. Merzouga has gusts of 50 km/h or more on about 5 of these 16 days. If sand blows at sunset, a 4×4 can take you to the camp.'),
fig('desert-camp-night-lanterns-easter-fig.webp','Lanterns light the path between the tents of a luxury desert camp at night'),
p('New to camp life? Read '+a(CP,'what a night in the camp is like')+', hour by hour.'),
h2('with-children','Easter with Children: Pools, Drives and the Coast'),
p('Two things disappoint families at Easter: a cold pool and a long day in the car. You can avoid both when you book.'),
UL('<strong>Pools.</strong> Riad pools are often not heated. Ask for the water temperature. If swimming matters, choose a hotel with a heated pool.',
'<strong>Sea.</strong> Agadir has sun and a long beach, but the water is only about 17 °C. It is good for sand castles, less for a long swim.',
'<strong>Drives.</strong> The 3-day tour back to Marrakech ends with 9 to 10 hours on the road. The '+a(M4,'4-day tour')+' keeps every day to 7 hours or less.',
'<strong>A shorter road.</strong> Fly to Errachidia. From there, the dunes are about 2 hours away by car.'),
note('Is your child under 6?',f'Start with our guide to the {a(KD,"Sahara with kids")}. It shows which trip fits each age.'),
fig('agadir-promenade-oufella-hill-fig.webp','Sandy beach and promenade in Agadir, with the Oufella hill behind'),
h2('snow','Snow on the Road to the Desert in Late March'),
p('The road is usually open at Easter, but snow is still possible. From Marrakech you cross the Tizi n’Tichka pass, at 2,260 m.'),
p('Snow can close it for a few hours, and sometimes for a day or more. The road from Fes also climbs, through the Middle Atlas.'),
UL('<strong>Keep your last night</strong> in the city you fly from. Never cross the pass on the day of your flight.',
'<strong>Look at the forecast</strong> the evening before the mountain day. A week before is too early.',
'<strong>Leave one easy day</strong> in your plan. If the road closes, that day can save your desert night.'),
p('For the stops and the hours on this road, see our '+a(RG,'Marrakech to Merzouga route guide')+'.'),
h2('where-to-go','Where to Go at Easter by Number of Days'),
p('Count only full days, without the flights. Then look at the longest day in the car, because that is what tires people most:'),
T(['Days','Start','Trip that fits','Longest day by car'],[
['3','Marrakech',a(E3,'Essaouira and the coast')+', from €340','About 3 h'],
['3','Fes',a(F3,'Fes to Merzouga and back')+', from €340','8 to 9 h'],
['4','Errachidia',a(ER,'The dunes, by plane')+', from €485','About 4.5 h'],
['4','Marrakech',a(M4,'Merzouga and back')+', from €485','6 to 7 h'],
['5','Marrakech',a(M5,'The Sahara, ending in Fes')+', from €630','8 to 9 h'],
['7','Marrakech',a(M7,'The Sahara, ending in Fes')+', from €920','About 6.5 h'],
['10','Casablanca',a(C10,'Imperial cities and dunes')+', from €1,355','About 8 h']],' wk-days'),
p('Prices are per person, without flights. For one week of holiday, we suggest the 7-day tour. It has two nights by the dunes, so one windy evening does not spoil the trip.'),
p('You can see all our '+a(HM,'Easter tours in Morocco')+' on one page.'),
note('Coming by ferry from Spain?',f'Our {a(T5,"5-day tour from Tangier")} joins Fes, the dunes and Marrakech. The school break in Madrid ends on 29 March, so later dates are calmer.'),
]
FAQ=[
('What is the time difference at Easter 2027?','Until 27 March, Morocco has the same time as the UK. From 28 March it is 1 hour behind the UK and 2 hours behind Spain and France.'),
('What should we wear in Morocco at Easter?','Light clothes for the day, a warm jacket for the night and closed shoes. Add a rain jacket for Fes and Chefchaouen.'),
('Do Moroccans celebrate Easter?','No, most Moroccans are Muslim. Do not expect egg hunts in town. Bring a few chocolate eggs from home, and keep them out of a hot car.'),
('Is late March or April better for Morocco?','Late March has cooler nights and more snow on the peaks. April is about 2 to 3 °C warmer. For the desert, both are good.'),
('Does the Marathon des Sables affect a desert tour?','It runs in the south from 2 to 12 April 2027. If your dates are the same, send us your route and we check it before you book.'),
]
FH,FI='FAQ: Easter in Morocco','easter-faq'
if '--len' in sys.argv:
    for z in re.findall(r'<(?:p|li)>(.*?)</(?:p|li)>',''.join(B)):
        t=re.sub('<[^>]+>','',z)
        if len(t)>172:print(len(t),t[:70])
    for q,z in FAQ:
        if len(z)>145:print('FAQ',len(z),q)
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
asd=asd.replace(uls[0],rel(uls[0],[(M7,'7-Day Marrakech to Fes Tour'),(M4,'4-Day Marrakech to Merzouga Tour'),(ER,'4-Day Errachidia to Merzouga Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[(AP,'Morocco in April'),(FAM,'Morocco with Kids'),(WW,'What to Wear in Morocco')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
cw,ch=Image.open(I+'sahara-stars-dunes-wide.webp').size
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}sahara-stars-dunes-wide.webp" alt="Stars above the Sahara dunes" width="{cw}" height="{ch}" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Easter Trip to Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your school dates, your airport and the ages of your children. We answer with a route and one clear price per person.'+k[2],re.S)
s=s.replace('28 December 2026','29 December 2026')
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'morocco at easter, morocco easter weather, easter holidays in morocco, is easter a good time to visit morocco, is easter a public holiday in morocco',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-12-29',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
head=re.sub(r'(<meta property="og:image" content=")[^"]*',lambda z:z[1]+U+I+HERO,head)
s=head+body
# shared files: everything is prepared and asserted before anything is written
b=rd('blog.html');nl='\r\n' if '\r\n' in b else '\n';b=b.replace('\r\n','\n')
def r1(o,n):
    global b
    assert b.count(o)==1,(o,b.count(o));b=b.replace(o,n)
r1('numberOfItems":75','numberOfItems":76');r1('These 75 guides','These 76 guides');r1('All articles</span><b>75</b>','All articles</span><b>76</b>');r1('Search 75 articles','Search 76 articles');r1('When to Go</span><b>17</b>','When to Go</span><b>18</b>')
li=re.search(r'\{[^{}]*"position":75,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":76,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
bd=b.index('</head>')
k=b.index(f'href="{SRC}"',b.index('id="when-to-go-list"'));i=b.rindex('<li>',0,k);j=b.index('</li>',k)+5
c=b[i:j].replace(SRC,F)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="Marrakech rooftops and the Koutoubia" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'See which school holidays overlap, how cold the desert nights are, what is open and which trip fits your days.'+z[2],c)
z=b.index('href="blog/morocco-in-may.html"',b.index('id="when-to-go-list"'));z=b.rindex('<li>',0,z);b=b[:z]+c+'\n        '+b[z:]
m=rd('sitemap.xml');ml='\r\n' if '\r\n' in m else '\n'
o='  <url><loc>https://moroccotourshub.com/blog/sahara-desert-or-chefchaouen.html</loc><lastmod>2026-12-29</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;m=m.replace(o,o+ml+o.replace('blog/sahara-desert-or-chefchaouen.html',F))
L=[(AP,'Easter Sunday is early in 2027, on 28 March.',f'Easter Sunday is early in 2027, on 28 March. See <a href="../{F}">Morocco at Easter</a> for that week.'),
(BM,'<td>Easter holidays</td>',f'<td><a href="../{F}">Easter holidays</a></td>'),
(FAM,'desert included. Book early.</li>',f'desert included. Book early, and see <a href="../{F}">the busiest Easter days</a>.</li>'),
('honeymoon-in-morocco.html','Riads fill early, so send us your dates soon.',f'Riads fill early, so send us your dates soon. Our <a href="{F}">Easter in Morocco guide</a> shows the busiest days.')]
W=[]
for f,o1,n1 in L:
    t=rd(f);assert t.count(o1)==1,(f,t.count(o1));W.append((f,t.replace(o1,n1)))
def crop(src,dst,w,h,cx,q):
    im=Image.open(I+src).convert('RGB');W0,H0=im.size;nw=min(W0,int(H0*w/h));nh=int(nw*h/w);l=int((W0-nw)*cx);t=(H0-nh)//2
    im.crop((l,t,l+nw,t+nh)).resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
crop('marrakech-koutoubia-atlas-rooftops.webp',HERO,1500,1000,1,70)
crop('jemaa-el-fna-evening-aerial-1600.webp','jemaa-el-fnaa-evening-easter-fig.webp',900,600,.5,72)
crop('luxury-camp-night-wide.webp','desert-camp-night-lanterns-easter-fig.webp',900,600,.5,74)
wr=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
wr(F,s);wr('blog.html',b.replace('\n',nl));wr('sitemap.xml',m)
for f,t in W:wr(f,t)
print('June left:',re.findall(r'.{30}[Jj]une.{30}',s)[:10])
