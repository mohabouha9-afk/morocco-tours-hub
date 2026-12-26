# One-off build of blog/best-morocco-itinerary-first-time-visitors.html (2026-12-26). Do not re-run on the finished page.
import re,json,os,glob
from PIL import Image
I='assets/images/'
D='.claude/tools/tour-build/'
src=open(D+'route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])
UL=lambda *x:'<ul class="article__ul">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
note=None
five=open(D+'ten-days-morocco-copy.py',encoding='utf8').read(); exec(five[five.index('UL=lambda'):five.index('B=[')])
F='blog/best-morocco-itinerary-first-time-visitors.html'; U='https://moroccotourshub.com/'; url=U+F
HERO='marrakech-souk-sunny-alley.jpg'; BAN='dune-ridge-solo.jpg'
H1='Morocco Itinerary for First-Time Visitors: The 9-Day Route We Recommend'
TITLE='Best Morocco Itinerary for First-Time Visitors: 9 Days'
DESC='The Morocco itinerary we give first-time visitors: 9 days from Marrakech to Fes, with hours on the road, nights, cost, and what to change if you have less.'
T7='tours/7-days-morocco-tour.html';CA9='tours/9-day-morocco-private-tour-from-casablanca.html';TA8='tours/8-day-morocco-tour-from-tangier.html'
TT7='tours/7-day-marrakech-to-tangier-tour.html';FM5='tours/5-day-fes-to-marrakech-desert-tour.html';WALK='tours/marrakech-medina-guided-tour.html';AG='tours/marrakech-agafay-desert-day-trip.html'
B5='blog/morocco-5-day-itinerary.html';B7='blog/ultimate-7-day-morocco-itinerary.html';B10='blog/ultimate-10-day-morocco-itinerary.html';B14='blog/ultimate-14-day-morocco-itinerary.html';BZ='blog/merzouga-or-zagora.html';TIPS='blog/morocco-travel-tips-first-time-visitors.html'
B=[
mp('The best Morocco itinerary for first-time visitors is nine days from Marrakech to Fes, with two nights by the Sahara dunes on the way.','You see the two great old cities, the High Atlas, the kasbahs and the desert, and you never drive the same road twice.'),
p('We are a local agency, and this is the route we would choose for a friend. Below you find each day, the hours in the car and the cost. If you have more or less time, we show you what to change.'),
h2('itinerary','Our 9-Day First-Time Morocco Itinerary'),
p('You spend two nights in Marrakech, then cross the country to Fes with a driver-guide. The hours are driving time, without the stops.'),
table(' wk-table wk-days',['Day','What you do','Drive','Night'],[
['1','Land in Marrakech','None','Marrakech'],
['2','Marrakech on foot','None','Marrakech'],
['3','High Atlas, Aït Ben Haddou','4 h','Aït Ben Haddou'],
['4','Skoura, Dades Gorge','4 h','Dades'],
['5','Todra Gorge, camel ride','6.5 h','Desert camp'],
['6','Merzouga by 4×4','Short trips','Merzouga hotel'],
['7','Ziz Valley','4.5 h','Midelt'],
['8','Cedar forest, Ifrane','4 h','Fes'],
['9','Fes with a local guide','None','Fly home, or stay in Fes']]),
h3('Days 1 and 2: Marrakech'),
p('Keep the first day empty. Find your riad, sleep, and go out for dinner when the air cools. The next morning, see the old city with a guide before you explore alone.'),
p(f'On our {a(WALK,"private walk in the Marrakech medina")}, you see the Koutoubia, the Bahia Palace, the souks and the Ben Youssef Madrasa. The afternoon is yours for a garden, a hammam or a rooftop.'),
h3('Days 3 and 4: The High Atlas and the Kasbahs'),
p('The road climbs to 2,260 m at the Tizi n’Tichka pass, then drops to the dry south. You sleep next to Aït Ben Haddou, so you can see it at sunset and again before the day visitors come.'),
p('On day 4, you walk in the palm grove of Skoura and visit Kasbah Amridil. In the afternoon, you climb the bends of the Dades Gorge.'),
h3('Days 5 and 6: The Sahara at Merzouga'),
p('Day 5 is the only long one. A walk in the Todra Gorge breaks it in the morning. By late afternoon, you are on a camel in the dunes of Erg Chebbi, and you sleep in a desert camp.'),
p('Many travellers leave the next morning. You stay one more day. You drink tea with a nomad family, hear Gnawa music in Khamlia and drive around the dunes by 4×4. That night, you sleep in a hotel with a hot shower.'),
h3('Days 7 to 9: The Middle Atlas and Fes'),
p('Merzouga is 470 km from Fes. We cut the drive in two with a night in Midelt, a small town in the mountains. You pass the palms of the Ziz Valley, then the cedar forest near Azrou, where wild macaques live.'),
fig('barbary-macaque-cedar-forest-fig.webp','Barbary macaque sitting on a rock in the cedar forest near Azrou'),
p('You reach Fes in the early afternoon of day 8. On day 9, a local guide leads you through the medina: the madrasas, the metalworkers of Place Seffarine, and the tanneries from a rooftop.'),
p(f'Days 3 to 9 are our {a(T7,"7-day tour from Marrakech to Fes")}. We can book the two Marrakech nights for you too.'),
h2('why','Why This Route Works for a First Trip'),
UL('<strong>One direction.</strong> You land in one city and fly home from another, so no day is lost on the way back.',
'<strong>Only one long drive.</strong> Four of the five road days take 4 to 4.5 hours. The longest takes about 6.5.',
'<strong>The desert gets two nights.</strong> You have time for the people around the dunes, and not only the camel ride.',
'<strong>Quiet between the cities.</strong> After Marrakech, you have six days of mountains, valleys and sand before the crowded lanes of Fes.'),
note('Land on a Tuesday or a Saturday','Then day 6 falls on a Sunday or a Thursday, when the big market of Rissani is open near Merzouga. Your day in Fes is a Wednesday or a Sunday. Try not to land on a Thursday. Your Fes day is then a Friday, when many shops in the medina close.'),
h2('days','How Many Days Do You Need in Morocco?'),
p('Plan 7 to 10 days for a first trip, and count only the days between your flights. With less time, choose one region. With more, add the north first, then the Atlantic coast.'),
table(' wk-table',['Your time','What fits well','Read next'],[
['5 days','One region: desert, coast or north',a(B5,'5-day routes')],
['7 days','Days 3 to 9 of this route, if you arrive the night before',a(B7,'One-week routes')],
['9 days','The full route on this page','You are here'],
['10 days','The desert, both cities and Chefchaouen',a(B10,'10-day plans')],
['14 days','All of that, plus the Atlantic coast',a(B14,'Two-week plans')]]),
p('Do you have nine days and one more evening? Give it to Fes. The second night there lets you eat in the medina without a suitcase to pack.'),
h2('start','Marrakech or Fes: Where to Start'),
p('Start in Marrakech if you can. It has more flights, and the drives from there begin gently. Fes is better at the end, because by then the noise and the narrow lanes feel normal.'),
p('Your ticket may decide for you. Search for a “multi-city” flight, into Marrakech and out of Fes. Compare it with a normal return before you book. If you land somewhere else, change the route and not only the first day:'),
table(' wk-table',['You land in','Take','Longest drive','Price from'],[
['Casablanca',a(CA9,'9 days to Marrakech')+', with Chefchaouen','8 h','€1,210'],
['Tangier',a(TA8,'8 days to Marrakech')+', with Chefchaouen','8 h','€1,065'],
['Fes',a(FM5,'5 days to Marrakech')+', plus your own city nights','8 h','€630']]),
p('All three have a longer desert drive than our route, because they go from Fes to Merzouga in one day. You can ask us to add a night in Midelt.'),
h2('later','Places to Leave for a Second Trip'),
p('Morocco is bigger than it looks on a map. These places are worth your time, but each one costs a day or two that a first trip needs elsewhere.'),
UL(f'<strong>Chefchaouen.</strong> The blue town is about four hours north of Fes. Add two days after Fes, or take our {a(TT7,"7-day tour from Marrakech to Tangier")}. It has one desert night and two nights in Chefchaouen.',
'<strong>Essaouira.</strong> The sea is three hours from Marrakech, the opposite way from the desert. Go there first if you can add two days.',
'<strong>Casablanca.</strong> The Hassan II Mosque is the reason to stop. If you do not land there, leave it for next time.',
f'<strong>Agafay.</strong> These stony hills are 40 minutes from Marrakech. You do not need them when you sleep in the real dunes. They help if you have {a(AG,"only one free day")}.'),
h2('mistakes','First-Trip Mistakes to Avoid'),
UL('<strong>A new bed every night.</strong> Two nights in Marrakech and two in the desert give you time to unpack and rest.',
'<strong>Trusting the hours on the map.</strong> A map does not count mountain bends, photo stops or lunch. Allow half a day for a “four-hour” drive.',
f'<strong>Going to the desert and back in a hurry.</strong> Merzouga is 560 km from Marrakech. If you have only two days, read {a(BZ,"Merzouga or Zagora")} before you book.',
'<strong>A flight home too early on day 9.</strong> Book an evening flight, or sleep in Fes and leave the next day. In December, January and February, take the extra night. Snow can close the road near Azrou for a while.',
'<strong>Plans for the first evening.</strong> Flights land late and queues are slow. Book nothing except your airport pick-up and your bed.'),
fig('grand-fes-coppersmith-fig.webp','Coppersmith at work between polished pots in the old medina of Fes'),
p(f'For money, clothes and manners, see our {a(TIPS,"Morocco travel tips for a first visit")}.'),
h2('cost','What This First Trip Costs'),
p('Plan about €1,050 to €1,090 per person for the parts below. Your two hotel nights in Marrakech and your flights are extra. The final price depends on your dates, your hotels and the size of your group.'),
table(' wk-table',['What','Per person'],[
['7-day private tour, days 3 to 9','from €920'],
['Guided walk in Marrakech, day 2','from €40'],
['Tickets in Marrakech: two sights','150 MAD, about €14'],
['Tickets on the tour: three sights','70 to 80 MAD, about €7'],
['Seven lunches, days 3 to 9','€70 to €105']]),
p('The tour price covers the car and driver-guide, 6 nights, 6 breakfasts, 5 dinners, the camel ride, the 4×4 day and the Fes guide. You pay a small deposit to book, and the rest when you arrive.'),
]
FAQ=[
('Do I need a driver for a first trip to Morocco?','For the cities, no. Trains link Marrakech, Casablanca, Rabat and Fes. For the mountains and the desert, a driver makes the trip much easier. There is no train to Merzouga, and the best stops are far from the bus stations.'),
('Is the Sahara worth the long drive on a first visit?','Yes, if you give it three days or more. The road is half of the trip, with passes, gorges and kasbahs on the way. If you do not like long hours in a car, see Marrakech and Essaouira instead.'),
('Is one night in the desert enough?','One night gives you the camel ride, the camp and the sunrise. A second night gives you a full day around Merzouga and a slower morning. On a trip of nine days, we choose two.'),
('Is Marrakech too much for first-time visitors?','The first hour can feel loud, with scooters, sellers and lanes that all look the same. Walk with a guide on your first morning, and say “no, thank you” without stopping. Most people relax by the second day.'),
('Can I follow this itinerary during Ramadan 2027?','Yes. Ramadan is expected from about 8 February to 9 March 2027. Some cafés close during the day, and many sights change their hours. The evenings are lively. Your driver-guide knows where lunch is served.'),
]
exec(open(D+'first-time-morocco-build.py',encoding='utf8').read())
