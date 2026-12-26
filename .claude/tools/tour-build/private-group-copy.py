# One-off build of blog/private-vs-group-tour-morocco.html (2026-12-26). Run from the site root. Do not re-run on the finished page.
import re,json,os,glob
from PIL import Image
I='assets/images/'
D='.claude/tools/tour-build/'
src=open(D+'route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])
UL=lambda *x:'<ul class="article__ul">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
F='blog/private-vs-group-tour-morocco.html'; U='https://moroccotourshub.com/'; url=U+F
HERO='dades-red-valley-kasbahs-hero.webp'; BAN='desert-camp-dunes.webp'
if not os.path.exists(I+HERO): Image.open(I+'dades-red-valley.jpg').convert('RGB').crop((0,700,1333,1550)).save(I+HERO,quality=62,method=6)
print('hero KB',os.path.getsize(I+HERO)//1024)
OLD='Private Tour vs Group Tour in Morocco: Which Is Better?'
H1='Private vs Group Tour in Morocco: Which Is Better?'
TITLE='Private vs Group Tour in Morocco: Prices and How to Choose'
DESC='Private or group tour in Morocco? Compare real prices per person for 1 to 7 travellers, what a shared tour is like, and which one fits your trip.'
SH='tours/3-day-marrakech-merzouga-group-tour.html';PR='tours/3-days-desert-tour-marrakech-to-merzouga.html';MF='tours/3-day-marrakech-to-fes-desert-tour.html'
P4='tours/4-day-marrakech-to-merzouga-desert-tour.html';FM5='tours/5-day-fes-to-marrakech-desert-tour.html';FG='tours/fes-medina-guided-tour.html';ST='tours/morocco-student-tours.html'
DT='blog/morocco-desert-tours-complete-guide.html';BU='blog/morocco-travel-budget.html';CT='blog/camel-trekking-in-merzouga.html';D34='blog/3-days-vs-4-days-marrakech-to-merzouga.html';GA='blog/how-to-get-around-morocco.html'
LAW='https://adala.justice.gov.ma/api/uploads/2024/02/19/%D8%AA%D9%86%D8%B8%D9%8A%D9%85%20%D9%85%D9%87%D9%86%D8%A9%20%D8%A7%D9%84%D9%85%D8%B1%D8%B4%D8%AF%20%D8%A7%D9%84%D8%B3%D9%8A%D8%A7%D8%AD%D9%8A-1708350539386.pdf'
B=[
mp('Private or group tour in Morocco? Count your travellers first. Alone, a shared tour costs about half as much.','For two, private costs a little more. From three people, it can cost less.'),
p('We took these answers from our own price list, for a 3-day trip to the Merzouga dunes. You will find every price below, and the cases where we would send you to the shared bus.'),
h2('which-one','Private or Shared: Which One Fits You'),
table(' wk-table',['You are','We suggest','Why'],[
['Alone, on a budget','Shared','One seat, and company on the road'],
['Alone, at your own pace','Private','You pay for the whole car, but you decide the day'],
['A couple or two friends','Private','About €35 more each than a shared seat'],
['Three or more','Private','Less per person than our shared seat'],
['With children','Private','You stop when they need it, child seats on request'],
['Keen to meet people','Shared','Same road, meals and camp evening together']]),
p(f'Are you a class, a club or a group of student friends? Then the whole bus can be yours. See our {a(ST,"student tours in Morocco")}.'),
h2('private-tour-cost','Morocco Private Tour Cost for 1 to 7 Travellers'),
p(f'These are our starting prices per person for the private {a(MF,"3-day tour from Marrakech to Fes")}. A seat on our {a(SH,"shared 3-day desert tour")} starts at €305.'),
table(' wk-table',['Travellers','Private, each','Next to a shared seat'],[
['1','€610','€305 more'],
['2','€340','€35 more'],
['3 to 4','€280','€25 less'],
['5 to 6','€245','€60 less'],
['7 or more','€220','€85 less']]),
mp('Both tours have one hotel night in the Dades Valley and one night in a desert camp. Breakfasts, dinners and the camel ride are in both prices.','One thing differs: the shared tour drives back to Marrakech, and this private one ends in Fes.'),
p(f'Do you need to come back to Marrakech? The private {a(PR,"3-day Marrakech to Merzouga tour")} also starts at €340 each for two.'),
p(f'Why does the price fall? The car, the fuel and the driver cost nearly the same for two people or for four. It works on longer trips too. Our {a(FM5,"5-day tour from Fes to Marrakech")} is €630 each for two, and €540 each for three or four.'),
h2('shared-tour','What a Shared Desert Tour Is Like'),
p('You buy one seat in a minibus. The driver collects everyone early in the morning, then follows a set route with set stops. If you want ten more minutes at a viewpoint, the group decides.'),
p('The evening is the best part. You ride camels together, eat together and sit around the same fire. If you came alone, you will not feel alone for long.'),
p('The last day is the hard one: 9 to 10 hours from Merzouga back to Marrakech. Bring a neck pillow, and do not book a flight for that night.'),
fig('sahara-sunset-camp-friends-card.webp','Three friends watching the sunset above a desert camp in the Merzouga dunes'),
h3('Why Some Shared Tours Cost €95'),
p('You will find cheaper seats than ours. In December 2026 we saw shared 3-day tours to Merzouga from about €95 to €215. They can suit a tight budget, if you know what you are buying.'),
p('Three things are often different, so ask about them:'),
UL('<strong>The bus:</strong> many carry up to 17 people. We tell you the group size before you pay the deposit.',
'<strong>The camp:</strong> the bathroom is often shared at the lowest price.',
'<strong>The shops:</strong> some tours stop at carpet or scarf shops. We plan no commission stops.'),
p(f'Our {a(DT,"guide to choosing a desert tour")} has the full list of questions to send to any agency.'),
h2('private-tour','What You Get on a Private Tour'),
p('The car and the driver-guide are only for your group. In practice, this is what changes:'),
UL('<strong>The start:</strong> you agree on the time with us, and nobody else has to be collected.',
'<strong>The stops:</strong> you can stay longer in the Todra Gorge, or shorten lunch and reach the dunes earlier.',
'<strong>The seat:</strong> the front one is yours. It helps on the bends of the Tizi n’Tichka pass if you get car-sick.',
'<strong>The end:</strong> you can finish in Fes instead of driving the same distance back.',
'<strong>The rooms:</strong> you choose the level of the hotel and the camp.'),
mp('A private car does not make the road shorter. Merzouga is still about 560 km from Marrakech.',f'If long days worry you, add a day before you pay for a better hotel. The {a(P4,"4-day Marrakech to Merzouga tour")} starts at €485 each for two.'),
h2('driver-or-guide','Driver-Guide or Licensed City Guide'),
p('These are two different jobs, and many offers mix them up.'),
UL('<strong>A driver</strong> takes you from place to place. Our shared tour has a driver who speaks English.',
'<strong>A driver-guide</strong> also looks after your stops and timing, and tells you about the places on the way. You have one on our private tours.',
'<strong>A city guide</strong> walks with you in the old town and explains the monuments.'),
p(f'In Morocco, guiding visitors for money needs a state permit, under {ext(LAW,"law 05-12 (in Arabic)")}. So if someone in the street offers to guide you, ask to see the official badge.'),
p(f'We suggest a city guide for your first day in Fes, where the lanes are hard to follow. Our {a(FG,"guided tour of the Fes medina")} starts at €45 each for two, or €70 if you are alone.'),
h2('solo-travellers','Morocco Tours for Solo Travellers'),
p('Take the shared tour for the desert. It is the longest and most expensive road of the trip, so this is where a single seat saves you the most.'),
p('You do not have to share a room or a tent with a stranger. Tell us when you book, and we add your own room and tent for an extra cost.'),
p('Go private if you want quiet, if you take a lot of photos, or if your dates cannot move. You then pay for the whole car, so put the money where it matters: two or three days in the desert, and trains between the big cities.'),
h2('mix-both','Three Ways to Mix Private and Shared'),
p('You do not need one answer for the whole trip.'),
UL(f'<strong>Shared desert, free cities.</strong> Stay in Marrakech on your own, then join the shared tour for three days.',
f'<strong>Private desert, train for the rest.</strong> Take the private tour from Marrakech to Fes, then continue by train to Rabat or Casablanca.',
f'<strong>Bus to the dunes, private camel ride.</strong> The Supratours bus from Marrakech to Merzouga costs about 250 to 280 MAD (€23 to €25) and takes about 12 hours. Our private {a(CT,"overnight camel trek")} starts at €70 per person.'),
p('The bus is the cheapest of the three. But it does not wait at Aït Ben Haddou or in the gorges. Choose it if you have already seen that road, or if the dunes are all you want.'),
fig('ait-ben-haddou-ksar-palms-card.webp','The clay houses of Aït Ben Haddou behind palm trees, a stop on both the shared and the private tour'),
]
FAQ=[
('Is a private tour in Morocco worth it for two people?','For most couples, yes. Together you pay about €70 more than for two shared seats, over three days. Choose shared if you enjoy new company more than choosing your own stops.'),
('Is a small group tour booked from home better than a local private tour?','It suits you if you want a tour leader and a ready-made group. In December 2026, 8-day trips from large companies started at about $650 to $1,200, often on fixed dates. With a local agency, you choose the dates and the route.'),
('What happens if not enough people book my shared tour?','We tell you in good time. You can take another date, change to the private tour at its own price, or get your deposit back.'),
('Do you run shared tours to other places in Morocco?','No. Our only shared tour is the 3-day trip from Marrakech to Merzouga. Our other tours are private, for your group only.'),
('Is it safe to travel alone with a private driver?','Book with a company, not with someone you meet in the street. Ask for the driver’s name and the car’s number plate, and send them to your family. On our tours you can reach our team on WhatsApp day and night. If you prefer other people around you, take the shared tour.'),
]
b=open(D+'best-time-morocco-build.py',encoding='utf8').read()
def r(o,n):
    global b
    assert b.count(o)==1,(b.count(o),o[:70]); b=b.replace(o,n)
r("'FAQ: When to Visit Morocco','best-time-faq'","'FAQ: Private and Group Tours in Morocco','private-group-faq'")
i=b.index("asd=asd.replace(uls[0]"); j=b.index("print('aside titles")
b=b[:i]+"""asd=asd.replace(uls[0],rel(uls[0],[(SH,'3-Day Shared Desert Tour from Marrakech'),(PR,'Private 3-Day Marrakech to Merzouga Tour'),(MF,'3-Day Marrakech to Fes Desert Tour'),('tours/index.html','All Private Morocco Tours')]))
asd=asd.replace(uls[1],rel(uls[1],[(DT,'How to Choose a Morocco Desert Tour'),(BU,'Is Morocco Expensive? What a Trip Really Costs'),(D34,'3 or 4 Days from Marrakech to Merzouga')]))
"""+b[j:]
r("'Ask About Your Month'","'Ask for Your Group Price'")
r(r'erg-chebbi-double-rainbow\.jpg"[^>]*>',r'palm-grove-camel-ride\.jpg"[^>]*>')
r('Best time to visit Morocco: a Berber village above green slopes near Tafraoute under a blue sky','Private vs group tour in Morocco: red rocks and clay houses in the Dades Valley, a stop on both tours')
r('mosque-sunset-1600.webp" alt="Minaret above the medina rooftops at sunset"',BAN+'" alt="White tents of a desert camp among the Merzouga dunes"')
r('31 May 2026 ·','11 April 2026 ·'); r('Plan Your Trip Around Your Month','Get Your Price, Private or Shared')
r('Tell us when you can travel. We will answer with the regions that suit that week, a route and a price.','Tell us your dates and how many you are. We send you both prices when both tours fit.')
r('best time to visit morocco, morocco weather by month, best month to visit morocco, visiting morocco during ramadan','private vs group tour morocco, morocco private tour cost, morocco small group tour, morocco group tours for solo travellers')
r("datePublished='2026-05-31'","datePublished='2026-04-11'")
r('"text":x}','"text":re.sub("<[^>]+>","",x)}')
k=b.index("OLD='The Best"); l=b.index('for f,t in out.items()')
b=b[:k]+'''bc0=open('blog.html',encoding='utf8').read(); q0=bc0.index('blog/private-vs-group'); dsc=re.search(r'<p class="htour__desc">(.*?)</p>',bc0[q0:]).group(1)
edit('blog.html',[(f'<img src="/assets/images/palm-grove-camel-ride.jpg" alt="{OLD}" width="1200" height="800"',f'<img src="/assets/images/{HERO}" alt="Red rocks and clay houses in the Dades Valley" width="{hw}" height="{hh}"'),(f'<h3 class="htour__title">{OLD}</h3>',f'<h3 class="htour__title">{H1}</h3>'),(dsc,'Our prices per person for 1 to 7 travellers, what a shared desert tour is like, and when a private car costs less.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-26')])
for f in glob.glob('*.html')+glob.glob('blog/*.html')+glob.glob('tours/*.html')+glob.glob('destinations/*.html'):
    f=f.replace('\\\\','/')
    if f==F: continue
    t=out.get(f) or open(f,encoding='utf8',newline='').read()
    n=t.replace(OLD,H1).replace('Private Tour vs Group Tour in Morocco','Private vs Group Tour in Morocco')
    if n!=t: out[f]=n
'''+b[l:]
exec(b)
