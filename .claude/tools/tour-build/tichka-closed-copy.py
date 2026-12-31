# Tizi n'Tichka pass closed by snow (NEW post), 2026-12-31. Shell: Flight after a desert tour. Run once, never again.
# Usage, from the project root: python .claude/tools/tour-build/tichka-closed-copy.py --len (lengths only), then without --len (build)
import re,json,os,sys
from PIL import Image
F='blog/tizi-n-tichka-pass-closed.html';SRC='blog/flight-after-desert-tour.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='tizi-n-tichka-snow-high-atlas-hero.webp';HW,HH=1500,1000
HALT='Fresh snow on the High Atlas, the mountains of the Tizi n’Tichka pass, closed at times in winter'
TITLE='Tizi n’Tichka Pass Closed by Snow? Your Desert Tour Plan'
H1='Tizi n’Tichka Pass Closed by Snow: What to Do'
DESC='Snow can close the Tizi n’Tichka pass for a few hours, or for two days. See how to check the road, which routes stay open, and what happens to your tour.'
T3='tours/3-days-desert-tour-marrakech-to-merzouga.html';T4='tours/4-day-marrakech-to-merzouga-desert-tour.html';F3='tours/3-day-fes-to-merzouga-desert-tour.html'
AG='tours/agafay-desert-camp-overnight.html';ER='tours/morocco-tours-from-errachidia.html';FD='desert-tours-from-fes.html';Z2='tours/2-day-marrakech-to-zagora-desert-tour.html'
RG='blog/marrakech-to-merzouga-route-guide.html';FL='blog/flight-after-desert-tour.html';DE='blog/morocco-in-december.html';BK='blog/book-morocco-desert-tour-in-advance.html'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
h3=lambda t:f'<h3 class="article__h3">{t}</h3>'
p=lambda t:f'<p>{t}</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
note=lambda b,t:f'<div class="note-callout" role="note"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg><div><b>{b}</b><p>{t}</p></div></div>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
X=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
B=[
p('Is the Tizi n’Tichka pass closed by snow? Wait before you cancel. The road often opens again after some hours. In January 2026 it took about two days. Keep one free night before your flight home.'),
p('This is the mountain road between Marrakech and Ouarzazate, and most desert tours from Marrakech use it twice. In winter our drivers check it the day before, and again that morning.'),
h2('how-often','How Often Does Snow Close the Tizi n’Tichka Pass?'),
p('A few times in a bad winter, and on most winter days the road is open. The pass is high: the sign at the top says 2,260 m. These are closures we found in the news:'),
T(['Closed on','What happened','How long'],[
['30 January 2025','Heavy snow in the evening','One night'],
['16 December 2025','Heavy snow','Just over 24 hours'],
['18 January 2026','Snow and fallen rocks','About two days'],
['24 January 2026','Fallen rocks','Short closure']]),
p('Sources: '+X('https://en.hespress.com/102238-heavy-snowfall-cuts-off-marrakech-ouarzazate-road-as-authorities-work-to-restore-traffic.html','Hespress')+', '+X('https://al3omk.com/1124934.html','Al Omk')+', '+X('https://h24info.ma/maroc/societe/marrakech-ouarzazate-route-rouverte-chutes-de-neige/','H24info')+' and '+X('https://snrtnews.com/fr/article/intemperies-fermeture-des-routes-menant-a-oukaimeden-setti-fatma-et-tichka-145318','SNRT')+'. The list is not complete. By 31 December 2026, we had found no closure reported this month.'),
p('Snow can fall at the pass from November to April. Many people worry about Christmas, but February has the most snow days:'),
T(['Month','Snow days at the pass','Day at the pass','Day in Marrakech'],[
['November','1','13 °C','24 °C'],
['December','3','9 °C','21 °C'],
['January','3','9 °C','20 °C'],
['February','5','9 °C','22 °C'],
['March','4','11 °C','23 °C']]),
p('These are averages for 2016 to 2025, from the '+X('https://open-meteo.com/en/docs/historical-weather-api','Open-Meteo weather archive')+'. A snow day means 1 cm or more. It does not mean a closed road, because a little snow is often cleared fast.'),
p('So what do you do? From December to March, go, but leave space in your plan. In November, one look at the forecast is usually enough.'),
fig('tizi-n-tichka-road-bends-atlas-fig.webp','Bends of the mountain road in the High Atlas between Marrakech and Ouarzazate'),
h2('road-conditions','How to Check Tizi n’Tichka Road Conditions'),
p('Check two days before, the evening before, and at breakfast. A photo from last week tells you nothing. A map app can also be slow to show a closed mountain road.'),
UL('<strong>Your driver or your hotel:</strong> the fastest way. Drivers call people who live on the road.',
'<strong>The road line:</strong> 05 37 71 17 17, day and night, or +212 5 37 71 17 17 from a foreign phone. Ask your hotel to call, because French or Arabic helps.',
'<strong>The road ministry:</strong> its '+X('https://www.equipement.gov.ma/','website')+' links to Maroute, an app for road conditions.',
'<strong>The weather service:</strong> '+X('http://www.marocmeteo.ma/fr','Maroc Météo')+' publishes snow alerts. Orange and red are the serious ones.'),
p('Ask one exact question: “Is the N9 open in both directions?” One side can open before the other. An open road at Ouarzazate does not always mean an open road at Marrakech.'),
note('Travelling with us?','You do not need to call anyone. Your driver-guide follows the road news and writes to you if the plan must change.'),
h2('your-desert-tour','What Happens to Your Desert Tour If the Pass Is Closed'),
p('The tour changes, but it rarely has to end. A private tour helps here, because only your group decides. What we do depends on where you are that morning.'),
h3('Before you leave Marrakech'),
p('First we wait for news. Ouarzazate is about 4 hours away with a short stop. If the road opens by noon, you can still sleep on the desert side that night.'),
p('If it stays closed all day, you spend one more night in Marrakech. Then we move the tour by a day, or change the order of your stops. Tell us early if your flight home cannot move.'),
p('Do you have no spare day? Then Merzouga may not fit any more, and we say so. A '+a(AG,'night in an Agafay camp')+' needs no mountain road. It is a stone desert without big dunes, about 40 minutes from Marrakech.'),
note('Zagora is not a plan B','The '+a(Z2,'2-day Zagora tour')+' crosses the same pass. If snow stops the road to Merzouga, it stops this one too.'),
h3('On the way back from the desert'),
p('This is the harder case, because your flight is on the other side. You wait in Ouarzazate or near Aït Ben Haddou, where there are many hotels. We do not wait in the car at the barrier all night.'),
p('The way back from Merzouga gives us time to choose. If the news is bad in the morning, we can look at the road to Fes instead. Then you fly home from there, if your ticket allows it.'),
fig('ouarzazate-kasbah-wait-tichka-pass-fig.webp','Red earth towers of the Taourirt Kasbah in Ouarzazate, a good town to wait in when the pass is closed'),
h3('Who pays for the extra night?'),
p('An extra night is not part of the tour price. We tell you the cost first, and nothing changes until you agree. Some travel insurance covers delays, so keep the hotel bill and ask your insurer.'),
UL('<strong>More than 24 hours before the start:</strong> you can cancel for free. So read the forecast two days before.',
'<strong>After that:</strong> we look for another road, another order or a new date with you.',
'<strong>If nothing works:</strong> nobody controls the snow, so we cannot promise all your money back. We refund what we can recover from the hotels and partners.'),
p('You can read the full rule in our '+a('terms.html#weather','booking terms')+'. Booking with another company? Ask for the same three answers in writing before you pay.'),
h2('other-roads','Other Roads from Marrakech to the Desert'),
p('There are other roads, but no quick one. For a closure of a few hours, waiting is faster. A detour makes sense only when the pass may stay closed for a day or more.'),
T(['Route','Distance','Driving, no stops'],[
['Marrakech to Ouarzazate by the pass','194 km','3 h 40'],
['Marrakech to Ouarzazate by Agadir and Taliouine','573 km','8 h 40'],
['Marrakech to Merzouga by the pass','555 km','10 h'],
['Marrakech to Merzouga by Beni Mellal and Midelt','674 km','11 h']]),
p('We measured these on a route calculator in December 2026. Add at least 1.5 hours for lunch and stops on the long ones.'),
UL('<strong>By Agadir and Taliouine:</strong> the long way round the High Atlas. It fills a whole day, and you reach Ouarzazate in the evening. Heavy rain can cut it too.',
'<strong>By Beni Mellal and Midelt:</strong> split it over two days, with a night in Midelt. Midelt is high and cold, and snow can fall there as well.',
'<strong>By plane to Errachidia:</strong> you fly over the snow, but there are only a few flights a week. We can pick you up there for our '+a(ER,'tours from Errachidia')+'.'),
p('We rarely advise the Agadir road for a 3-day tour. You spend a full day in the car to save a few hours of waiting. With 5 days or more, it can save the trip.'),
h2('drive-yourself','Driving Tizi n’Tichka in Winter Yourself'),
p('On a dry winter day, a normal car is fine. Leave Marrakech by 09:00 and be over the top before the afternoon. Ice comes back in the shade when the sun goes down.'),
UL('Fill the tank before the mountains, and carry water, food and a warm layer for each person.',
'Never drive around a barrier. The police close the road because of ice or falling rocks, not only because of snow.',
'If it starts to snow, turn back to the last village. Do not stop on a bend to take photos.',
'Ask the rental company what the insurance covers on a snowy road.'),
p('If you wait at a barrier, keep your place and ask the police for the next news. After heavy snow, they may let cars pass in small groups behind the snow plough.'),
fig('high-atlas-snow-clouds-winter-fig.webp','Dark snow clouds over the white peaks of the High Atlas mountains'),
h2('plan-winter-tour','How to Plan a Winter Desert Tour around the Pass'),
p('Give the mountains one spare night. Put it at the end, in Marrakech, and a closed road becomes a late dinner and not a lost flight.'),
UL('<strong>Desert first, Marrakech last:</strong> start the tour soon after you land. Keep the city days for the end.',
'<strong>Never fly the day after the desert</strong> from December to March, if you can choose. See our advice on a '+a(FL,'flight after a desert tour')+'.',
'<strong>Choose 4 days, not 3:</strong> the '+a(T4,'4-day Marrakech to Merzouga tour')+' ends with a night in Ouarzazate, so the pass is a short last day. From €485 per person.',
'<strong>Start in Fes:</strong> a '+a(F3,'3-day tour from Fes and back')+' never uses this pass. From €340 per person.'),
p('The Fes road is not free of snow. It can close for a while between Azrou and Midelt. But one storm does not always stop both roads, so ask us which side looks better.'),
p('Winter is still a lovely time for the dunes: blue days, soft light and quiet camps. For the road itself, stop by stop, read our '+a(RG,'Marrakech to Merzouga route guide')+'.'),
]
FAQ=[
('Do I need snow chains for the Tizi n’Tichka pass?','Not on a normal day, and rental cars rarely have them. If the road needs chains, wait for the snow plough or go another day.'),
('Do buses run when the pass is closed?','No. CTM and Supratours buses use the same road and wait like the cars. Ask at the bus station before you check out of your hotel.'),
('Is Tizi n’Test a good alternative?','No. It is another high mountain road, narrower and slower, and it gets snow too. Do not use it to escape a storm.'),
('Can I still visit Aït Ben Haddou on a day trip?','Not while the pass is closed, because the village is on the other side. Move the trip by a day, or see Essaouira first.'),
('Should I cancel my winter desert tour?','No, if you have one spare night. If your flight is fixed and you have no free day, start in Fes or choose Agafay.'),
]
FH,FI='Tizi n’Tichka Pass Closed: FAQ','tichka-closed-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(T4,'4-Day Marrakech to Merzouga Tour'),(T3,'3-Day Marrakech to Merzouga Tour'),(FD,'Desert Tours from Fes')]))
asd=asd.replace(uls[1],rel(uls[1],[(RG,'Marrakech to Merzouga Route Guide'),(FL,'Flight After a Desert Tour'),(DE,'Morocco in December')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Winter Desert Tour'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates and your flight times. We tell you where to put the spare night, and if Marrakech or Fes is the better start.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+"tizi n'tichka pass closed, tizi n'tichka road conditions, tizi n'tichka in december, tizi n'tichka snow, marrakech to ouarzazate road closed",head)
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
r1('numberOfItems":81','numberOfItems":82');r1('These 81 guides','These 82 guides');r1('All articles</span><b>81</b>','All articles</span><b>82</b>');r1('Planning &amp; Practical</span><b>18</b>','Planning &amp; Practical</span><b>19</b>');r1('Search 81 articles','Search 82 articles')
li=re.search(r'\{[^{}]*"position":81,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":82,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('id="planning-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'How long closures last, how to check the road, and what happens to your desert tour.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/'+SRC+'</loc><lastmod>2026-12-31</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace(SRC,F))
def box(src,dst,b,w,h,q):
    im=Image.open(I+src).convert('RGB').crop(b).resize((w,h),Image.LANCZOS);im.save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
box('atlas-snow-autumn.jpg',HERO,(0,90,1230,910),HW,HH,78)
box('high-atlas-winding-road-hero.webp','tizi-n-tichka-road-bends-atlas-fig.webp',(0,330,1005,1000),900,600,74)
box('ouarzazate-kasbah.jpg','ouarzazate-kasbah-wait-tichka-pass-fig.webp',(200,0,1600,933),900,600,74)
box('high-atlas-snow-spring-clouds.jpg','high-atlas-snow-clouds-winter-fig.webp',(0,60,1448,1025),900,600,74)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
print('left:',re.findall(r'.{30}(?:shower|landing|airport).{30}',s[s.index('<h1>'):s.index('</article>')])[:8],re.findall(r'.{20}flight-after-desert-tour.{20}',s)[:5])
