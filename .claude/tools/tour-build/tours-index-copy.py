# One-off copy pass for tours/index.html (2026-12-24). Never re-run on the finished page.
import re,json,html,os,sys
from PIL import Image
sys.stdout.reconfigure(encoding='utf8')
F='tours/index.html'
s=open(F,encoding='utf8',newline='').read()
NL='\r\n' if '\r\n' in s else '\n'
s=s.replace('\r\n','\n')
def one(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
def rx(p,b):
    global s
    s,n=re.subn(p,lambda m:b,s,flags=re.S); assert n==1,(n,p[:90])
def paras(*x,cls='m-paras'): return f'<p class="{cls}">'+' '.join(f'<span>{y}</span>' for y in x)+'</p>'
U=lambda f:f'../tours/{f}.html'

# --- head
T='Morocco Tour Packages from 2 to 21 Days | Morocco Tours Hub'
D='Compare Morocco tour packages by start city, theme or number of days. Private Sahara, imperial city and coast tours, with a local driver-guide.'
rx(r'<title>.*?</title>',f'<title>{T}</title>')
for k in('property="og:title"','name="twitter:title"','name="description"','property="og:description"','name="twitter:description"'):
    if re.search(f'<meta {k} content=',s): rx(f'<meta {k} content="[^"]*"',f'<meta {k} content="{T if "title" in k else D}"')
HERO='atlas-village-snow-peaks-hero.webp'
im=Image.open('assets/images/atlas-village-snow-peaks.jpg').convert('RGB')
q=80
while True:
    im.save('assets/images/'+HERO,quality=q,method=6)
    if os.path.getsize('assets/images/'+HERO)<=200000 or q<45: break
    q-=6
print('hero',q,os.path.getsize('assets/images/'+HERO)//1000,'KB',im.size)
for k in('property="og:image"','name="twitter:image"'):
    if re.search(f'<meta {k} content=',s): rx(f'<meta {k} content="[^"]*"',f'<meta {k} content="https://moroccotourshub.com/assets/images/{HERO}"')

# --- hero, trust, intro
rx(r'<img src="/assets/images/home-hero\.jpg"[^>]*>',f'<img src="/assets/images/{HERO}" alt="Red earth village below the snowy High Atlas, a view from our Morocco tour packages" width="{im.size[0]}" height="{im.size[1]}" loading="eager" fetchpriority="high">')
rx(r'<h1>.*?</h1>','<h1>Morocco Tour Packages<span class="script">By City, Theme and Number of Days</span></h1>')
one('Every Morocco tour is 100% private and fully customizable. Browse by starting city, theme or number of days, or contact us to build your own itinerary.','All our Morocco tour packages are on this page, from a weekend in the dunes to three weeks around the country. Pick your start city, your theme or your number of days.')
tr=[('Private Tours','Only you and your own group'),('Local Driver-Guide','The same person all the way'),('Your Own Vehicle','Air-conditioned 4×4 or minivan'),('Help Day and Night','On WhatsApp, in English'),('Run in Morocco','We live and work here'),('Easy Payment','20–30% now, the rest on arrival')]
it=iter(tr)
a=s.index('<div class="trust__grid">'); b=s.index('</section>',a); blk=s[a:b]
def tf(m): x=next(it); return f'<b>{x[0]}</b><small>{x[1]}</small>'
blk,n=re.subn(r'<b>[^<]*</b><small>[^<]*</small>',tf,blk); assert n==6,n
s=s[:a]+blk+s[b:]
rx(r'<h2 class="cstart__title" id="tp-intro-title">.*?</h2>\s*<p class="m-paras">.*?</p>','<h2 class="cstart__title" id="tp-intro-title">What Is Included in a Morocco Tour Package</h2>\n      '+paras(
 'Your package covers the car, the fuel, an English-speaking driver-guide and pick-up at your hotel, airport or port.',
 'It also covers your nights and breakfasts, and most dinners. On most Sahara tours, the camel ride and the desert camp are in the price too.',
 'You pay for lunches, drinks, entrance fees and tips on the way. Flights are not part of the package.'))

# --- best tours
rx(r'<h2 id="tpick-title">.*?</h2>\s*<p class="tsec__lead m-paras">.*?</p>','<h2 id="tpick-title">Best Morocco Tour Packages</h2>\n        '+paras(
 'New to Morocco? Start with these four.','Three of them reach the Merzouga dunes in 3 days. The last one takes 10 days and adds Rabat, blue Chefchaouen and Fes.','You can change the stops on any of them before you book.',cls='tsec__lead m-paras'))

# --- days
rx(r'<h2 id="tdays-title">.*?</h2>\s*<p class="tsec__lead m-paras">.*?</p>','<h2 id="tdays-title">How Many Days for a Morocco Tour?</h2>\n        '+paras(
 'Count your full days, without the flights.','Then open the tour that fits. We give the longest drives here, so nothing surprises you on the road.',cls='tsec__lead m-paras'))
def days(old,txt):
    global s
    p=rf'(<li class="tdays__card"><h3>{old}</h3><p>).*?(</p>)'
    s,n=re.subn(p,lambda m:m[1]+txt+m[2],s,flags=re.S); assert n==1,(old,n)
days('2–3 days','One night in the desert, and mostly road. With 3 days you sleep in the Merzouga dunes. The drive back to Marrakech takes 10 hours, so many travellers finish in Fes. With 2 days, Zagora is the shorter drive.')
days('4–5 days','The same dunes with more time. Our 4-day round trip from Marrakech has no day over 6 hours on the road. The 5-day tour gives you a full day in Merzouga and a guided day in Fes.')
days('6–8 days','One week is enough for the old cities and the Sahara. You land in Casablanca and cross the country to Marrakech. Fes, the dunes and Aït Ben Haddou are all on the way.')
days('9 days or more','Now you can stay two nights in the best places. Ten days bring you back to Casablanca with Chefchaouen, Fes and Merzouga. Fourteen days add Essaouira and the Atlantic coast.')

# --- section heads
def sec(id,h,*p):
    global s
    pat=rf'(<section class="section" id="{id}"><div class="wrap">\s*<div class="head-row"><div>)<h2>.*?</h2><p class="m-paras">.*?</p>'
    s,n=re.subn(pat,lambda m:m[1]+f'<h2>{h}</h2>'+paras(*p),s,flags=re.S); assert n==1,(id,n)
L=lambda f,t:f'<a href="{f}">{t}</a>'
sec('morocco-tours-from-marrakech','Tours Starting in Marrakech','Marrakech has our widest choice: 34 tours, from 2 to 18 days.','The Sahara is the usual first pick. You can also climb Toubkal, follow the coast or cross the country to Casablanca, Fes or Tangier.','Our guide to '+L(U('morocco-tours-from-marrakech'),'tours from Marrakech')+' compares them.')
sec('morocco-tours-from-casablanca','Tours Starting in Casablanca','Most long flights land in Casablanca, so your tour can begin at the airport.','These 10 tours last 4 to 16 days. Most end in Marrakech, which saves you the road back.','See all '+L(U('morocco-tours-from-casablanca'),'tours from Casablanca')+'.')
sec('morocco-tours-from-tangier','Tours Starting in Tangier','Coming from Spain? Your driver meets you off the ferry, or at the airport or your hotel.','Chefchaouen is only two hours away. These 13 tours last 5 to 21 days.','See all '+L(U('morocco-tours-from-tangier'),'tours from Tangier')+'.')
sec('morocco-tours-from-fes','Tours Starting in Fes','From Fes, the road to the dunes crosses cedar forest and the palms of the Ziz Valley.','Choose from 10 tours of 2 to 10 days. Go back to Fes, or finish in Marrakech or Tangier.','See all '+L(U('morocco-tours-from-fes'),'tours from Fes')+'.')
sec('morocco-tours-from-errachidia','Tours Starting in Errachidia','This small airport is the closest one to the Merzouga dunes, about two hours by road.','It suits you if you want the desert without the long drive over the Atlas.','See the '+L(U('morocco-tours-from-errachidia'),'tours from Errachidia')+'.')
sec('morocco-tours-from-agadir','Tours Starting in Agadir','Staying by the beach? We pick you up in Agadir, Taghazout or Tamraght.','Five tours of 3 to 12 days lead to the Sahara by Taroudant, or up the coast to Essaouira.','See the '+L(U('morocco-tours-from-agadir'),'tours from Agadir')+'.')
sec('morocco-tours-from-more','Tours Starting in Ouarzazate, Merzouga and Rabat','Already on the road in Morocco? Join us where you are.','From Ouarzazate and Rabat we drive to the dunes. From Merzouga you can cross Erg Chebbi by camel, or travel on to Marrakech or Fes.','These six trips last 2 or 3 days.')
sec('desert','Sahara Desert Tour Packages','Merzouga has the high dunes. Zagora is closer to Marrakech. Erg Chigaga is the quiet one, reached by 4×4.','These 32 tours last 2 to 10 days, and nearly all include a night in a desert camp.','Not sure which dunes? Read our '+L('../sahara-desert-tours.html','Sahara desert guide')+'.')
sec('grand','Long Morocco Tours, 5 to 21 Days','These tours cross the country, with old cities, mountains, dunes and often the sea.','Most run one way, so you see new places every day. The longest starts at the port of Tangier and takes three weeks.')
sec('northern','Tours of Northern Morocco','Blue Chefchaouen, the Roman stones of Volubilis and the medina of Fes are close together.','These 4 tours last 3 to 7 days, with short drives and no desert.')
sec('coast','Atlantic Coast Tours and Short Breaks','Sea air in Essaouira, surf in Taghazout, or a few quiet days based in Marrakech.','Short on days? Climb Toubkal in two. With 18 days, follow the ocean all the way to Dakhla.')
sec('student','Student and Group Tour Packages','Five of these tours are private, for your own class or group of friends.','The sixth is a shared minibus tour, where you book one seat.','All six include a night in a desert camp. Teachers can start with our '+L(U('morocco-student-tours'),'student tours page')+'.')
sec('theme-more','Family, Honeymoon, Yoga and Photography Tours','Each of these four tours is planned around one kind of trip.','The family tour keeps a slow day in the dunes. The photography tour waits for the light. For two, see also our '+L('../honeymoon-in-morocco.html','Morocco honeymoon ideas')+'.')

# --- cards
C={
'2-day-marrakech-to-merzouga-desert-tour':'The high dunes in one weekend. You drive about 10 hours each day, with a sunset camel ride and a camp night in between.',
'2-day-marrakech-to-zagora-desert-tour':'The shortest desert trip from Marrakech. See Aït Ben Haddou and the Draa palm groves, then ride a camel to your camp near Zagora.',
'3-days-desert-tour-marrakech-to-merzouga':'The classic Sahara trip. Sleep in the Dades Valley, then in a camp in the Merzouga dunes, and drive home on day three.',
'3-day-marrakech-to-fes-desert-tour':'Cross the Atlas, sleep in the Merzouga dunes and finish in Fes. You never drive the same road twice.',
'3-day-marrakech-erg-chigaga-tour':'A 4×4 trip to the quiet dunes of Erg Chigaga. Ride a camel at sunset, sleep in camp and return over the dry Iriqui lake.',
'3-day-marrakech-to-fes-student-tour':'For your own student group. Sleep in a desert camp, follow the Ziz Valley and reach Fes through the cedar forest and Ifrane.',
'3-day-marrakech-merzouga-student-tour':'For your own student group. Kasbahs, two gorges, a camel ride and a camp night. On large groups, one teacher travels free.',
'3-day-marrakech-merzouga-group-tour':'One seat in a shared minibus. You see Aït Ben Haddou, the Dades and the Todra Gorge, then ride a camel to the camp.',
'3-day-marrakech-essaouira-tour':'One guided day in the Marrakech medina, one night by the sea. In Essaouira you get the beach at sunset and the port early.',
'4-day-marrakech-merzouga-student-tour':'For your own student group. After the gorges and the desert camp, a night in Ouarzazate cuts the long road home in two.',
'4-day-marrakech-erg-chigaga-tour':'Zagora, the old library village of Tamegroute, then sand tracks to Erg Chigaga. A night in Ouarzazate keeps the way back easy.',
'4-day-marrakech-to-merzouga-desert-tour':'The easy round trip to the dunes, never more than 6 hours of driving a day. You come back by the Draa Valley and Telouet.',
'4-day-marrakech-to-fes-desert-tour-via-merzouga':'Two nights in Merzouga, one in a camp and one in a hotel. You get a full day around the dunes before Fes.',
'4-day-marrakech-essaouira-agadir-tour':'A slow trip down the coast. Souks in Marrakech, one night in Essaouira, one in Taghazout, then Paradise Valley and Agadir beach.',
'5-day-morocco-student-desert-tour-marrakech':'For your own student group, airport to airport. One night in Marrakech, a desert camp, then a 4×4 day with nomads and Gnawa music.',
'5-day-marrakech-to-fes-sahara-desert-tour':'The gorges, a camp in the dunes, a free-paced day in Merzouga and a guided day in the Fes medina to finish.',
'6-day-marrakech-zagora-ouzina-merzouga-tour':'Follow the old Paris–Dakar track from Zagora to the small dunes of Ouzina. Then spend two nights in Merzouga, one in a camp.',
'6-day-morocco-family-tour-marrakech-merzouga':'The Sahara with children, without the rush. A gentle camel ride, a camp night and a full family day in the dunes.',
'6-day-marrakech-surroundings-tour':'Unpack once and stay in one riad. Visit the medina with a guide, then the Ourika Valley, the Ouzoud falls and Aït Ben Haddou.',
'7-days-morocco-tour':'One week from Marrakech to Fes. Two nights by the Merzouga dunes, one at Aït Ben Haddou and a stop in Midelt.',
'7-day-coastal-morocco-tour-from-marrakech':'Six nights near the ocean. Essaouira, the surf village of Imsouane, the Timlalin dunes, Taghazout and Agadir.',
'7-day-marrakech-erg-chigaga-merzouga-tour':'Both big dune seas in one week. Camp in Merzouga, cross to Zagora by 4×4 track, then camp again in Erg Chigaga.',
'7-day-marrakech-to-tangier-tour':'From the red city to the strait. One night in a Merzouga camp, two in Fes, two in Chefchaouen and a walk in Tetouan.',
'8-day-marrakech-to-casablanca-tour':'Dunes first, cities after. One night in Merzouga, two in Fes, two in Chefchaouen, then Rabat and the Hassan II Mosque.',
'9-day-morocco-honeymoon-tour-from-marrakech':'For two. Romantic riads, a luxury desert camp, a camel ride at sunset and two slow days beside the dunes.',
'morocco-yoga-retreat-sahara-desert':'Daily yoga on the sand, with five nights in Merzouga. Between classes there is a camel ride and a night in a camp.',
'10-day-morocco-tour-marrakech-to-tangier':'Two nights in Merzouga, then north to Fes. After a free day in Chefchaouen, we leave you at the Tangier ferry, airport or train.',
'10-day-marrakech-to-casablanca-tour':'Begin with a guided day in Marrakech. Then stay two nights in Merzouga, two in Fes and two in Chefchaouen before your flight.',
'12-day-marrakech-to-casablanca-tour':'Essaouira comes first, with two nights by the sea. Then Aït Ben Haddou, the Merzouga dunes, Fes, Chefchaouen and Rabat.',
'13-day-marrakech-to-casablanca-tour':'See all four imperial cities. You also get two nights in Essaouira, two by the dunes and an evening in Rabat.',
'14-day-morocco-tour-from-marrakech':'Two weeks, one airport. Out by the gorges and the dunes to Fes and Chefchaouen, home along the coast by Oualidia and Essaouira.',
'15-day-marrakech-to-casablanca-tour':'Essaouira, the Sahara and Fes, then the whole north. Take a free day in Chefchaouen before Tetouan, Tangier and Asilah.',
'18-day-atlantic-morocco-tour-marrakech-to-dakhla':'The long ocean road south. Essaouira, Taghazout, Tafraoute, Legzira and Tarfaya, then five nights by the Dakhla lagoon.',
'4-day-casablanca-to-merzouga-desert-tour':'The quickest Sahara trip from Casablanca. See the Hassan II Mosque, Rabat and Fes, sleep in Merzouga and end in Marrakech.',
'6-day-casablanca-to-marrakech-tour':'Rabat, two nights in Fes and a camp in the dunes. After the gorges, you finish with a guided morning in Marrakech.',
'7-day-morocco-tour-from-casablanca':'One full week with Chefchaouen on the route. A guided day in Fes comes next, then a night in the Merzouga dunes.',
'8-day-morocco-imperial-cities-sahara-tour':'Rabat, Meknes, Fes and Marrakech in one trip. Between them: Roman Volubilis, a Merzouga camp and a night at Aït Ben Haddou.',
'9-day-morocco-private-tour-from-casablanca':'Rest in Casablanca on the first night. Then stay two nights each in Chefchaouen, Fes and Merzouga on the way to Marrakech.',
'10-days-morocco-journey':'Rabat, blue Chefchaouen, two nights in Fes and two by the Merzouga dunes. You end with a guided day in Marrakech.',
'10-day-morocco-tour-casablanca-round':'Fly in and out of Casablanca. The loop takes in Chefchaouen, Fes, the Merzouga dunes and two nights in Marrakech.',
'11-day-morocco-photography-tour-from-casablanca':'Planned around the light. Chefchaouen at dawn, old Fes, the dunes at sunrise and sunset, and a free photo day in Marrakech.',
'14-days-best-of-morocco':'Two nights in each main stop: Chefchaouen, Fes, Merzouga, Marrakech and Essaouira. The coast road brings you back by Oualidia.',
'16-day-complete-morocco-tour':'North, desert and ocean in one loop. Asilah, Tangier and Chefchaouen first, then Fes, Merzouga, Marrakech and Essaouira.',
'5-day-morocco-student-tour-from-tangier':'For your own student group, met off the ferry. Chefchaouen, Fes, a desert camp and Marrakech, then back to Tangier.',
'5-day-morocco-tour-tangier-to-marrakech':'North to south in five days. Chefchaouen, Fes, a camp night in Merzouga, then the gorges and Aït Ben Haddou.',
'5-day-tangier-chefchaouen-fes-tour':'The north without the desert. Cap Spartel, a night in Chefchaouen, Volubilis and Meknes, then two nights in Fes.',
'7-day-tangier-to-marrakech-imperial-cities-tour':'A city trip with no desert drive. Fes, Meknes, Rabat and Marrakech, with Chefchaouen and the Hassan II Mosque on the way.',
'7-day-morocco-tour-tangier-to-marrakech':'We meet you at the ferry. Then come Chefchaouen, two nights in Fes, two by the Merzouga dunes and the two gorges.',
'7-day-northern-morocco-tour':'A full week in the north. Asilah and Larache by the sea, two nights in Chefchaouen with Akchour, and two in Fes.',
'8-day-morocco-tour-from-tangier':'Chefchaouen, a guided day in Fes and two nights by the dunes. A guided morning in Marrakech closes the trip.',
'10-day-morocco-tour-from-tangier':'From the ferry port to Marrakech. Asilah, two nights in Chefchaouen, Volubilis, Fes, two nights by the dunes and the Todra Gorge.',
'12-days-grand-morocco':'From the ferry to the red city, with time to stay. Two nights each in Chefchaouen, Fes, Merzouga and Marrakech, plus Essaouira.',
'13-day-tangier-to-marrakech-tour':'After Fes and Merzouga, you go deeper south. Follow 4×4 tracks by Ouzina to Zagora, then rest three nights in Marrakech.',
'14-day-tangier-to-tangier-tour':'One big circle from the port. Down the coast to Essaouira, across to Marrakech and the dunes, home by Fes and Chefchaouen.',
'17-day-tangier-to-marrakech-grand-tour':'The far south, without hurry. Fes, the Todra Gorge, Merzouga, Ouzina and Zagora, then Marrakech and the sea at Essaouira.',
'21-day-complete-morocco-tour':'Three weeks, two deserts. Merzouga and Erg Chigaga, Chefchaouen, Fes, Taroudant and Essaouira, with a night in the High Atlas.',
'3-day-fes-chefchaouen-volubilis-tour':'Sleep one night in the blue town. Visit Volubilis, Moulay Idriss and Meknes, then see the Fes medina with a guide.',
'2-day-fes-to-merzouga-desert-tour':'The dunes and back in two days, with about 8 hours on the road each day. Ride at sunset and wake up in the camp.',
'3-day-fes-to-merzouga-desert-tour':'The same road as the 2-day trip, plus a full day around Erg Chebbi by 4×4. You return to Fes.',
'2-day-fes-to-marrakech-desert-tour':'Two cities and one Sahara night. It is the fastest way across, by the cedar forest, Merzouga and Aït Ben Haddou.',
'3-day-fes-to-marrakech-desert-tour':'Sleep in the Merzouga dunes, then in the Dades Valley. You reach Marrakech by Aït Ben Haddou and the high pass.',
'4-day-fes-to-marrakech-desert-tour':'Merzouga camp, the Todra Gorge and the Dades Valley. The last day is yours, to enjoy Marrakech at your own pace.',
'4-day-fes-desert-tour':'A round trip with a full day in the Sahara. A night at the Todra Gorge comes before the drive back to Fes.',
'4-day-fes-to-tangier-via-chefchaouen':'Fes with a guide, then Meknes and Volubilis. Stay two nights in Chefchaouen, walk at Akchour and end in Tangier.',
'5-day-fes-to-marrakech-desert-tour':'Two nights in Merzouga and one at Aït Ben Haddou. The last three days are short drives, 5 hours at most.',
'10-day-merzouga-desert-nomad-experience':'Spend one night with a nomad family and one in a desert camp. Three nights in Marrakech finish the trip.',
'3-day-errachidia-to-merzouga-desert-tour':'Land in the morning, see dunes the same day. Two nights in Merzouga, one in a camp, with a day out by 4×4.',
'4-day-errachidia-to-merzouga-desert-tour':'Two nights by the dunes, a camel ride and a day in the Sahara. Then sleep beside the Todra Gorge before your flight.',
'5-day-errachidia-to-marrakech-desert-tour':'Fly in close to the dunes and leave from Marrakech. Two nights in Merzouga, one at Todra, one beside Aït Ben Haddou.',
'3-day-desert-tour-from-agadir':'From the beach to the dunes. Taroudant, the saffron villages and Aït Ben Haddou, a Merzouga camp, then Marrakech.',
'4-day-desert-tour-agadir-merzouga-marrakech':'Out by Taroudant and the Draa Valley, back by the gorges. You sleep one night in the Merzouga dunes and end in Marrakech.',
'5-day-desert-tour-agadir-merzouga-errachidia-airport':'Cross the south and fly home from Errachidia. One night at Aït Ben Haddou, then two by the Merzouga dunes.',
'6-day-morocco-tour-agadir-essaouira-marrakech':'Land in Agadir, leave from Marrakech. Two nights in Taghazout, one in Essaouira and a guided day in the medina.',
'12-day-morocco-tour-from-agadir':'A loop of the whole country from the beach. The dunes, Fes, Chefchaouen, Rabat, Marrakech and Essaouira, on new roads all the way.',
'2-day-ouarzazate-to-merzouga-desert-tour':'Go out by the Dades and the Todra Gorge, come back by Rissani and the N’Kob kasbahs. One camp night in the dunes.',
'merzouga-to-marrakech-tour':'Start with a night in a desert camp. Then drive to Marrakech in two parts, with a stop to sleep in the Dades Valley.',
'merzouga-to-fes-tour':'An afternoon by the dunes, a camel ride and a camp night. The next day we drive you to Fes in daylight.',
'3-day-desert-tour-rabat-merzouga-marrakech':'From the capital to the dunes by cedar forest and palm valley. You finish in Marrakech, after the gorges and Aït Ben Haddou.',
'3-day-desert-tour-rabat-merzouga-rabat':'There and back from Rabat. One night in the Merzouga camp, one in Midelt, then Volubilis and Meknes on the way home.',
'toubkal-2-day-trek-from-marrakech':'Climb the highest mountain in North Africa. Sleep at the refuge, start for the summit at 05:00 and be in Marrakech that evening.',
'merzouga-camel-trek-2-nights':'Three days across Erg Chebbi by camel. One night in a desert camp, lunch with a nomad family, one night in a nomad camp.',
}
PICK={'3-days-desert-tour-marrakech-to-merzouga':'Our first choice from Marrakech: kasbahs, a gorge and a night in the high dunes.',
'3-day-marrakech-to-fes-desert-tour':'Best if you fly home from Fes, or want to see new roads every day.',
'3-day-fes-to-marrakech-desert-tour':'Best if you land in Fes. The dunes come on the very first evening.',
'10-days-morocco-journey':'Best for a first visit. The old cities, the blue town and the Sahara in one trip.'}

# new cards, cloned from a normal card
def card(slug,title,days,img,alt,w,h,start,end,dayn):
    src=re.search(r'<article class="htour"><a class="htour__link" href="\.\./tours/2-day-marrakech-to-merzouga-desert-tour\.html">.*?</article>',s,re.S)[0]
    c=src.replace('2-day-marrakech-to-merzouga-desert-tour',slug)
    c=re.sub(r'<img [^>]*>',lambda m:f'<img src="/assets/images/{img}" alt="{alt}" width="{w}" height="{h}" loading="lazy">',c)
    c=re.sub(r'(htour__title">).*?(</h3>)',lambda m:m[1]+title+m[2],c)
    c=c.replace('</svg>2 Days</span>',f'</svg>{days}</span>').replace('<b>Start:</b> Marrakech',f'<b>Start:</b> {start}').replace('<b>End:</b> Marrakech',f'<b>End:</b> {end}')
    return c
sz=lambda n:Image.open('assets/images/'+n).size
tk=card('toubkal-2-day-trek-from-marrakech','2-Day Toubkal Trek from Marrakech','2 Days','asni-high-atlas-ridge.webp','Snow on the High Atlas ridge near Asni',*sz('asni-high-atlas-ridge.webp'),'Marrakech','Marrakech',2)
ct=card('merzouga-camel-trek-2-nights','2-Night Camel Trek in Merzouga','3 Days','merzouga-camel-caravan-guide.jpg','A guide leading a line of camels over the Merzouga dunes',*sz('merzouga-camel-caravan-guide.jpg'),'Merzouga','Merzouga',3)
def insert(sec,c,maxd):
    global s
    i=s.index(f'<section class="section" id="{sec}">'); e=s.find('<section class="section"',i+20); e=len(s) if e<0 else e
    for m in re.finditer(r'<article class="htour"[^>]*>.*?</article>',s[i:e],re.S):
        last=i+m.end()
        if int(re.search(r'</svg>(\d+) Days',m[0])[1])>maxd:
            p=i+m.start(); s=s[:p]+c+s[p:]; return
    s=s[:last]+c+s[last:]
insert('morocco-tours-from-marrakech',tk,2); insert('coast',tk,2)
insert('morocco-tours-from-more',ct,3); insert('desert',ct,3)

used=set(); alts=0
def fix(m):
    global alts
    a=m[0]
    if 'htour--dt' in a[:60]: return a
    slug=re.search(r'href="\.\./tours/([^"]+)\.html"',a)[1]
    txt=PICK[slug] if 'htour__ribbon' in a else C[slug]; used.add(slug)
    a,n=re.subn(r'(htour__desc">).*?(</p>)',lambda k:k[1]+txt+k[2],a,flags=re.S); assert n==1,slug
    if slug=='3-day-marrakech-merzouga-group-tour':
        assert a.count('</svg>Private tour</span>')==1; a=a.replace('</svg>Private tour</span>','</svg>Shared tour</span>')
    # a real picture description where the tour page's main photo is this same photo
    p=open(f'tours/{slug}.html',encoding='utf8').read()
    h=re.search(r'page-hero__bg[^>]*>\s*<img src="([^"]+)" alt="([^"]+)"',p); i=re.search(r'<img src="([^"]+)" alt="([^"]*)"',a)
    if h and os.path.splitext(h[1])[0]==os.path.splitext(i[1])[0]:
        a=a.replace(f'alt="{i[2]}"',f'alt="{h[2]}"',1); alts+=1
    return a
s=re.sub(r'<article class="htour.*?</article>',fix,s,flags=re.S)
print('cards used',len(used),'unused copy',set(C)-used,'alts',alts)

# --- chips, search, days view
s=re.sub(r'(#morocco-tours-from-marrakech">.*?<b>)33(</b>)',r'\g<1>34\2',s,count=1,flags=re.S)
s=re.sub(r'(#morocco-tours-from-more">.*?<b>)5(</b>)',r'\g<1>6\2',s,count=1,flags=re.S)
one('Search 79 tours','Search 81 tours')
one("count+' private'+word","count+word+' of this length'")
one("singles.length+' private tours, one for each length'","'One tour for each of these lengths'")
rx(r'<p class="bsearch__empty" hidden>.*?</p>','<p class="bsearch__empty" hidden>Nothing found. Try one word, like Sahara, Fes or 5 days, or <a href="../day-trips.html">look at our day trips</a>.</p>')

# --- private or group
rx(r'(?<=<h2 id="tps-title">)Private or Shared Morocco Tour\?</h2>\s*<p class="tps-lead m-paras">.*?</p>\s*<p class="tps-lead m-paras">.*?</p>','Private or Group Tour in Morocco?</h2>\n        '+paras(
 '<b>On a private tour</b> the car is yours.','Leave later, stop for a photo, or stay longer in a village you like. It suits families, couples and anyone who dislikes a fixed timetable.',cls='tps-lead m-paras')+'\n        '+paras(
 '<b>On a group tour</b> you share a minibus and follow a set plan.','You pay less, and you may make friends on the way. Travelling alone on a small budget? Our '+L(U('3-day-marrakech-merzouga-group-tour'),'shared 3-day desert tour')+' is the one to take.','Every other tour on this page is private.',cls='tps-lead m-paras'))

# --- day trips
rx(r'<h2 id="tdt-title">.*?</h2>\s*<p class="tsec__lead m-paras">.*?</p>','<h2 id="tdt-title">Day Trips from Marrakech, Fes and Tangier</h2>\n        '+paras(
 'Only one day free? You can still leave the city and be back at your hotel the same evening.','You can also add a day trip before or after your tour. Just tell us when you write.',cls='tsec__lead m-paras'))
DT={'marrakech-agafay-desert-day-trip':'Bare stone hills only 40 minutes from the city. Ride a camel or a quad, have lunch at a camp and stay for sunset.',
'marrakech-atlas-mountains-day-trip':'Up to Imlil, under Mount Toubkal. Walk between walnut trees and Berber villages, then eat facing the mountains.',
'marrakech-to-ouzoud-waterfalls-day-trip':'The water falls about 110 metres in three steps. Follow the olive trees down to the pool and look out for wild monkeys.',
'marrakech-to-essaouira-day-trip':'A walled port on the Atlantic with blue boats and fresh fish. You have about five hours there, part of it with a local guide.',
'fes-volubilis-meknes-day-trip':'Roman floors at Volubilis, the hill town of Moulay Idriss, then the great gate of Meknes. All in one day from Fes.',
'tangier-to-chefchaouen-day-trip':'Two hours to the blue town. Walk the lanes with a local guide, then take your time over lunch before the road back.'}
for k,v in DT.items():
    p=rf'(<article class="htour htour--dt"><a class="htour__link" href="\.\./tours/{k}\.html">(?:(?!</article>).)*?htour__desc">).*?(</p>)'
    s,n=re.subn(p,lambda m:m[1]+v+m[2],s,flags=re.S); assert n==1,(k,n)

# --- booking
one('<h2 id="hhow-title">How Booking Works</h2>','<h2 id="hhow-title">How to Book a Morocco Tour Package</h2>')
one('From first message to first day, in four steps. Planning is free.','You pay nothing until you are happy with the plan.')
for a_,b_ in [('Tell us your trip','Send us your dates'),('On WhatsApp or by form: your dates, how many travellers and the places you dream of.','Write on WhatsApp or use the form. Say how many you are and which tour you like.'),
 ('Get your plan within 1 hour','Read your plan within 1 hour'),('Your private route day by day, with one clear price. Change anything you like, no obligation.','You get each day in writing, with one price for the whole trip. Ask for as many changes as you need.'),
 ('Secure your dates','Pay a small deposit'),('A small deposit of 20–30% by bank transfer reserves your driver, vehicle and nights.','Send 20–30% by bank transfer. We then hold your driver, your car and your rooms.'),
 ('Pay the rest on arrival','Meet us and pay the rest'),('The balance in cash or by card when you meet your driver. What we agree on is what you pay.','Pay in cash or by card when you arrive. The price is the one we agreed on.')]: one(f'>{a_}</',f'>{b_}</')
one('Free cancellation up to 24 hours before your tour starts. <a href="../terms.html">Read the terms</a>','Plans change. You can cancel free of charge until 24 hours before the start. <a href="../terms.html">See our terms</a>')
one('Prefer email? Send the form','Or write to us by email')

# --- enquiry + FAQ
rx(r'(?<=<h2 id="tf-enq-title">Send an Enquiry</h2>)\s*<p class="tsec__lead m-paras">.*?</p>','\n            '+paras('Give us your dates and the cities you fly in and out of.','We answer with the tours that fit.',cls='tsec__lead m-paras'))
one('Your details stay with our team only.','Only our own team reads your message.')
one('<h2 id="tfaq-title">Questions Before You Book</h2>','<h2 id="tfaq-title">Morocco Tour Packages FAQ</h2>')
Q=[('How much does a Morocco tour package cost?','It depends on your dates, your hotels and how many you are. The more people share the car, the less each one pays. Every tour page shows a starting price per person.'),
('Are your Morocco tours all inclusive?','Not fully. Your car, driver-guide, nights, breakfasts and most dinners are covered. Lunches, drinks, entrance fees, tips and flights are extra. Each tour page has the exact list.'),
('How many days do you need for a tour of Morocco?','Three days are enough for the dunes and back. One week adds the old cities. With about ten days you can also see Chefchaouen and slow down. Merzouga in two days is possible, but the drives are long.'),
('Which Morocco tour is best for a first visit?',f'With ten days, take the {L(U("10-days-morocco-journey"),"10-day tour from Casablanca")}. With only three or four, choose a desert tour from Marrakech or Fes.'),
('Where should I start my Morocco tour?','Start in the city where your flight or ferry arrives. If you can, fly home from another city. A one-way tour saves a long drive back, and we can change the start or the end for you.'),
('How long are the drives?','Marrakech to Merzouga takes 9 to 10 hours, and Fes to Merzouga about 8. We break the road with stops. If you prefer short days, add one night in the Dades Valley or in Ouarzazate.'),
('Can I change a tour package?','Yes. Add a night, skip a stop or choose better hotels. Tell us before you book, and we send a new plan with its price.'),
('How do I pay for my tour?','You send a deposit of 20–30% by bank transfer. You pay the rest when you arrive, in cash or by card. You never need to send the full price before the trip.'),
('Will the driver take us to shops?','Only if you ask. We do not make commission stops at carpet or spice shops. If you want a souk or a women’s cooperative, your driver-guide will plan it.'),
('When is the best time to visit Morocco?','March to May and September to November are the most comfortable. In 2027, Ramadan runs from about 8 February to 9 March. On 2 August 2027, a total solar eclipse crosses Tangier and Chefchaouen, so book the north early.'),
('Can we bring children?',f'Yes. Child seats are free to ask for, and you decide when to stop. The {L(U("6-day-morocco-family-tour-marrakech-merzouga"),"6-day family tour")} has a full day in the dunes without a long drive.')]
Q[-1]=('Can we bring children?',Q[-1][1].replace('Child seats are free to ask for','We bring child seats if you ask'))
IC='<span class="hfaq-item__ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg></span>'
items='\n'.join(f'          <details class="hfaq-item"{" open" if i==0 else ""}>\n            <summary><h3>{a}</h3>{IC}</summary>\n            <div class="hfaq-item__a"><p>{b}</p></div>\n          </details>' for i,(a,b) in enumerate(Q))
rx(r'<div class="hfaq__list">.*?</details>\s*</div>(?=\s*<div class="hdest__more hfaq__more">)','<div class="hfaq__list">\n'+items+'\n        </div>')
plain=lambda x:html.unescape(re.sub('<[^>]+>','',x))
B='https://moroccotourshub.com/tours/'
seen=[]; 
for m in re.finditer(r'<article class="htour"[^>]*><a class="htour__link" href="\.\./tours/([^"]+)\.html">.*?htour__title">(.*?)</h3>',s,re.S):
    if m[1] not in [x[0] for x in seen]: seen.append((m[1],html.unescape(m[2])))
dump=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":plain(b)}} for a,b in Q]}
col={"@context":"https://schema.org","@type":"CollectionPage","name":"Morocco Tour Packages","description":D,"url":B+"index.html","mainEntity":{"@type":"ItemList","numberOfItems":len(seen),"itemListElement":[{"@type":"ListItem","position":i+1,"name":t,"url":B+k+".html"} for i,(k,t) in enumerate(seen)]}}
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://moroccotourshub.com/"},{"@type":"ListItem","position":2,"name":"Tours","item":B+"index.html"}]}
rx(r'<script type="application/ld\+json">\{"@context":"https://schema\.org","@type":"FAQPage".*?</script>','\n  '.join(map(dump,(faq,col,bc))))
s,n=re.subn(r'("description":\s*")Private Morocco tours and custom[^"]*"',r'\1Local Moroccan agency for private tours of 2 to 21 days: the Sahara, the old cities, the mountains and the coast."',s); print('agency desc',n)
print('unique tours',len(seen))

# --- banner
one('Couldn’t Find the Right Tour?','Ask for a Custom Morocco Tour')
one('Tell us your dates and ideas, and we’ll design a private tour around them.','None of these is quite right? Send us your dates and the places you want to see, and we will write the route with you.')
open(F,'w',encoding='utf8',newline='').write(s.replace('\n',NL))
