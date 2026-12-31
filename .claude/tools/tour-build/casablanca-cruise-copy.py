# Casablanca cruise port (NEW post), 2026-12-31. Shell: Tizi n'Tichka pass closed. Run once, never again.
# Usage, from the project root: python .claude/tools/tour-build/casablanca-cruise-copy.py --len (lengths only), then without --len (build)
import re,json,os,sys
from PIL import Image
F='blog/casablanca-cruise-port.html';SRC='blog/tizi-n-tichka-pass-closed.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='casablanca-cruise-port-hassan-ii-mosque-hero.webp';HW,HH=1500,1000
HALT='Hassan II Mosque on the ocean at sunset, the main sight near the Casablanca cruise port'
TITLE='Casablanca Cruise Port: City, Rabat or Marrakech for a Day?'
H1='Casablanca Cruise Port: Casablanca, Rabat or Marrakech in One Day?'
DESC='At the Casablanca cruise port for a day? Stay in the city with 8 hours, add Rabat from 9, and try Marrakech only with 12. Times, costs and return plan.'
CT='tours/hassan-ii-mosque-casablanca-city-tour.html';RT='tours/rabat-private-city-tour.html';TR='tours/casablanca-to-marrakech-transfer.html'
BC='blog/best-things-to-do-in-casablanca.html';BR='blog/best-things-to-do-in-rabat.html';CS='blog/casablanca-to-sahara-desert.html'
TOC=[]
a=lambda u,t:f'<a href="../{u}">{t}</a>'
def h2(i,t):TOC.append((i,t));return f'<h2 class="article__h2" id="{i}">{t}</h2>'
p=lambda t:f'<p>{t}</p>'
UL=lambda *l:'<ul class="article__ul">'+''.join(f'<li>{z}</li>' for z in l)+'</ul>'
note=lambda b,t:f'<div class="note-callout" role="note"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg><div><b>{b}</b><p>{t}</p></div></div>'
def T(head,rows):
    return '<div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{z}</th>' for z in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{z}</td>' for z in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
fig=lambda n,alt:f'<figure class="article__fig"><img src="/{I}{n}" alt="{alt}" width="900" height="600" loading="lazy"></figure>'
X=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
B=[
p('From the Casablanca cruise port, see Casablanca itself if you have 8 hours or less. Rabat becomes possible from about 9 hours. Marrakech means 6 hours on the road, so we advise it only with 12 hours or more.'),
p('When a cruise guest writes to us, the first thing we need is the all-aboard time. We plan the day backwards from that hour, then we choose the mosque visit.'),
h2('hours-in-port','How Many Hours Do You Have in Port?'),
p('Count from the time the ship docks to all-aboard, not to departure. All-aboard is often 30 to 60 minutes before the ship leaves. Take off another half hour in the morning, because nobody walks out the minute the ship stops.'),
T(['Hours in port','Best plan','Time it takes'],[
['5 to 6','The mosque and the old medina','About 2.5 h'],
['7 to 8','Casablanca city tour','About 5 h'],
['9 or more','Rabat, with its four main sights','About 7 h'],
['10 or more','The mosque first, then a shorter Rabat','About 7.5 h'],
['12 or more','Marrakech, a tiring day','About 9.5 h']]),
p('The last column is the trip alone. The rest is time to leave the ship and a safe margin at the end.'),
p('Most ships do not stay long enough for Marrakech. We looked at the '+X('https://www.cruisemapper.com/ports/casablanca-port-747?month=2027-04','port calendar for April 2027')+'. Of 14 one-day calls with both times listed, only 3 last 12 hours or more.'),
note('Check which clock your ship uses','Since September 2026 Morocco is on GMT, one hour behind Spain in winter and two in summer. Ask if all-aboard is in ship time.'),
h2('casablanca-day','One Day in Casablanca from Your Cruise Ship'),
p('Start with the Hassan II Mosque. It is about 10 minutes from the port by car, and it is the best reason to get off the ship. You can only go inside with a guided visit, at fixed times.'),
T(['Season','Saturday to Thursday','Friday'],[
['16 Sept to 14 March','09:00, 10:00, 11:00, 14:00','09:00, 10:00, 14:00'],
['15 March to 15 Sept','The same, plus 15:00','The same, plus 15:00']]),
p('The ticket is 140 MAD for an adult, and the visit takes 45 to 60 minutes. Look at the '+X('https://www.fmh2.ma/fr/mosqu%C3%A9e/visites/visites-guid%C3%A9es-payantes','official mosque page')+' just before your cruise, because the hours can change.'),
p('Does your ship dock at 08:00? Take the 10:00 visit. The 09:00 one is only safe if the ship arrives by 07:00. If you dock at 11:00, see the city first and the mosque at 14:00.'),
p('After the mosque, this order saves driving:'),
UL('<strong>Old medina and the Sqala:</strong> a short walk to a sea bastion with cannons that still face the port.',
'<strong>Downtown:</strong> white buildings from the 1920s and 1930s, Place Mohammed V and the Central Market.',
'<strong>Habous quarter:</strong> arcades, olives and almond pastries. Buy your souvenirs here, not in the old medina.',
'<strong>The Corniche:</strong> grilled fish by the ocean, if you have an hour left.'),
p('Our '+a(CT,'private Casablanca tour')+' does this in about 5 hours, from €60 per person. On your own, read '+a(BC,'the best things to do in Casablanca')+' and keep three stops, not ten.'),
fig('casablanca-mosque-sea-wall-cruise-stop-fig.webp','Hassan II Mosque and its minaret above the sea wall, the first stop on a cruise day in Casablanca'),
h2('rabat','Casablanca Cruise Port to Rabat'),
p('Rabat is the better choice if you have already seen the mosque, or if you want a calmer city. The drive takes 1 h 15 to 1 h 25 each way. The four sights then need a little more than 4 hours.'),
p('Here is a day for a ship in port from 08:00 to 18:00.'),
T(['Time','Where you are'],[
['08:45','You leave the port'],
['10:10','Hassan Tower and the Mausoleum of Mohammed V'],
['11:15','Kasbah of the Udayas, with its terrace over the ocean'],
['12:15','The medina and a quick lunch'],
['13:15','Chellah, Roman and medieval ruins'],
['14:30','You leave Rabat'],
['16:00','Back at the port, before the evening traffic']]),
p('Casablanca drives home between 17:00 and 19:00, and the roads near the centre get slow. So leave Rabat at 14:30 and not at 15:30, even when the ship sails at 18:00.'),
p('You pay an entrance fee only at Chellah, 70 MAD. The '+a(RT,'private Rabat tour')+' starts at €65 per person from Rabat. Ask us for the price from the port, because the road is longer.'),
p('The train is cheaper. It runs from Casa Port station and takes about an hour. Check the times on '+X('https://www.oncf-voyages.ma/','the ONCF website')+', and come back one train earlier than you need.'),
fig('rabat-kasbah-udayas-ocean-cruise-day-fig.webp','Terrace of the Kasbah of the Udayas in Rabat above the ocean, a day trip from the Casablanca cruise port'),
h2('marrakech','Casablanca Cruise Port to Marrakech'),
p('Marrakech is about 3 hours away by motorway, and 3 hours back. With a 12-hour stop you have around 3.5 hours in the city. That is enough for one palace, the souks, the main square and a fast lunch.'),
p('The cruise lines need the same time. Holland America lists its '+X('https://www.hollandamerica.com/en/us/cruise-destinations/grand-voyages/grand-voyages-world-cruises-ports/cas/14002','Marrakech excursion')+' at about 12.5 hours. A faster driver cannot make this a short trip.'),
UL('<strong>Go if</strong> you have 12 hours or more, you do not mind long drives, and you do not expect to come back to Morocco.',
'<strong>Skip it if</strong> you have less time, small children or a sore back. Casablanca gives you a full day without the road.',
'<strong>Do not go alone by train.</strong> One late train can cost you the ship.'),
note('Does your cruise start or end in Casablanca?','Then you can enjoy Marrakech without a clock. Take a '+a(TR,'private transfer to Marrakech')+' and sleep there for two nights.'),
fig('marrakech-rooftops-koutoubia-from-casablanca-port-fig.webp','Marrakech rooftops, the Koutoubia minaret and the Atlas, about 3 hours from the Casablanca cruise port'),
h2('leaving-the-port','Leaving the Port: Shuttle, Taxi or Driver'),
p('Do not plan to walk out. This is a working port, and most guides advise against it. A new cruise terminal opened in September 2025, so older guides may describe another place.'),
UL('<strong>Shuttle:</strong> guides disagree on who runs it and what it costs. Ask on board the evening before, and ask for the time of the last bus back.',
'<strong>Red taxi:</strong> three passengers at most. Ask for the meter before you sit down. If the driver says no, take the next car.',
'<strong>Private driver:</strong> we wait at the port gate, and we confirm the time on WhatsApp the day before.'),
p('You may meet drivers at the gate who offer the whole country in one day. Ask three things before you get in: the total price for the car, the time you are back, and if there are shop stops. No clear answer means no.'),
h2('ship-or-private','Ship Excursion or Private Tour?'),
T(['','Ship excursion','Private tour'],[
['If you are late','The ship normally waits','The ship does not wait'],
['Group','Usually a bus','Only you'],
['Your pace','Fixed','You choose the stops'],
['Shop stops','Ask before you book','None on our tours, unless you ask']]),
p('For Marrakech, take the ship excursion if the fear of missing the ship would spoil your day. For Casablanca and Rabat the road is short, so a private car is a small risk and gives you more time at the sights.'),
p('Before you pay a private company, us included, ask what happens to your money if the ship is late or does not stop. In a heavy swell a ship can skip a port. Get the answer in writing.'),
h2('back-on-time','Getting Back Before All-Aboard'),
p('Plan to be at the gate at least 1 h 30 before all-aboard after Casablanca or Rabat. After Marrakech, make it 2 hours. It sounds like a lot, until there is an accident on the motorway.'),
UL('<strong>Take a photo of the all-aboard time</strong> on the ship’s board and send it to your driver.',
'<strong>Do the far stop first.</strong> The Corniche or a coffee downtown can wait until you are close to the ship.',
'<strong>Carry the port agent’s number.</strong> Ask for it on board, and call at once if you are late.'),
p('If you miss the ship on a private tour, you pay your own way to the next port. So we prefer to bring you back too early, with time for a last mint tea.'),
]
FAQ=[
('Can we pay in euros or dollars in Casablanca?','Bring dirhams for the mosque, taxis and markets, from a cash machine downtown. You can pay our tour balance in euros or dollars.'),
('Do cruise passengers need a visa for Morocco?','Many do not, such as US, UK, Canadian and French citizens. Others need one or stay on board. Ask your cruise line early, also about your passport.'),
('What should we wear for the mosque?','Shoulders and knees covered, for men and women. Shorts and sleeveless tops are refused. Shoes come off inside, so bring socks.'),
('What if our ship stops on a Friday or in Ramadan?','The mosque still opens, with other hours. On Friday, many small shops close at midday. In Ramadan, eat lunch at a hotel or on board.'),
('Is Casablanca possible with a wheelchair or tired legs?','Yes, with a car. We shorten the medina walk and drive between the sights. Tell us before the day, because the mosque visit has steps.'),
]
FH,FI='Casablanca Cruise Port FAQ','casablanca-cruise-faq'
if '--len' in sys.argv:
    for z in re.findall(r'<(?:p|li|td)>(.*?)</(?:p|li|td)>',''.join(B)):
        t=re.sub('<[^>]+>','',z)
        if len(t)>185:print(len(t),t[:70])
    for q,z in FAQ:
        if len(z)>150:print('faq',len(z),q)
    print(len(TITLE),len(DESC));sys.exit()
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{z}</p></details>' for q,z in FAQ)+'\n      </section>'
TOC.append((FI,FH))
assert not os.path.exists(F),'already built'
rd=lambda f:open(f,encoding='utf8',newline='').read()
s=rd(SRC).replace('\r\n','\n')
OH=re.search(r'<div class="page-hero__bg"><img src="/assets/images/([^"]+)"',s)[1]
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl);assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
for u in set(re.findall(r'href="\.\./([^"#]+)',art)):assert os.path.exists(u),u
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
asd=re.search(r'<aside>.*?</aside>',s,re.S)[0]
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S);assert len(uls)==2
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S)[0]
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(CT,'Casablanca City Tour'),(RT,'Rabat City Tour'),(TR,'Casablanca to Marrakech Transfer')]))
asd=asd.replace(uls[1],rel(uls[1],[(BC,'Best Things to Do in Casablanca'),(BR,'Best Things to Do in Rabat'),(CS,'Casablanca to the Sahara Desert')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Casablanca Cruise Day'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your ship’s name, the date and the all-aboard time. We tell you if Casablanca or Rabat fits, and when we meet you.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'casablanca cruise port, one day in casablanca from cruise ship, casablanca cruise port to rabat, casablanca cruise port to marrakech, private driver casablanca cruise port',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-12-31',mainEntityOfPage=url);old.pop('dateModified',None)
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":k+1,"name":n,"item":z} for k,(n,z) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":z}} for q,z in FAQ]}
head=head.rstrip()+'\n'+'\n'.join('<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>' for d in(old,bc,fq))+'\n'
head=head.replace(SRC,F).replace(OH,HERO)
head=re.sub(r'(<meta property="og:image" content=")[^"]*',lambda z:z[1]+U+I+HERO,head)
s=head+body
# blog list and sitemap: prepared before anything is written
b=rd('blog.html');nl='\r\n' if '\r\n' in b else '\n';b=b.replace('\r\n','\n')
def r1(o,n):
    global b
    assert b.count(o)==1,(o,b.count(o));b=b.replace(o,n)
r1('numberOfItems":83','numberOfItems":84');r1('These 83 guides','These 84 guides');r1('All articles</span><b>83</b>','All articles</span><b>84</b>');r1('Planning &amp; Practical</span><b>19</b>','Planning &amp; Practical</span><b>20</b>');r1('Search 83 articles','Search 84 articles')
li=re.search(r'\{[^{}]*"position":83,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":84,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('id="planning-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'Which trip fits your hours in port, when to visit the mosque, and how to be back before all-aboard.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/'+SRC+'</loc><lastmod>2026-12-31</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace(SRC,F))
def box(src,dst,b,w,h,q):
    im=Image.open(I+src).convert('RGB').crop(b).resize((w,h),Image.LANCZOS);im.save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
box('casablanca-hassan-ii-sunset.jpg',HERO,(200,200,1600,1133),HW,HH,80)
box('casablanca.webp','casablanca-mosque-sea-wall-cruise-stop-fig.webp',(432,60,4032,2460),900,600,74)
box('rabat-udayas-ocean.jpg','rabat-kasbah-udayas-ocean-cruise-day-fig.webp',(200,280,1800,1347),900,600,72)
box('marrakech-koutoubia-atlas-rooftops.webp','marrakech-rooftops-koutoubia-from-casablanca-port-fig.webp',(560,40,1820,880),900,600,72)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
print('left:',re.findall(r'.{30}(?:Tichka|tichka|snow).{30}',s)[:8])
