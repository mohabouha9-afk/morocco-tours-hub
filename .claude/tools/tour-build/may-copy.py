# Morocco in May post (NEW), 2026-12-28. Takes the April post as shell. Run once, never again after text fixes.
# NOTE: the page was hand-edited after this script (phone line lengths). Never re-run.
# usage: python may-copy.py PHOTO_DIR
import re,json,os,sys
from PIL import Image
F='blog/morocco-in-may.html';SRC='blog/morocco-in-april.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='kelaat-mgouna-kasbah-green-valley-hero.webp';HALT='Old earth kasbah above the green valley of Kelaat M’Gouna, the rose town, in Morocco in May'
TITLE='Morocco in May: Weather, Best Weeks and Desert Heat'
H1='Morocco in May: Weather and Desert Heat by Week'
DESC='Marrakech is about 30 °C in May and Merzouga 33 °C. See which weeks suit the desert, when the roses bloom, and what Eid al-Adha changes in May 2027.'
M3='tours/3-days-desert-tour-marrakech-to-merzouga.html';M7='tours/7-days-morocco-tour.html';AT='tours/marrakech-atlas-mountains-day-trip.html';TK='tours/toubkal-2-day-trek-from-marrakech.html';ES='tours/marrakech-to-essaouira-day-trip.html'
BT='blog/best-time-to-visit-morocco.html';BS='blog/best-time-to-visit-sahara-desert.html';WR='blog/what-to-wear-in-morocco.html';CH='blog/best-things-to-do-in-chefchaouen.html';AP='blog/morocco-in-april.html';LX='blog/luxury-vs-standard-desert-camp.html'
OM='https://open-meteo.com/en/docs/historical-weather-api';NV='https://aa.usno.navy.mil/data/MoonPhases';TH='https://travelhealthpro.org.uk/country/154/morocco'
GB='https://www.gov.uk/bank-holidays';TQ='https://telquel.ma/instant-t/2026/05/08/rose-a-parfum-une-production-previsionnelle-de-5-000-tonnes-en-2026_1988545/';ON='https://www.maroc.ma/fr/actualites/loncf-met-en-place-un-dispositif-special-aid-al-adha-1447';GM='https://medias24.com/2026/07/06/heure-legale-le-decret-actant-le-retour-au-gmt-publie-au-bulletin-officiel-1717173/'
CC='https://commons.wikimedia.org/wiki/File:Rose_fields_in_Kelaa_Mgouna.jpg';CL='https://creativecommons.org/licenses/by-sa/4.0/'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
x=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
def p(*s):return f'<p>{s[0]}</p>' if len(s)==1 else '<p class="m-paras">'+' '.join(f'<span>{z}</span>' for z in s)+'</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
B=[
p('Yes, Morocco in May is a good choice. Marrakech is about 30 °C by day, the north is drier than in April, and the roses are in bloom.','The desert needs more care. Merzouga is about 32 °C in early May and 35 °C at the end of the month.'),
p('So we put the Sahara first and the cooler places last. In 2027 there is one more date to plan around: Eid al-Adha, in the middle of the month.'),
h2('weather','Morocco Weather in May by Region'),
p('The coast stays mild, the mountains are pleasant, and the south is already hot. Rain is rare in the desert and on the Agadir coast.'),
T(['Place','Day / night','Rain days','Plan for'],[
['Marrakech','30 / 15 °C','4','Sights early, shade after lunch'],
['Fes','28 / 14 °C','5','Full days in the medina'],
['Chefchaouen','24 / 12 °C','7','Hill walks, a light jacket'],
['Merzouga (Sahara)','33 / 20 °C','1','Dunes at sunrise and sunset'],
['Essaouira','22 / 16 °C','2','Wind on most afternoons'],
['Agadir','24 / 16 °C','1','Beach days without strong heat'],
['Imlil (High Atlas)','21 / 10 °C','8','Walks in the morning']]),
p(f'These are averages for 2016 to 2025 from the {x(OM,"Open-Meteo weather archive")}. A rain day has at least 1 mm.','Single days can be much hotter. In those ten years, the hottest May day in Marrakech reached 43 °C. So ask your riad about air conditioning before you book.'),
h2('sahara-heat','Is the Sahara Too Hot in May?'),
p('No, not for most people. The afternoons are hot, but the evenings and mornings are pleasant. The big change comes in June.'),
T(['Merzouga','Day / night','Days of 38 °C or more'],[
['1 to 10 May','32 / 18 °C','3 in ten years'],
['11 to 20 May','33 / 20 °C','5 in ten years'],
['21 to 31 May','35 / 21 °C','1 or 2 every year'],
['June','38 / 24 °C','About 18 every year']]),
p('In the middle of May the sun rises in Merzouga at about 05:20 and sets at about 19:03. Build your day around those two times:'),
UL('<strong>Before 10:00:</strong> climb the dunes, walk or take photos. The sand is still cool.',
'<strong>From 12:00 to 16:00:</strong> stay out of the sun. Have lunch, use a pool or sit in the palm grove.',
'<strong>Near sunset:</strong> ride to the camp. On our tours a 4×4 can take you in place of the camel.',
'<strong>At night:</strong> about 20 °C is mild. If heat keeps you awake, choose our luxury camp. It has air conditioning at night. Here is how a '+a(LX,'luxury and a standard desert camp')+' compare.'),
fig('merzouga-4x4-dunes-dusk-fig.webp','4×4 on the Merzouga dunes at dusk, when the heat of a May day is over'),
p('Wind is the other thing to know. Merzouga gets gusts of 50 km/h or more on about 12 days in May. They often last a few hours, so bring a long scarf for your face.'),
p('Travelling with small children or older parents? Choose the first ten days of May, or stay by the coast.'),
h2('best-week','Which Week of May 2027 Should You Choose?'),
p('Our pick is 1 to 12 May. The desert is at its best for this month, the roses are in bloom, and you travel before Eid.'),
T(['Dates','What happens','Good for'],[
['1 to 10 May',f'Labour Day on the 1st, {x(GB,"UK bank holiday")} on the 3rd, Ascension Day on the 6th. New moon on the 6th','The Sahara, stars and roses'],
['11 to 15 May','Families prepare for Eid. Trains and roads get busy','Finishing the desert part by the 14th'],
['16 to 20 May','Eid al-Adha, about the 16th or 17th. Full moon on the 20th','A slow stay in one city'],
['21 to 31 May','Shops open again. UK bank holiday on the 31st','The north, the coast and the Atlas']]),
p(f'Ascension Day is a long weekend for many people in France and Germany, so book Marrakech early for 6 to 9 May. Moon dates come from the {x(NV,"US Naval Observatory")}.'),
p('With one free week in early May, our '+a(M7,'7-day tour from Marrakech to Fes')+' gives you two nights in Merzouga. It starts from €920 per person. With three days, take the '+a(M3,'3-day tour from Marrakech to Merzouga')+', from €340.'),
h2('rose-festival','Rose Festival in Kelaat M’Gouna'),
p('Kelaat M’Gouna is the rose town, on the road between Ouarzazate and the Dades Valley. The harvest runs from about mid-April to mid-May. The festival usually falls in the first half of May.'),
p(f'The 2027 dates are not announced yet. The last two festivals were on 5 to 8 May 2025 and {x(TQ,"7 to 10 May 2026")}. In 2023 it was earlier, from 26 to 29 April.'),
fig('kelaat-mgouna-rose-fields-fig.webp','Pink roses in the fields of Kelaat M’Gouna in Morocco, before the harvest'),
f'<p class="dt-acc__note">Photo: {x(CC,"مصطفى ملو, Wikimedia Commons")}, {x(CL,"CC BY-SA 4.0")}, cropped.</p>',
UL('<strong>For the festival:</strong> expect a rose market, music and a street parade. Rooms in the valley are few, so ask us before you book your flights.',
'<strong>For the flowers only:</strong> skip the festival and come in early May. Our 3-day tour to Merzouga already passes these fields. Tell us, and we plan time for a stop.',
'<strong>For the smell:</strong> come in the morning. The flowers are picked early, before the heat.'),
h2('eid-al-adha','Eid al-Adha in May 2027'),
p('Eid al-Adha is expected on 16 or 17 May 2027. Morocco confirms the date about ten days before, when the new moon is seen. It is the biggest family feast of the year.'),
UL('<strong>What closes:</strong> most shops, souks and small restaurants, often for two or three days. Some craftsmen stay away longer. Hotels and riads stay open, so book your dinner there.',
f'<strong>Transport:</strong> trains and buses fill up in the days before. In 2026 the railway ran {x(ON,"extra trains for Eid")}. Buy your ticket early, or do not travel on those days.',
'<strong>What you may see:</strong> sheep in markets and on carts, and on the morning itself, the sacrifice and small fires in the streets. If this is hard for you or your children, spend that morning in your riad.',
'<strong>Your route:</strong> avoid a long drive on Eid and the day before. Two or three nights in one place is easier.'),
p('Already have flights for those dates? Send them to us before you fix the rest. We will tell you what is possible.'),
h2('late-may','Where to Go in Late May'),
p('After 20 May, go up or go to the sea. These places are about 10 °C cooler than the desert:'),
UL('<strong>Chefchaouen,</strong> about 25 °C by day. It has fewer wet days than in April. See '+a(CH,'what to do in Chefchaouen')+'.',
'<strong>Essaouira,</strong> about 22 °C. The wind is strong, so it is better for walks and fish than for lying on the beach. Our '+a(ES,'Essaouira day trip')+' leaves from Marrakech.',
'<strong>Imlil,</strong> about 22 °C. You walk between mountain villages on our '+a(AT,'Atlas Mountains day trip')+', from €70.'),
fig('chefchaouen-blue-white-houses-fig.webp','Blue and white houses in Chefchaouen, a cooler place to visit in late May'),
p('Is late May your only time for the dunes? Go, but stay two nights and leave the middle of the day free.'),
h2('what-to-wear','What to Wear in Morocco in May'),
p('Pack for summer days and add one layer for the evening. You no longer need a thick jacket, except in the high mountains.'),
UL('<strong>Cities:</strong> loose cotton or linen that covers shoulders and knees, and a sun hat.',
'<strong>Desert:</strong> long, thin sleeves, a scarf, sunglasses and closed shoes. The sand burns bare feet in the afternoon.',
'<strong>Coast:</strong> a windproof layer, even on a sunny day.',
'<strong>Mountains:</strong> walking shoes and a fleece. Nights in Imlil are about 10 °C.'),
p('For mosques, medinas and the camel ride, read our guide to '+a(WR,'what to wear in Morocco')+'.'),
]
FAQ=[
('Is Morocco busy in May?','Yes, mostly in the first ten days, when many Europeans have a long weekend. Book good riads and desert camps first. The days after Eid are often quieter.'),
('Can you swim in Morocco in May?','Yes, but the sea is still cool, about 18 °C in Agadir. Essaouira is also windy. Many people prefer a pool, so ask if the pool at your hotel is heated.'),
('Is May or June better for Morocco?','May is better if you want the desert. Merzouga goes from about 33 °C in May to 38 °C in June. June is good for the coast and the mountains.'),
('What time is it in Morocco in May 2027?','Morocco is on GMT all year since September 2026. In May it is one hour behind the UK and two hours behind France. Older guides may show sunset one hour too late.'),
('Is there still snow on Toubkal in May?','There can be, near the top, after a snowy winter. You may need crampons. We check the conditions with you before the 2-day Toubkal trek.'),
]
FH,FI='FAQ: Morocco in May','may-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+f'\n        <p class="dt-acc__note">Clock change: {x(GM,"Médias24, July 2026")}.</p>\n      </section>'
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
asd=asd.replace(uls[0],rel(uls[0],[(M3,'3-Day Tour to Merzouga'),(M7,'7-Day Tour, Marrakech to Fes'),(AT,'Atlas Mountains Day Trip')]))
asd=asd.replace(uls[1],rel(uls[1],[(BT,'Best Time to Visit Morocco'),(BS,'Best Time for the Sahara'),(AP,'Morocco in April')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
OH='green-fields-snowy-mountains-hero.webp'
sub(r'<img [^>]*'+re.escape(OH)+r'"[^>]*>',f'<img src="/{I}{HERO}" alt="{HALT}" width="1500" height="1000" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>',f'<img class="hcta__bg" src="/{I}rooftops-minaret-sunset-banner.webp" alt="Sunset over rooftops and a minaret in a Moroccan city" width="1300" height="867" loading="lazy">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 28 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your May Trip to Morocco'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates in May. We answer with a route that keeps you away from the strongest heat and the Eid travel days, with a clear price.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'morocco in may, morocco weather in may, sahara desert in may, how hot is morocco in may, what to wear in morocco in may',head)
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
D=sys.argv[1]
crop(D+'/kasbah.jpg',HERO,1500,1000,cy=.55);crop(D+'/roses.jpg','kelaat-mgouna-rose-fields-fig.webp',900,600);crop(I+'mosque-sunset.jpg','rooftops-minaret-sunset-banner.webp',1300,867)
open(F,'w',encoding='utf8',newline='').write(s)
print(len(TITLE),len(DESC),'April left:',[m for m in re.findall(r'.{25}\bApril\b.{15}',body)][:12])
