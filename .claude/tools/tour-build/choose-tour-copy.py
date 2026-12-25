# One-off build of blog/morocco-desert-tours-complete-guide.html (2026-12-25). Do not re-run on the finished page.
import re,json
src=open('.claude/tools/tour-build/route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])   # shared helpers: mp p h2 h3 fig table a ext TOC
F='blog/morocco-desert-tours-complete-guide.html'; U='https://moroccotourshub.com/'; url=U+F
TITLE='How to Choose a Morocco Desert Tour: Checks Before You Book'
H1='How to Choose a Morocco Desert Tour'
DESC='How to choose a Morocco desert tour: fair prices from Marrakech, what must be included, how to check the agency and what to ask before you pay a deposit.'
ALT='Camel caravan in the Moroccan Sahara, the part of a desert tour every offer shows'
T3='tours/3-days-desert-tour-marrakech-to-merzouga.html';T4='tours/4-day-marrakech-to-merzouga-desert-tour.html'
TG='tours/3-day-marrakech-merzouga-group-tour.html';TF4='tours/4-day-marrakech-to-fes-desert-tour-via-merzouga.html'
T2='tours/2-day-marrakech-to-merzouga-desert-tour.html';TZ='tours/2-day-marrakech-to-zagora-desert-tour.html';TC='tours/3-day-marrakech-erg-chigaga-tour.html'
UL=lambda *x:'<ul class="article__ul">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
B=[
mp('To choose a Morocco desert tour, compare four things in writing: the name of every night, the hours in the car, what you pay on the way, and who drives you.','If an agency answers all four clearly, the price is easy to judge. If it avoids one, keep looking.'),
p(f'We are a local agency and we run these trips from Marrakech. Use this page to check any offer, ours too. Still choosing the place? Start with {a("blog/merzouga-or-zagora.html","Merzouga or Zagora")}.'),
h2('prices','Morocco Desert Tour Prices from Marrakech'),
p('A private desert tour from Marrakech starts at about €235 per person for 2 days and €340 for 3 days. These are our own prices:'),
table('',['Private tour','From, per person','Time to the dunes'],[
[a(TZ,'2 days, Zagora'),'€235','About 7 h'],
[a(T2,'2 days, Merzouga'),'€235','9 to 10 h'],
[a(T3,'3 days, Merzouga'),'€340','Two days, with a night in Dades'],
[a(TC,'3 days, Erg Chigaga'),'€365','Two days, the last part off-road'],
[a(T4,'4 days, Merzouga'),'€485','Two days, with a night in Dades'],
[a(TF4,'4 days, Marrakech to Fes'),'€485','Two days, with a night in Dades']]),
'<p class="dt-acc__note">The final price depends on your dates, your accommodation and the number of travellers.</p>',
mp('Three things move the price most: how many people share the car, the level of the camp, and the season.','So compare two offers only when these three are the same.'),
p('A shared tour costs less, because you buy one seat. Before you compare it with a private tour, ask how many seats the bus has and which camp you sleep in.'),
h2('included','What the Price Must Include'),
p('The car, the driver, the fuel, the nights, dinners and breakfasts should all be in the price. Here is what we include, and what to ask any other agency:'),
table('',['Item','Our private tours','Ask the agency'],[
['Car, driver, fuel','Included','Is the car only for us?'],
['Hotels and camp','Included','What are their names?'],
['Breakfasts and dinners','Included','How many of each?'],
['Camel ride','Included','How long is it?'],
['Lunches and drinks','You pay, about €10–15 per lunch','Who chooses the restaurant?'],
['Entrance fees','You pay at the door','Which sites have a fee?'],
['Tips','Up to you','Is any tip obligatory?']]),
mp('Lunch is the extra that surprises people most. Many agencies leave it out, and so do we.','You eat where you like on the road, and pay for what you order. Plan it in your budget, and carry cash in dirhams. Few places in the south take cards.'),
h2('itinerary','How to Read a Desert Tour Itinerary'),
p('A good itinerary gives a place for each night and hours for each day. Check these five points:'),
UL('<strong>The place of the desert night.</strong> “A night in the Sahara” is not an address. It can be Merzouga, Zagora, or a hotel beside the sand.',
'<strong>The hours in the car.</strong> Merzouga is 560 km from Marrakech, or 9 to 10 hours. A plan that does not mention this is hiding the hardest part.',
'<strong>The time you reach the camp.</strong> In December the sun sets at about 17:20. If you arrive after dark, you ride the camel without a sunset.',
'<strong>“Stop at” or “visit”.</strong> A stop can be ten minutes for a photo. At Aït Ben Haddou, ask if you have time to walk up to the granary.',
'<strong>Where and when it ends.</strong> Check the city and the hour before you book a flight or a train.'),
fig('merzouga-camel-caravan-guide-card.webp','Camel guide leading travellers over the dunes'),
p(f'If the hours worry you, read {a("blog/3-days-vs-4-days-marrakech-to-merzouga.html","3 or 4 days to Merzouga")}. The {a("blog/marrakech-to-merzouga-route-guide.html","Marrakech to Merzouga route")} shows every stop on the way.'),
h2('shared-or-private','Shared or Private Tour: Who Each One Suits'),
UL('<strong>Shared suits you</strong> if you travel alone, your budget is tight, and a fixed timetable is fine. You also meet other people at the camp.',
'<strong>Private suits you</strong> if you are two or more, travel with children, or want to stop when you like. You split the cost of the car.'),
mp('On a shared tour, ask for the group size on your date. A minibus can carry 15 people or more, and every stop takes longer with a full bus.',f'We sell both, so we have no reason to push you. Compare our {a(TG,"shared 3-day tour")} with the {a(T3,"private 3-day tour")}.'),
h2('check-the-agency','How to Check a Morocco Tour Company'),
p('Send one precise question and look at the answer. An agency that knows the road replies with names, hours and prices, not with “no problem, my friend”. Then check this:'),
UL('<strong>Who runs the tour.</strong> Some websites sell your booking to another company. Ask who drives you, and who you call if something goes wrong.',
'<strong>Real people and a real address.</strong> Look for the team, the city and a phone number that somebody answers.',
'<strong>Recent reviews with details.</strong> Read the worst ones first. Look for the same problem twice, such as a changed camp or many shop stops.',
'<strong>The camp by name.</strong> Look it up on a map and read its own reviews. Then check that the photos match.',
'<strong>The plan in writing.</strong> You need each day, each night, the price and the extras in one message or document.'),
fig('luxury-camp-night-card.webp','A desert camp lit by lanterns at night'),
p(f'You can test us the same way. Our {a("about.html","About page")} shows who we are and what we agree with you before you pay.'),
h2('deposit','Paying the Deposit Safely'),
mp('Pay a small part first, and the rest when you meet your driver. We ask for 20–30% by bank transfer, and the rest on arrival in cash or by card.','Never send the full price to a company you have not checked.'),
mp('Bank transfers need care, because they are hard to get back.',f'The {ext("https://consumer.ftc.gov/consumer-alerts/2025/06/how-avoid-travel-website-scams","US Federal Trade Commission")} says a travel site that demands a wire transfer can be a sign of a scam. We take deposits by transfer too, so do these checks with us as well:'),
UL('The account is in the company’s name.','You have the full plan and the total price in writing.','The cancellation rule has a clear limit. Ours is free up to 24 hours before the start.','You know the currency of the final payment, and when you pay it.'),
h2('bad-offers','Signs of a Bad Desert Tour Offer'),
p('One of these is a reason to ask more. Two are a reason to leave:'),
UL('<strong>A price far below all the others.</strong> Something is missing. Often it is the camp, the size of the group, or hours lost in shops.',
'<strong>“Luxury camp” without a name.</strong> The word has no fixed meaning. Ask if the bathroom is inside your tent.',
'<strong>“Merzouga in one day”.</strong> It is not possible from Marrakech. For one free day, choose '+a('tours/marrakech-agafay-desert-day-trip.html','Agafay')+', a stone desert 40 minutes away.',
'<strong>Many “cooperatives” in the plan.</strong> These stops are often shops. Travellers have reported more than ten café and shop stops on one 3-day trip.',
'<strong>Pressure to pay today.</strong> An honest agency gives you time to read the plan.'),
h2('questions','Questions to Send Before You Book'),
p('Copy this list into an email or WhatsApp message. A serious agency can answer it in one reply:'),
UL('Where do we sleep each night? Please send the names.','How many hours do we drive each day?','Is the car only for us? If not, how many people?','Who is our driver, and does the driver speak English?','Do we reach the camp before sunset?','Is the bathroom inside the tent? Is there a heater in winter?','What do we pay on the way, and how much?','Do you stop at shops? Can we say no?','What happens if snow closes the mountain road?','How much is the deposit, and until when can we cancel?'),
p(f'Send it to us as well, on {ext("https://wa.me/212621460083","WhatsApp")}, with your dates. Or first compare all our {a("sahara-desert-tours.html","Sahara desert tours")} by city and number of days.'),
]
FAQ=[
('Is a Morocco desert tour worth it?','Yes, if you can give it at least 3 days. You also see the High Atlas, Aït Ben Haddou and the Todra Gorge on the way. If you hate long drives or have only one night, Agafay near Marrakech suits you better.'),
('Are Morocco desert tours safe?','The main roads to the dunes are paved and busy with visitors. The driver matters most. Ask for seat belts for everyone and real breaks, and avoid any plan that crosses the mountains late at night.'),
('Should I book online or when I arrive in Marrakech?','Book before you arrive if you want a private car, a certain camp or fixed dates. You have time to check the agency. In Marrakech you can find a late seat on a shared tour, but you often decide in a hurry. Ask the same questions there.'),
('How early should I book a desert tour?','As soon as your flights are fixed. Good camps fill first in spring, in autumn and around New Year. In other months there is more choice, but early booking still gives you time to compare.'),
('Can I change the plan after booking?','With us, usually yes. We can move your dates, add a night or change a hotel. Ask early. If the price changes, you see the new one in writing before you agree.'),
]
links={'Agafay near Marrakech':'tours/marrakech-agafay-desert-day-trip.html'}
def lk(x):
    for t,u in links.items(): x=x.replace(t,a(u,t),1)
    return x
FH,FI='FAQ: Choosing a Desert Tour in Morocco','choose-tour-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(T3,'3-Day Marrakech to Merzouga Desert Tour'),(T4,'4-Day Marrakech to Merzouga Desert Tour'),(TC,'3-Day Erg Chigaga Tour'),(TF4,'4-Day Marrakech to Fes Desert Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[('blog/merzouga-or-zagora.html','Merzouga or Zagora'),('blog/3-days-vs-4-days-marrakech-to-merzouga.html','3 or 4 Days to Merzouga'),('blog/sahara-desert-with-kids.html','Sahara Desert with Kids')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<img src="/assets/images/camel-caravan\.webp") alt="[^"]*"',lambda k:f'{k[1]} alt="{ALT}" width="1080" height="1440"')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 9 November 2025 · Updated 25 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Ask Us About Your Desert Tour'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates and your questions. You get the full plan and the price in writing.'+k[2],re.S)
sub(r'<title>.*?</title>',f'<title>{TITLE}</title>')
for k in ('name="description"','property="og:description"','name="twitter:description"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+DESC)
for k in ('property="og:title"','name="twitter:title"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+TITLE)
sub(r'<meta property="og:type" content="website">','<meta property="og:type" content="article">')
sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'how to choose a morocco desert tour, morocco desert tour prices, best morocco desert tour companies, are morocco desert tours safe')
ld=lambda d:'<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
mb=json.loads(next(x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',m,re.S) if '"BlogPosting"' in x))
mb.update(headline=H1,description=DESC,image=U+'assets/images/camel-caravan.webp',datePublished='2025-11-09',dateModified='2026-12-25',mainEntityOfPage=url if isinstance(mb.get('mainEntityOfPage'),str) else {**mb['mainEntityOfPage'],'@id':url})
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":x} for i,(n,x) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in FAQ]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Article".*?</script>',lambda z:ld(mb)+'\n'+ld(bc)+'\n'+ld(fq))
out={F:s.replace('\n',nl)}
def edit(f,pairs):
    t=open(f,encoding='utf8',newline='').read()
    for o,n in pairs: assert t.count(o)==1,(f,o,t.count(o)); t=t.replace(o,n)
    out[f]=t
OLD='How to Choose a Morocco Desert Tour: A Guide for First-Time Visitors'
b=open('blog.html',encoding='utf8').read(); d=re.search(r'<p class="htour__desc">(Everything a first-time visitor needs to know before booking a Morocco Sahara.*?)</p>',b)[1]
edit('blog.html',[(f'alt="{OLD}"','alt="Camel caravan in the Moroccan Sahara"'),(f'<h3 class="htour__title">{OLD}</h3>',f'<h3 class="htour__title">{H1}</h3>'),(d,'Prices from Marrakech, what must be included, how to check the agency and ten questions to ask before you pay.')])
edit('index.html',[('Merzouga or Zagora, camps and seasons.','Prices, checks and questions to ask.')])
edit('sahara-desert-tours.html',[('3-day shared tour from Marrakech</a>.</span></p>\r\n      </header>' if '\r\n' in open('sahara-desert-tours.html',encoding='utf8',newline='').read() else '3-day shared tour from Marrakech</a>.</span></p>\n      </header>','3-day shared tour from Marrakech</a>. Comparing offers? See <a class="sdh-link" href="blog/morocco-desert-tours-complete-guide.html">how to choose a Morocco desert tour</a>.</span></p>\n      </header>')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-25')])
for f,t in out.items(): open(f,'w',encoding='utf8',newline='').write(t)
print('written',list(out))
