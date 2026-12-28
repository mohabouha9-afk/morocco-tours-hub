# Travel tips post, 2026-12-28. Takes the get-around post as shell. Run once, never again after text fixes.
import re,json,os,sys
from PIL import Image
PH=sys.argv[1]
F='blog/morocco-travel-tips-first-time-visitors.html';SRC='blog/how-to-get-around-morocco.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='marrakech-medina-gate-hero.webp';HALT='Morocco travel tips for first-time visitors: a medina gate in the red walls of Marrakech'
TITLE='Morocco Travel Tips for First-Time Visitors: What to Know'
H1='Morocco Travel Tips for First-Time Visitors'
DESC='Morocco travel tips for first-time visitors: entry rules, cash, SIM cards, tap water, Fridays, Ramadan 2027 and how to reach your riad on day one.'
FT='blog/best-morocco-itinerary-first-time-visitors.html';D7='tours/7-days-morocco-tour.html';AT='tours/marrakech-airport-transfer.html';FA='tours/fes-airport-transfer.html'
SF='blog/is-morocco-safe-for-tourists.html';TP='blog/tipping-in-morocco.html';BU='blog/morocco-travel-budget.html';PK='blog/what-to-pack-for-morocco.html';WR='blog/what-to-wear-in-morocco.html';GA='blog/how-to-get-around-morocco.html';FE='blog/best-things-to-do-in-fes.html';MM='blog/best-things-to-do-in-marrakech.html'
UKE='https://www.gov.uk/foreign-travel-advice/morocco/entry-requirements';UKS='https://www.gov.uk/foreign-travel-advice/morocco/safety-and-security'
USA='https://travel.state.gov/en/international-travel/travel-advisories/morocco.html';CAN='https://travel.gc.ca/destinations/morocco'
CDC='https://wwwnc.cdc.gov/travel/destinations/traveler/none/morocco';CDF='https://wwwnc.cdc.gov/travel/page/food-water-safety';NTH='https://travelhealthpro.org.uk/country/149/morocco'
GMT='https://www.newarab.com/news/morocco-turns-back-clock-permanent-return-gmt';OC='https://www.oc.gov.ma/sites/default/files/reglementation/pdf/2026-01/IGOC%202026.pdf'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
x=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
def p(*s):return f'<p>{s[0]}</p>' if len(s)==1 else '<p class="m-paras">'+' '.join(f'<span>{z}</span>' for z in s)+'</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
note=lambda b,t:f'<div class="note-callout" role="note"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg><div><b>{b}</b><p>{t}</p></div></div>'
B=[
p('The Morocco travel tips that matter most for first-time visitors are simple. Take dirhams from a bank machine when you land, drink bottled water, and know how you will reach your riad.','That last one surprises people. The car stops at the medina gate, and the final part is on foot. So this guide starts before your flight and follows you to the door.'),
h2('before-you-go','Before You Go to Morocco: Passport, Visa and Bookings'),
p('Citizens of the UK, the US, Canada and Australia need no visa for a holiday of up to 90 days. The date in your passport is what you should check first.'),
UL('<strong>UK passport:</strong> valid for at least '+x(UKE,'3 months after you arrive')+'.',
'<strong>US passport:</strong> valid for '+x(USA,'6 months when you enter')+', with a blank page.',
'<strong>Canadian passport:</strong> valid for '+x(CAN,'6 months after the day you plan to leave')+'.',
'<strong>Another passport:</strong> ask the Moroccan consulate in your country before you pay for flights.'),
p('Leave your drone at home. You need a permit from the aviation authority, and without it customs can keep the drone.','Two things are worth booking early: a riad you really want, and Majorelle Garden in Marrakech. We take the 08:00 entry there, as we explain in our '+a(MM,'Marrakech guide')+'.'),
p('Your suitcase has its own page: see '+a(PK,'what to pack for Morocco')+' and '+a(WR,'what to wear')+' in each month.'),
h2('arrival','Arriving in Morocco: Your First Hours, Step by Step'),
p('Do these five things in this order. The first four happen inside or just outside the airport.'),
T(['Step','What to do','Good to know'],[
['1. Passport control','Have the name and address of your first hotel ready','Look for the entry stamp before you walk away'],
['2. Cash','Use a bank machine, not the exchange desk','Up to 2,000 MAD at a time on most machines'],
['3. Phone','Buy a SIM, or switch on your eSIM','About 100 to 200 MAD for a normal trip'],
['4. Car','Meet your driver, or agree the taxi price first','15 to 25 minutes to the Marrakech medina'],
['5. Medina gate','Walk the last part with someone who knows the door','Cars cannot enter most old streets']]),
p('The paper arrival card is gone at the airports since 2019. The stamp still matters: the UK government says some visitors had problems leaving without one.'),
fig('marrakech-red-medina-lane-fig.webp','Narrow lane between red walls in the Marrakech medina, with painted plates on one side'),
p('Many riads have a plain door and a small sign, in a lane that looks like the one before it. At night, with bags, it is hard to find alone.','So write to your riad the day before. Ask which gate to use, and who will meet you there. Save the map on your phone while you still have Wi-Fi.'),
p('If we drive you, the driver waits in arrivals with your name on a sign. He parks at the closest gate and walks with you to the door.','We do this from '+a(AT,'Marrakech airport')+' and from '+a(FA,'Fes airport')+'.'),
note('If someone says your riad is closed','Keep walking and call the riad. It is an old trick to take you to another place. The others are in our guide to '+a(SF,'safety and scams in Morocco')+'.'),
h2('money','Cash, Cards and ATMs in Morocco'),
p('The money is the Moroccan dirham, written MAD or DH. In late December 2026, one euro is about 11 dirhams and one US dollar about 10.','You cannot really buy dirhams at home. The '+x(OC,'Moroccan exchange office')+' lets you carry only 2,000 MAD in or out.'),
UL('<strong>At the machine:</strong> many banks add a fee for foreign cards, often about 35 MAD. Take a larger amount once, not a little every day.',
'<strong>If the screen offers your own currency:</strong> refuse, and choose dirhams. Your own bank usually gives a better rate.',
'<strong>Where cards work:</strong> hotels, good restaurants and city shops. Souks, taxis and small cafés want cash.',
'<strong>Small notes:</strong> pay the bigger bills with your 200 MAD notes. Keep the 20s and the coins for taxis and tea.'),
p('Going to the desert? Take your cash in the city, or in Erfoud or Rissani at the latest. Do not count on a machine in Merzouga.','Keep one receipt from the bank or the exchange desk. You may need it to change your last dirhams at the airport.'),
p('How much you need is in our '+a(BU,'Morocco travel budget')+'. When to leave a tip, and when not to, is in '+a(TP,'tipping in Morocco')+'.'),
h2('phone','SIM Cards, eSIM and Signal in the Desert'),
p('Maroc Telecom, Orange and inwi all sell SIM cards and eSIMs to visitors. Buy at the airport or in a phone shop in town, and bring your passport.','For a week of maps and messages, 10 to 20 GB is plenty.'),
UL('<strong>eSIM:</strong> buy it before you fly if your phone accepts one. You have internet before you reach the baggage belt.',
'<strong>WhatsApp:</strong> install it. Riads, drivers and guides in Morocco use it more than email.',
'<strong>Maps:</strong> download the city for offline use. In the narrowest lanes the blue dot jumps, so look for the next big gate or square.'),
p('In Merzouga village the signal is good. Between the dunes it is weak, and at some camps there is none.','Tell your family before the camp night, and send the photos the next morning.'),
h2('tap-water','Can You Drink the Tap Water in Morocco?'),
p('We advise you not to. City water is treated and many Moroccans drink it, but a visitor’s stomach is not used to it. Drink sealed bottled water or use a filter bottle.'),
fig('moroccan-tea-tray-fig.webp','Silver teapot, blue sugar bowl and tea glasses on a round tray'),
UL('<strong>Teeth:</strong> use bottled water if your stomach is sensitive.',
'<strong>Ice and salad:</strong> fine in a good hotel for most guests. On the road, leave them. The '+x(CDF,'US health agency')+' gives the same advice for places with unsafe water.',
'<strong>Hot food:</strong> eat what is cooked in front of you or arrives steaming. A tagine that boiled for two hours is a safe lunch.',
'<strong>Mint tea:</strong> say yes. The water has been boiled.'),
p('If you do get ill, rest, drink water with rehydration salts and ask at a pharmacy. You see them in every town, under a green sign.'),
h2('fridays-ramadan','Opening Hours, Fridays and Ramadan 2027'),
p('Friday is the day to plan around. The big prayer is at midday, and many shops in the old towns close for some hours. In the Fes medina, many stay closed all day.','Marrakech changes less. If your only day in Fes is a Friday, start early and read '+a(FE,'what stays open in Fes')+'.'),
UL('<strong>Ramadan 2027:</strong> about 8 February to 9 March. Some cafés close by day and monuments shorten their hours.',
'<strong>Eid al-Fitr:</strong> about 10 March, at the end of Ramadan. Expect closed shops for a day or two, and full trains.',
'<strong>Eid al-Adha:</strong> about 16 or 17 May. It is the biggest family feast of the year, and small restaurants can stay closed for several days.'),
p('The moon decides the exact dates, so they can move by a day. Ramadan is still a good time to come. You will find lunch in hotels and visitor restaurants, and the streets are full after sunset.','Just do not eat, drink or smoke in the street by day.'),
note('Morocco changed its clock','Since 20 September 2026, '+x(GMT,'Morocco stays on GMT all year')+'. That is London time in winter and one hour less in summer. Older guides still say GMT+1, so check your flight time on the ticket.'),
h2('dos-and-donts','Dos and Don’ts in Morocco'),
p('Moroccans are patient with visitors. Nobody expects you to know every custom, and these few cover most situations.'),
UL('<strong>Do say hello first.</strong> In a shop, a taxi or a café, “salam alaikum” comes before the question.',
'<strong>Do ask before you photograph a person.</strong> If the answer is no, smile and put the phone down.',
'<strong>Do eat and give with your right hand,</strong> above all when you share one dish.',
'<strong>Don’t photograph police, soldiers or their buildings.</strong> It is against the law.',
'<strong>Don’t walk into a mosque.</strong> Most are only for Muslims. The Hassan II Mosque in Casablanca is the great exception, with guided visits.',
'<strong>Don’t kiss in the street.</strong> Holding hands is fine for a couple. Sex between people of the same sex is illegal, so read the '+x(UKS,'official advice')+' if this concerns you.'),
h2('bargaining','Bargaining in the Souk'),
p('Bargain for carpets, lamps, bags and leather. Do not bargain for food, bottled water, or anything with a price label.'),
fig('marrakech-souk-paintings-stall-fig.webp','Stalls with paintings, scarves and baskets under a cloth roof in a Marrakech souk'),
UL('Ask the price in two or three shops before you want anything.',
'Decide what the thing is worth to you, and offer less than that.',
'Say a number only if you are ready to pay it. When the seller agrees, you have bought it.',
'If the price stays high, say thank you and leave. Often you are called back.'),
p('Tea in a shop is not a contract. You can drink it, look at twenty carpets and leave with none. Saying no politely is enough.','Most people feel tired of selling on the first day and relaxed on the third. If you can, buy at the end of the trip.'),
h2('useful-words','Useful Words in Moroccan Arabic'),
p('Moroccan Arabic is called Darija. Six words are enough for a first trip, and they change how people answer you.'),
T(['Say','It means','When'],[
['Salam alaikum','Hello','Every time you enter a place'],
['Shukran','Thank you','Always'],
['La, shukran','No, thank you','To sellers and false guides. Say it once and keep walking'],
['Bsh-hal?','How much?','Before you buy, ride or sit down'],
['Bezzaf','Too much','When you hear the price'],
['Afak','Please','With any request']]),
p('In the Atlas and around Merzouga, many people speak Amazigh at home. They also speak Darija, and they will like that you tried.'),
p('Now the route. If you have not chosen one, start with our '+a(FT,'9-day itinerary for a first trip')+'. The part from Marrakech to Fes is our '+a(D7,'7-day private tour')+', from €920 per person.','If you prefer to travel alone, see '+a(GA,'how to get around Morocco')+' by train and bus.'),
]
FAQ=[
('Do people speak English in Morocco?','In hotels, riads and shops for visitors, usually yes. In taxis, small towns and pharmacies, French helps more. In Tangier and Chefchaouen many people speak Spanish. A translation app with the language saved offline solves the rest.'),
('Can you drink alcohol in Morocco?','Yes, in licensed hotels, bars and restaurants, and from licensed shops. Drinking in the street is illegal. Many riads and small restaurants serve none, so ask before you book if a glass of wine with dinner is important to you.'),
('Can unmarried couples share a hotel room in Morocco?','Foreign couples normally can, and hotels rarely ask. UK travel advice says the rule does not generally apply to visitors. It is different if one of you is Moroccan. In that case, ask the hotel before you pay.'),
('Are there toilets on the road in Morocco?','Yes, in cafés and petrol stations. Some are squat toilets, and paper is often missing. Carry tissues and small coins, because public toilets cost 2 to 5 MAD. On our tours, tell the driver and we stop at the next good café.'),
('Do I need vaccines for Morocco?','No vaccine is required for most visitors. US and UK health advice both mention hepatitis A for people who are not protected. They differ on typhoid. Ask your doctor or a travel clinic some weeks before you leave.'),
]
FH,FI='Morocco Travel Tips FAQ','tips-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+f'\n        <p class="dt-acc__note">Health sources: {x(CDC,"CDC, Morocco page")} and {x(NTH,"TravelHealthPro, Morocco page")}, checked in December 2026.</p>\n      </section>'
TOC.append((FI,FH))
rd=lambda f:open(f,encoding='utf8',newline='').read()
s=rd(SRC).replace('\r\n','\n')
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl);assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
for u in set(re.findall(r'href="\.\./([^"#]+)"',art)):assert os.path.exists(u),u
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
asd=re.search(r'<aside>.*?</aside>',s,re.S)[0]
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S);assert len(uls)==2
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S)[0]
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(D7,'7-Day Tour, Marrakech to Fes'),(AT,'Marrakech Airport Transfer'),(FA,'Fes Airport Transfer')]))
asd=asd.replace(uls[1],rel(uls[1],[(FT,'First-Time Morocco Itinerary'),(SF,'Is Morocco Safe for Tourists?'),(BU,'Morocco Travel Budget')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
OH='marrakech-train-station-hero.webp'
sub(r'<img src="/assets/images/'+re.escape(OH)+r'"[^>]*>',f'<img src="/{I}{HERO}" alt="{HALT}" width="1500" height="1000" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}marrakech-covered-souk-banner.webp" alt="Covered souk street with brass lamps and bags in Marrakech" width="1400" height="933" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 18 April 2026 · Updated 28 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your First Trip to Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Tell us your dates, who is coming and what worries you. We answer with a route, the hours on the road and a clear price.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=old['description']
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'morocco travel tips for first-time visitors, things to know before going to morocco, first time in morocco, dos and donts in morocco, what to avoid in morocco',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-04-18',dateModified='2026-12-28',mainEntityOfPage=url)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
s=head+body
for w in('get-around','Get Around','train-station','2026-04-09','Transport'):print(w,s.count(w))
out={F:s}
b=rd('blog.html');k=b.index('href="'+F+'"');e=b.index('</article>',k);c=b[k:e]
c2=re.sub(r'<img src="/assets/images/souk-painted-tagines-doors\.jpg"[^>]*>',f'<img src="/{I}{HERO}" alt="Medina gate in the red walls of Marrakech" width="1500" height="1000" loading="lazy">',c)
c2=re.sub(r'(<p class="htour__desc">)[^<]*(</p>)',lambda m:m[1]+'From the airport to the riad door: passport rules, cash, SIM cards, tap water, Fridays, Ramadan 2027, and six words to learn before you fly.'+m[2],c2)
assert HERO in c2 and 'six words' in c2;out['blog.html']=b[:k]+c2+b[e:]
m=rd('sitemap.xml');o=url+'</loc><lastmod>2026-11-09';assert m.count(o)==1;out['sitemap.xml']=m.replace(o,url+'</loc><lastmod>2026-12-28')
def crop(src,dst,w,h,cy=.5,q=80):
    im=Image.open(next(os.path.join(PH,f) for f in os.listdir(PH) if f.startswith(src))).convert('RGB')
    W,H=im.size;r=w/h
    if W/H>r:nw=int(H*r);im=im.crop(((W-nw)//2,0,(W-nw)//2+nw,H))
    else:nh=int(W/r);t=int((H-nh)*cy);im=im.crop((0,t,W,t+nh))
    im=im.resize((w,h),Image.LANCZOS)
    while 1:
        im.save(I+dst,'WEBP',quality=q,method=6)
        if os.path.getsize(I+dst)<(195000 if 'hero' in dst else 145000):break
        q-=5
    print(dst,os.path.getsize(I+dst),q)
for d in (HERO,'marrakech-red-medina-lane-fig.webp','moroccan-tea-tray-fig.webp','marrakech-souk-paintings-stall-fig.webp','marrakech-covered-souk-banner.webp'):assert not os.path.exists(I+d),d
crop('1613169465179',HERO,1500,1000);crop('1705765281523','marrakech-red-medina-lane-fig.webp',900,600);crop('1518439532222','moroccan-tea-tray-fig.webp',900,600);crop('1779050527960','marrakech-souk-paintings-stall-fig.webp',900,600);crop('1772580310425','marrakech-covered-souk-banner.webp',1400,933)
for f,t in out.items():open(f,'w',encoding='utf8',newline='').write(t)
print('written',list(out),len(TITLE),len(DESC))
for q,z in FAQ:print(len(z.split()),q)
