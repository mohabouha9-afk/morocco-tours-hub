# One-off build of blog/morocco-5-day-itinerary.html (2026-12-26). Do not re-run on the finished page.
import re,json,os,glob
from PIL import Image
I='assets/images/'
D='.claude/tools/tour-build/'
src=open(D+'route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])
ten=open(D+'ten-days-morocco-copy.py',encoding='utf8').read()
exec(ten[ten.index('UL=lambda'):ten.index('B=[')])
F='blog/morocco-5-day-itinerary.html'; U='https://moroccotourshub.com/'; url=U+F; HERO='jemaa-el-fna-koutoubia-sunset.webp'; BAN='desert-camp-dunes.webp'
H1='5-Day Morocco Itinerary: Five Routes That Include Your Flights'
TITLE='5-Day Morocco Itinerary: 5 Routes with the Real Hours'
DESC='Five 5-day Morocco itinerary options that include your flight days, with hours on the road, nights, prices, and which one lets you sleep in the Sahara.'
M4='tours/4-day-marrakech-to-merzouga-desert-tour.html';ML='tours/3-days-desert-tour-marrakech-to-merzouga.html';MF='tours/3-day-marrakech-to-fes-desert-tour.html';ER='tours/5-day-errachidia-to-marrakech-desert-tour.html'
ES='tours/3-day-marrakech-essaouira-tour.html';NO='tours/5-day-tangier-chefchaouen-fes-tour.html';MF5='tours/5-day-marrakech-to-fes-sahara-desert-tour.html';FM5='tours/5-day-fes-to-marrakech-desert-tour.html'
TM7='tours/7-day-morocco-tour-tangier-to-marrakech.html';ZA='tours/2-day-marrakech-to-zagora-desert-tour.html';AG='tours/marrakech-agafay-desert-day-trip.html';AC='tours/agafay-desert-camp-overnight.html'
AT='tours/marrakech-atlas-mountains-day-trip.html'
B7='blog/ultimate-7-day-morocco-itinerary.html';B34='blog/3-days-vs-4-days-marrakech-to-merzouga.html'
B=[
mp('Most 5-day trips to Morocco have three full days, because the first and the last go to flights.','So a good 5-day Morocco itinerary keeps to one region: the Sahara, the Atlantic coast or the north.'),
p('We are a local agency, and we drive all of these roads. Here are five routes that fit between two flights, with the hours in the car and what each one costs.'),
h2('enough','Is 5 Days Enough for Morocco?'),
p('Yes, for one region and one or two cities. You can sleep in the dunes of Merzouga, or see Tangier, Chefchaouen and Fes. You cannot do both well.'),
p(f'The trip we advise against is Tangier, Fes, the Sahara and Marrakech in five days. It works on paper, but it takes about 25 hours of driving. Our {a(TM7,"7-day tour from Tangier to Marrakech")} covers the same line with more time in each place.'),
h2('routes','Five 5-Day Morocco Routes Compared'),
p('Day 1 is your arrival and day 5 is your flight home. The hours are driving time, without the stops.'),
table(' wk-table',['Route','Hours driving','Longest day','Where you sleep'],[
['1. Marrakech, Merzouga, Marrakech','20 to 22','9 to 10 h','Marrakech, Dades, desert camp, Marrakech'],
['2. Marrakech, Merzouga, Fes','19 to 22','8 to 9 h','Marrakech, Dades, desert camp, Fes'],
['3. Errachidia, Merzouga, Marrakech','About 15.5','5.5 h','Merzouga, desert camp, Todra Gorge, Aït Ben Haddou'],
['4. Marrakech and Essaouira','About 6','3 h','Marrakech 2, Essaouira, Marrakech'],
['5. Tangier, Chefchaouen, Fes','About 8','4.5 h','Tangier, Chefchaouen, Fes 2']]),
UL('<strong>First trip, and you dream of the dunes:</strong> route 2, if you can fly home from Fes. If not, route 1.',
'<strong>The Sahara, but no very long day:</strong> route 3.',
'<strong>Sea air and little driving:</strong> route 4.',
'<strong>Old towns and mountains, or a ferry from Spain:</strong> route 5.'),
h2('sahara','5 Days in Morocco with the Sahara'),
p('Merzouga is 560 km from Marrakech, so the way there takes two days. These three routes all give you a camel ride at sunset, a night in a desert camp and sunrise on the dunes.'),
h3('Route 1: Marrakech to Merzouga and Back'),
UL('<strong>Day 1:</strong> land in Marrakech and sleep in the city.',
'<strong>Day 2:</strong> we pick you up at 08:00. Cross the High Atlas, walk through Aït Ben Haddou and sleep in the Dades Valley.',
'<strong>Day 3:</strong> walk in the Todra Gorge, then reach Merzouga for the camel ride and the camp.',
'<strong>Day 4:</strong> sunrise, then the long road home by Alnif and the Draa Valley. You are in Marrakech between 19:00 and 20:00.',
'<strong>Day 5:</strong> fly home.'),
p(f'Days 2 to 4 are our {a(ML,"3-day Marrakech desert tour")}. Never book a flight for the evening of day 4.'),
p(f'Does your flight on day 5 leave in the evening? Then take the {a(M4,"4-day tour")} on days 2 to 5, from €485. It cuts the way back in two, so no day has more than 6 to 7 hours of driving. Our guide to {a(B34,"3 or 4 days to Merzouga")} compares them.'),
h3('Route 2: Marrakech to Fes through Merzouga'),
p('Days 1 to 3 are the same as route 1. On day 4 you drive north instead of back:'),
UL('<strong>Day 4:</strong> the Ziz Valley, lunch in Midelt, the cedar forest near Azrou, and Fes at about 19:00.',
'<strong>Day 5:</strong> fly home from Fes. With an afternoon flight, you have the morning for the medina.'),
p(f'You see new country every day, and the last drive is about an hour shorter. This is our {a(MF,"3-day tour from Marrakech to Fes")}. Before you book, compare flights into Marrakech and out of Fes with a normal return ticket.'),
h3('Route 3: Fly to Errachidia, Finish in Marrakech'),
p('Few guides mention this one. Errachidia has a small airport, only two hours from the dunes. You start in the desert and see the gorges and kasbahs on the way out.'),
UL('<strong>Day 1:</strong> we meet your flight and drive to a hotel in Merzouga.',
'<strong>Day 2:</strong> nomads, Gnawa music and the desert by 4×4. Then the camel ride and the camp.',
'<strong>Day 3:</strong> Rissani market, Tinghir, and the Todra Gorge when the day visitors leave.',
'<strong>Day 4:</strong> the bends of the Dades Gorge, the Skoura palm grove, and sunset at Aït Ben Haddou.',
'<strong>Day 5:</strong> over the Atlas to Marrakech by early afternoon, then an evening flight.'),
p(f'This is our {a(ER,"5-day tour from Errachidia to Marrakech")}. {ext("https://www.royalairmaroc.com/","Royal Air Maroc")} flies to Errachidia from Casablanca. There is not always a flight every day, and it can land late at night. Check it first, then book your flight to Morocco around it.'),
fig('todra-gorge-bridge-card.webp','Road and small bridge between the red rock walls of the Todra Gorge'),
note('In winter, keep the Atlas pass away from your flight','Snow can close the Tizi n’Tichka pass between December and February. Route 2 crosses it only on day 2, so it is the safer choice. Route 3 and the 4-day tour cross it on the last day. In those months, add a night in Marrakech before you fly.'),
h2('no-desert','5 Days in Morocco without the Desert'),
p('Leave out the dunes and your trip changes. You drive less in five days than desert travellers drive in one or two.'),
h3('Route 4: Marrakech and Essaouira'),
UL('<strong>Day 1:</strong> land in Marrakech. Dinner on Jemaa el-Fna, if you arrive in time.',
'<strong>Day 2:</strong> the Saadian Tombs, the Bahia Palace and the souks with a local guide.',
'<strong>Day 3:</strong> three easy hours to Essaouira. Walk by the port and on the sea walls, and sleep in the town.',
'<strong>Day 4:</strong> the port in the early morning, then back in Marrakech by mid-afternoon.',
'<strong>Day 5:</strong> fly home.'),
p(f'Days 2 to 4 are our {a(ES,"3-day Marrakech and Essaouira tour")}. Is your flight on day 5 in the evening? Then add a half day in the city. If you like mountains more than the sea, stay in Marrakech and take our {a(AT,"Atlas Mountains day trip")} on day 3.'),
fig('essaouira-skala-port-card.webp','Blue fishing boats below the stone tower of the Skala du Port in Essaouira'),
h3('Route 5: Tangier, Chefchaouen and Fes'),
UL('<strong>Day 1:</strong> we meet your ferry, train or flight. See the Kasbah, Cap Spartel and the Caves of Hercules.',
'<strong>Day 2:</strong> into the Rif Mountains to Chefchaouen, with the afternoon in the blue lanes.',
'<strong>Day 3:</strong> Roman Volubilis and Meknes, then Fes in the afternoon.',
'<strong>Day 4:</strong> a full day in the Fes medina with a local guide.',
'<strong>Day 5:</strong> a free morning, then your flight or train.'),
p(f'This is our {a(NO,"5-day tour from Tangier to Fes")}. It has the slowest start and the slowest end of the five, because both days follow your ticket.'),
h2('which-desert','Merzouga, Zagora or Agafay on a Short Trip'),
p('All three are sold in Marrakech as “the desert”, but they are very different places. Only Merzouga has the high dunes you see in photos.'),
table(' wk-table',['Desert','From Marrakech','Time you need','What you see','Price from'],[
['Merzouga','560 km, over two days','3 days','High orange dunes of Erg Chebbi','€340'],
['Zagora','360 km, about 7 h','2 days','Stone plains and low dunes',a(ZA,'€235')],
['Agafay','40 minutes','Half a day or one night','Pale stony hills, no big dunes',f'{a(AG,"€65")} for the day, {a(AC,"€115")} with a night']]),
p('With one free day, take Agafay for the sunset and the open space. With three, go to Merzouga. We suggest Zagora only if you enjoy the road itself, because you drive about 14 hours in two days.'),
h2('full-days','If You Have Five Full Days'),
p('Some travellers land the evening before and fly the day after. That is really a week off work, or six nights. Then you can take one of our longer desert tours:'),
UL(f'<strong>{a(MF5,"Marrakech to Fes in 5 days")}.</strong> You get a whole day around Merzouga and a guided day in Fes. The longest drive is 8 to 9 hours, on day 4.',
f'<strong>{a(FM5,"Fes to Marrakech in 5 days")}.</strong> The long drive comes first. After it, no day has more than about five hours in the car.'),
p(f'Can you add two more days? See {a(B7,"our one-week routes")} before you decide.'),
h2('cost','What 5 Days in Morocco Cost'),
p('Prices are per person and include a private car with a driver-guide. Your final price depends on your dates, your hotels and the size of your group.'),
table(' wk-table',['Route','Tour from','Lunches','Tickets','Total from about'],[
['1 and 2. Merzouga from Marrakech','€340','€30 to €45','Free sites','€370 to €385, plus 2 hotel nights'],
['3. Errachidia to Marrakech','€630','€50 to €75','About €4','€685 to €710'],
['4. Marrakech and Essaouira','€340','€30 to €45','310 MAD, about €30','€400 to €415, plus 2 hotel nights'],
['5. Tangier to Fes','€630','€50 to €75','320 MAD, about €30','€710 to €735']]),
p('On routes 1, 2 and 4, the tour covers days 2 to 4. You pay your first and last hotel night yourself, or we can add them to your plan.'),
p('Dinners make a difference too. Routes 1 and 2 include two, and route 3 includes four. Routes 4 and 5 include breakfast only. Flights, travel insurance and tips are extra on every route.'),
]
FAQ=[
('Is Marrakech or Fes better for 5 days?','Marrakech is easier if you stay in one place. The desert road, the Atlas Mountains and the coast all start there. Fes is better if old streets and craft workshops matter most to you. It also goes well with Chefchaouen. Route 2 ends in one and starts in the other.'),
('How much cash do I need for 5 days in Morocco?','For five lunches and the tickets, plan about 550 to 1,100 MAD per person. Add your dinners, drinks and shopping. Take money out in the city, because few places on the desert road accept cards.'),
('Can I do 5 days in Morocco by train?','Yes, if you stay with the cities. Marrakech to Fes takes about seven hours, with Casablanca and Rabat on the same line. Check times on the <a href="https://www.oncf.ma/en/" target="_blank" rel="noopener">ONCF website</a>. No train goes to Merzouga, Essaouira or Chefchaouen.'),
('Is a 5-day trip a good idea in December or January?','Yes. Days are often sunny in Marrakech and the south, but short: the sun sets at about 17:30. Desert nights drop to about 3 to 5 °C, so bring warm clothes. If you do not like the cold, choose Marrakech and Essaouira.'),
('What should I pack for 5 days in Morocco?','A cabin bag is enough. Bring layers, comfortable shoes, a scarf for sun and sand, and something that covers your shoulders and knees. For the camp, pack a small bag for one night. The rest stays in the car.'),
]
exec(open(D+'five-days-morocco-build.py',encoding='utf8').read())
