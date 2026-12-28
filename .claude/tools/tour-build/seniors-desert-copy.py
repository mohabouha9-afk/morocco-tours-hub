# Sahara desert tour for seniors (NEW post), 2026-12-28. Takes the May post as shell. Run once, never again. Page hand-edited after this script.
import re,json,os,sys
from PIL import Image
F='blog/sahara-desert-tour-for-seniors.html';SRC='blog/morocco-in-may.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='morocco-straight-road-banner.webp';HALT='Straight paved road across a wide desert plain in Morocco, the long part of a Sahara desert tour for seniors'
TITLE='Sahara Desert Tour for Seniors: Is It Too Hard at 70?'
H1='Sahara Desert Tour for Seniors: Is It Too Hard?'
DESC='Most older travellers can do it. The long road is the hard part, not the camel. Compare the easiest routes, the camp night and who should not go.'
E3='tours/3-day-errachidia-to-merzouga-desert-tour.html';E4='tours/4-day-errachidia-to-merzouga-desert-tour.html';E5='tours/5-day-errachidia-to-marrakech-desert-tour.html'
M4='tours/4-day-marrakech-to-merzouga-desert-tour.html';M5='tours/5-day-marrakech-to-fes-sahara-desert-tour.html';F4='tours/4-day-fes-desert-tour.html'
EH='tours/morocco-tours-from-errachidia.html';LC='tours/merzouga-luxury-desert-camp.html';AO='tours/agafay-desert-camp-overnight.html';AD='tours/marrakech-agafay-desert-day-trip.html'
CT='blog/camel-trekking-in-merzouga.html';SL='blog/sleeping-in-a-sahara-desert-camp.html';BS='blog/best-time-to-visit-sahara-desert.html';ES='destinations/essaouira.html'
NH='https://www.nhs.uk/conditions/deep-vein-thrombosis-dvt/';GH='https://www.gov.uk/foreign-travel-advice/morocco/getting-help';GI='https://www.gov.uk/foreign-travel-advice/morocco/health'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
x=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
def p(*s):return f'<p>{s[0]}</p>' if len(s)==1 else '<p class="m-paras">'+' '.join(f'<span>{z}</span>' for z in s)+'</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
CAT=re.search(r'article__cat">([^<]*)',open('blog/morocco-travel-guide-families.html',encoding='utf8').read())[1]
B=[
p('No, for most older travellers it is not too hard. The camel worries people most, but you can skip it. The road is the real test.','You can see it in our own day plans. The camel ride takes about one hour. The drive from Fes takes about nine.'),
p('So choose your route by its longest day in the car. This guide shows the easiest ones, the camp night, and when to choose another trip.'),
h2('too-hard','Is a Sahara Desert Tour Too Hard for Older Travellers?'),
p('Your age matters less than three simple things. If you can do these, you can enjoy a private tour to Merzouga:'),
UL('<strong>Sit in a car for two to five hours a day,</strong> with stops to stand up and walk.',
'<strong>Walk a short way on soft sand,</strong> slowly and with help. The high dune is a choice, not a duty.',
'<strong>Sleep one night away from a town,</strong> about two hours from the regional hospital.'),
p('Is one of them a problem? Do not cancel the trip yet. Each one has a solution below. With a heart, lung, back or joint condition, show your doctor the day plan first.'),
h2('shortest-drives','Which Desert Route Has the Shortest Drives?'),
p('A tour from Errachidia, the closest airport to the dunes. The table uses our own day plans for Merzouga, the village beside the Erg Chebbi dunes.'),
T(['Private tour','Longest day on the road','Price from','Nights by the dunes'],[
[a(E3,'3 days from Errachidia'),'About 2.5 hours','€340','2'],
[a(E4,'4 days from Errachidia'),'About 4.5 hours','€485','2'],
[a(E5,'5 days, Errachidia to Marrakech'),'About 5.5 hours','€630','2'],
[a(M4,'4 days from Marrakech'),'6 to 7 hours','€485','1'],
[a(M5,'5 days, Marrakech to Fes'),'8 to 9 hours','€630','2'],
[a(F4,'4 days from Fes'),'About 9 hours','€485','2']]),
p('Prices are per person. The number of days can mislead you: four days from Fes is harder on the body than three days from Errachidia.'),
p('Already booked your flights to Marrakech or Fes? These changes make the road easier:'),
UL('<strong>From Marrakech:</strong> never do it in one day. Sleep in the Dades Valley, as our tours do.',
'<strong>From Fes:</strong> ask us about an extra night in Midelt, where we stop for lunch. We tell you the price before you book.',
'<strong>In the car:</strong> it is a private tour, so you say when we stop. Ask for a break every hour.',
'<strong>Which desert:</strong> choose Merzouga. The road is paved all the way. Erg Chigaga starts with two hours of bumps.'),
p(f'The hourly break is more than comfort. The {x(NH,"NHS")} says blood clots are more likely over 60, and on journeys of more than four hours. It advises water, loose clothes and walking when you can.'),
h2('fly-to-errachidia','Flying to Errachidia Instead of Driving'),
p('Errachidia airport is about two hours by road from Merzouga. You fly over the Atlas and miss the mountain pass.'),
p('Royal Air Maroc flies there from Casablanca. There is one catch. In winter 2026-27 the plane lands around 23:00, and the flight back leaves around 06:15.'),
UL('<strong>When you land:</strong> sleep in Errachidia. Your driver takes you to the dunes after breakfast, in daylight.',
'<strong>When you leave:</strong> spend the last night in Errachidia, about ten minutes from the airport.',
'<strong>To avoid the early flight:</strong> finish in Marrakech with the 5-day tour. The way back is split over three days.'),
p('Airlines change these times. Send us the flight before you pay for it, and we check it with your tour. See also our page on '+a(EH,'desert tours from Errachidia')+'.'),
h2('camel','Do You Have to Ride a Camel?'),
p('No. A 4×4 can take you to our Merzouga camps. You arrive for the same dinner, the same stars and the same sunrise.'),
p('The hard moments are getting on and getting off. The camel stands up and kneels down in big tilts. A bad back, hip or knee feels each one.'),
UL('<strong>One way only:</strong> ride in at sunset, and take the 4×4 back in the morning.',
'<strong>On foot:</strong> walk beside the camels for a few minutes, then go by 4×4.',
'<strong>Two groups:</strong> some of you ride and the others drive. You meet at the camp.'),
p('Tell us before the trip, not at the saddle. If you want to try, read '+a(CT,'how a Merzouga camel ride feels')+' first.'),
h2('camp-or-hotel','Desert Camp or Hotel for Seniors?'),
p('Choose the camp if you sleep well in new places. Choose a hotel in Merzouga if you get up often at night or feel the cold. Both are close to the dunes.'),
T(['What matters','Our Merzouga camps','Hotel in Merzouga'],[
['Toilet at night','Inside your own tent','Inside your room'],
['Winter cold','Heater in the luxury camp','Thick walls. Ask for heating'],
['Noise','Drums until about 23:00 in winter, midnight in summer','Usually quieter'],
['Underfoot','Sand around the tents','Firm floors'],
['Getting there','4×4 or camel','By car']]),
fig('luxury-camp-car-beside-tents-fig.webp','White tents of a Merzouga desert camp from above, with a car parked beside the largest tent'),
p('No camp website we read gives the height of the bed or the walk from the car. So send us your list: a high bed, no steps, a tent close to the 4×4. We ask the camp, and you get the answer before you pay.'),
p('Our '+a(LC,'luxury camp in Merzouga')+' costs from €150 per person. With two nights, you can do both: one in the camp and one in a hotel. Most tours in the table already do this.'),
h2('best-months','Best Months for Older Travellers'),
p('Come in April or October. Days are about 29 °C in Merzouga, and nights are 15 to 17 °C. You need no heater and no air conditioning.'),
UL('<strong>March and November:</strong> cooler, about 25 and 23 °C by day. Nights drop to about 10 °C.',
'<strong>December to February:</strong> sunny days, but nights of 4 to 7 °C. Take the heated tent or a hotel.',
'<strong>June to August:</strong> 38 to 42 °C by day. We advise older guests not to go then.'),
p('These are ten-year averages. Our guide to the '+a(BS,'best time to visit the Sahara')+' has every month in one table.'),
h2('medical-help','Hospitals and Medical Help near Merzouga'),
p('Merzouga has no hospital. The regional public hospital, Moulay Ali Cherif, is in Errachidia. That is about 120 km away, or two hours by road.'),
p(f'For an ambulance in Morocco, dial 150. For the gendarmerie, who work outside the cities, dial 177. Both numbers come from the {x(GH,"UK government")}.'),
p('This is how we ask older guests to prepare:'),
UL('<strong>Keep your medicine with you.</strong> On most tours, big bags stay in the car when you go to the camp. Put pills, glasses and a small torch in the small bag.',
'<strong>Write one page:</strong> your conditions, your medicines and a family phone number. Give your driver a copy.',
'<strong>Bring extra medicine</strong> for some days, in case a flight changes.',
'<strong>Tell us early.</strong> If you feel unwell in the afternoon, say so then. It is easier to change the plan before you go to the camp.'),
h2('who-should-not-go','Who Should Not Go, and What to Do Instead'),
p('Sometimes the honest answer is another trip. In these cases, we would not send you to Merzouga:'),
UL('<strong>Your doctor wants you close to a hospital.</strong> Choose the Agafay desert, about 40 minutes from Marrakech. It is stone desert, without high dunes. You can go for '+a(AD,'a day')+' or stay for '+a(AO,'one night in a camp')+'.',
'<strong>Two hours in a car already hurts.</strong> Agafay is again the better choice.',
'<strong>You can only travel in July or August.</strong> Go to the coast. '+a(ES,'Essaouira')+' stays much cooler than the desert.',
'<strong>You have only one free night from Marrakech.</strong> The road to Merzouga is too long for that. Wait until you have four days.'),
fig('traveller-fossil-seller-desert-fig.webp','Grey-haired traveller looking at fossils with a local seller at the edge of the Sahara dunes'),
p('For everyone else, the desert does not ask for speed. Tea with a nomad family, fossils in Erfoud and a sunset from the foot of the dune need no climbing.'),
]
FAQ=[
('Can a wheelchair user visit the Merzouga dunes?','Deep sand stops most wheels, so the dunes are difficult. You can see them from the village and from hotels at the edge of the sand. Tell us what you can do, and we say honestly if it works.'),
('Can I use a CPAP machine in a desert camp?','Ask us before you book. In simpler camps, the power can go off during the night. If you need it every night, a hotel in Merzouga is the safer choice.'),
('How do I keep medicine cool on a desert tour?','Bring a small insulated bag, and ask your pharmacist how long it stays cool. Never leave medicine in a parked car. Tell us, and we ask your hotel or camp about a fridge.'),
('What travel insurance do older travellers need for the Sahara?','Choose a policy that covers treatment in Morocco and medical evacuation. Tell the insurer about every health condition. Check that a camel ride is covered if you want one.'),
('Can grandparents and grandchildren do the same desert tour?','Yes. The children can ride camels while the grandparents go by 4×4, and you all meet at the camp. Choose two nights by the dunes, so nobody has to rush.'),
]
FH,FI='Sahara Desert Tour for Seniors FAQ','seniors-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+f'\n        <p class="dt-acc__note">Insurance advice: {x(GI,"UK government, Morocco health page")}, read in December 2026.</p>\n      </section>'
TOC.append((FI,FH))
assert not os.path.exists(F),'already built'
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
asd=asd.replace(uls[0],rel(uls[0],[(E4,'4-Day Tour from Errachidia'),(E5,'5-Day Tour, Errachidia to Marrakech'),(LC,'Luxury Camp in Merzouga')]))
asd=asd.replace(uls[1],rel(uls[1],[(CT,'Camel Trekking in Merzouga'),(SL,'Sleeping in a Desert Camp'),(BS,'Best Time for the Sahara')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
OH='kelaat-mgouna-kasbah-green-valley-hero.webp'
sub(r'<img [^>]*'+re.escape(OH)+r'"[^>]*>',f'<img src="/{I}{HERO}" alt="{HALT}" width="1400" height="933" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}moroccan-desert-dunes-shrubs-banner.webp" alt="Low sand dunes with green shrubs in the Moroccan desert" width="1400" height="933" loading="lazy">')
assert s.count('Best Time</span>')==2;s=s.replace('Best Time</span>',CAT+'</span>')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 28 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan an Easier Sahara Tour'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Tell us your age, your dates and what worries you: the road, the camel or the night. We answer with a day plan that fits you, and a clear price.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'sahara desert tour for seniors, morocco desert tour for seniors, merzouga without a camel, camel ride with a bad back, errachidia airport to merzouga',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-12-28',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
s=head+body
def crop(src,dst,w,h,cy=.5,q=80):
    im=Image.open(src).convert('RGB');W,H=im.size;r=w/h
    if W/H>r:nw=int(H*r);im=im.crop(((W-nw)//2,0,(W-nw)//2+nw,H))
    else:nh=int(W/r);t=int((H-nh)*cy);im=im.crop((0,t,W,t+nh))
    im=im.resize((w,h),Image.LANCZOS)
    while 1:
        im.save(I+dst,'WEBP',quality=q,method=6)
        if os.path.getsize(I+dst)<(195000 if 'hero' in dst else 145000):break
        q-=5
    print(dst,os.path.getsize(I+dst)//1024,'KB q',q)
crop(I+'luxury-camp-aerial.webp','luxury-camp-car-beside-tents-fig.webp',900,600,cy=1.0)
crop(I+'sahara-fossils-guide.jpg','traveller-fossil-seller-desert-fig.webp',900,600)
open(F,'w',encoding='utf8',newline='').write(s)
print(len(TITLE),len(DESC),'May left:',[m for m in re.findall(r'.{25}\bMay\b.{15}',body)][:12])
