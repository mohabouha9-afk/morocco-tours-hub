# One-off build of blog/morocco-travel-budget.html (2026-12-26). Run from the site root. Do not re-run on the finished page.
import re,json,os,glob
from PIL import Image
I='assets/images/'
D='.claude/tools/tour-build/'
src=open(D+'route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])
UL=lambda *x:'<ul class="article__ul">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
F='blog/morocco-travel-budget.html'; U='https://moroccotourshub.com/'; url=U+F
HERO='fes-copper-pots-souk-hero.webp' # crop of grand-fes-coppersmith.jpg; long phone paragraphs split by hand after the build; BAN='ait-ben-haddou-terrace-tea.webp'
if not os.path.exists(I+BAN): Image.open(I+'ait-ben-haddou-terrace-tea.jpg').convert('RGB').save(I+BAN,quality=72,method=6)
OLD='Is Morocco Expensive? A Complete Morocco Travel Budget'
H1='Is Morocco Expensive? What a Trip Really Costs'
TITLE='Is Morocco Expensive? Real Trip Costs and Daily Budget'
DESC='Is Morocco expensive? Plan about €27 to €58 a day for a simple trip, or €58 to €118 with more comfort. See real prices for riads, food, trains and tours.'
T7='tours/7-days-morocco-tour.html';FG='tours/fes-medina-guided-tour.html';AP='tours/marrakech-airport-transfer.html'
TIP='blog/tipping-in-morocco.html';B7='blog/ultimate-7-day-morocco-itinerary.html';FT='blog/best-morocco-itinerary-first-time-visitors.html'
BT='blog/best-time-to-visit-morocco.html';RT='blog/marrakech-to-merzouga-route-guide.html';DT='blog/morocco-desert-tours-complete-guide.html'
B=[
mp('No, Morocco is not expensive for most visitors from Europe or North America. Plan about €27 to €58 per person a day for a simple trip.','With a good riad and nicer dinners, plan €58 to €118.'),
p('We plan private trips here, and every tour page we write lists what you still pay on the road. This guide does the same for the whole country. The prices are in dirhams (MAD), as you will see them on the spot. In December 2026, €1 is about 11 MAD.'),
h2('daily-budget','Morocco Daily Budget in Three Levels'),
p('These amounts are per person, with two people sharing a room. They include the room, lunch, dinner, drinks, short taxi rides and one sight. Breakfast is usually part of the room price.'),
table(' wk-table',['Style','What you get','Per day'],[
['Simple','Small riad, local food','300 to 640 MAD<br>€27 to €58'],
['Comfortable','Good riad, a nice dinner','640 to 1,300 MAD<br>€58 to €118'],
['High-end','Luxury riad, fine dining, a shared guide','1,630 to 3,850 MAD<br>€148 to €350']]),
p('Trains, tours and flights come on top. Do you travel alone? You pay the whole room, so add 125 to 250 MAD a day at the simple level and 300 to 600 at the comfortable one.'),
p(f'Real trips land in the same range. On {ext("https://travel-spend.com/travel-costs/morocco/","TravelSpend")}, an app where travellers note their costs, the middle value for Morocco is about $95 a day with the room.'),
h2('riad-prices','Riad and Hotel Prices in Marrakech and Fes'),
p('In Marrakech, these are normal prices for a double room, per night:'),
UL('<strong>Simple riad:</strong> 250 to 500 MAD (€23 to €45)','<strong>Good riad:</strong> 600 to 1,200 MAD (€54 to €109)','<strong>Luxury riad:</strong> from 1,500 MAD (€136), and 4,000 or more at the top'),
p(f'Fes is often a little cheaper for the same comfort. In both cities, prices go up in March, April, October, November and at Christmas. Our guide to the {a(BT,"best time to visit Morocco")} shows which quieter months still have good weather.'),
h2('food-prices','Food and Drink Prices, Alcohol Included'),
p('Food is where Morocco feels cheap. You can have two local meals a day for less than €20.'),
table(' wk-table',['What','MAD','About'],[
['Tagine, local place','40 to 100','€4 to €9'],
['Dinner, nice restaurant','150 to 300','€14 to €27'],
['Mint tea or coffee','10 to 20','€1 to €2'],
['Water, 1.5 litres','5 to 10','under €1'],
['Beer in a bar','50 to 90','€5 to €8'],
['Bottle of wine, restaurant','150 to 400','€14 to €36']]),
fig('cooking-tagine-lid-card.webp','Lifting the lid of a tagine, a dish that costs 40 to 100 MAD in a local place'),
p('Alcohol is the exception. Two beers can cost more than your tagine, and many local restaurants do not serve any. If wine with dinner matters to you, choose the restaurant for it and add it to your budget.'),
h2('transport-prices','Train, Bus and Taxi Prices'),
p('Trains join the big cities and give the best value. These are one-way fares per person, in second class for the trains:'),
table(' wk-table',['Route','By','MAD'],[
['Marrakech to Casablanca','Train','90 to 150'],
['Marrakech to Fes','Train','200 to 320'],
['Tangier to Casablanca','Fast train','150 to 300'],
['Marrakech to Merzouga','Supratours bus','250 to 280']]),
p('Book the trains early if you can. The first tickets on some routes sell for less than 100 MAD.'),
p(f'There is no train to the Sahara. The bus works, but it drives past the places you came to see. Our {a(RT,"Marrakech to Merzouga route guide")} shows what is on the way.'),
h2('entrance-fees','Entrance Fees in Marrakech and Beyond'),
p('Tickets add up in the cities, not in the desert. These are adult prices for foreign visitors in 2026:'),
table(' wk-table',['Sight','City','MAD'],[
['Majorelle Garden','Marrakech','170'],
['Hassan II Mosque, guided','Casablanca','140'],
['Bahia Palace','Marrakech','100'],
['Saadian Tombs','Marrakech','100'],
['Volubilis','near Meknes','100'],
['Ben Youssef Madrasa','Marrakech','50'],
['Bou Inania Madrasa','Fes','about 20']]),
p('On our 7-day tour from Marrakech to Fes, the tickets come to only 70 to 80 MAD for the whole week. The gorges, the villages and the dunes are free. Four sights in and near the cities can cost 440 MAD: Volubilis, the Hassan II Mosque, the Bahia Palace and the Saadian Tombs.'),
p(f'Majorelle sells its tickets {ext("https://tickets.jardinmajorelle.com/visite","online only")}, for a fixed time. Book before you fly.'),
h2('small-costs','Small Costs That Surprise Visitors'),
p('None of these is big. Together they come to about €25 to €40 for a week, so plan for them:'),
UL('<strong>Tourist tax:</strong> about 26 MAD per person per night in a Marrakech riad, often paid in cash when you leave.',
'<strong>Cash machine fee:</strong> about 35 MAD each time. Take out a larger amount, less often.',
'<strong>Card fee:</strong> some riads add 3 to 5%. Ask before you pay.',
'<strong>Local SIM or eSIM:</strong> 100 to 200 MAD for a normal trip.',
'<strong>Public toilets:</strong> 2 to 5 MAD. Keep coins in your pocket.'),
p(f'Tips are the other extra. They have their own customs, so we explain them in our guide to {a(TIP,"tipping in Morocco")}.'),
h2('fair-prices','Fair Prices for Taxis and Henna'),
p('Most sellers and drivers are fair. The problem is nearly always the same: nobody said the price first. So ask before you sit down, get in or take the photo.'),
UL(f'<strong>City taxi in Marrakech:</strong> most short rides cost 10 to 35 MAD on the meter, and about half more at night. Say “compteur, s’il vous plaît”. If the driver refuses, take the next taxi.',
f'<strong>Airport taxi:</strong> the price is often bargained. We compare it with a fixed price on our {a(AP,"Marrakech airport transfer")} page.',
'<strong>Henna:</strong> travel guides give 20 to 50 MAD for a small design, but visitors are sometimes asked for 200 or more afterwards. Agree on the design and the price before the first line.',
'<strong>Photos with animals:</strong> we know no fair price, and we suggest you walk on. The monkeys and snakes do not have a good life there.',
'<strong>Souk shopping:</strong> there is no secret percentage. Look at the same thing in three shops, decide what it is worth to you, and stay friendly if you leave.'),
h2('one-week-cost','Morocco Trip Cost for 1 Week: Two Examples'),
p('Both examples are for 7 days and 6 nights, per person, with two people travelling. Flights are extra.'),
h3('Marrakech and Fes on Your Own, by Train'),
table(' wk-table',['Cost','Detail','Per person'],[
['Good riads','6 nights, shared room','1,800 to 3,600 MAD'],
['Food, taxis, sights','7 days, comfortable level','2,380 to 4,900 MAD'],
['Train','Marrakech to Fes','200 to 320 MAD'],
['<strong>Total</strong>','','<strong>4,380 to 8,820 MAD<br>€400 to €800</strong>']]),
p('This is a good week if you love cities and want to keep it simple. It does not include the desert.'),
h3('Marrakech to Fes by the Sahara, on a Private Tour'),
table(' wk-table',['Cost','Detail','Per person'],[
['Private tour','From','€920'],
['Lunches','7, where you choose','€70 to €105'],
['Tickets','Three sights','about €7'],
['<strong>Total</strong>','','<strong>€1,000 to €1,050</strong>']]),
mp(f'Our {a(T7,"7-day tour from Marrakech to Fes")} includes the car and driver-guide, 6 nights, 6 breakfasts and 5 dinners. The camel ride, a 4×4 day and the guide in Fes are in the price too.','Your drinks and one dinner are extra.'),
p(f'Group size changes a private price more than people expect, because the car and the guide are shared. Our {a(FG,"guided tour of the Fes medina")} is a clear example. It starts from €45 each for two people, and from €70 if you come alone.'),
h2('cash','How Much Cash to Bring to Morocco'),
p('Bring little and take dirhams from a cash machine when you arrive. Most machines give up to 2,000 MAD at a time, which covers several days of food, taxis and tickets for one person.'),
mp('Going to the desert? Take your cash out in the city, or in Rissani or Erfoud at the latest. Do not count on a machine in Merzouga.','For lunches and tickets on our 7-day tour, 1,250 MAD per person is enough. Add a little for drinks, tips and shopping.'),
fig('rissani-market-street-card.webp','Market street in Rissani, one of the last towns with cash machines before Merzouga'),
h2('save-money','Where to Save, and Where Not To'),
p('Save on the things that stay good when they are cheap:'),
UL('<strong>Lunch:</strong> eat where local people eat, and keep the nice restaurant for one or two evenings.',
'<strong>City to city:</strong> take the train.',
'<strong>Dates:</strong> come in January after the New Year, in February, or between late November and mid-December.'),
mp('Be careful with the cheapest desert tour. In public reviews, many guests are happy, but the complaints repeat: long days in a minibus, uneven hotels, no hot water and stops made for shopping.','A low price can still be right for you. Ask these questions first:'),
UL('How many hours do we drive each day?','What are the names of the hotels and the camp?','Is the bathroom in the camp private, and is there hot water?','Which meals are included?','How many people are in the vehicle?'),
p(f'If the answers are clear, you know what you are buying. Our {a(DT,"guide to Morocco desert tours")} explains what a normal price covers.'),
]
FAQ=[
('Is Morocco expensive for Americans?','No. One US dollar is about 10 MAD in December 2026. A comfortable day costs about $62 to $126 per person, with a shared room. For British travellers it is about £49 to £99.'),
('Is 1,000 MAD a day enough in Morocco?','For one person, yes. It is about €91 and pays for half of a good riad room, meals, taxis and a sight. For a couple, 1,000 MAD in total means simple riads and local food.'),
('Can you pay by card in Morocco?','Often in riads, larger restaurants and modern shops. Taxis, souks and small cafés want cash, and card machines are rare on the desert road. Keep small notes, because change can be hard to find.'),
('Which month is the cheapest for a trip to Morocco?','Usually January, once the New Year guests have left. Rooms cost less than in spring and flights from the UK are often at their lowest. Nights are cold, so ask if your riad has heating.'),
('Can you take Moroccan dirhams home?',f'Only up to 2,000 MAD in banknotes, says the {ext("https://www.oc.gov.ma/fr/faq/peut-exporter-des-dirhams","Moroccan exchange office")}. The same limit applies when you arrive. Dirhams are hard to change abroad, so spend them before you fly.'),
]
b=open(D+'best-time-morocco-build.py',encoding='utf8').read()
def r(o,n):
    global b
    assert b.count(o)==1,(b.count(o),o[:70]); b=b.replace(o,n)
r("'FAQ: When to Visit Morocco','best-time-faq'","'FAQ: Money and Prices in Morocco','budget-faq'")
i=b.index("asd=asd.replace(uls[0]"); j=b.index("print('aside titles")
b=b[:i]+"""asd=asd.replace(uls[0],rel(uls[0],[(T7,'7-Day Marrakech to Fes Tour'),('tours/3-day-marrakech-to-fes-desert-tour.html','3-Day Marrakech to Fes Desert Tour'),(FG,'Guided Tour of the Fes Medina'),('tours/index.html','All Private Morocco Tours')]))
asd=asd.replace(uls[1],rel(uls[1],[(TIP,'How Much Should You Tip in Morocco?'),(B7,'One Week in Morocco: Which Itinerary to Choose'),(FT,'Morocco Itinerary for First-Time Visitors'),('blog/private-vs-group-tour-morocco.html','Private Tour vs Group Tour in Morocco')]))
"""+b[j:]
r("'Ask About Your Month'","'Ask for a Clear Price'")
r(r'erg-chebbi-double-rainbow\.jpg"[^>]*>',r'berber-silver-jewellery\.jpg"[^>]*>')
r('Best time to visit Morocco: a Berber village above green slopes near Tafraoute under a blue sky','Is Morocco expensive? Copper pots for sale outside a coppersmith workshop in the Fes medina')
r('mosque-sunset-1600.webp" alt="Minaret above the medina rooftops at sunset"',BAN+'" alt="Mint tea on a terrace facing Ait Ben Haddou"')
r('31 May 2026 ·','22 March 2026 ·'); r('Plan Your Trip Around Your Month','Get One Clear Price for Your Trip')
r('Tell us when you can travel. We will answer with the regions that suit that week, a route and a price.','Send us your dates and the number of travellers. We answer with a route, one price, and a list of what you still pay on the way.')
r('best time to visit morocco, morocco weather by month, best month to visit morocco, visiting morocco during ramadan','is morocco expensive, morocco travel budget, morocco trip cost, morocco daily budget')
r("datePublished='2026-05-31'","datePublished='2026-03-22'")
r('"text":x}','"text":re.sub("<[^>]+>","",x)}')
k=b.index("OLD='The Best"); l=b.index('for f,t in out.items()')
b=b[:k]+'''edit('blog.html',[(f'<img src="/assets/images/berber-silver-jewellery.jpg" alt="{OLD}" width="1200" height="800"',f'<img src="/assets/images/{HERO}" alt="Copper pots outside a workshop in the Fes medina" width="{hw}" height="{hh}"'),(f'<h3 class="htour__title">{OLD}</h3>',f'<h3 class="htour__title">{H1}</h3>'),('How much does a trip to Morocco cost? A guide to Morocco travel budgets — what drives the price, daily costs by travel style, and how to save money.','Real prices for riads, food, trains and tickets, a daily budget in three levels, and what one week costs.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-26')])
for f in glob.glob('blog/*.html'):
    f=f.replace('\\\\','/')
    if f==F: continue
    t=open(f,encoding='utf8',newline='').read()
    if OLD in t: out[f]=t.replace(OLD,H1)
'''+b[l:]
exec(b)
