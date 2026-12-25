# One-off build of blog/3-days-vs-4-days-marrakech-to-merzouga.html (2026-12-25). Do not re-run on the finished page.
import re,json
src=open('.claude/tools/tour-build/route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])   # shared helpers: mp p h2 h3 fig table a ext TOC
F='blog/3-days-vs-4-days-marrakech-to-merzouga.html'; U='https://moroccotourshub.com/'; url=U+F
TITLE='3 Days vs 4 Days Marrakech to Merzouga: Which Is Better?'
H1='Marrakech to Merzouga: 3 Days vs 4 Days'
DESC='3 days vs 4 days Marrakech to Merzouga: compare the hours on the road each day, the stops, nights and prices, then pick the tour that fits your trip.'
ALT='Tall Erg Chebbi dunes at the end of the road from Marrakech to Merzouga'
T3='tours/3-days-desert-tour-marrakech-to-merzouga.html';T4='tours/4-day-marrakech-to-merzouga-desert-tour.html'
TG='tours/3-day-marrakech-merzouga-group-tour.html';TF4='tours/4-day-marrakech-to-fes-desert-tour-via-merzouga.html'
T2='tours/2-day-marrakech-to-merzouga-desert-tour.html'
B=[
mp('Marrakech to Merzouga, 3 days vs 4 days: the difference is the drive home. Take 4 days if you have them. Take 3 days if your time or budget is short.','Both of our tours give you the same night in the dunes. The fourth day cuts the long return in two, and adds a few places on the way.'),
h2('tours-compared','3-Day and 4-Day Merzouga Tours Compared'),
p('We run both tours, and the way to the dunes is almost the same. This is where they differ:'),
table('',['Compare','3 days','4 days'],[
['Longest day','9 to 10 hours','6 to 7 hours'],
['Total driving','20 to 22 hours','22 to 24 hours'],
['Nights','Dades Valley, desert camp','Dades Valley, desert camp, Ouarzazate'],
['Nights in the dunes','1','1'],
['Aït Ben Haddou','Day 1, around midday','Day 4, in the morning'],
['Telouet Kasbah','No','Yes, when it is open'],
['Back in Marrakech','19:00 to 20:00','Late afternoon'],
['Private tour from','€340','€485']]),
'<p class="dt-acc__note">Our own private tours. Hours are time in the car, without stops. Prices are per person.</p>',
h2('driving-hours','Driving Hours Each Day'),
p('The first two days feel almost the same. Look at day 3:'),
table('',['Day','3-day tour','4-day tour'],[
['Day 1','6 to 7 h, to the Dades Valley','6 to 7 h, to the Dades Valley'],
['Day 2','About 5 h, to Merzouga','About 5 h, to Merzouga'],
['Day 3','9 to 10 h, to Marrakech','6 to 7 h, to Ouarzazate'],
['Day 4','-','About 5 h, to Marrakech']]),
mp('Many people expect less driving with 4 days. In fact you drive about two hours more, because the last day takes the small road by Telouet.','What changes is the longest day. It is about three hours shorter, and you never sit in the car from breakfast to dinner.'),
mp('On the 3-day tour, day 3 starts before sunrise on top of a dune. Then comes the whole road back to Marrakech.','We stop for lunch, coffee and photos, and you are at your hotel by 20:00. If you know that long drives make you unhappy, choose 4 days.'),
h2('what-day-four-adds','What the Fourth Day Adds'),
p('You get a slower way home, a night in Ouarzazate and one more valley:'),
'<ul class="article__ul"><li><strong>Time in the Draa Valley.</strong> Both tours come home this way. With 4 days, we can stop in N’Kob to see its earth kasbahs, and still arrive by evening.</li><li><strong>An evening in Ouarzazate.</strong> You arrive by evening, have dinner and sleep in a hotel. The next morning starts without a rush.</li><li><strong>Aït Ben Haddou in the morning.</strong> It is only 30 minutes from your hotel. You walk up to the old granary first, before lunch and before the long road.</li><li><strong>The Ounila Valley and Telouet.</strong> This green valley leads to the old palace of the Glaoui family. The earthquake of 2023 damaged it, so we check that it is open. If it is closed, you stay longer at Aït Ben Haddou.</li></ul>',
fig('ouarzazate-taourirt-card.webp','Taourirt Kasbah in Ouarzazate, where the 4-day tour spends its third night'),
h2('nights-in-merzouga','How Many Nights in Merzouga Do You Need?'),
mp('One night is enough to see the dunes at sunset and at sunrise. That is what you get on both tours.','You arrive in the late afternoon, ride a camel to the camp, and leave after breakfast.'),
mp('Here is the part that surprises people. The 4-day tour does not give you more time in the desert.','Its extra night is in Ouarzazate. When you compare tours from any agency, look at where each night is, not only at the number of days.'),
fig('desert-camp-dunes-card.webp','Tents of a desert camp between the dunes of Merzouga'),
mp('Is the desert your main reason to come? Then sleep two nights in Merzouga. You have a full day for a dune walk, Khamlia village or a quad ride.','There are two good ways to do it:'),
f'<ul class="article__ul"><li><strong>You return to Marrakech:</strong> add a second Merzouga night to the 3-day tour. It becomes 4 days, but the last day stays long.</li><li><strong>You continue north:</strong> the {a(TF4,"4-day tour from Marrakech to Fes")} already has two nights in Merzouga, one in the camp and one in a hotel. It also starts at €485.</li></ul>',
p(f'Our list of {a("blog/best-things-to-do-in-merzouga.html","things to do in Merzouga")} helps you see if one day there is enough.'),
h2('extra-day-cost','What the Extra Day Costs'),
mp('The 4-day tour costs from €145 more per person. That pays for one more day with your car and driver-guide.','It also covers the hotel in Ouarzazate, one breakfast and one dinner. You pay for one more lunch, about €10 to €15.'),
mp('Now check your flight. The 3-day tour ends too late to fly the same evening, so you need one more hotel night in Marrakech.','After the 4-day tour, we can drop you at the airport for an evening flight. If you go home right after the desert, the real difference in price is smaller.'),
h2('choose-3-days','When to Choose 3 Days'),
'<ul class="article__ul"><li>You have a week or less in Morocco, and you also want time in Marrakech.</li><li>One long day in the car is fine for you.</li><li>You sleep in Marrakech after the tour and fly the next day.</li><li>You want the lowest price for a trip that does not rush to the dunes.</li></ul>',
p(f'This is our {a(T3,"3-day desert tour from Marrakech")}. Are you travelling alone? The {a(TG,"shared 3-day tour")} starts at €305, and you pay for your seat, not for the car.'),
h2('choose-4-days','When to Choose 4 Days'),
'<ul class="article__ul"><li>You travel with children, or with parents who need more breaks.</li><li>You get car-sick or your back hurts on long drives.</li><li>You have an evening flight from Marrakech on the last day.</li><li>You love old villages and kasbahs as much as sand.</li></ul>',
p(f'This is our {a(T4,"4-day Marrakech to Merzouga tour")}. If this is your first visit to the south and you have the time, take this one.'),
p(f'Still between the two? Send us your flight times on {ext("https://wa.me/212621460083","WhatsApp")}. They often decide it, and we tell you which tour fits.'),
]
FAQ=[
('Do both tours sleep in the same desert camp?','Yes. You choose a standard, midrange or luxury camp, and the choice is the same for 3 and 4 days. If a camp is full, we book a similar one and tell you.'),
('Is 3 or 4 days better with children?','Four. No day has more than 7 hours in the car, and the driver-guide stops when a child needs a break. Our guide to the Sahara with kids has advice for each age.'),
('Which is better in winter, 3 or 4 days?','Four, if you can. Days are short, and in December the sun sets at about 17:20. On the 3-day tour, the last part of the road home is in the dark. With 4 days, you cross the mountains in daylight.'),
('Can we sleep near Aït Ben Haddou on the 4-day tour?','Yes. We can move the third night from Ouarzazate to a hotel beside Aït Ben Haddou. Ask us when you book, so we can check the rooms.'),
('Is 2 days enough for Merzouga?','It is possible, but hard. You drive about 10 hours on the first day and 10 to 11 on the second. Read about our 2-day Merzouga tour before you decide.'),
]
links={'blog/sahara-desert-with-kids.html':'Sahara with kids',T2:'2-day Merzouga tour'}
def lk(x):
    for u,t in links.items(): x=x.replace(t,a(u,t),1)
    return x
FH,FI='FAQ: 3 or 4 Days in the Desert','three-four-days-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{lk(x)}</p></details>' for q,x in FAQ)+'\n      </section>'
TOC.append((FI,FH))

s=open(F,encoding='utf8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl); assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
m=open('blog/best-things-to-do-in-merzouga.html',encoding='utf8').read().replace('\r\n','\n')
asd=re.search(r'<aside>.*?</aside>',m,re.S).group(0)
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S)
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S).group(0)
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(T3,'3-Day Marrakech to Merzouga Desert Tour'),(T4,'4-Day Marrakech to Merzouga Desert Tour'),(TG,'3-Day Shared Desert Tour'),(TF4,'4-Day Marrakech to Fes Desert Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[('blog/marrakech-to-merzouga-route-guide.html','Marrakech to Merzouga Route'),('blog/merzouga-or-zagora.html','Merzouga or Zagora'),('blog/sahara-desert-with-kids.html','Sahara Desert with Kids')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<img src="/assets/images/erg-chebbi-dunes-wide\.jpg") alt="[^"]*"',lambda k:f'{k[1]} alt="{ALT}"')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 17 August 2026 · Updated 25 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Choose Your 3 or 4 Day Merzouga Tour'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Tell us your dates and flight times. We tell you which tour fits, with a clear price.'+k[2],re.S)
sub(r'<title>.*?</title>',f'<title>{TITLE}</title>')
for k in ('name="description"','property="og:description"','name="twitter:description"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+DESC)
for k in ('property="og:title"','name="twitter:title"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+TITLE)
sub(r'<meta property="og:type" content="website">','<meta property="og:type" content="article">')
sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'3 days vs 4 days marrakech to merzouga, marrakech to merzouga 3 days, marrakech to merzouga 4 day tour, how many days in merzouga, merzouga how many nights')
ld=lambda d:'<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
mb=json.loads(next(x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',m,re.S) if '"BlogPosting"' in x))
mb.update(headline=H1,description=DESC,image=U+'assets/images/erg-chebbi-dunes-wide.jpg',datePublished='2026-08-17',dateModified='2026-12-25',mainEntityOfPage=url if isinstance(mb.get('mainEntityOfPage'),str) else {**mb['mainEntityOfPage'],'@id':url})
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":x} for i,(n,x) in enumerate([("Home",U),("Blog",U+"blog.html"),("3 Days vs 4 Days to Merzouga",url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in FAQ]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Article".*?</script>',lambda z:ld(mb)+'\n'+ld(bc)+'\n'+ld(fq))
open(F,'w',encoding='utf8',newline='').write(s.replace('\n',nl))
# index card and sitemap
b=open('blog.html',encoding='utf8',newline='').read()
for o,n in ((f'alt="{TITLE}"',f'alt="{ALT}"'),(f'<h3 class="htour__title">{TITLE}</h3>',f'<h3 class="htour__title">{H1}</h3>'),('Should you do the Marrakech to Merzouga desert tour in 3 days or 4? An honest comparison of the pace, driving, desert time and cost to help you choose.','The hours on the road each day, where you sleep, what the fourth day adds and what it costs.')):
    assert b.count(o)==1,o; b=b.replace(o,n)
open('blog.html','w',encoding='utf8',newline='').write(b)
x=open('sitemap.xml',encoding='utf8',newline='').read(); o=url+'</loc><lastmod>2026-11-09'; assert o in x
open('sitemap.xml','w',encoding='utf8',newline='').write(x.replace(o,url+'</loc><lastmod>2026-12-25'))
