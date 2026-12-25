"""One-off copy pass for destinations/index.html (2026-12-24). Never re-run on the finished page."""
import re, json, html, os
from PIL import Image
P='destinations/index.html'
t=open(P,encoding='utf-8',newline='').read(); nl='\r\n' if '\r\n' in t else '\n'; t=t.replace('\r\n','\n')
def sub(pat,rep,n=1):
    global t
    t,k=re.subn(pat,lambda m:rep(m) if callable(rep) else rep,t,flags=re.S)
    assert k==n,(pat[:70],k)
def tag(open_pat,new,close):          # replace the inside of one element
    sub('('+open_pat+').*?('+re.escape(close)+')',lambda m:m.group(1)+new+m.group(2))

im=Image.open('assets/images/mosque-sunset.jpg').convert('RGB'); W,H=im.size
HERO='medina-minaret-sunset-hero.webp'
for q in (80,74,68,60):
    im.save('assets/images/'+HERO,'WEBP',quality=q,method=6)
    if os.path.getsize('assets/images/'+HERO)<200*1024: break

T='Best Places to Visit in Morocco: 12 Cities, Deserts &amp; Coast'
D='The best places to visit in Morocco, from a local agency: what each of the 12 is best for, how many nights to stay, drive times and private tours.'
tag('<title>',T,'</title>')
for k in ('name="description"','property="og:description"','name="twitter:description"'): tag('<meta '+k+' content="',D,'">')
for k in ('property="og:title"','name="twitter:title"'): tag('<meta '+k+' content="',T,'">')
for k in ('property="og:image"','name="twitter:image"'): tag('<meta '+k+' content="','https://moroccotourshub.com/assets/images/'+HERO,'">')

sub(r'<div class="page-hero__bg"><img [^>]*></div>',f'<div class="page-hero__bg"><img src="/assets/images/{HERO}" alt="Minaret above old medina rooftops at sunset, one of the places to visit in Morocco" width="{W}" height="{H}" loading="eager" fetchpriority="high"></div>')
sub(r'<h1>.*?</h1>','<h1>Places to Visit in Morocco<span class="script">12 cities, deserts and coast towns</span></h1>')
tag(r'<p style="max-width:560px;color:rgba\(255,255,255,\.9\)">','See what each place is best for and how many nights to give it. Then join your favourites in one private trip, with your own driver-guide.','</p>')

def paras(*a): return ' '.join(f'<span>{x}</span>' for x in a)
def head(hid,h,lead):
    tag(f'<h2 id="{hid}">',h,'</h2>')
    sub(rf'(<h2 id="{hid}">.*?</h2>\s*<p class="[^"]*">).*?(</p>)',lambda m:m.group(1)+lead+m.group(2))
head('dintro-title','Where to Go in Morocco',paras(
 'The best places to visit in Morocco fall into four groups: the desert, the imperial cities, the Atlantic coast, and the north with the kasbah road. We drive to all twelve below. Each card tells you what the place is best for and how long to stay.',
 'Is this your first trip? Start with Marrakech, the Merzouga dunes and Fes. Then open a place to see its tours, day trips and things to do.'))
tag('<a href="#desert">','Desert','</a>'); tag('<a href="#cities">','Imperial Cities','</a>'); tag('<a href="#coast">','Atlantic Coast','</a>'); tag('<a href="#north">','The North &amp; Kasbahs','</a>')
head('dreg-desert-title','Sahara and Desert Places','Merzouga and Erg Chigaga are the Sahara, with real sand dunes. Agafay is a stone desert next to Marrakech, for when you have one free evening.')
head('dreg-cities-title','Imperial Cities to Visit','Morocco has four imperial cities, and each was once its capital. Three are below, and Rabat still holds the title. The fourth is Meknes, a stop on our <a href="../tours/8-day-morocco-imperial-cities-sahara-tour.html">8-day imperial cities tour</a>.')
head('dreg-coast-title','Atlantic Coast Cities and Beaches','Go to Essaouira for old streets, Agadir for the beach and Casablanca for its mosque above the ocean. In summer the coast is much cooler than inland.')
head('dreg-north-title','Northern Morocco and the Kasbah Road','Chefchaouen and Tangier sit close together in the north. Ouarzazate is in the south, on the road from Marrakech to the Sahara.')
cards={
'merzouga':('The highest dunes','Ride a camel to a desert camp, then spend a day with nomads. Stay two nights if you can.','Merzouga','Curved Erg Chebbi dunes shaped by the wind, near Merzouga'),
'erg-chigaga-zagora':('Quiet dunes and palm groves','Follow the Draa Valley south from Marrakech. Allow one night for Zagora, two for Erg Chigaga.','Erg Chigaga','Nomad tent under flat-topped hills in the south of Morocco'),
'agafay':('A desert evening near Marrakech','Camels, quads and dinner in the stone hills, 40 minutes from the city. One evening is enough.','Agafay','Camels grazing next to a camp in the Agafay stone desert'),
'marrakech':('Palaces, souks and gardens','Jemaa el-Fnaa fills with food stalls after sunset. Stay two full days, plus one for a day trip.','Marrakech','Jemaa el-Fnaa square in Marrakech at dusk, with the Koutoubia behind'),
'fes':('Craftsmen and a car-free medina','Tanners and coppersmiths still work in the old lanes. Stay two days, or three with a day trip.','Fes','Golden doors of the Royal Palace in Fes'),
'rabat':('A calm day in the capital','See the Hassan Tower, Chellah and the Kasbah of the Udayas. One full day is right for most.','Rabat','Hassan Tower and its rows of stone columns in Rabat at sunset'),
'essaouira':('Seafood and sea walls','Walk the ramparts, eat fresh fish and watch the blue boats come in. One night suits most people.','Essaouira','Fishing boats below the sea walls of Essaouira at sunset'),
'agadir':('A beach holiday','A wide sandy bay, with surf in Taghazout just up the coast. Four days let you rest and explore.','Agadir','Agadir beach and bay, below the old hilltop kasbah'),
'casablanca':('The Hassan II Mosque','Tour the mosque, then walk the old medina and the Habous quarter. Half a day shows you the best.','Casablanca','Hassan II Mosque above the Atlantic in Casablanca, in evening light'),
'chefchaouen':('Blue lanes in the mountains','Go out before 9 am, while the blue steps are still quiet. One night is right for most people.','Chefchaouen','Blue houses of Chefchaouen on the slope of the Rif Mountains'),
'tangier':('The Kasbah and the ferry to Spain','See the medina, the Kasbah and Cap Spartel, then sit on a terrace. One full day covers it.','Tangier','Tangier seafront road and kasbah walls at dusk'),
'ouarzazate':('Kasbahs and film studios','Visit Aït Ben Haddou, an old clay village on the UNESCO list. Stay one night on your way to the dunes.','Ouarzazate','Clay houses of Aït Ben Haddou above the river, near Ouarzazate'),
}
for k,(b,d,g,a) in cards.items():
    def f(m,b=b,d=d,g=g,a=a):
        s=m.group(0)
        for p,r in ((r'(<img [^>]*alt=")[^"]*',a),(r'(class="dcard__best">)[^<]*',b),(r'(class="dcard__desc">)[^<]*',d),(r'(class="dcard__go">)[^<]*','See '+g)):
            s,n=re.subn(p,lambda q:q.group(1)+r,s); assert n==1,(k,p,n)
        return s
    sub(rf'<a class="dcard" href="\.\./destinations/{k}\.html">.*?</a>',f)
head('dmap-title','Map of Places to Visit in Morocco','The coast, the north and the Sahara lie far apart, so the order of your stops matters. Use the map to see which places sit close together. The hours by car are in the <a href="#drive-times">FAQ below</a>.')
head('darr-title','Morocco Tours by Arrival City',paras('Your driver-guide meets you at the airport, and your tour starts from there. You do not need to reach Marrakech first. Errachidia is the closest airport to the Merzouga dunes.','Many of our tours finish in a different city. You see more of the country and never drive the same road twice, so book your flight home from the last stop.'))
tag('<p class="darr__label">','Choose your arrival city','</p>'); tag('<p class="darr__hint">','Open a city to see the tours that start or stop there.','</p>')
head('ddays-title','Where to Go in Morocco by Number of Days','Count your full days, then pick a row. Each one lists the places that fit and three private tours that visit them.')
rows=[('One city and the Sahara','Where to go in 4 to 6 days','Choose one city and the Sahara. Four days take you from Marrakech to Merzouga and back, with one night in a desert camp.','Five or six days give you a second night in the desert. Would you rather have the sea? Take our <a href="../tours/7-day-coastal-morocco-tour-from-marrakech.html">7-day coastal tour</a>.'),
('Cities, gorges and dunes','Where to go in 7 to 9 days','A week joins Marrakech, the gorges, Merzouga and Fes in one line, with two nights in the desert.','With eight days, start in Casablanca and add Rabat and Meknes. Nine days also give you two nights in Chefchaouen.'),
('The whole country, at an easy pace','Where to go in 10 to 14 days','Now the north, the desert and the big cities fit in one trip, and Fes, Chefchaouen and Merzouga can each have more time.','Twelve days from Tangier add a night in Essaouira. Fourteen days from Marrakech make a loop and come home along the coast.')]
for o,h,a,b in rows: sub(rf'<h3>{re.escape(o)}</h3>(\s*)<p class="m-paras">.*?</p>',lambda m:f'<h3>{h}</h3>{m.group(1)}<p class="m-paras">{paras(a,b)}</p>')
tag('<p class="ddays__note">','Are your dates between two rows? Send them on <a href="https://wa.me/212621460083">WhatsApp</a> and we fit the route to them.','</p>')
sub(r'(<h2 id="dq-enq-title">Plan Your Route</h2>\s*<p class="tsec__lead">).*?(</p>)',lambda m:m.group(1)+'Tell us where you land, how many days you have and which places you like. We answer with a route.'+m.group(2))
tag('<h2 id="dq-faq-title">','Morocco Destinations FAQ','</h2>')
dl=lambda p,x:f'<a href="../destinations/{p}.html">{x}</a>'
tl=lambda p,x:f'<a href="../tours/{p}.html">{x}</a>'
faq=[
('What are the best places to visit in Morocco for the first time?',f'Marrakech, the Merzouga dunes and Fes. You get a lively city, a night in the Sahara and an old medina full of craftsmen. Aït Ben Haddou and the Todra Gorge are on the way. Our {tl("7-days-morocco-tour","7-day tour from Marrakech to Fes")} visits them all.'),
('Which cities should I visit in Morocco?',f'See Marrakech and Fes first, for their souks, palaces and madrasas. Add {dl("rabat","Rabat")} for a calm day, or {dl("essaouira","Essaouira")} for the sea. In one week, two big cities are enough. You spend less time in the car and more time on foot.'),
('Should I choose Marrakech or Fes?',f'{dl("marrakech","Marrakech")} has palaces, gardens and busy evenings. {dl("fes","Fes")} has the older medina and more craftsmen at work. In both, a local guide on your first morning keeps pushy sellers away. Our {tl("5-day-fes-to-marrakech-desert-tour","5-day desert tour")} starts in Fes and ends in Marrakech, so you can see both.'),
('Merzouga, Erg Chigaga or Agafay: which desert is best?',f'{dl("merzouga","Merzouga")} has the highest dunes, up to 150 m, and a paved road all the way. {dl("erg-chigaga-zagora","Erg Chigaga")} is quieter, and you reach it by 4×4. {dl("agafay","Agafay")} has stone hills, not sand, but you can go for one evening from Marrakech.'),
('Is Essaouira or Agadir better?',f'Essaouira is better for old streets, seafood and long walks. Agadir is better for swimming, with a sheltered bay and big hotels. Do you want both? Our {tl("7-day-coastal-morocco-tour-from-marrakech","7-day coastal tour")} gives you two nights in Essaouira, two in Taghazout and one in Agadir.'),
('Is Casablanca worth a stop?',f'Yes, for half a day. Its Hassan II Mosque stands above the ocean, and visitors of any religion can take a guided tour inside. See {dl("casablanca","Casablanca")} on the day you land or fly home. Then sleep in Rabat, about 1 h 15 away by road.'),
('Where should I go in Morocco in summer?','Go to the coast or the mountains. Essaouira stays below 30 °C on most days, while the Sahara passes 40 °C. If summer is your only time for the dunes, we plan the camel ride for the evening. Our <a href="../blog/best-time-to-visit-morocco.html">guide to the best time to visit Morocco</a> covers each season.'),
('Where should I go in Morocco with kids?',f'Agadir has the easiest beach, and Agafay has slow camel rides close to Marrakech. For the Sahara, take our {tl("6-day-morocco-family-tour-marrakech-merzouga","6-day family tour")}. It has two nights in Merzouga and shorter drives on the way there.'),
('How far apart are the places by car?','From Marrakech, Agafay is 40 minutes away. Essaouira, Agadir and Casablanca are about 3 hours, Ouarzazate about 4, Zagora 7 and Merzouga 9 to 10. From Fes, allow 4 to 5 hours to Chefchaouen and 8 to 9 to Merzouga. We split the desert roads over two days when your dates allow.'),
]
ic=re.search(r'<span class="hfaq-item__ic">.*?</span>',t,re.S).group(0)
items=''
for i,(q,a) in enumerate(faq):
    items+=f'''          <details class="hfaq-item"{' open' if i==0 else ''}{' id="drive-times"' if i==8 else ''}>
            <summary><h3>{q}</h3>{ic}</summary>
            <div class="hfaq-item__a"><p>{a}</p></div>
          </details>
'''
sub(r'(<div class="hfaq__list">\n).*</details>\n(\s*</div>)',lambda m:m.group(1)+items+m.group(2))
tag('<h2 id="hcta-title">','Ask Us Where to Go in Morocco','</h2>')
tag('<p class="hcta__sub">','Send us your dates and what you like to see. We suggest the places, the order and the nights.','</p>')
sub(r'(<img class="hcta__bg"[^>]*alt=")[^"]*',lambda m:m.group(1)+'Travellers at a Sahara camp as the sun goes down')
# schema
U='https://moroccotourshub.com/'
strip=lambda x:html.unescape(re.sub('<[^>]+>','',x))
F={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in faq]}
def ld(d): return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',ld(F)+'\n'
 +ld({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":U},{"@type":"ListItem","position":2,"name":"Destinations","item":U+"destinations/index.html"}]})+'\n'
 +ld({"@context":"https://schema.org","@type":"CollectionPage","name":"Places to Visit in Morocco","description":D,"url":U+"destinations/index.html","inLanguage":"en"}))
sub(r'"@type":"ItemList","name":"[^"]*"','"@type":"ItemList","name":"Places to visit in Morocco"')
open(P,'w',encoding='utf-8',newline='').write(t.replace('\n',nl))
print('ok',HERO,W,H,os.path.getsize('assets/images/'+HERO)//1024,'KB')
