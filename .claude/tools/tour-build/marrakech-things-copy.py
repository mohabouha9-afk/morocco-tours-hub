# One-off build of blog/best-things-to-do-in-marrakech.html (2026-12-26). Run from the site root. Do not re-run on the finished page.
import re,json,os,glob
from PIL import Image
I='assets/images/'
D='.claude/tools/tour-build/'
src=open(D+'route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])
def fig(f,a):
    w,h=Image.open(I+f).size
    return f'<figure class="article__fig"><img src="/assets/images/{f}" alt="{a}" width="{w}" height="{h}" loading="lazy"></figure>'
UL=lambda *x:'<ul class="article__ul">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
F='blog/best-things-to-do-in-marrakech.html'; U='https://moroccotourshub.com/'; url=U+F
HERO='marrakech-caleche-square.webp'; BAN='marrakech-koutoubia-rooftops-banner.webp'
H1='Best Things to Do in Marrakech'
TITLE='Best Things to Do in Marrakech: Prices, Hours and Local Tips'
DESC='Best things to do in Marrakech with prices, opening hours and closing days. What is worth your time, what to skip, and plans for 1, 2 or 3 days.'
MG='tours/marrakech-medina-guided-tour.html';MJ='tours/majorelle-garden-palaces-marrakech-tour.html';FO='tours/marrakech-food-tour.html';CK='tours/marrakech-cooking-class.html';HM='tours/marrakech-hammam-experience.html';BL='tours/marrakech-hot-air-balloon-ride.html'
AG='tours/marrakech-agafay-desert-day-trip.html';AT='tours/marrakech-atlas-mountains-day-trip.html';OU='tours/marrakech-ourika-valley-day-trip.html';OZ='tours/marrakech-to-ouzoud-waterfalls-day-trip.html';ES='tours/marrakech-to-essaouira-day-trip.html';AB='tours/marrakech-to-ait-ben-haddou-day-trip.html'
CR='tours/marrakech-palmeraie-camel-ride.html';HUB='destinations/marrakech.html'
SF='blog/is-morocco-safe-for-tourists.html';FD='blog/moroccan-food-dishes-to-try.html';FT='blog/best-morocco-itinerary-first-time-visitors.html';WW='blog/what-to-wear-in-morocco.html'
MJO='https://www.jardinmajorelle.com/en/';YSL='https://www.museeyslmarrakech.com/en/';FNM='https://fnm.ma/museums/26';MP='https://www.maisondelaphotographie.ma/'
B=[
mp('The best things to do in Marrakech are the souks, Bahia Palace, Ben Youssef Madrasa and Jemaa el-Fnaa at sunset.','All four are in the old city, and you can walk between them in one day.'),
mp('Go to Majorelle Garden on your second morning, then leave the city on the third day.','On our city tours, we reach Majorelle at 08:00 and Bahia Palace before 11:00. After that, the big groups fill the paths.'),
h2('prices-and-hours','Marrakech Attractions: Prices, Hours and Closing Days'),
p('Prices are for one foreign adult, in dirhams. We checked them on 26 December 2026. They can change, so bring a little extra cash.'),
table(' wk-table',['Place','Price','Open','Good to know'],[
['Bahia Palace','100 MAD','09:00–17:00','Go at opening time'],
['Ben Youssef Madrasa','50 MAD','09:00–19:00','Pay in cash'],
[ext(MJO,'Majorelle Garden'),'From about 170 MAD','08:00–17:30','Online tickets only'],
[ext(YSL,'YSL Museum'),'See official site','10:00–18:00','Closed Wednesday'],
['El Badi Palace','100 MAD','09:00–17:00','Some parts may be closed for works'],
['Saadian Tombs','100 MAD','09:00–17:00','Small, with a queue'],
['Le Jardin Secret','100 MAD','09:30–18:00, later from March','Tower costs 40 MAD more'],
[ext(FNM,'Dar El Bacha'),'60 MAD','10:00–18:00','Closed Monday'],
[ext(MP,'Photography museum'),'100 MAD','09:30–19:00','Tickets at the door']]),
mp('Last entry is often 30 minutes before closing.','If you want only two tickets, take Bahia Palace and Ben Youssef. Together they cost 150 MAD.'),
h2('best-things-to-do-in-marrakech','12 Best Things to Do in Marrakech'),
h3('1. See Jemaa el-Fnaa at sunset'),
mp('By day the square is wide and hot, with juice carts and not much shade. Come back an hour before sunset.','Drummers form their circles, smoke rises from the grills, and the square fills from every side.'),
p('The sun sets at about 17:30 in December and 19:40 in June. Take a terrace seat early, then go down and walk through the crowd.'),
fig('jemaa-el-fna-dusk-stalls-card.webp','Food stalls and crowds on Jemaa el-Fnaa square after sunset'),
h3('2. Walk through the Marrakech souks'),
mp('Start on Souk Semmarine, the wide main lane north of the square. It leads to Rahba Kedima, a small square of spices and baskets.','The dyers and leather workers are in the narrower lanes behind it.'),
mp('Look at three or four shops before you ask a price. Offer what the thing is worth to you, and leave with a smile if it is too much.','The seller often calls you back.'),
h3('3. Visit Bahia Palace early'),
mp('Look up in every room. The cedar ceilings are painted with flowers, and no two are the same.','A grand vizier, Ba Ahmed, lived here in the 1890s. Allow 45 minutes, and see the marble courtyard first, while it is empty.'),
fig('bahia-palace-courtyard-card.webp','Marble and tiled courtyard of Bahia Palace in Marrakech'),
h3('4. Look inside Ben Youssef Madrasa'),
mp('This old Islamic college is the best place to see carved plaster, cedar and tilework up close.','Climb to the small student rooms upstairs. From their windows you look down on the courtyard.'),
p('It stays open later than the palaces, so keep it for late afternoon.'),
fig('ben-youssef-madrasa-courtyard-card.webp','Carved cedar and plaster walls around the courtyard of Ben Youssef Madrasa'),
h3('5. Book the first entry at Majorelle Garden'),
mp('The blue villa, the cacti and the bamboo are beautiful, but the garden is small.','With the 08:00 ticket you have room for photos. From about 10:00 you walk in a line.'),
mp('Buy on the official site. Copies of it charge more.',f'We book the 08:00 ticket for guests on our {a(MJ,"Majorelle and palaces tour")}.'),
fig('majorelle-garden-blue-villa-hero-card.webp','Blue villa behind cacti and palm trees in Majorelle Garden'),
h3('6. Rest in the Koutoubia gardens'),
mp('The Koutoubia minaret is 77 metres high, and you see it from half the city. The mosque is for Muslims only, but the gardens are open to all.','Sit under the orange trees when your feet need a break from the souks.'),
h3('7. Find the storks at El Badi Palace'),
mp('El Badi is a ruin, and that is its charm. Huge clay walls stand around sunken gardens, and storks nest on top.','Its marble was taken to Meknes long ago. Go here if you like space and history more than decoration.'),
h3('8. See the Saadian Tombs'),
mp('A narrow passage opens onto a garden of royal graves from the 16th century. The carved rooms are superb, but you see them from the door.','The visit takes 30 minutes. If the queue is long, go to El Badi, a short walk away.'),
h3('9. Sit in Le Jardin Secret'),
mp('This garden is in the middle of the souks, and it is quiet. Water runs in channels between olive and fruit trees.','Is Majorelle sold out? Come here. Did you already see Majorelle? Save your money.'),
h3('10. Try a hammam'),
mp('First comes steam and black soap, then a firm scrub with a rough glove.','A public hammam is cheap and local, but you bring your own soap and towel. In a spa, everything is ready for you.'),
p(f'Our {a(HM,"hammam and massage")} takes 3 hours, with the ride from your riad and back.'),
h3('11. Eat tanjia, the dish of Marrakech'),
mp('Tagine is everywhere in Morocco. Tanjia belongs to Marrakech. The meat cooks for hours in a clay jar, in the embers that heat a hammam.','Ask for it by name, and go at lunch or early evening before it runs out.'),
p(f'You taste it on our {a(FO,"evening food tour")}. Do you prefer to cook? Join a {a(CK,"Marrakech cooking class")} and start at the market.'),
h3('12. Fly over the plain in a balloon'),
mp('You leave the city in the dark and watch the sun come up behind the Atlas. The flight lasts 45 to 60 minutes.',f'Wind can cancel it, so book your {a(BL,"hot air balloon ride")} for your first free morning. Then you still have another day to try.'),
h2('free-things-to-do','Free Things to Do in Marrakech'),
p('You can fill a good half day without buying one ticket:'),
UL('Jemaa el-Fnaa, with small coins ready if you stop to listen or take a photo',
'The souks, early, when sellers open their doors',
'The Koutoubia gardens',
'The Mellah, the old Jewish quarter, and its spice market',
'Place des Ferblantiers, where lanterns are cut by hand',
'Bab Agnaou, the carved stone gate of the Kasbah quarter'),
h2('at-night','Things to Do in Marrakech at Night'),
mp('Evening is the best part of the day here, above all in summer.','The food stalls start to set up between 17:00 and 18:30, and the square is busiest from 21:00 to 23:00.'),
UL('<strong>Eat at the stalls:</strong> choose one full of Moroccan families, and read the prices before you sit.',
'<strong>Watch from above:</strong> most terraces ask you to buy a drink.',
f'<strong>Leave the city:</strong> ride a camel in the {a(CR,"Palmeraie at sunset")}, or have dinner in the Agafay Desert.'),
p(f'The souk lanes empty when the shops close. Walk back on the main streets, and read our {a(SF,"advice on safety at night")} first.'),
h2('marrakech-1-2-or-3-days','What to Do in Marrakech in 1, 2 or 3 Days'),
p('Three days are right for a first visit: two in the city and one outside.'),
h3('1 day in Marrakech'),
UL('<strong>09:00:</strong> Bahia Palace, then the Mellah on foot.',
'<strong>11:00:</strong> the souks from Souk Semmarine, then lunch.',
'<strong>16:00:</strong> Ben Youssef Madrasa.',
'<strong>One hour before sunset:</strong> a terrace above Jemaa el-Fnaa.'),
p(f'To see the same places with someone who knows the lanes, take our {a(MG,"private medina walk")}. It is about 5 km, with no shop stops unless you ask.'),
h3('2 days in Marrakech'),
UL('<strong>Day 1:</strong> as above.',
'<strong>Day 2, 08:00:</strong> Majorelle Garden, then the YSL Museum if you love fashion.',
'<strong>Day 2, late morning:</strong> El Badi Palace and the Saadian Tombs.',
'<strong>Day 2, afternoon:</strong> a hammam, then dinner.'),
h3('3 days in Marrakech'),
p('Keep days 1 and 2, then use day 3 for the mountains, the coast or Agafay. The table of day trips below helps you choose.'),
h2('what-to-skip','What to Skip or Avoid in Marrakech'),
mp('Most problems here cost you time and a little money, not your safety.','These are the ones visitors complain about most in reviews.'),
table(' wk-table',['Skip or avoid','Why','Do this instead'],[
['The tanneries with a stranger','Pressure to pay and to buy','See the leather workers in the souks'],
['“This street is closed”','He wants to lead you for money','Say “la, shukran” and walk on'],
['Henna before a price','The bill comes after','Agree the price first, or say no'],
['Photos with monkeys or snakes','The animals suffer, and you pay','Watch the musicians'],
['A taxi without a meter','The price is higher for visitors','Agree the price before you get in'],
['Four monuments in one day','They start to look the same','Two monuments, then a long lunch']]),
h2('day-trips','Best Day Trips from Marrakech'),
p('Choose by the time in the car and what you miss in the city. Prices are our own “From” prices per person.'),
table(' wk-table',['Day trip','Drive each way','Price','Best for'],[
[a(AG,'Agafay Desert'),'40 minutes','From €65','Camels and sunset, little driving'],
[a(OU,'Ourika Valley'),'1 to 1.5 hours','From €70','River, villages, a short waterfall walk'],
[a(AT,'Imlil, High Atlas'),'1.5 hours','From €70','Mountain walks'],
[a(OZ,'Ouzoud Waterfalls'),'2.5 to 3 hours','From €95','High falls and wild monkeys'],
[a(ES,'Essaouira'),'2.5 to 3 hours','From €95','Sea air and a calm old town'],
[a(AB,'Aït Ben Haddou'),'3.5 hours','From €100','The famous clay village']]),
mp('Agafay is stone, not sand. The high dunes of Merzouga are too far for one day.',f'For those, see our {a("desert-tours-from-marrakech.html","desert tours from Marrakech")}.'),
mp(f'For the airport, the weather and where our tours start, open our {a(HUB,"Marrakech travel page")}.','Or send us your dates on '+ext('https://wa.me/212621460083','WhatsApp')+', and we plan your days with you.'),
]
FAQ=[
('Is Marrakech closed on Fridays?','No. The monuments open as usual. Many shops close around midday for the prayer and open again in the afternoon. Visit the palaces in the morning and the souks after 15:00.'),
('What if Majorelle Garden tickets are sold out?','Look again early the next morning, and try the last entry times. In busy months, book at least a week before. Do not buy from a seller at the gate.'),
('What can you do in Marrakech with kids?','Children like the storks at El Badi, the drummers on the square and a camel ride in the Palmeraie. Plan one sight in the morning and a pool in the afternoon. Hold hands in the lanes, because scooters use them too.'),
('Can you visit Marrakech during Ramadan 2027?','Yes. Ramadan should run from about 8 February to 9 March 2027, depending on the moon. Monuments close earlier, so start in the morning. After sunset the streets come alive.'),
('What do you do in Marrakech when it rains or is very hot?','In the rain, choose the photography museum, a cooking class or a hammam. In July and August, go out before 11:00 and again after 18:00. Keep the hours between for lunch, a rest or a pool.'),
]
b=open(D+'best-time-morocco-build.py',encoding='utf8').read()
def r(o,n):
    global b
    assert b.count(o)==1,(b.count(o),o[:70]); b=b.replace(o,n)
r("'FAQ: When to Visit Morocco','best-time-faq'","'Things to Do in Marrakech FAQ','marrakech-faq'")
i=b.index("asd=asd.replace(uls[0]"); j=b.index("print('aside titles")
b=b[:i]+"""asd=asd.replace(uls[0],rel(uls[0],[(MG,'Marrakech Guided Tour on Foot'),(MJ,'Majorelle Garden and Palaces Tour'),(FO,'Marrakech Evening Food Tour'),(AG,'Agafay Desert Day Trip')]))
asd=asd.replace(uls[1],rel(uls[1],[(SF,'Is Morocco Safe for Tourists?'),(FD,'Moroccan Food: Dishes to Try'),(WW,'What to Wear in Morocco'),(FT,'Morocco Itinerary for First-Time Visitors')]))
"""+b[j:]
r("'Ask About Your Month'","'Plan Your Marrakech Days'")
r(r'erg-chebbi-double-rainbow\.jpg"[^>]*>',r'marrakech-spice-shop\.jpg"[^>]*>')
r('Best time to visit Morocco: a Berber village above green slopes near Tafraoute under a blue sky','Best things to do in Marrakech: a horse carriage beside the shops of Jemaa el-Fnaa square')
r('mosque-sunset-1600.webp" alt="Minaret above the medina rooftops at sunset"',BAN+'" alt="Koutoubia minaret and the rooftops of Marrakech with the Atlas Mountains behind"')
r('31 May 2026 ·','12 November 2025 ·'); r('Plan Your Trip Around Your Month','See Marrakech with a Local Guide')
r('Tell us when you can travel. We will answer with the regions that suit that week, a route and a price.','Tell us your dates and what you like. We answer with a plan for each day and a clear price.')
r('best time to visit morocco, morocco weather by month, best month to visit morocco, visiting morocco during ramadan','best things to do in marrakech, things to do in marrakech, free things to do in marrakech, things to do in marrakech at night, marrakech in 3 days')
r("datePublished='2026-05-31'","datePublished='2025-11-12'")
r('"text":x}','"text":re.sub("<[^>]+>","",x)}')
k=b.index("OLD='The Best"); l=b.index('for f,t in out.items()')
b=b[:k]+'''bc0=open('blog.html',encoding='utf8').read(); q0=bc0.index('blog/best-things-to-do-in-marrakech'); dsc=re.search(r'<p class="htour__desc">(.*?)</p>',bc0[q0:]).group(1)
edit('blog.html',[(f'marrakech-spice-shop.jpg" alt="{H1}" width="1200" height="800"',f'{HERO}" alt="Horse carriage beside the shops of Jemaa el-Fnaa square" width="{hw}" height="{hh}"'),(dsc,'Prices, opening hours and closing days for the main sights, what to skip, and plans for 1, 2 or 3 days.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-26')])
'''+b[l:]
exec(b)
