# Built blog/best-things-to-do-in-essaouira.html on 2026-12-26 from the Chefchaouen post layout. Never re-run.
import re, json
from PIL import Image
SRC='blog/best-things-to-do-in-chefchaouen.html'; F='blog/best-things-to-do-in-essaouira.html'
s=open(SRC,encoding='utf-8').read()
im=Image.open('assets/images/essaouira-beach-blue-dress.webp').convert('RGB'); w,h=im.size; ch=round(w*2/3); y=round((h-ch)*.6)
im.crop((0,y,w,y+ch)).resize((900,600)).save('assets/images/essaouira-beach-wet-sand-fig.webp','WEBP',quality=68)
T='Best Things to Do in Essaouira, Hour by Hour, with Prices'
M='Best things to do in Essaouira by the hour: port, walls at sunset, beach and Sidi Kaouki, with prices, a plan for windy days and what to skip.'
def P(*a): return '      <p class="m-paras">'+' '.join(f'<span>{x}</span>' for x in a)+'</p>\n' if len(a)>1 else f'      <p>{a[0]}</p>\n'
toc=[]
def H2(i,t): toc.append((i,t)); return f'      <h2 class="article__h2" id="{i}">{t}</h2>\n'
def H3(t): return f'      <h3 class="article__h3">{t}</h3>\n'
def UL(*a): return '      <ul class="article__ul">'+''.join(f'<li>{x}</li>' for x in a)+'</ul>\n'
def FIG(f,alt): return f'      <figure class="article__fig"><img src="/assets/images/{f}" alt="{alt}" width="900" height="600" loading="lazy"></figure>\n'
def TB(head,rows): return '      <div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr><th scope="row">'+r[0]+'</th>'+''.join(f'<td>{c}</td>' for c in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>\n'
def A(u,t): return f'<a href="../{u}">{t}</a>'
def X(u,t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def K(a,b,c,l='Best hour'): return P(f'<strong>{l}:</strong> {a}. <strong>Time:</strong> {b}. <strong>Cost:</strong> {c}.')

b=''
b+=P('The best things to do in Essaouira are the fishing port, the Skala du Port tower, a fish lunch, the medina workshops and the sunset on the town walls.','With a second day, add the beach, a surf lesson or the village of Sidi Kaouki.')
b+=P('The order matters here. On our tours we go to the port first, because its tower closes at about 17:00.','The beach is best in the morning, before the wind. The walls are best at the end of the day.')
b+=H2('one-day-or-overnight','What to Do in Essaouira in One Day, One Night or Two')
b+=P('Your number of nights decides how much of this list you can do.')
b+=TB(['Your stay','What fits','What you miss','Our private tour'],[
 ['Day trip','The medina and town walls with a guide, a fish lunch, then the port or the beach','The sunset and the early morning',f'{A("tours/marrakech-to-essaouira-day-trip.html","From Marrakech")}, from €95'],
 ['One night','All of the town, the sunset and the port at breakfast time','Sidi Kaouki and a lesson on the water',f'{A("tours/3-day-marrakech-essaouira-tour.html","3 days from Marrakech")}, from €340, or {A("tours/4-day-marrakech-essaouira-agadir-tour.html","4 days to Agadir")}, from €485'],
 ['Two nights','Everything on this page, without a rush','Very little',f'{A("tours/7-day-coastal-morocco-tour-from-marrakech.html","7 days on the coast")}, from €920']])
b+=P('Prices are per person. On our day trip you are in town from about 10:45 to 16:00.','The sun never sets before 17:30 here. If you want to see it from the walls, sleep in Essaouira.')
b+=H2('best-things-to-do','9 Best Things to Do in Essaouira')
b+=P('Numbers 1 to 8 are on foot. Number 9 needs a short drive. Prices are from late 2026.')
b+=H3('1. Watch the fishing port wake up')
b+=K('before 10:00','45 minutes','free')
b+=P('Go out before breakfast. Crews mend their nets on the quay, and cats wait for their share.','The day trips from Marrakech are still on the road, so the port belongs to the people who work there.')
b+=P('Wear closed shoes. The ground is wet, it smells of fish, and the gulls are not polite. Keep children by the hand near the edge.')
b+=H3('2. Climb the Skala du Port')
b+=K('before 16:00','30 to 45 minutes','60 MAD, or 30 MAD for a child of 7 to 13')
b+=P('This is the square stone tower beside the harbour. From the top you see the blue boats on one side and the white town on the other.','Closing time is about 17:00, but we found no official timetable. Do not keep it for last.')
b+=FIG('essaouira-skala-port-card.webp','Skala du Port tower above the blue fishing boats in Essaouira')
b+=H3('3. Eat grilled fish near the port')
b+=K('12:30, before the rush','1 hour','about €10 to €15 a person')
b+=P('You choose the fish, and it goes on the grill. Sardines are the simple choice, and they are cheap.','Ask three things before they cook: the price per kilo, the weight, and the charge for grilling.')
b+=P('On our day trip, your guide helps you agree on the price. If you prefer a menu with fixed prices, eat in a medina café.')
b+=H3('4. Meet the thuya carvers in the medina')
b+=K('late morning or late afternoon','1 to 2 hours','free')
b+=P('The medina was drawn with straight streets, so you will not get lost for long. There are no cars.','Follow the smell of the wood. Thuya grows in this region, and the carvers work with their doors open. You can watch and buy nothing.')
b+=H3('5. Walk through the Mellah to Bayt Dakira')
b+=K('morning, Sunday to Friday','1 hour','usually free')
b+=P('The Mellah is the old Jewish quarter. Bayt Dakira is a restored house with a small synagogue inside. It shows how Jews and Muslims lived together in this town.','It may close on Saturday, and we found no official hours. Ask your riad to call first.')
b+=H3('6. Walk or ride on the beach')
b+=K('before noon','1 to 2 hours','free, or a paid ride')
b+=P('The sand is flat and firm, and it runs south for about 3 km. In the morning the air is often still.','In the afternoon the wind lifts the sand. Then it is a beach for kites, not for towels.')
b+=P('For a ride, expect about 200 MAD an hour for a camel and €20 to €35 for a horse. Agree on the price and the minutes first.','Look at the animal before you pay. Walk away if you see ribs, open sores or bare patches of skin.')
b+=FIG('essaouira-beach-wet-sand-fig.webp','Woman in a blue dress on the wide sandy beach of Essaouira')
b+=H3('7. Take a surf or kitesurf lesson')
b+=K('morning','2 hours','surf about €30, kitesurf about €50 to €95, in a group')
b+=P('The season decides for you. Learn to surf from October to April. Learn to kitesurf from April to August, when the wind is steady.','The water is cool all year, so check that a wetsuit is included.')
b+=H3('8. Watch the sunset from the Skala de la Ville')
b+=K('30 minutes before sunset','1 hour','free')
b+=P('This is the long sea wall of the medina, with a row of old cannons that point at the ocean. It is not the same place as the Skala du Port.','The sun sets at about 17:40 in late December, 18:50 in late March and 19:45 in late June.')
b+=P('Bring a jacket, even in July. If the gate to the wall is shut, walk down to the beach. The light is just as good there.')
b+=H3('9. Spend half a day in Sidi Kaouki')
b+=K('morning','half a day','the taxi or your driver')
b+=P('Sidi Kaouki is a small surf village 26 km to the south, about 30 minutes by road. It has a long wild beach, a few cafés and very little else. That is the reason to go.','Walk, ride or surf with a school. Do not swim alone, because the currents are strong.')
b+=P('A local bus goes there too. Ask for the last return time before you leave.')
b+=H2('free-things-to-do','Free Things to Do in Essaouira')
b+=P('The Skala du Port is the only ticket on our list for the town. A full day without it looks like this:')
b+=UL('<strong>Early:</strong> the boats and the nets at the port','<strong>Morning:</strong> the beach, as far as you like','<strong>Afternoon:</strong> the wood workshops and the small art galleries','<strong>Evening:</strong> the sunset from the town walls')
b+=H2('windy-or-rainy-day','What to Do in Essaouira on a Windy or Rainy Day')
b+=H3('When it is windy')
b+=P('July is the windiest month, and the wind is strongest between about 14:00 and 17:00. Plan around it.')
b+=UL('<strong>Morning:</strong> beach, port and photos','<strong>Afternoon:</strong> the medina, where the high walls stop most of the wind','<strong>Lunch:</strong> a courtyard, not a roof terrace','<strong>In your bag:</strong> a light jacket, sunglasses against the sand, and a scarf')
b+=H3('When it rains')
b+=P('November and December are the wettest months, with about five days of rain each. It rarely fills a whole day.')
b+=UL('<strong>Cook:</strong> a cooking class costs about 350 to 1,000 MAD.','<strong>Get warm:</strong> a hammam with a scrub costs about 200 to 450 MAD in a riad.','<strong>Look around:</strong> visit the galleries, then Bayt Dakira.')
b+=H2('at-night','Essaouira at Night')
b+=P('Nights are quiet. People walk on Place Moulay Hassan, the big square by the port, and then sit down to eat.')
b+=P('You may hear Gnawa music in a café or on the square. It is not on every night, so ask at your riad.',f'For the real thing, come for the {X("https://www.festival-gnaoua.net/en/home/","Gnaoua festival")} on 24 to 26 June 2027. Rooms go early.')
b+=P(f'Do you want a big show every evening? That is {A("blog/best-things-to-do-in-marrakech.html","Marrakech")}, not Essaouira.')
b+=H2('what-to-buy','What to Buy in Essaouira')
b+=UL('<strong>A thuya box.</strong> Look at the edges. In solid wood, the pattern continues around the corner. In thin veneer, it stops. Open and close the lid before you pay.','<strong>Argan oil.</strong> Oil for the skin has almost no smell. Oil for food is darker and smells of nuts.','<strong>Paintings.</strong> Many local artists sell in the small galleries of the medina.')
b+=P('On the road from Marrakech, we do not stop at an argan shop unless you ask.')
b+=H2('what-to-skip','What to Skip in Essaouira')
b+=TB(['Skip','Why','Do this instead'],[
 ['Paid photos of goats in trees',f'Goats do climb argan trees, but {X("https://www.nationalgeographic.com/animals/article/moroccos-tree-climbing-goats","some are put there for tourists")}','Look from the road, and do not pay'],
 ['The Sidi Mohammed Ben Abdallah museum','Still closed in December 2026, with no opening date','Bayt Dakira'],
 ['A beach afternoon in July','Strong wind and flying sand','The beach before noon'],
 ['A boat trip to land on Mogador island','It is a nature reserve, and visitors cannot land','See it from the port tower or the beach']])
b+=P(f'For the drive, the bus, the best months and all our tours with a night there, open our {A("destinations/essaouira.html","Essaouira travel page")}.',f'Or send us your dates on {X("https://wa.me/212621460083","WhatsApp")}, and we tell you if one day is enough.')
FAQ=[('Is Essaouira good for children?','Yes. The medina has no cars and the beach is wide. Go to the sand in the morning, before the wind. Children also like the boats, and some surf schools take young beginners.'),
('Can you swim in Essaouira?','Yes, on a calm day, in the main bay. The water is only 17 to 21 °C, even in summer. If swimming is the reason for your trip, Agadir suits you better.'),
('How long do you need to see the medina?','Two hours are enough for the main streets, the Mellah and the town walls. Add an hour if you like to look at workshops.'),
('Did Jimi Hendrix write a song about Essaouira?','No. He made a short visit in the summer of 1969. “Castles Made of Sand” was already out by then. The cafés tell the story anyway.'),
('Which part of Essaouira is in Game of Thrones?','The sea walls. In season 3 they are Astapor, the city where Daenerys finds her army. The wall of the Skala de la Ville is the easiest part to visit.')]
toc.append(('essaouira-faq','Things to Do in Essaouira FAQ'))
b+='      <section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="essaouira-faq"><span class="bar"></span> Things to Do in Essaouira FAQ</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{a}</p></details>' for q,a in FAQ)+'\n      </section>\n'

i=s.index('<article class="detail__main article">\n')+len('<article class="detail__main article">\n'); j=s.index('    </article>',i)
s=s[:i]+b+s[j:]
s=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda m:m[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in toc)+m[2],s,flags=re.S)
uls=list(re.finditer(r'<ul class="article__related">.*?</ul>',s,re.S)); assert len(uls)==2
arrow=re.search(r'<svg.*?</svg>',uls[0][0])[0]
def rel(L): return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{arrow}<span>{t}</span></a></li>' for u,t in L)+'</ul>'
g=rel([('blog/best-things-to-do-in-marrakech.html','Best Things to Do in Marrakech'),('blog/chefchaouen-why-the-city-is-blue.html','Why Is Chefchaouen Blue?'),('blog/moroccan-food-dishes-to-try.html','Moroccan Food: Dishes to Try'),('blog/is-morocco-safe-for-tourists.html','Is Morocco Safe for Tourists?')])
t=rel([('tours/marrakech-to-essaouira-day-trip.html','Essaouira Day Trip from Marrakech'),('tours/3-day-marrakech-essaouira-tour.html','3-Day Marrakech and Essaouira Tour'),('tours/4-day-marrakech-essaouira-agadir-tour.html','4-Day Marrakech, Essaouira and Agadir Tour'),('tours/7-day-coastal-morocco-tour-from-marrakech.html','7-Day Coastal Morocco Tour')])
s=s[:uls[0].start()]+t+s[uls[0].end():uls[1].start()]+g+s[uls[1].end():]
def R(a,c,n=1):
    global s
    assert s.count(a)>=n,(a,s.count(a)); s=s.replace(a,c)
R('<img src="/assets/images/chefchaouen-sunset-panorama.jpg" alt="Best things to do in Chefchaouen: sunset over the blue town and the Rif mountains" width="1034" height="968"','<img src="/assets/images/essaouira-port-blue-boats.jpg" alt="Best things to do in Essaouira: blue boats in the port below the Skala tower" width="896" height="942"')
R('chefchaouen-sunset-panorama.jpg','essaouira-port-blue-boats.jpg',3)
R('25 November 2025','17 February 2026'); R('"datePublished":"2025-11-25"','"datePublished":"2026-02-17"')
R('src="/assets/images/chefchaouen-city.webp" alt="Blue lane under a lamp in Chefchaouen in the evening" width="1300" height="732"','src="/assets/images/essaouira-sea-walls-dusk.webp" alt="Sea walls of Essaouira and the port at dusk" width="1920" height="1280"')
R('See Chefchaouen with a Local Guide','See Essaouira with a Local Guide')
R('Tell us where you start and how many nights you have. We answer with a private plan and a clear price.','Tell us your dates and if you want a day or a night by the sea. We answer with a private plan and a clear price.')
R('Plan Your Chefchaouen Stay','Plan Your Essaouira Trip')
R('Best Things to Do in Chefchaouen: Day Trip or Overnight',T,3)
R('Best things to do in Chefchaouen on a day trip, one night or two: quiet hours in the blue lanes, the sunset walk, Akchour, entry fees and what to skip.',M,4)
R('best things to do in chefchaouen, things to do in chefchaouen morocco, free things to do in chefchaouen, chefchaouen at night, what to buy in chefchaouen','best things to do in essaouira, things to do in essaouira in one day, free things to do in essaouira, essaouira at night, what to do in essaouira when it rains')
R('best-things-to-do-in-chefchaouen.html','best-things-to-do-in-essaouira.html')
for x in ('<h1>%s</h1>','"headline":"%s"','"position":3,"name":"%s"'): R(x%'Best Things to Do in Chefchaouen',x%'Best Things to Do in Essaouira')
f={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
s=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(f,ensure_ascii=False,separators=(',',':'))+'</script>',s,flags=re.S)
open(F,'w',encoding='utf-8',newline='').write(s)
B=open('blog.html',encoding='utf-8',newline='').read()
o="Morocco's laid-back Atlantic port — the walled medina, sea ramparts, fishing harbour, beach and Gnawa music. The best things to do in breezy Essaouira."
assert B.count(o)==1
open('blog.html','w',encoding='utf-8',newline='').write(B.replace(o,'The best hour for the port, the beach and the sunset walls, what each costs, and a plan for windy or rainy days.'))
S=open('sitemap.xml',encoding='utf-8',newline='').read()
o='best-things-to-do-in-essaouira.html</loc><lastmod>2026-11-09'; assert S.count(o)==1
open('sitemap.xml','w',encoding='utf-8',newline='').write(S.replace(o,o[:-10]+'2026-12-26'))
print(len(T),len(M))
