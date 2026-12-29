# Book a desert tour in advance or on arrival (NEW post), 2026-12-29. Shell: Sahara or Chefchaouen. Run once, never again.
# Usage, from the project root: python .claude/tools/tour-build/book-ahead-copy.py --len (lengths only), then without --len (build)
import re,json,os,sys
from PIL import Image
F='blog/book-morocco-desert-tour-in-advance.html';SRC='blog/sahara-desert-or-chefchaouen.html'
U='https://moroccotourshub.com/';url=U+F;I='assets/images/'
HERO='marrakech-medina-street-taxi-hero.webp';HW,HH=1500,1000
HALT='Busy street in the Marrakech medina, where some travellers book a Morocco desert tour on arrival'
TITLE='Book a Morocco Desert Tour in Advance or on Arrival?'
H1=TITLE
DESC='Book before you fly for a private car, fixed dates or a named camp. Wait only with spare days and a small budget. Lead times, prices and checks inside.'
M3='tours/3-days-desert-tour-marrakech-to-merzouga.html';GR='tours/3-day-marrakech-merzouga-group-tour.html';MF='tours/3-day-marrakech-to-fes-desert-tour.html'
FM='tours/3-day-fes-to-marrakech-desert-tour.html';CN='tours/merzouga-desert-camp-camel-ride.html';DM='desert-tours-from-marrakech.html'
GU='blog/morocco-desert-tours-complete-guide.html';PG='blog/private-vs-group-tour-morocco.html';BT='blog/best-time-to-visit-sahara-desert.html';AI='blog/fly-into-casablanca-or-marrakech.html'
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
p('Book your Morocco desert tour in advance if you want a private car, fixed dates or a certain camp. Wait until Marrakech only if you have spare days and a small budget.'),
p('Booking early is a small risk when you can cancel. With us, you can cancel up to 24 hours before the start and get the full deposit back.'),
h2('ahead-or-wait','Book Ahead or on Arrival: Which One Fits You'),
p('Find the line that sounds like your trip:'),
T(['Your trip','Best choice','Why'],[
['Two or more, in a private car','Book ahead','Car, driver, hotel and camp must be free on the same nights'],
['Four or five days in total','Book ahead','Merzouga takes three days, so you have no day to lose'],
['Easter, October or New Year','Book ahead','Good camps fill first'],
['Children, a sore back or a special diet','Book ahead','The hotel and the camp need to know before you come'],
['Alone, any seat is fine','Both work','A shared tour sells single seats'],
['Two weeks, no fixed plan','You can wait','You can leave a day or two later']]),
p('Why do days matter so much? The Merzouga dunes are 9 to 10 hours from Marrakech by road. If you lose a day looking for a tour, you may lose the desert.'),
h2('how-far-ahead','How Far in Advance to Book a Desert Tour'),
p('For spring, autumn and New Year, write 2 to 3 months ahead. For other dates, a few weeks is usually enough. These are the dates to watch in 2027:'),
T(['Travel dates','Book','Good to know'],[
['8 February to 9 March, Ramadan','A few weeks ahead','Lunch stops change, so plan them with your driver'],
['About 10 March, Eid al-Fitr','2 to 3 months ahead','Many shops close'],
['Late March and April','2 to 3 months ahead','Easter is on 28 March'],
['About 16 to 17 May, Eid al-Adha','2 to 3 months ahead','Shops and souks close'],
['July and August','A few weeks ahead','Very hot. Ask which camps are open'],
['September to November','2 to 3 months ahead','October is the busiest'],
['Christmas and New Year','2 to 3 months ahead','Good camps fill first']]),
p('Ramadan and Eid follow the moon, so these dates can move by a day. Reserve the camp before the other hotels. It has only a few tents.'),
p('Are you leaving next week? Ask anyway. We tell you what is still free, and the question costs nothing.'),
fig('merzouga-camp-few-tents-fig.webp','Desert camp near Merzouga seen from above, with a small number of white tents'),
note('No month chosen yet?','Look at the heat, the wind and the busy weeks first, in '+a(BT,'the best time to visit the Sahara')+'.'),
h2('cheaper','Is It Cheaper to Book a Desert Tour in Marrakech?'),
p('Sometimes, for a shared seat. On travel forums, people say that street agencies are more open to a lower price. We cannot promise you will find one.'),
p('How much lower? We found no reliable street price for 2026. One blog still says a quarter of the online price, but the writer paid that in 2017.'),
p('Online is not always expensive. In December 2026 we saw shared 3-day tours to Merzouga from about €95 to €215. Before you take the lowest price, ask about:'),
UL('<strong>The camp.</strong> At the lowest price, the bathroom is often shared.',
'<strong>The bus.</strong> Many carry up to 17 people.',
'<strong>The shops.</strong> Some tours stop at carpet or scarf shops, and you pay with your time.',
'<strong>The meals.</strong> Dinners are usually in the price. Lunches and drinks often are not.'),
p('Are you three or more? Then compare a private car too. A seat on our '+a(GR,'shared 3-day tour')+' starts at €305. Our '+a(MF,'private 3-day tour to Fes')+' starts at €280 each for 3 or 4.'),
fig('jemaa-el-fna-square-lights-fig.webp','Jemaa el-Fna square in Marrakech at dusk, close to many small tour agencies'),
h2('leave-tomorrow','Can You Book Today and Leave Tomorrow?'),
p('For a shared seat in a quiet month, often yes. Most shared tours leave between 07:00 and 08:30. So you must choose, pay and pack the evening before.'),
p('A private tour is harder at one day’s notice. We need a car, a driver, a room in the Dades Valley and a tent, all free on the right nights.'),
p('If you arrive without a booking, this plan gives you the best chance:'),
UL('Ask on your first day in Marrakech, not on the last.',
'Keep at least four free days: one to compare, three for the tour.',
'Get the price, the camp’s name and the pick-up time in writing.',
'Take out cash in Marrakech. Few places on the desert road take cards.',
'Have a second plan. The '+a('tours/marrakech-agafay-desert-day-trip.html','Agafay desert')+' is 40 minutes away and fits in one day.'),
note('Flights not booked yet?','Your landing city can save you a day. Compare '+a(AI,'Casablanca and Marrakech airports')+' before you pay.'),
h2('not-full','What Happens if a Shared Tour Does Not Fill?'),
p('Ask this before you pay, because agencies have different rules. We saw tours that need four people, and one that needs eight. You may hear only two days before.'),
p('On our shared tour, you choose between three things: another date, the private tour at its own price, or your deposit back.'),
p('A private tour does not have this problem. It leaves on your date, even for one person. Compare both in '+a(PG,'private or group tour')+'.'),
h2('who-drives','Who Will Really Drive You to the Desert?'),
p('The shop that sells you the tour may not be the company that runs it. This is true for some websites as well. Send these four questions before you pay:'),
UL('Is it your own car and driver?','Do we keep the same driver on all days?','What is the camp’s name, and is the bathroom private?','Who do we call if something goes wrong at night?'),
p('On our shared tour, one driver and one minibus take you to Merzouga and back. We never move you to another company’s van on the way.'),
fig('desert-tour-4x4-merzouga-road-fig.webp','A 4x4 beside the dunes of Merzouga on a desert tour'),
h2('check-agency','How to Check a Travel Agency in Marrakech'),
p('Travel agencies in Morocco need a licence. The Ministry of Tourism has '+X('https://www.mtaess.gov.ma/fr/annuaires/annuaire-des-agences-de-voyages/','an official list of agencies')+', with names and cities. Ask for the legal name first, as the shop sign can differ.'),
p('Do not buy a tour from a man who stops you in the street. The '+X('https://www.gov.uk/foreign-travel-advice/morocco/safety-and-security','UK travel advice')+' says false guides are common. It suggests a good agency or your hotel.'),
p('Check us in the same way. Ask for our legal name, our address and the full plan in writing. Then pay a small part first, never the full price.'),
note('Ready to compare two offers?','Our guide on '+a(GU,'how to choose a desert tour')+' shows what the price must include and how to pay the deposit safely.'),
h2('plans-change','If Your Plans Change After You Book'),
p('This is the real fear behind waiting: a flight moves, or somebody gets ill. So read the rules before you pay. These are ours:'),
UL('<strong>You cancel 24 hours or more before the start.</strong> The full deposit comes back.',
'<strong>You cancel later.</strong> We keep the deposit, but you never owe the rest.',
'<strong>You want another date.</strong> We can usually move a private tour. If the price changes, you see it first.',
'<strong>Snow closes the Tichka road.</strong> We change the day with you, by another road or in another order.'),
p('Other agencies are often stricter. In December 2026 we saw limits from 24 hours to four days, and one with no money back in the last week.'),
p('If the deposit does not come back, buy your flights first and book the tour the same day. Then both dates match.'),
]
FAQ=[
('I travel alone. Should I wait until Marrakech?','In quiet months, you can. In spring, October or at New Year, book one seat ahead, and ask how many people are in the group.'),
('Can my riad book the desert tour for me?','Yes, many riads do. Ask which company runs the tour, and get its name and the price in writing.'),
('Can I book a desert tour when I arrive in Fes?','The same advice works there. Our private 3-day tour from Fes starts at €340 and ends in Marrakech. Our shared tour starts only in Marrakech.'),
('Can I book only the camp in Merzouga?','Yes. One night with a camel ride, dinner and breakfast starts at €70. Come by car or by bus, about 1.5 hours before sunset.'),
('I land late at night. Can the tour start the next morning?','It can, but the first day is long. Sleep one extra night in Marrakech if you have the time.'),
]
FH,FI='Booking a Desert Tour in Morocco FAQ','booking-desert-tour-faq'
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
asd=asd.replace(uls[0],rel(uls[0],[(M3,'Private 3-Day Merzouga Tour'),(GR,'Shared 3-Day Merzouga Tour'),(DM,'All Desert Tours from Marrakech')]))
asd=asd.replace(uls[1],rel(uls[1],[(GU,'How to Choose a Desert Tour'),(PG,'Private or Group Tour'),(BT,'Best Time to Visit the Sahara')]))
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'(<div class="page-hero__bg">)<img [^>]*>',lambda k:k[1]+f'<img src="/{I}{HERO}" alt="{HALT}" width="{HW}" height="{HH}" loading="eager" fetchpriority="high">')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Ask Us What Is Free on Your Dates'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Send us your dates and the number of travellers. We tell you which tours and camps are still free, with the full price in writing.'+k[2],re.S)
i=s.index('</head>');head,body=s[:i],s[i:]
old=json.loads(next(z for z in re.findall(r'<script type="application/ld\+json">(.*?)</script>',head,re.S) if '"BlogPosting"' in z))
ot=re.search(r'<title>(.*?)</title>',head)[1];od=re.search(r'<meta name="description" content="([^"]*)"',head)[1]
head=head.replace(f'<title>{ot}</title>',f'<title>{TITLE}</title>').replace(f'content="{ot}"',f'content="{TITLE}"').replace(f'content="{od}"',f'content="{DESC}"')
head=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'book morocco desert tour in advance, book desert tour in marrakech, last minute desert tour marrakech, how far in advance to book sahara desert tour, desert tour on arrival',head)
head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(BlogPosting|BreadcrumbList|FAQPage)".*?</script>\n?','',head,flags=re.S)
old.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-12-29',mainEntityOfPage=url);old.pop('dateModified',None)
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
r1('numberOfItems":76','numberOfItems":77');r1('These 76 guides','These 77 guides');r1('All articles</span><b>76</b>','All articles</span><b>77</b>');r1('Planning &amp; Practical</span><b>16</b>','Planning &amp; Practical</span><b>17</b>');r1('Search 76 articles','Search 77 articles')
li=re.search(r'\{[^{}]*"position":76,[^{}]*\}',b)[0]
r1(li,li+','+json.dumps({"@type":"ListItem","position":77,"name":H1,"url":url},ensure_ascii=False,separators=(',',':')))
k=b.index('id="planning-list">');i=b.index('<li>',k);j=b.index('</li>',i)+5
c=b[i:j]
c=re.sub(r'href="[^"]*"',f'href="{F}"',c,count=1)
c=re.sub(r'<img [^>]*>',f'<img src="/{I}{HERO}" alt="{H1}" width="{HW}" height="{HH}" loading="lazy">',c,count=1)
c=re.sub(r'(<h3 class="htour__title">).*?(</h3>)',lambda z:z[1]+H1+z[2],c)
c=re.sub(r'(<p class="htour__desc">).*?(</p>)',lambda z:z[1]+'See who should book ahead, who can wait, and what to ask an agency in Marrakech.'+z[2],c)
b=b[:i]+c+'\n        '+b[i:]
m=rd('sitemap.xml');o='  <url><loc>https://moroccotourshub.com/'+SRC+'</loc><lastmod>2026-12-29</lastmod><changefreq>weekly</changefreq><priority>0.6</priority></url>'
assert m.count(o)==1;ml='\r\n' if '\r\n' in m else '\n'
m=m.replace(o,o+ml+o.replace(SRC,F))
def crop(src,dst,top,w,h,q):
    im=Image.open(src).convert('RGB');W,H=im.size;nh=int(W/1.5);t=min(int(H*top),H-nh)
    im.crop((0,t,W,t+nh)).resize((w,h),Image.LANCZOS).save(I+dst,'WEBP',quality=q,method=6);print(dst,os.path.getsize(I+dst)//1024,'KB')
crop(I+'marrakech.webp',HERO,.5,1500,1000,72)
crop(I+'desert-camp-aerial-circular.jpg','merzouga-camp-few-tents-fig.webp',0,900,600,72)
crop(I+'jemaa-el-fna-evening-aerial.jpg','jemaa-el-fna-square-lights-fig.webp',0,900,600,72)
crop(I+'merzouga-4x4-day-tour-dunes.jpg','desert-tour-4x4-merzouga-road-fig.webp',.3,900,600,72)
w=lambda f,t:open(f,'w',encoding='utf8',newline='').write(t)
w(F,s);w('blog.html',b.replace('\n',nl));w('sitemap.xml',m)
print(len(TITLE),len(DESC),'left:',re.findall(r'.{30}(?:[Cc]hefchaouen).{30}',s[s.index('<h1>'):s.index('</article>')])[:12],re.findall(r'.{20}sahara-desert-or-chef.{20}',s)[:5])
