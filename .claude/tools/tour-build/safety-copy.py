# One-off build of blog/is-morocco-safe-for-tourists.html (2026-12-26). Run from the site root. Do not re-run on the finished page.
import re,json,os,glob
from PIL import Image
I='assets/images/'
D='.claude/tools/tour-build/'
src=open(D+'route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])
UL=lambda *x:'<ul class="article__ul">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
F='blog/is-morocco-safe-for-tourists.html'; U='https://moroccotourshub.com/'; url=U+F
HERO='jemaa-el-fna-koutoubia-sunset.jpg'; BAN='casablanca-hassan-ii-sunset-1600.webp'; ROAD='dades-gorge-road-bends-wide.webp'
if not os.path.exists(I+ROAD): Image.open(I+'dades-road-banner.webp').convert('RGB').crop((0,400,820,947)).save(I+ROAD,quality=74,method=6)
print('KB',os.path.getsize(I+HERO)//1024,os.path.getsize(I+ROAD)//1024)
OLD=H1='Is Morocco Safe for Tourists?'
TITLE='Is Morocco Safe for Tourists? Real Risks and What to Do'
DESC='Is Morocco safe for tourists? Yes, for most trips. See the real risks, dated government advice, emergency numbers and what to do if something goes wrong.'
PR='tours/3-days-desert-tour-marrakech-to-merzouga.html';MG='tours/marrakech-medina-guided-tour.html';AT='tours/marrakech-airport-transfer.html';FAM='tours/6-day-morocco-family-tour-marrakech-merzouga.html'
PG='blog/private-vs-group-tour-morocco.html';SO='blog/morocco-travel-guide-solo-travelers.html';WW='blog/what-to-wear-in-morocco.html';FT='blog/best-morocco-itinerary-first-time-visitors.html';GA='blog/how-to-get-around-morocco.html'
UK='https://www.gov.uk/foreign-travel-advice/morocco';CA='https://travel.gc.ca/destinations/morocco'
US='https://travel.state.gov/en/international-travel/travel-advisories/morocco.html';AU='https://www.smartraveller.gov.au/destinations/africa/morocco'
NARSA='https://www.narsa.ma/sites/default/files/2026-09/Bilan%20des%20accidents%20de%20la%20circulation%20routi%C3%A8re%202025.pdf'
CDC='https://wwwnc.cdc.gov/travel/destinations/traveler/none/morocco'
B=[
mp('Yes, Morocco is safe for tourists on most trips.','The usual problems are small: a false guide, a taxi without a meter, a phone taken in a crowd. The most serious risk is the road.'),
mp('At checkpoints on the way to the desert, our driver-guide talks to the officers and you show your passport. Then the trip goes on.','This page covers the risks that matter, what to do about each one, and who to call.'),
h2('government-advice','What Governments Say About Travel to Morocco Now'),
p('None of these four governments tells its citizens to avoid Morocco as a whole. We checked their advice on 26 December 2026.'),
table(' wk-table',['Government','Advice for Morocco','Date on the page'],[
[ext(UK,'United Kingdom'),'No advice against travel to mainland Morocco','19 August 2026'],
[ext(US,'United States'),'Level 2 of 4: exercise increased caution','4 September 2026'],
[ext(CA,'Canada'),'High degree of caution','21 December 2026'],
[ext(AU,'Australia'),'High degree of caution','12 December 2026']]),
mp('The reason for the caution is terrorism. Attacks on visitors are rare, but the risk is not zero. Two hikers were killed near Imlil in 2018.','For mountain walks, go with a licensed guide and tell your hotel your route.'),
mp('Two areas have stricter rules: the Algerian border and the far south, which these pages call Western Sahara.','Canada advises against non-essential travel to all of that southern region, and Dakhla is part of it. Check your insurance before you book there.'),
p('Read the section on local laws too. Sex outside marriage and same-sex relations are illegal in Morocco.'),
h2('real-risks','The Real Risks for Tourists in Morocco'),
p('The first lines are the most common. The last ones are rarer, but more serious.'),
table(' wk-table',['Risk','Where','What to do'],[
['False guides','Medinas of Marrakech and Fes','Say no once and keep walking'],
['Taxi prices','Airports, stations, big squares','Ask for the meter or agree first'],
['Phone or bag theft','Crowds, and streets with scooters','Bag closed, on the side of the wall'],
['Card fraud','Street cash machines','Use a machine at a bank, by day'],
['Summer heat','Marrakech, Fes, the desert','Go out early, rest at midday'],
['Strong sea currents','Atlantic beaches','Swim only where there is a lifeguard'],
['Floods and snow','Valleys and mountain passes','Never cross moving water; wait or turn back'],
['Road accidents','Everywhere','Seat belt on, no night driving']]),
h2('morocco-scams','Morocco Scams: False Guides, Taxis and “Closed” Streets'),
mp('A man tells you the street is closed, or the tannery is open only today. He offers to show you the way.','The street is usually open. He wants money at the end, or a commission from a shop.'),
UL('Say “la, shukran” (no, thank you) and do not slow down.',
'If you are lost, ask a shopkeeper who is busy with his own shop.',
'If someone still follows you, go into a cafe or a hotel and wait.',
'If he threatens you, call the police on 190.'),
p('The police do act on this. In 2026, the Moroccan press reported several arrests of false guides in Marrakech.'),
fig('fes-medina-narrow-alley-fig.webp','People walking down a narrow shopping street in the Fes medina'),
mp('A real guide carries an official badge. Ask to see it before you start, and agree on the price and the hours.',f'On our {a(MG,"guided walk through Marrakech")}, you know both before the day.'),
mp('For a petit taxi, ask for the meter before you sit down. If the driver refuses, take the next one.',f'Our guide on {a(GA,"getting around Morocco")} explains the other choices.'),
h2('women-alone','Is Morocco Safe for Women Travelling Alone?'),
mp('Many women travel alone in Morocco and enjoy it. The usual trouble is comments in the street, and sometimes a man who walks beside you.','It is tiring, and it is not your fault.'),
UL('Do not answer and do not explain. Walk on as if you know the way.',
'Go into a shop or sit near a family if someone does not stop.',
'Choose a riad with good recent reviews from women, close to a road that taxis can reach.',
f'Loose clothes that cover shoulders and knees bring fewer looks. See {a(WW,"what to wear in Morocco")}.'),
mp('Are you booking a driver? Choose a company, never a man you met in the street. Send his name and the number plate to someone at home.','On our tours, our team answers on WhatsApp day and night.'),
p(f'Our {a(SO,"solo travel guide")} covers the cities that are easiest alone.'),
h2('at-night','Is Morocco Safe at Night?'),
mp('Busy streets are fine in the evening. Families eat out late, and Jemaa el-Fna in Marrakech is full of people.','The small lanes are different. They empty when the shops close, and some have little light.'),
p('Walk home before the shops shut, or take a taxi to the gate nearest your riad. Then ask the riad to send someone to meet you there.'),
mp('Landing late is the moment to plan. You are tired, and cars cannot enter many medina streets. So book your ride before you fly.',f'With our {a(AT,"Marrakech airport transfer")}, the driver waits with your name and walks you to the door of your riad.'),
h2('road-safety','Road Safety in Morocco'),
mp(f'Roads deserve more care than pickpockets. In 2025, 4,786 people died on Moroccan roads, says the {ext(NARSA,"national road safety agency (in French)")}.','Riders of motorbikes and other small vehicles were 45% of them, and people on foot 26%.'),
p('So look both ways twice, even on a green light. Think hard before you rent a scooter. In the medina, keep to the right and listen for motorbikes behind you.'),
fig(ROAD,'White car on the steep bends of the Dades Gorge road'),
mp('Do not drive between towns at night. People, animals and carts without lights use the same road.','The same goes for tours: say no to any plan that crosses the High Atlas late in the evening.'),
p('Before you book a driver, ask for a seat belt for every person and real breaks. If snow or a flood closes the road on our tours, we take another road or change the order of the days.'),
h2('sahara-algerian-border','Is the Sahara Safe, and How Close Is the Algerian Border?'),
mp('Yes, for the usual desert trips with a driver who knows the area. The main roads to Merzouga are paved, and police checkpoints on the way are routine.','In the dunes, do not walk far alone. They look alike, and a phone may have no signal.'),
mp('The border with Algeria is closed, and tours stay inside Morocco. Canada goes further. It says to avoid all travel within 20 km of the border.','Published distances from the border to Merzouga and its dunes go from about 20 to 50 km.'),
p('Are you Canadian? Ask us where your camp is before you pay the deposit, and ask your insurer if you are covered there. If the answer is no, the Agafay Desert near Marrakech is far from the border.'),
p(f'Our {a(PR,"3-day tour from Marrakech to Merzouga")} shows the road and the stops, day by day.'),
h2('emergency-numbers','Emergency Numbers in Morocco'),
p('Save these before you fly. The number for the police depends on where you are.'),
table(' wk-table',['Who','Number','When'],[
['Police','190 from a mobile, 19 from a landline','In a town or city'],
['Gendarmerie Royale','177','On the road, in villages, in the desert'],
['Ambulance','150','Illness or accident'],
['Fire service','150','Fire or rescue']]),
mp('The person who answers may not speak English. Give your phone to your riad, a shopkeeper or your driver, and let them explain.'),
p('If something is stolen, ask the police for a written report. Your insurer will want it, and so will your embassy for a lost passport.'),
]
FAQ=[
('Is Morocco safe for families with children?',f'Yes. Moroccans are kind to children, and families are out in the evening. Traffic and heat need the most care. Ask for child seats before you book. Our {a(FAM,"6-day family tour")} has shorter days on the road.'),
('Is Morocco safe for American travellers?',f'The daily risks are the same as for everyone else. Before you fly, you can join the free {ext("https://step.state.gov/","STEP programme")}. The US embassy then sends you its alerts by email.'),
('Do I need to carry my passport in Morocco?','Carry it when you travel between towns, because officers may ask for it. For a walk in the city, we suggest a copy, with the passport locked in your room.'),
('What if a dog or a cat bites or scratches me?',f'Wash the wound with soap and water and see a doctor at once, even if you are vaccinated. {ext(CDC,"Rabies is present in Morocco")}. Do not touch street animals, even calm ones.'),
('Can I bring a drone to Morocco?',f'Leave it at home. You need a permit from the civil aviation authority. {ext(UK+"/safety-and-security","The UK government warns")} of fines and confiscation without one.'),
]
b=open(D+'best-time-morocco-build.py',encoding='utf8').read()
def r(o,n):
    global b
    assert b.count(o)==1,(b.count(o),o[:70]); b=b.replace(o,n)
r("'FAQ: When to Visit Morocco','best-time-faq'","'Morocco Safety FAQ','safety-faq'")
i=b.index("asd=asd.replace(uls[0]"); j=b.index("print('aside titles")
b=b[:i]+"""asd=asd.replace(uls[0],rel(uls[0],[(PR,'3-Day Marrakech to Merzouga Tour'),(FAM,'6-Day Morocco Family Tour'),(MG,'Marrakech Guided Tour on Foot'),(AT,'Marrakech Airport Transfer')]))
asd=asd.replace(uls[1],rel(uls[1],[(PG,'Private vs Group Tour in Morocco: Which Is Better?'),(SO,'Morocco Travel Guide for Solo Travelers'),(FT,'Morocco Itinerary for First-Time Visitors')]))
"""+b[j:]
r("'Ask About Your Month'","'Ask Us a Question'")
r(r'erg-chebbi-double-rainbow\.jpg"[^>]*>',r'jemaa-el-fna-koutoubia-sunset\.jpg"[^>]*>')
r('Best time to visit Morocco: a Berber village above green slopes near Tafraoute under a blue sky','Is Morocco safe for tourists: evening crowd on Jemaa el-Fna square in Marrakech')
r('mosque-sunset-1600.webp" alt="Minaret above the medina rooftops at sunset"',BAN+'" alt="Hassan II Mosque by the sea in Casablanca at sunset"')
r('31 May 2026 ·','19 March 2026 ·'); r('Plan Your Trip Around Your Month','Travel Morocco with a Local Driver-Guide')
r('Tell us when you can travel. We will answer with the regions that suit that week, a route and a price.','Tell us your dates, who is travelling and what worries you. We answer with a route, a price and an honest reply.')
r('best time to visit morocco, morocco weather by month, best month to visit morocco, visiting morocco during ramadan','is morocco safe for tourists, is morocco safe for women, is morocco safe at night, morocco scams, emergency numbers morocco')
r("datePublished='2026-05-31'","datePublished='2026-03-19'")
r('"text":x}','"text":re.sub("<[^>]+>","",x)}')
k=b.index("OLD='The Best"); l=b.index('for f,t in out.items()')
b=b[:k]+'''bc0=open('blog.html',encoding='utf8').read(); q0=bc0.index('blog/is-morocco-safe'); dsc=re.search(r'<p class="htour__desc">(.*?)</p>',bc0[q0:]).group(1)
edit('blog.html',[(f'alt="{OLD}" width="1200" height="800"',f'alt="Evening crowd on Jemaa el-Fna square in Marrakech" width="{hw}" height="{hh}"'),(dsc,'What governments say now, the risks that matter, what to do about each one, and the emergency numbers to save.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-26')])
'''+b[l:]
exec(b)
