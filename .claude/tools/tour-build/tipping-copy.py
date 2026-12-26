# One-off build of blog/tipping-in-morocco.html (2026-12-26). Run from the site root. Do not re-run on the finished page.
import re,json,os,glob
from PIL import Image
I='assets/images/'
D='.claude/tools/tour-build/'
src=open(D+'route-guide-copy.py',encoding='utf8').read()
exec(src[src.index('def mp('):src.index("T3='tours")])
UL=lambda *x:'<ul class="article__ul">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
F='blog/tipping-in-morocco.html'; U='https://moroccotourshub.com/'; url=U+F
HERO='taghazout-beach-cafes-hero.webp'; BAN='jemaa-el-fna-dusk-stalls.webp'; GOAT='goats-argan-tree-wide.webp'
if not os.path.exists(I+HERO): Image.open(I+'taghazout-beach-cafes.jpg').convert('RGB').crop((0,330,750,830)).save(I+HERO,quality=78,method=6)
if not os.path.exists(I+GOAT): Image.open(I+'goats-argan-tree.jpg').convert('RGB').crop((0,250,741,744)).save(I+GOAT,quality=72,method=6)
print('KB',os.path.getsize(I+HERO)//1024,os.path.getsize(I+GOAT)//1024)
OLD='How Much Should You Tip in Morocco?'
H1='Tipping in Morocco: How Much to Tip'
TITLE='Tipping in Morocco: How Much to Tip and When Not To'
DESC='Tipping in Morocco is normal but small. See how much to tip in cafes, riads, taxis and hammams in dirhams, and what to do when someone asks for more.'
PR='tours/3-days-desert-tour-marrakech-to-merzouga.html';ES='tours/marrakech-to-essaouira-day-trip.html';FG='tours/fes-medina-guided-tour.html';CT='blog/camel-trekking-in-merzouga.html'
BU='blog/morocco-travel-budget.html';PG='blog/private-vs-group-tour-morocco.html';GA='blog/how-to-get-around-morocco.html'
LAW='https://casainvest.ma/sites/default/files/Code%20du%20travail.pdf'
B=[
mp('Tipping in Morocco is normal, but the amounts are small. A few coins are enough in a cafe, and 5 to 10% is kind in a restaurant.','Nobody can oblige you to tip.'),
mp('On the road to Essaouira, herders put goats in the argan trees and ask for a tip for the photo.','Is that fair, and how much? This page gives you the usual amounts, and shows when you owe nothing.'),
h2('how-much','How Much to Tip in Morocco'),
p('These are usual amounts in dirhams (MAD). 10 MAD is a little less than €1.'),
table(' wk-table',['Who','Usual tip','Good to know'],[
['Cafe waiter','2 to 5 MAD','Leave the coins on the table'],
['Restaurant','5 to 10%','Read the bill first'],
['Hotel porter','10 to 20 MAD','Per bag'],
['Room cleaning','About 20 MAD','Per night, for the room'],
['Petit taxi','Round up','To the next 5 MAD'],
['Car guardian','2 to 5 MAD','By day; 10 to 20 for a night'],
['Hammam scrub','20 to 50 MAD','More in a spa than in a local bath'],
['Toilet attendant','1 to 5 MAD','Keep coins ready'],
['Photo with a performer','10 to 20 MAD','Agree before the photo']]),
p('Prices differ from one town to the next, so use the table as a guide and not as a rule.'),
h2('do-you-have-to-tip','Do You Have to Tip in Morocco?'),
p('No. A tip thanks someone for good service. If the service was bad, leave nothing. You do not need to explain.'),
mp('In cafes, restaurants and hotels, the law protects the tip. It belongs to the staff who serve you, and the employer may not keep it.',f'This is article 376 of the {ext(LAW,"Moroccan Labour Code (in French)")}.'),
h2('restaurants-cafes','Tipping in Moroccan Restaurants and Cafes'),
p('Look at the bill before you add anything. If it shows “service”, the tip is already there. You can still leave a few coins for a waiter who looked after you.'),
p('Pay the tip in cash, even when you pay the meal by card. Many card machines have no place to add it, and cash goes straight to the waiter.'),
p('At a street food stall, pay the price and round up if you like. Nobody expects a percentage there.'),
fig('jemaa-el-fna-food-tent-card.webp','People eating at a food stall on Jemaa el-Fna square in Marrakech at night'),
h2('riads-hotels','Tipping in Riads, Hotels and All-Inclusive Resorts'),
mp('In a riad, a small team does everything: breakfast, rooms, bags. So one tip at the end is easier than many small ones.','Ask at reception if there is a shared box. If you use it, you do not need to tip each person again.'),
p('In a large hotel, the cleaner may change during your stay. Leave the tip in the room each morning, with a short thank-you note. Then it is clear that the money is not forgotten.'),
h3('All-Inclusive Hotels'),
mp('Your drinks and meals are paid, and tipping is still your choice. Some guests give 10 to 20 MAD now and then to a waiter or barman they see every day.','You do not need to tip for each drink. A few resorts do not allow tips, so ask at reception.'),
h2('taxis-hammams','Taxis, Parking and Hammams'),
UL('<strong>Petit taxi:</strong> ask for the meter before you leave. If you agreed on a fixed price, that price is enough.',
'<strong>Grand taxi:</strong> you pay for your seat or for the whole car. No tip is needed.',
'<strong>Parking:</strong> a man in a yellow vest often watches the cars. Pay him when you come back. If a sign or a ticket shows a fee, pay the fee only.',
'<strong>Hammam:</strong> tip the person who scrubs you, at the end. Keep the money in your locker, because you will not have a pocket.'),
p(f'Our guide on {a(GA,"how to get around Morocco")} compares taxis with trains, buses and a private driver.'),
h2('guides-drivers','Tips for Guides, Drivers and the Desert Camp'),
p('On our tours, tips are up to you. They are not included in the price. If you want to thank your driver-guide, do it on the last day, from the whole group.'),
mp('A desert camp has people you may never see, like the cook. Ask if there is one box for the team, and ask if it includes the man who leads the camels.','Then you know who still needs a thank-you, and you do not pay twice.'),
p(f'Are you still choosing your trip? On the {a(PR,"3-day Marrakech to Merzouga tour")}, you travel with your own driver-guide.'),
h2('price-or-tip','When It Is a Price and Not a Tip'),
p('Many bad moments start here. You think it is a tip, and the other person thinks it is a price. So ask “how much?” before you say yes.'),
table(' wk-table',['Situation','What it is','What to do'],[
['Cart for your bags in the medina','A price','Agree before the bags move'],
['Henna in the square','A price','Agree before she takes your hand'],
['Snake charmer or musician','A tip for the photo','Agree first, or keep the camera down'],
['Goats in the argan trees','A tip for the photo','Pay a little, or drive on'],
['Tannery terrace in Fes','Free entry','A small tip is polite if you buy nothing'],
['Someone walks with you without asking','Nothing owed','Say no early, and keep walking']]),
fig(GOAT,'Goats standing in the branches of an argan tree'),
mp(f'Goats do climb argan trees for the fruit. By the main road, though, herders often place them there for visitors.',f'If you do not like that, do not stop. We pass this road on our {a(ES,"day trip from Marrakech to Essaouira")}.'),
p(f'The tanneries are easier with someone you trust. On our {a(FG,"guided tour of the Fes medina")}, we only go into a shop if you ask.'),
h2('asked-for-more','What to Do When Someone Asks for More'),
p('Stay calm and smile. If you gave a fair amount, you do not owe more. These steps help:'),
UL('Say “la, shukran” (no, thank you) once, and walk on.',
'Do not open your wallet again. Keep small money in a separate pocket.',
'If you agreed on a price, repeat it: “We said 20.”',
'If someone does not leave you alone, go into a shop, a cafe or your hotel.'),
p('Do not give money to a child who offers to guide you. If you are lost, ask a shopkeeper.'),
h2('dirhams-or-euros','Dirhams or Euros, and How to Get Small Change'),
p('Tip in dirhams. Exchange offices usually take foreign notes but not coins. So a €1 coin is hard to use for the person who receives it.'),
mp('Cash machines often give 100 and 200 MAD notes, and your first tip may be for the porter, one hour after you land.','Buy a bottle of water or a coffee at the airport, and ask for coins.'),
p('After that, pay for bigger things with the big notes: dinner, a supermarket, your hotel. Keep every 5 and 10 MAD coin and every 20 MAD note for the day.'),
p(f'Tips are a small part of the trip. For meals, hotels and transport, see our {a(BU,"Morocco travel budget")}.'),
]
FAQ=[
('Is 20 dirhams a good tip in Morocco?','Yes, for most small services. It is a kind tip for a porter or for a day of room cleaning. In a cafe it is generous. In a restaurant, look at the size of the bill.'),
('Can I tip in euros, pounds or dollars?','A note can be exchanged, so it is better than nothing. But a €5 note is about 50 MAD, which is more than most small tips. Dirhams are easier for both of you.'),
('How much cash should I keep for tips each day?','About 50 MAD in small money is enough for a normal day in a city: a coffee, a toilet, a taxi and your room. Take a little more on the days you change hotels.'),
('Do Moroccans tip?','Yes, but little. People leave a coin or two in a cafe and give something to the man who watches the car. Visitors often give more.'),
('Should I tip more during Ramadan?','You do not have to. Many people work the day without food or water, so patience and a kind word matter. If you want to give a little more, it is welcome.'),
]
b=open(D+'best-time-morocco-build.py',encoding='utf8').read()
def r(o,n):
    global b
    assert b.count(o)==1,(b.count(o),o[:70]); b=b.replace(o,n)
r("'FAQ: When to Visit Morocco','best-time-faq'","'Tipping in Morocco FAQ','tipping-faq'")
i=b.index("asd=asd.replace(uls[0]"); j=b.index("print('aside titles")
b=b[:i]+"""asd=asd.replace(uls[0],rel(uls[0],[(PR,'3-Day Marrakech to Merzouga Tour'),(ES,'Essaouira Day Trip from Marrakech'),(FG,'Guided Tour of the Fes Medina'),('tours/index.html','All Private Morocco Tours')]))
asd=asd.replace(uls[1],rel(uls[1],[(BU,'Is Morocco Expensive? What a Trip Really Costs'),(PG,'Private vs Group Tour in Morocco: Which Is Better?'),(CT,'Camel Trekking in Merzouga')]))
"""+b[j:]
r("'Ask About Your Month'","'Ask Us About Your Trip'")
r(r'erg-chebbi-double-rainbow\.jpg"[^>]*>',r'marrakech-olive-stall\.jpg"[^>]*>')
r('Best time to visit Morocco: a Berber village above green slopes near Tafraoute under a blue sky','Tipping in Morocco: cafe terraces above the beach in Taghazout')
r('mosque-sunset-1600.webp" alt="Minaret above the medina rooftops at sunset"',BAN+'" alt="Lights of the food stalls on Jemaa el-Fna square at dusk"')
r('31 May 2026 ·','4 May 2026 ·'); r('Plan Your Trip Around Your Month','Plan Your Private Morocco Tour')
r('Tell us when you can travel. We will answer with the regions that suit that week, a route and a price.','Send us your dates and your wishes. We answer with a route, and a price that shows what is included and what you pay on the way.')
r('best time to visit morocco, morocco weather by month, best month to visit morocco, visiting morocco during ramadan','tipping in morocco, how much to tip in morocco, do you tip in morocco, tipping in morocco all inclusive')
r("datePublished='2026-05-31'","datePublished='2026-05-04'")
r('"text":x}','"text":re.sub("<[^>]+>","",x)}')
k=b.index("OLD='The Best"); l=b.index('for f,t in out.items()')
b=b[:k]+'''bc0=open('blog.html',encoding='utf8').read(); q0=bc0.index('blog/tipping-in-morocco'); dsc=re.search(r'<p class="htour__desc">(.*?)</p>',bc0[q0:]).group(1)
edit('blog.html',[(f'<img src="/assets/images/marrakech-olive-stall.jpg" alt="{OLD}" width="1200" height="800"',f'<img src="/assets/images/{HERO}" alt="Cafe terraces above the beach in Taghazout" width="{hw}" height="{hh}"'),(f'<h3 class="htour__title">{OLD}</h3>',f'<h3 class="htour__title">{H1}</h3>'),(dsc,'Usual tips in dirhams for cafes, riads, taxis and hammams, and how to tell a tip from a price.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-26')])
for f in glob.glob('*.html')+glob.glob('blog/*.html')+glob.glob('tours/*.html')+glob.glob('destinations/*.html'):
    f=f.replace('\\\\','/')
    if f==F: continue
    t=out.get(f) or open(f,encoding='utf8',newline='').read()
    n=t.replace(OLD,H1)
    if n!=t: out[f]=n
'''+b[l:]
exec(b)
