# One-off build of blog/best-time-to-visit-morocco.html (2026-12-26). Run from the site root. Do not re-run on the finished page.
import re,json,os,glob
from PIL import Image
I='assets/images/'
D='.claude/tools/tour-build/'
src=open(D+'route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])
UL=lambda *x:'<ul class="article__ul">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
F='blog/best-time-to-visit-morocco.html'; U='https://moroccotourshub.com/'; url=U+F
HERO='tafraoute-berber-village-hero.webp'; BAN='mosque-sunset-1600.webp'
H1='Best Time to Visit Morocco, Month by Month'
TITLE='Best Time to Visit Morocco: Weather by Month and Region'
DESC='The best time to visit Morocco is April or October. Compare the weather month by month in the cities, coast, mountains and desert, and pick your route.'
SAH='blog/best-time-to-visit-sahara-desert.html';T7='tours/7-days-morocco-tour.html';CO='tours/7-day-coastal-morocco-tour-from-marrakech.html'
ES='tours/3-day-marrakech-essaouira-tour.html';TK='tours/toubkal-2-day-trek-from-marrakech.html';AT='tours/marrakech-atlas-mountains-day-trip.html'
TA='tours/8-day-morocco-tour-from-tangier.html';RT='blog/marrakech-to-merzouga-route-guide.html'
FT='blog/best-morocco-itinerary-first-time-visitors.html';B7='blog/ultimate-7-day-morocco-itinerary.html';B10='blog/ultimate-10-day-morocco-itinerary.html'
M=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
CITY='20/6 22/7 23/9 26/12 30/15 34/18 39/21 39/22 34/19 30/16 24/10 21/7'.split()
COAST='19/11 20/11 20/13 21/15 22/16 24/18 25/19 26/20 25/19 24/17 22/14 20/12'.split()
ATLAS='12/1 13/2 15/3 18/6 21/10 25/13 30/18 30/18 25/14 22/10 16/6 13/3'.split()
SAND='18/4 20/7 25/11 29/15 33/20 38/24 42/28 41/27 35/22 29/17 23/10 18/5'.split()
sl=lambda x:x.replace('/',' / ')
B=[
mp('The best time to visit Morocco is April or October. The cities, the mountains, the coast and the desert are all pleasant in the same week.','October is a little drier in the north. May and November are close behind.'),
p('Every other month works too, if you choose the right region. We are a local agency, and we plan trips here all year. Below you find each month in numbers, then where we would send you.'),
h2('weather-by-month','Morocco Weather by Month and Region'),
p('These are the average day and night temperatures in °C. For the coast we use Essaouira. For the mountains we use Imlil, a village at 1,740 m below Mount Toubkal. For the desert we use Merzouga.'),
table(' wk-table wk-days',['','Marrakech','Coast','Atlas','Desert'],[[m,sl(CITY[i]),sl(COAST[i]),sl(ATLAS[i]),sl(SAND[i])] for i,m in enumerate(M)]),
f'<p class="dt-acc__note">Day / night averages for 2016 to 2025 from {ext("https://open-meteo.com/en/docs/historical-weather-api","Open-Meteo")} weather data. A single day can be much warmer or colder.</p>',
p('One country, four climates. In July the coast is 14 degrees cooler than Marrakech, and the two are only three hours apart. So choose your month first, then your route:'),
table(' wk-table',['Month','Where we would go','Watch out for'],[
['January','Marrakech, Agadir, the desert','Cold nights, snow on the passes'],
['February','Marrakech, Agadir, the desert','Ramadan from about 8 February in 2027'],
['March','Marrakech, the desert','Rain in Fes and the north'],
['April','<strong>Every region</strong>','Showers in the north, full hotels'],
['May','Fes, Chefchaouen, the Atlas','Hot afternoons in the desert'],
['June','The coast, the Atlas, Chefchaouen','34 °C in Marrakech'],
['July','Essaouira, Agadir','Strong heat inland'],
['August','Essaouira, Agadir','Heat inland, busy beaches'],
['September','The coast, then the cities','Early September is still hot'],
['October','<strong>Every region</strong>','Camps and riads fill early'],
['November','Marrakech, the desert, Agadir','Rain returns to the north'],
['December','Marrakech, Agadir, the desert','Cold nights, busy last week']]),
h2('cities','Best Months for Marrakech and Fes'),
p('Come in April, May, October or November. Marrakech is then between 24 and 30 °C by day, and you can walk the medina all day without hiding from the sun.'),
mp('Fes is greener and wetter than Marrakech. It has about 8 rainy days in April and 6 in October. Marrakech has 5 and 3.','If you visit both cities in spring, take a light raincoat for Fes. A covered souk is also a good place for a wet hour.'),
p(f'Our {a(T7,"7-day tour from Marrakech to Fes")} joins the two cities through the mountains and the dunes. It suits April, October and November best, from €920 per person.'),
h2('coast','Best Months for the Atlantic Coast'),
p('The coast is open all year. In Essaouira the average day goes from 19 °C in January to 26 °C in August. No other region of Morocco changes so little.'),
mp('The wind is the thing to know. In Essaouira it is strongest from April to September. Kitesurfers love it, and sunbathers do not.','For warm days with less wind, come in September or October. For a winter beach walk, Agadir is the better choice, at about 21 °C in January.'),
fig('taghazout-surfers-sunset-fig.webp','Two surfers with their boards on the wet sand of Taghazout at sunset'),
p(f'With one week, take our {a(CO,"7-day coastal tour from Marrakech")}, by Essaouira, Taghazout and Agadir. It starts from €920 per person.'),
h2('mountains','Best Months for the Atlas Mountains'),
p('For walking, choose May, June, September or October. Imlil is then between 21 and 25 °C by day, and the village paths are usually free of snow.'),
mp('April is beautiful, with green terraces and white peaks above them. It is also the month with the most rainy days in Imlil, about 11.','Bring a waterproof jacket and start early.'),
mp(f'For the summit of Toubkal, at 4,167 m, you usually need crampons from November to April. If you have never used them, book our {a(TK,"2-day Toubkal trek")} between June and October.',f'If you want the views without the climb, our {a(AT,"Atlas Mountains day trip")} works in every season.'),
h2('desert','Best Months for the Sahara Desert'),
p('March, April, October and November are the best months for the dunes. Days are about 23 to 29 °C, and a jacket is enough at night. June to August is too hot for most people.'),
p(f'The desert has its own calendar of wind, sunsets and camps. We explain it in our guide to the {a(SAH,"best time to visit the Sahara Desert")}.'),
h2('summer','Morocco in Summer: Where to Go in July and August'),
p('Go to the sea. Marrakech and Fes reach 38 or 39 °C on an average day in July and August, and Merzouga passes 40 °C. Essaouira stays near 25 °C.'),
p('If your holidays are only in summer, this is the plan we would make:'),
UL(f'<strong>Few days:</strong> give Marrakech one day, then sleep by the sea. Our {a(ES,"3-day Marrakech and Essaouira tour")} does this, from €340 per person.',
'<strong>One week:</strong> stay on the coast the whole time, and move south from Essaouira to Agadir.',
'<strong>City days:</strong> visit from 08:00 to 11:00, rest until 17:00, and go out again for dinner. Book a room with air conditioning, and a pool if you can.',
'<strong>The mountains:</strong> Imlil has 30 °C days, but the nights drop to 18 °C. It is an easy escape from Marrakech, 65 km away.'),
p('Moroccan families take their holidays in August too. Book the coast early, above all for weekends.'),
h2('winter','Morocco in Winter: Cold Nights, Snow and Rain'),
p('Winter days are mild and often sunny in the south. Marrakech has about 20 °C in January. The cold comes with the dark: about 6 °C in Marrakech, 4 °C in Merzouga and 1 °C in Imlil.'),
UL('<strong>Cold rooms.</strong> Old riads are built around an open courtyard, to stay cool in summer. Ask how your room is heated before you book.',
f'<strong>Snow on the passes.</strong> It can close the Tizi n’Tichka, between Marrakech and the desert. Keep one free day before your flight home. Our {a(RT,"Marrakech to Merzouga route guide")} explains the road.',
'<strong>Rain in the north.</strong> Chefchaouen has about 9 or 10 rainy days in each winter month, and 13 in March. Keep it for May to October.',
'<strong>Short days.</strong> In mid-December the sun sets at about 17:30 in Marrakech. Start your day by 09:00, and keep the museums for late afternoon.'),
fig('ifrane-house-snow-fig.webp','House with a steep tiled roof and snow in the garden in Ifrane, in the Middle Atlas'),
p('Do you want to see snow? Ifrane and the cedar forest near Azrou are an easy day out from Fes. January and February give you the best chance.'),
h2('ramadan','Visiting Morocco During Ramadan 2027'),
mp('Ramadan is expected from about 8 February to 9 March 2027. You can travel, and our tours run as usual.','The days are quieter, and the evenings are full of life. After sunset, families and friends fill the streets until late.'),
UL('<strong>Food:</strong> you do not have to fast. Some cafés close by day, so we plan lunch with you. In the street, eat and drink discreetly.',
'<strong>Sights:</strong> many open later or close earlier. Visit them in the morning.',
'<strong>Sunset:</strong> everybody goes home to eat, and taxis are hard to find for about an hour. Be where you want to be before then.'),
mp('Two feasts follow. Eid al-Fitr is expected about 10 March 2027, and Eid al-Adha about 16 to 17 May. Many shops and souks close on those days, so do not plan a long road day.',f'All these dates {ext("https://industries.ma/ramadan-1448-pourquoi-le-8-fevrier-2027-est-la-date-la-plus-probable-au-maroc/","depend on the moon")} and can move by a day.'),
h2('crowds-prices','Quiet Months, Busy Weeks and Cheaper Flights'),
p('For good weather with fewer people, choose the second half of November or the first half of December. You miss the autumn groups and arrive before the Christmas guests.'),
table(' wk-table',['When in 2027','What happens','What to do'],[
['Around 28 March','Easter holidays','Book early'],
['April and October','Best weather in every region','Book the desert camp first'],
['Mid-April to mid-May','Roses bloom near Kelaat M’Gouna','Stop there on the desert road'],
['24 to 26 June',ext('https://www.festival-gnaoua.net/en/home/','Gnaoua festival')+' in Essaouira','Book a riad now, or avoid that week'],
['20 December to 2 January','Christmas and New Year','Ask about minimum stays and gala dinners']]),
mp(f'Flights follow the same rhythm. From the UK to Marrakech, {ext("https://www.kayak.co.uk/flight-routes/United-Kingdom-GB0/Marrakesh-Menara-RAK","Kayak searches")} show January as the cheapest month, at about £104 return. August is the most expensive, at about £232.','We read these prices in December 2026. Check your own airport before you choose.'),
p(f'When you have your month, choose your route. Start with our {a(FT,"itinerary for a first trip")}, or the {a(TA,"8-day tour from Tangier")} if you want Chefchaouen and the desert in one trip.'),
]
FAQ=[
('What is the coldest month in Morocco?','January. An average night is 6 °C in Marrakech and Fes, 4 °C in Merzouga and 1 °C in Imlil. The coast is much milder, with nights of about 11 °C in Essaouira and Agadir.'),
('Is December a good time to visit Morocco?','Yes, for Marrakech, Agadir and the desert. Days are about 18 to 22 °C. Pack a warm jacket for the evenings. For a quieter trip, come before 20 December.'),
('Is March a good time to visit Morocco?','Yes, in the south. Marrakech has days of about 23 °C and the desert about 25 °C. The north is still wet, with about 10 rainy days in Fes. In 2027, Ramadan ends around 9 March, so the second half of the month is easier.'),
('When can you swim in the sea in Morocco?','The Atlantic is warmest from August to October, at about 21 °C in Essaouira. In February it is about 17 °C, and surfers wear a wetsuit. Swim where there are lifeguards, because the currents are strong.'),
('Does snow close the road from Marrakech to the desert?','Sometimes, between December and March. The Tizi n’Tichka pass closed on 16 December 2025 and again on 24 January 2026. It usually opens again within hours, but it can take a day or more. If it happens on our tour, we adapt the day with you.'),
]
exec(open(D+'best-time-morocco-build.py',encoding='utf8').read())
