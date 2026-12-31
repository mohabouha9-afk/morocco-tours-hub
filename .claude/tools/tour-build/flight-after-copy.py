# Flight after a desert tour (NEW post), 2026-12-31. Shell: book in advance. Run once, never again.
# Usage, from the project root: python .claude/tools/tour-build/flight-after-copy.py --len (lengths only), then without --len (build)
import re,json,os,sys
from PIL import Image
F='blog/flight-after-desert-tour.html';SRC='blog/book-morocco-desert-tour-in-advance.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='desert-dunes-before-flight-home-hero.webp';HW,HH=1400,933
HALT='Quiet dunes in the Moroccan desert on the last morning, before a flight after a desert tour'
TITLE='Flight After a Desert Tour in Morocco: Same Day or Next?'
H1=TITLE
DESC='Most desert tours reach Marrakech or Fes between 19:00 and 21:00, so fly the next day. See which tours allow an evening flight and how to plan the time.'
M2='tours/2-day-marrakech-to-merzouga-desert-tour.html';M3='tours/3-days-desert-tour-marrakech-to-merzouga.html';M4='tours/4-day-marrakech-to-merzouga-desert-tour.html'
ZG='tours/2-day-marrakech-to-zagora-desert-tour.html';FM2='tours/2-day-fes-to-marrakech-desert-tour.html';FM='tours/3-day-fes-to-marrakech-desert-tour.html'
MF='tours/3-day-marrakech-to-fes-desert-tour.html';MF4='tours/4-day-marrakech-to-fes-desert-tour-via-merzouga.html';MF5='tours/5-day-marrakech-to-fes-sahara-desert-tour.html'
F2='tours/2-day-fes-to-merzouga-desert-tour.html';F4='tours/4-day-fes-desert-tour.html'
E5='tours/5-day-errachidia-to-marrakech-desert-tour.html';E4='tours/4-day-errachidia-to-merzouga-desert-tour.html';C4='tours/4-day-casablanca-to-merzouga-desert-tour.html'
AG='tours/marrakech-agafay-desert-day-trip.html';AT='tours/marrakech-airport-transfer.html'
D34='blog/3-days-vs-4-days-marrakech-to-merzouga.html';AI='blog/fly-into-casablanca-or-marrakech.html';BT='blog/best-time-to-visit-sahara-desert.html';PK='blog/what-to-pack-for-morocco.html'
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
p('For most desert tours, book your flight for the next day. You are usually back in Marrakech or Fes between 19:00 and 21:00, too late for a safe flight home.'),
p('A few tours finish earlier. After our 4-day tour from Marrakech, you reach the city in the late afternoon, and we can take you straight to the airport for an evening flight.'),
h2('flight-by-tour','Same Day or Next Day: Flights by Tour'),
p('These are the usual arrival times on our own private tours. If your tour ends in Marrakech:'),
T(['Tour','You arrive','Your flight'],[
[a(M2,'2 days, Marrakech and Merzouga'),'20:00 to 21:00','Next day'],
[a(ZG,'2 days, Marrakech and Zagora'),'Depends on the mountain road','Next day'],
[a(M3,'3 days, Marrakech and Merzouga'),'19:00 to 20:00','Next day'],
[a(M4,'4 days, Marrakech and Merzouga'),'Late afternoon','Evening flight possible. Ask us first'],
[a(FM2,'2 days, Fes to Marrakech'),'19:00 to 20:00','Next day'],
[a(FM,'3 days, Fes to Marrakech'),'Late afternoon','Next day is safer'],
[a(E5,'5 days, Errachidia to Marrakech'),'Early afternoon','Evening flight']]),
p('If your tour ends in Fes or Errachidia:'),
T(['Tour','You arrive','Your flight'],[
[a(MF,'3 days, Marrakech to Fes'),'About 19:00','Next day'],
[a(MF4,'4 days, Marrakech to Fes'),'About 19:00','Next day'],
[a(MF5,'5 days, Marrakech to Fes'),'Early evening','Next day, or ask us about a late flight'],
[a(F2,'2 days, Fes and Merzouga'),'Early evening','Next day, or ask us to leave the camp earlier'],
[a(F4,'4 days, Fes and Merzouga'),'About 19:00','Next day'],
[a(E4,'4 days, Errachidia and Merzouga'),'Early afternoon, at the airport','Afternoon or evening flight']]),
p('Is your tour with another agency? Ask for the usual arrival time in writing. “In the evening” is not enough to buy a plane ticket.'),
h2('return-time','What Time Do Desert Tours Return to Marrakech?'),
p('It depends on where you sleep on the last night. From Merzouga, the road to Marrakech takes 9 to 10 hours with stops. You leave after breakfast and arrive in the evening.'),
p('On the 4-day tour, the last night is in Ouarzazate. Only about 5 hours of road are left, with Aït Ben Haddou on the way. That is why this tour can work with an evening flight.'),
p('Does your flight leave a little too early for the normal plan? We can start sooner from Ouarzazate and skip Telouet. You lose one stop, but not the desert.'),
fig('marrakech-road-from-car-fig.webp','View from a car on a road through red hills near Marrakech'),
note('Not sure how many days you need?','Compare the two routes and their last days in '+a(D34,'3 days or 4 days to Merzouga')+'.'),
h2('count-back','How to Count the Hours Before Your Flight'),
p('Start with the flight and count back. Plan to be at the airport 3 hours before an international flight. For example:'),
T(['Flight leaves at','Be at the airport by'],[
['18:00','15:00'],['20:00','17:00'],['22:00','19:00'],['23:30','20:30']]),
p('Now look at the 3-day tour again. It reaches Marrakech between 19:00 and 20:00 on a normal day. Even a flight at 22:00 is already too tight, before any delay.'),
p('Do you need three full hours? '+X('https://www.royalairmaroc.com/us-en/information/check-in-conditions','Royal Air Maroc')+' asks for 3 hours before short and medium international flights, and 4 at busy times. Its desks close 60 minutes before.'),
p('Ryanair is strict too. Since 10 November 2026, its '+X('https://corporate.ryanair.com/news/ryanair-airport-check-in-bag-drop-to-close-at-60-mins-up-from-40-mins-from-nov-2026/','bag drop closes 60 minutes before')+' the flight. It was 40 minutes before that.'),
p('Do you need to collect a bag at your riad first? Add the stop, then 15 to 25 minutes from the medina to Marrakech airport. In the evening it can take longer.'),
h2('delays','What Can Make You Late on the Last Day'),
p('Most last days go to plan. But a plane does not wait, so know the three usual reasons for a delay:'),
UL('<strong>Snow on the Tichka pass.</strong> The road between Ouarzazate and Marrakech climbs to 2,260 m. In winter, snow can close it for some hours, or longer.',
'<strong>Slow trucks and roadworks.</strong> The mountain road has many bends and few places to pass.',
'<strong>Long stops.</strong> One more hour at Aït Ben Haddou is lovely, until you look at the clock.'),
p('From December to February, keep one free day between the tour and your flight, even after the 4-day tour. A day in the Marrakech medina is a good use for it.'),
fig('high-atlas-road-snow-fig.webp','Car on a mountain road toward the snowy High Atlas, where winter weather can delay you before a flight'),
p('Before you travel, ask your insurer one question: do you pay if a closed road makes me miss my flight? Not every policy does. Get the answer in writing.'),
h2('landing-day','Can You Start a Desert Tour on Arrival Day?'),
p('From Marrakech, sleep in the city first. Our 4-day tour leaves around 08:00, and the first day has 6 to 7 hours of road. That is hard after a flight, and a late plane can spoil the day.'),
p('Do you land early in the morning and have no spare night? Send us the landing time before you buy the ticket. We tell you honestly if the first day still works.'),
p('Two other arrival cities are easier:'),
UL('<strong>Casablanca.</strong> Land in the morning and we meet your flight, then start the '+a(C4,'4-day tour to Merzouga')+' the same day.',
'<strong>Errachidia.</strong> The dunes are about two hours from the airport. We meet every flight, even after midnight, and the first night is in a hotel.'),
note('Still choosing your airport?','See which city fits your route in '+a(AI,'Casablanca or Marrakech airport')+'.'),
h2('short-trip','If Your Flights Leave Too Few Days'),
p('Count only the full days between your two flights. The landing day and the flight day do not count. Then choose:'),
T(['Full days','What fits'],[
['1','The '+a(AG,'Agafay desert')+', 40 minutes from Marrakech. Stones and hills, not high dunes'],
['2','Zagora, or Merzouga with two long days in the car. Fly the day after'],
['3','The 3-day Merzouga tour. Fly the day after'],
['4','The 4-day Merzouga tour. An evening flight on day 4 may work'],
['5','Errachidia to Marrakech, with two nights by the dunes. An evening flight on day 5 works']]),
p('Agafay is also a good last day. We leave at 10:00 and come back after sunset, so you sleep in Marrakech and fly the next morning.'),
fig('agafay-hills-last-day-fig.webp','Two chairs facing the stony Agafay hills, 40 minutes from Marrakech'),
h2('already-booked','If You Have Already Booked a Flight That Is Too Early'),
p('Do not cancel the desert yet. Try these steps in this order:'),
UL('Send us the flight time and the date. We check which tours can still finish in time.',
'Ask the airline what a later flight costs. Compare it with the price of one hotel night.',
'Change the last night. A stop in Ouarzazate makes the last day about half as long as from Merzouga.',
'Choose a shorter desert. Agafay is better than a race to Merzouga and a missed plane.'),
p('If somebody promises Merzouga in three days and a flight the same evening, ask who pays if you miss it.'),
h2('last-day','What to Do on the Last Day of the Tour'),
p('If you do fly the same evening, these small things save time:'),
UL('Tell your driver the flight time again at breakfast on the last day.',
'Check in online the night before, at the hotel. The signal is weak in parts of the mountains.',
'Keep your passport with you, not in the big bag.',
'Put clean clothes for the plane on top of the big bag. It stays in the car while you are at the camp.',
'Eat a real lunch on the road, not a late dinner at the airport.'),
note('Packing for both?','Desert nights are cold and planes are strict about bags. See '+a(PK,'what to pack for Morocco')+'.'),
]
FAQ=[
('Can the tour end at the airport instead of my hotel?','Yes, on our private tours. Tell us when you book, and keep your bags in the car. The driver then goes straight to the airport.'),
('Is an early morning flight after the tour a good idea?','Yes, but the night is short. For a 07:00 flight, be at the airport at 04:00. A flight around midday is easier.'),
('Are flight times in Morocco shown in local time?','Yes. Morocco has stayed on GMT since September 2026. If you bought your ticket before that, check the time again in the airline’s app.'),
('Can I fly home from Errachidia instead of driving back?','Yes, but there are few flights. Check them first, then choose the tour dates. The airport is two hours from Merzouga.'),
('How much is a transfer to Marrakech airport the next day?','Our private transfer starts at €25. We collect you about 3 hours before an international flight.'),
]
FH,FI='Flights and Desert Tours in Morocco FAQ','flight-desert-tour-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(M4,'4-Day Marrakech to Merzouga Tour'),(E5,'5-Day Errachidia to Marrakech Tour'),(AT,'Marrakech Airport Transfer')]))
asd=asd.replace(uls[1],rel(uls[1],[(D34,'3 or 4 Days to Merzouga'),(AI,'Casablanca or Marrakech Airport'),(BT,'Best Time to Visit the Sahara')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Send Us Your Flight Times'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Tell us when you land and when you fly home. We tell you which desert tour fits between the two flights, before you pay for anything.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'flight after a desert tour, what time do desert tours return to marrakech, desert tour from marrakech airport, merzouga to marrakech airport, desert tour on arrival day',head)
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
r1('numberOfItems":77','numberOfItems":78');r1('These 77 guides','These 78 guides');r1('All articles</span><b>77</b>','All articles</span><b>78</b>');r1('Planning &amp; Practical</span><b>17</b>','Planning &amp; Practical</span><b>18</b>');r1('Search 77 articles','Search 78 articles')
li=re.search(r'\{[^{}]*"position":77,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":78,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('id="planning-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'See when each desert tour gets back, and which ones leave time for an evening flight.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/'+SRC+'</loc><lastmod>2026-12-29</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace(SRC,F).replace('2026-12-29','2026-12-31'))
def crop(src,dst,top,w,h,q):
    im=Image.open(src).convert('RGB');W,H=im.size;nh=int(W/1.5);t=min(int(H*top),H-nh)
    im.crop((0,t,W,t+nh)).resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
crop(I+'moroccan-desert-dunes-shrubs-banner.webp',HERO,.5,HW,HH,74)
crop(I+'agafay-view.jpg','agafay-hills-last-day-fig.webp',.45,900,600,74)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
print(len(TITLE),len(DESC),'left:',re.findall(r'.{30}(?:[Bb]ook ahead|on arrival).{30}',s[s.index('<h1>'):s.index('</article>')])[:12],re.findall(r'.{20}book-morocco-desert.{20}',s)[:5])
