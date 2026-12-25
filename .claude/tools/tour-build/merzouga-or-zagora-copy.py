# One-off build of blog/merzouga-or-zagora.html (2026-12-25). Do not re-run on the finished page.
import re
src=open('.claude/tools/tour-build/route-guide-copy.py',encoding='utf8').read()
# reuse the helpers and the page assembly of the route guide, with new content only
TITLE=H1='Merzouga or Zagora: Which Desert Should You Choose?'
DESC='Merzouga or Zagora? Compare dunes, hours on the road, camps and price, and see which Moroccan desert fits your trip of 2, 3 or 4 days from Marrakech.'
ALT='Two camels and their guide below high Sahara dunes, for the choice between Merzouga or Zagora'
helpers=src[src.index('def mp('):src.index("T3='tours")]
exec(helpers)
T3='tours/3-days-desert-tour-marrakech-to-merzouga.html';T4='tours/4-day-marrakech-to-merzouga-desert-tour.html'
T2='tours/2-day-marrakech-to-merzouga-desert-tour.html';TF='tours/3-day-marrakech-to-fes-desert-tour.html'
TG='tours/3-day-marrakech-merzouga-group-tour.html';TZ='tours/2-day-marrakech-to-zagora-desert-tour.html'
TC='tours/3-day-marrakech-erg-chigaga-tour.html';T6='tours/6-day-marrakech-zagora-ouzina-merzouga-tour.html'
B=[
mp('Merzouga or Zagora? Choose Merzouga for high orange dunes, if you have three days or more. Choose Zagora if you have two days and want less time in the car.','We take guests from Marrakech to both. Here are the real driving hours, the prices and what each desert looks like.'),
h2('merzouga-vs-zagora','Merzouga vs Zagora: Main Differences'),
p('The dunes and the distance decide for most people. The rest of the table helps when you are still between the two.'),
table('',['','Merzouga','Zagora'],[
['The desert','High orange dunes, up to about 150 m','Stone plain with some low dunes'],
['From Marrakech','560 km, 9 to 10 hours','360 km, about 7 hours'],
['Days you need','3 (2 is possible)','2'],
['On the way','Aït Ben Haddou, Dades Valley, Todra Gorge','Aït Ben Haddou, Ouarzazate, Draa Valley'],
['Camp bathrooms','Private, in every tent','Shared in the standard camp, private in the others'],
['Private tour from','€340 for 3 days','€235 for 2 days'],
['Best for','A first time in the Sahara','A short holiday']]),
'<p class="dt-acc__note">One-way drives, without stops. Prices are per person, on our own tours.</p>',
h2('dunes','The Dunes: Erg Chebbi and Zagora'),
mp('Merzouga wins on sand. The village stands right beside Erg Chebbi, a field of dunes up to about 150 m high.','You can walk over the first ridge and see only sand in front of you.'),
mp('Zagora is a different desert. The land is wide, flat and stony, with acacia trees and dark hills around it.','The best known dunes are at Tinfou, about 28 km past the town. They are a small group, not a sea of sand.'),
fig('grand-desert-plateau-card.webp','Stony desert plain with low sand and flat hills in southern Morocco'),
mp('So look at the photos before you book any Zagora trip. If the advert shows giant orange dunes, ask where the picture was taken.','If that picture is your reason to come to Morocco, go to Merzouga.'),
h2('hours-on-the-road','Hours on the Road from Marrakech'),
p('Zagora saves you about 6 hours of driving in total. These are the hours on our own tours, day by day:'),
table(' mz-todo',['Tour','Each day','In total','From'],[
['Zagora, 2 days','7 h, 7 h','14 h',a(TZ,'€235')],
['Merzouga, 2 days','10 h, 10 to 11 h','20 to 21 h',a(T2,'€235')],
['Merzouga, 3 days','6 to 7 h, 5 h, 9 to 10 h','20 to 22 h',a(T3,'€340')],
['Merzouga, 4 days','6 to 7 h, 5 h, 6 to 7 h, 5 h','22 to 24 h',a(T4,'€485')]]),
'<p class="dt-acc__note">Round trips from Marrakech. Time in the car only, so add your stops and lunch. Prices are per person.</p>',
mp('Two things surprise our guests here. Both 2-day tours start at the same price, so you choose between high dunes and an easier road.','And a third day in Merzouga adds almost no driving. It only divides the same road into better days.'),
h2('how-many-days','Merzouga or Zagora for 2, 3 or 4 Days?'),
h3('With 2 days'),
mp('Take Zagora if you want time to stop and look around. We start at 07:30, and you are back in Marrakech between 17:00 and 18:00 the next day.',f'Take {a(T2,"Merzouga in 2 days")} only if the dunes matter more than sleep. We leave at 06:00, or 05:00 in winter, and we are back between 20:00 and 21:00.'),
h3('With 3 days'),
mp(f'Go to Merzouga. The {a(T3,"3-day Merzouga tour")} sleeps in the Dades Valley first, so you reach the dunes in the afternoon and not in the dark.',f'Travelling alone? The {a(TG,"3-day shared tour")} costs less, from €305.'),
h3('With 4 days'),
mp(f'Merzouga again, with an easier way home. On the {a(T4,"4-day tour")} no day has more than 7 hours of driving.','That is the same as one day of a Zagora trip, but with the high dunes at the end of the road.'),
h2('two-day-zagora-trip','What a 2-Day Zagora Trip Is Like'),
mp('A Zagora trip is about the road as much as the desert. The first morning is the High Atlas and Aït Ben Haddou.','After lunch in Ouarzazate, the Draa Valley begins at Agdz. You drive beside date palms and earth villages for almost two hours.'),
mp('You reach the camp around sunset. The camel ride takes 45 minutes to an hour, then you have dinner and the stars.','The next morning you see the sunrise and have breakfast. We leave at about 08:00, so your time in the desert is one evening and one early morning.'),
mp('Here is a small tip. Zagora has its big market on Wednesday and Sunday. If you start on a Tuesday or a Saturday, you wake up there on market day.','Tell us before the trip, and we plan a short stop. Tamegroute, with its green pottery and old library, is 18 km south of town.'),
mp('Who should skip Zagora? Anyone who will feel sad without big dunes.',f'If you like palms, kasbahs and a quiet night, the {a(TZ,"2-day Zagora tour")} is a very good use of two days.'),
h2('camps-and-temperatures','Camps and Night Temperatures'),
mp('In Merzouga, the camps we use have a private bathroom in every tent. Near Zagora, the standard camp has shared bathrooms.','The midrange and luxury camps there have private ones. Tell us what you need, and we confirm it before you pay the deposit.'),
fig('desert-camp-aerial-circular-card.webp','Desert camp beside the Erg Chebbi dunes in Merzouga, seen from above'),
mp('Winter nights are cold in both places. In December and January, expect about 7 to 8 °C near Zagora and about 3 to 5 °C in Merzouga.','Some nights are colder, so bring warm layers for the evening and the sunrise.'),
p('Booking with another company? Ask three questions: how far the camp is from the sand, if the bathroom is private, and how many people share the car.'),
h2('erg-chigaga-or-agafay','When to Choose Erg Chigaga or Agafay'),
p('Sometimes the right answer is another desert:'),
f'<ul class="article__ul"><li><strong>Erg Chigaga, for wild and quiet dunes.</strong> You need 3 days, and the last 50 km are on a 4×4 track. The {a(TC,"3-day Erg Chigaga tour")} starts at €365. If rough tracks make you sick, stay with Merzouga.</li><li><strong>Agafay, for one free evening.</strong> It is 40 minutes from Marrakech. The hills are bare stone, without sand dunes. See our {a("destinations/agafay.html","Agafay desert guide")}.</li></ul>',
p(f'Still not sure? Send us your dates on {ext("https://wa.me/212621460083","WhatsApp")} and tell us how much driving is fine for you. We answer honestly, even when it is the cheaper tour.'),
]
FAQ=[
('Is Zagora in the Sahara Desert?','Zagora is at the edge of the Sahara, where the Draa Valley ends and the stone plains begin. It is real desert, but most of it is not sand.'),
('Can you visit both Merzouga and Zagora in one trip?','Yes, with about 6 days. Our 6-day tour goes from Marrakech to Zagora, then crosses by 4×4 through Ouzina to Merzouga. It starts at €775 per person.'),
('Is Merzouga or Zagora better with children?','With 2 days, Zagora, because the drives are shorter. With 4 days, Merzouga, because children love to play in the high sand and no day is too long.'),
('Can you finish the desert trip in Fes?','Yes, from Merzouga. Fes is about 470 km north, or 8 hours with stops. From Zagora we drive back to Marrakech, so for Fes choose the 3-day Marrakech to Fes tour.'),
('Which desert is better in summer?','Neither is easy. In July, days reach about 40 °C in Zagora, and Merzouga is very hot too. Travel from October to April if you can. In summer, ride your camel late and rest at midday.'),
]
links={T6:'6-day tour',TF:'3-day Marrakech to Fes tour'}
def lk(x):
    for u,t in links.items(): x=x.replace(t,a(u,t),1)
    return x
r=src
r=r.replace(r[r.index("TITLE='"):r.index('def mp(')],'')
r=r[:r.index('TOC=[]')]+r[r.index("FH='"):]
r=r.replace("blog/marrakech-to-merzouga-route-guide.html'\nU=","blog/merzouga-or-zagora.html'\nU=",1).replace("FH='Marrakech to Merzouga FAQ'","FH='FAQ: Merzouga and Zagora'").replace('route-faq','merzouga-zagora-faq').replace('<p>{x}</p></details>','<p>{lk(x)}</p></details>')
i=r.index("asd=asd.replace(uls[0]");j=r.index("s=re.sub(r'<aside>.*?</aside>'")
r=r[:i]+'''asd=asd.replace(uls[0],rel(uls[0],[(T3,'3-Day Marrakech to Merzouga Desert Tour'),(TZ,'2-Day Marrakech to Zagora Desert Tour'),(T4,'4-Day Marrakech to Merzouga Desert Tour'),(TC,'3-Day Erg Chigaga Tour'),(T6,'6-Day Zagora, Ouzina and Merzouga Tour')]))
asd=asd.replace(uls[1],rel(uls[1],[('blog/marrakech-to-merzouga-route-guide.html','Marrakech to Merzouga Route'),('blog/3-days-vs-4-days-marrakech-to-merzouga.html','3 Days or 4 Days to Merzouga'),('blog/sahara-desert-with-kids.html','Sahara Desert with Kids')]))
'''+r[j:]
r=r.replace('dades-road.jpg','sahara-dunes.jpg').replace('width="1080" height="1349"','width="{W}" height="{H}"').replace('12 August 2026','19 August 2026').replace("2026-08-12","2026-08-19")
r=r.replace('Plan Your Marrakech to Merzouga Trip','Plan Your Merzouga or Zagora Trip').replace('Send us your dates and how many days you have. We reply with a route, the stops and a clear price.','Tell us your dates and how long you like to drive. We suggest the desert that fits, with a clear price.')
r=re.sub(r"\\1marrakech to merzouga, [^']*",r"\\\\1merzouga or zagora, merzouga vs zagora, zagora desert, merzouga desert, erg chebbi dunes",r)
r=r.replace('("Marrakech to Merzouga",url)','("Merzouga or Zagora",url)')
k=r.index("b=b.replace(");l=r.index("open('blog.html','w'")
r=r[:k]+'''OLD='Merzouga or Zagora: Which Morocco Desert Should You Visit?'
b=b.replace(f'alt="{OLD}"',f'alt="{ALT}"').replace(f'<h3 class="htour__title">{OLD}</h3>',f'<h3 class="htour__title">{H1}</h3>')
b=re.sub(r"Merzouga or Zagora\\? Compare Morocco's two main desert destinations[^<]*",'High dunes or a shorter drive? See the hours on the road, the camps and the price of each desert, for 2, 3 or 4 days.',b)
'''+r[l:]
from PIL import Image
W,H=Image.open('assets/images/sahara-dunes.jpg').size
exec(r)
