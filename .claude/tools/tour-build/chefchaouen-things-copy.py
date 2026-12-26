# Built blog/best-things-to-do-in-chefchaouen.html on 2026-12-26 from the Fes post layout. Never re-run.
import re, json
from PIL import Image
SRC='blog/best-things-to-do-in-fes.html'; F='blog/best-things-to-do-in-chefchaouen.html'
s=open(SRC,encoding='utf-8').read()
def crop(src,out,top,q=68):
    im=Image.open('assets/images/'+src).convert('RGB'); w,h=im.size; ch=round(w*2/3); y=max(0,round((h-ch)*top))
    im.crop((0,y,w,min(h,y+ch))).resize((900,600)).save('assets/images/'+out,'WEBP',quality=q)
crop('chefchaouen-blue-steps.webp','chefchaouen-steps-lane-fig.webp',.3)
crop('grand-chefchaouen-blue.jpg','chefchaouen-decorated-courtyard-fig.webp',.5)
crop('akchour-waterfall.jpg','akchour-gorge-fig.webp',.62,60)

T='Best Things to Do in Chefchaouen: Day Trip or Overnight'
M='Best things to do in Chefchaouen on a day trip, one night or two: quiet hours in the blue lanes, the sunset walk, Akchour, entry fees and what to skip.'
def P(*a): return '      <p class="m-paras">'+' '.join(f'<span>{x}</span>' for x in a)+'</p>\n' if len(a)>1 else f'      <p>{a[0]}</p>\n'
toc=[]
def H2(i,t): toc.append((i,t)); return f'      <h2 class="article__h2" id="{i}">{t}</h2>\n'
def H3(t): return f'      <h3 class="article__h3">{t}</h3>\n'
def UL(*a): return '      <ul class="article__ul">'+''.join(f'<li>{x}</li>' for x in a)+'</ul>\n'
def FIG(f,alt): return f'      <figure class="article__fig"><img src="/assets/images/{f}" alt="{alt}" width="900" height="600" loading="lazy"></figure>\n'
def TB(head,rows): return '      <div class="dt-acc-wrap"><table class="dt-acc sdh-table mz-months wk-table"><thead><tr>'+''.join(f'<th scope="col">{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr><th scope="row">'+r[0]+'</th>'+''.join(f'<td>{c}</td>' for c in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>\n'
def A(u,t): return f'<a href="../{u}">{t}</a>'
def X(u,t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

b=''
b+=P('The best things to do in Chefchaouen are a walk in the blue lanes, the Kasbah, the Ras El Maa spring and the sunset from the Spanish Mosque.','With a second day, add the waterfalls of Akchour.')
b+=P('The hour matters more than the list. Our day trips from Tangier arrive at about 10:45, when the lanes are filling up.','Guests who sleep in Chefchaouen see the same lanes almost empty, before breakfast.')
b+=H2('one-day-or-overnight','What to Do in Chefchaouen in One Day, One Night or Two')
b+=P('Choose your stay first. It decides what you can see.')
b+=TB(['Your stay','What fits','What you miss','Our private tour'],[
 ['Day trip','The medina with a guide, lunch, then the Kasbah or the view from the Spanish Mosque','Sunset and the empty lanes',f'{A("tours/tangier-to-chefchaouen-day-trip.html","From Tangier")}, from €90, or {A("tours/fes-to-chefchaouen-day-trip.html","from Fes")}, from €100'],
 ['One night','All of the town, the sunset and an early walk','Akchour',f'{A("tours/3-day-fes-chefchaouen-volubilis-tour.html","3 days from Fes")}, from €340'],
 ['Two nights','All of the town and a day at Akchour','Very little',f'{A("tours/4-day-fes-to-tangier-via-chefchaouen.html","4 days, Fes to Tangier")}, from €485']])
b+=P('Prices are per person. On a day trip you have about 5 hours in town from Tangier, and 4 to 5 from Fes.','If you can choose, stay one night. It gives you both ends of the day.')
b+=H2('best-things-to-do','9 Best Things to Do in Chefchaouen')
b+=P('Numbers 1 to 7 are in town or a short walk from it. Numbers 8 and 9 need a car and a pair of good shoes.')
b+=H3('1. Walk the blue lanes before nine')
b+=P('<strong>Best hour:</strong> 07:30 to 09:00. <strong>Time:</strong> 1 to 2 hours. <strong>Cost:</strong> free.')
b+=P('At this hour you share the steps with a few cats. Go up from the main square, not down.','The lanes above it stay the quietest, even later in the day.')
b+=P('Do you come on a day trip? Walk up there after lunch, while the groups sit on the square.')
b+=FIG('chefchaouen-steps-lane-fig.webp','Stone steps between blue and white houses in the Chefchaouen medina')
b+=H3('2. Photograph the painted stairs')
b+=P('<strong>Best hour:</strong> before 08:00. <strong>Time:</strong> 30 minutes. <strong>Cost:</strong> often free, sometimes 5 to 20 MAD.')
b+=P('The famous stairs with flower pots are on Derb El Assri, also written Callejon El Asri. By late morning there is a queue.','Place El Haouta, a small square with a fountain, is a good second stop.')
b+=P('Some families decorate a corner and charge for photos. About 5 MAD is common, and 10 to 20 MAD for the big sets.','Ask the price first, or walk on. Most lanes cost nothing. Ask people before you photograph them too.')
b+=FIG('chefchaouen-decorated-courtyard-fig.webp','Blue courtyard in Chefchaouen decorated with plants and pots for photos')
b+=H3('3. Drink a mint tea on Uta el-Hammam square')
b+=P('<strong>Best hour:</strong> late afternoon. <strong>Time:</strong> 45 minutes. <strong>Cost:</strong> the price of your tea.')
b+=P('This is the main square of the old town. The red walls of the Kasbah are on one side, and the cafés are on the other.','Look for the minaret of the Grand Mosque. It has eight sides, and most minarets in Morocco have four.')
b+=H3('4. Climb the tower of the Kasbah')
b+=P('<strong>Open:</strong> about 09:00 to 17:00. <strong>Time:</strong> 45 minutes. <strong>Cost:</strong> 80 MAD, or 40 MAD for a child.')
b+=P('The town began here in 1471, as a small fortress. Inside there is a garden, a little museum and a tower above the roofs.','Our sources do not agree on a closing day. Ask your riad before you go.')
b+=P('Is your budget tight? The view from the Spanish Mosque is wider, and it is free.')
b+=H3('5. Cool your feet at Ras El Maa')
b+=P('<strong>Best hour:</strong> a hot afternoon. <strong>Time:</strong> 30 minutes. <strong>Cost:</strong> free.')
b+=P('Cold spring water comes out of the mountain at the eastern edge of the medina. Local women still wash wool and carpets here.','Small cafés sit beside the stream, and a fresh orange juice costs about 10 MAD.')
b+=H3('6. Watch the sunset from the Spanish Mosque')
b+=P('<strong>Best hour:</strong> leave the medina one hour before sunset. <strong>Time:</strong> 20 to 30 minutes uphill. <strong>Cost:</strong> free.')
b+=P('The path starts at Ras El Maa. At the top, the whole blue town is below you, with the mountains behind it.','The sun sets at about 17:10 in mid-December and 19:35 in mid-June.')
b+=P('The path has no lamps, so bring a light for the way down. You come for the hill and the view, not for the inside of the building.')
b+=H3('7. See the market on Monday or Thursday')
b+=P('<strong>Best hour:</strong> morning. <strong>Time:</strong> 1 hour. <strong>Cost:</strong> free.')
b+=P('Farmers come down from the Rif villages to sell vegetables, herbs and cheese. Many women wear a red and white striped cloth and a straw hat.','The market is below the old town. Ask your riad for the exact place that day.')
b+=H3('8. Walk to the waterfalls of Akchour')
b+=P('<strong>Best months:</strong> April to June. <strong>Time:</strong> half a day or a full day. <strong>Cost:</strong> the car.')
b+=P('Akchour is 45 to 50 minutes away by road. A path follows the river through a green gorge.','The first waterfall is 30 to 60 minutes on foot. The big one takes 4 to 6 hours, there and back.')
b+=P('From July to October the big fall can be thin. The river walk is still good, so stop at the first pools.')
b+=P('Without a tour, take a shared taxi. In 2026, expect about 25 to 35 MAD for a seat, or 150 to 200 MAD for the whole car, one way.','Agree on the return hour with the driver, because taxis are few in the late afternoon.')
b+=FIG('akchour-gorge-fig.webp','Falls and pink oleander in the river gorge at Akchour, near Chefchaouen')
b+=H3('9. Stand under God’s Bridge')
b+=P('<strong>Best hour:</strong> start before 10:00. <strong>Time:</strong> 45 to 90 minutes each way. <strong>Cost:</strong> free.')
b+=P('This is a natural arch of red rock, high above the river. It starts from Akchour too, but on a different path from the waterfalls.','Choose one of the two, or start early. In late summer, choose the bridge.')
b+=H2('free-things-to-do','Free Things to Do in Chefchaouen')
b+=P('Only the Kasbah sells a ticket. A full day without paying any entry fee looks like this:')
b+=UL('<strong>Early:</strong> the lanes above the square','<strong>Morning:</strong> the market, on Monday or Thursday','<strong>Afternoon:</strong> the stream at Ras El Maa','<strong>Evening:</strong> the sunset from the Spanish Mosque')
b+=H2('at-night','Things to Do in Chefchaouen at Night')
b+=P('Evenings are calm. The day visitors have left, and the town belongs to the people who live there.')
b+=UL('<strong>First:</strong> walk down from the Spanish Mosque while there is still some light.','<strong>Then:</strong> have dinner around Uta el-Hammam square, where it stays lively.','<strong>After dinner:</strong> take a slow walk under the street lamps. The blue looks darker, and the lanes are quiet.')
b+=P('Go back to your riad through the lanes where you see people. For a bar or a club, wait for Tangier.')
b+=H2('when-it-rains','What to Do in Chefchaouen When It Rains')
b+=P('Rain is common from November to March. Wet walls look even bluer, so keep your camera with you.')
b+=UL('<strong>Leave out Akchour.</strong> The path crosses the river, and the stones get slippery.','<strong>Visit the Kasbah</strong> in the first dry hour, because its garden is open to the sky.','<strong>Spend time in the wool shops,</strong> then eat a long lunch.','<strong>Watch your feet.</strong> The painted steps are slippery too.')
b+=P('Check that your riad has heating before you book a winter night. Not all of them do.')
b+=H2('buy-and-eat','What to Buy and Eat in Chefchaouen')
b+=H3('What to buy')
b+=P('Buy wool. Look for woven blankets, hats and thick jackets from the Rif. Leather slippers and carved wooden spoons are light to carry.','Some goods come from Fes, so ask, “Was this made here?”')
b+=P('We make no shop stops on our tours unless you ask for them.')
b+=H3('What to eat')
b+=UL('<strong>Goat cheese,</strong> fresh and mild, with bread and olives','<strong>Bissara,</strong> a thick bean soup with olive oil, good on a cold morning','<strong>Kefta tagine,</strong> small meatballs in tomato sauce, often with an egg')
b+=P(f'Lunch costs about €10 to €15 in the places our guides point out. For other plates to look for, read our guide to {A("blog/moroccan-food-dishes-to-try.html","Moroccan dishes")}.')
b+=H2('what-to-skip','What to Skip in Chefchaouen')
b+=TB(['Skip','Why','Do this instead'],[
 ['Only one hour in town, at midday','You see the queues, not the town','Stay a night, or take a tour with at least 4 hours there'],
 ['A day trip from Casablanca','About 5 hours by road each way','Go from Tangier or Fes'],
 ['Hashish, whoever offers it','It is illegal in Morocco','Say no once, and keep walking'],
 ['A big suitcase','Cars stop at the gates, and the lanes have steps','A small bag, and a riad near a gate']])
b+=P(f'Chefchaouen is a small, calm town. For the common tricks in the bigger cities, see our page on {A("blog/is-morocco-safe-for-tourists.html","safety in Morocco")}.')
b+=P(f'For the roads, the buses and all our tours with a night there, open the {A("destinations/chefchaouen.html","Chefchaouen travel page")}.',f'Or send us your dates on {X("https://wa.me/212621460083","WhatsApp")}, and we tell you if a day is enough.')
FAQ=[('Can non-Muslims visit the Grand Mosque in Chefchaouen?','No. Only Muslims go inside. You can see the door and the minaret well from the square.'),
('Is Chefchaouen good for children?','Yes, if they can walk. There are no cars in the lanes. Children like the cats and the water at Ras El Maa. Bring a baby carrier, not a stroller.'),
('How hard is the walk at Akchour?','The path to the first waterfall is easy, with some stones to step over. The big waterfall is a long day, for people who hike. Carry water.'),
('Can you see Akchour on a day trip to Chefchaouen?','Yes, but it takes the place of part of your time in town. Tell us when you book. To enjoy both, stay two nights.'),
('Why is Chefchaouen painted blue?','Nobody knows for sure. Some say Jewish families began it. Others say blue keeps houses cool. People repaint every year, often in spring.')]
toc.append(('chefchaouen-faq','Things to Do in Chefchaouen FAQ'))
b+='      <section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="chefchaouen-faq"><span class="bar"></span> Things to Do in Chefchaouen FAQ</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{a}</p></details>' for q,a in FAQ)+'\n      </section>\n'

# article
i=s.index('<article class="detail__main article">\n')+len('<article class="detail__main article">\n'); j=s.index('    </article>',i)
s=s[:i]+b+s[j:]
# toc
s=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda m:m[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in toc)+m[2],s,flags=re.S)
# related
uls=list(re.finditer(r'<ul class="article__related">.*?</ul>',s,re.S)); assert len(uls)==2
arrow=re.search(r'<svg.*?</svg>',uls[0][0])[0]
def rel(L): return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{arrow}<span>{t}</span></a></li>' for u,t in L)+'</ul>'
g=rel([('blog/chefchaouen-why-the-city-is-blue.html','Why Is Chefchaouen Blue?'),('blog/best-things-to-do-in-fes.html','Best Things to Do in Fes'),('blog/is-morocco-safe-for-tourists.html','Is Morocco Safe for Tourists?'),('blog/moroccan-food-dishes-to-try.html','Moroccan Food: Dishes to Try')])
t=rel([('tours/tangier-to-chefchaouen-day-trip.html','Chefchaouen Day Trip from Tangier'),('tours/fes-to-chefchaouen-day-trip.html','Chefchaouen Day Trip from Fes'),('tours/3-day-fes-chefchaouen-volubilis-tour.html','3-Day Fes, Chefchaouen and Volubilis Tour'),('tours/4-day-fes-to-tangier-via-chefchaouen.html','4-Day Fes to Tangier via Chefchaouen')])
s=s[:uls[0].start()]+t+s[uls[0].end():uls[1].start()]+g+s[uls[1].end():]
def R(a,c,n=1):
    global s
    assert s.count(a)>=n,(a,s.count(a)); s=s.replace(a,c)
R('<img src="/assets/images/fes-chouara-tannery.jpg" alt="Best things to do in Fes: the dye pits of the Chouara tannery seen from above" width="830" height="984"','<img src="/assets/images/chefchaouen-sunset-panorama.jpg" alt="Best things to do in Chefchaouen: sunset over the blue town and the Rif mountains" width="1034" height="968"')
R('fes-chouara-tannery.jpg','chefchaouen-sunset-panorama.jpg',3)
R('17 November 2025','25 November 2025'); R('"datePublished":"2025-11-17"','"datePublished":"2025-11-25"')
R('src="/assets/images/fes-royal-palace-gates.jpg" alt="Royal Palace doors on Place des Alaouites in Fes" width="1300" height="866"','src="/assets/images/chefchaouen-city.webp" alt="Blue lane under a lamp in Chefchaouen in the evening" width="1300" height="732"')
R('See Fes with a Local Guide','See Chefchaouen with a Local Guide')
R('Tell us when you arrive and how you like to walk. We answer with a route, a guide and a clear price.','Tell us where you start and how many nights you have. We answer with a private plan and a clear price.')
R('Plan Your Fes Days','Plan Your Chefchaouen Stay')
R('Best Things to Do in Fes: Prices, Hours and Closing Days',T,3)
R('Best things to do in Fes with entry fees, opening hours and closing days. See what to visit first, what to skip, and plans for Friday, one day or two.',M,4)
R('best things to do in fes, things to do in fes morocco, free things to do in fes, fes at night, fes on a friday','best things to do in chefchaouen, things to do in chefchaouen morocco, free things to do in chefchaouen, chefchaouen at night, what to buy in chefchaouen')
R('best-things-to-do-in-fes.html','best-things-to-do-in-chefchaouen.html')
s=s.replace('../blog/best-things-to-do-in-chefchaouen.html"><svg','../blog/best-things-to-do-in-fes.html"><svg')
for x in ('<h1>%s</h1>','"headline":"%s"','"position":3,"name":"%s"'): R(x%'Best Things to Do in Fes',x%'Best Things to Do in Chefchaouen')
f={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
s=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(f,ensure_ascii=False,separators=(',',':'))+'</script>',s,flags=re.S)
open(F,'w',encoding='utf-8',newline='').write(s)
B=open('blog.html',encoding='utf-8',newline='').read()
o="Morocco's Blue Pearl in the Rif Mountains — wander the blue-washed medina, catch sunset at the Spanish Mosque, hike to waterfalls, and shop for local crafts."
assert B.count(o)==1
open('blog.html','w',encoding='utf-8',newline='').write(B.replace(o,'What fits in a day trip, one night or two, the best hour for each place, when Akchour has water, and what to skip.'))
S=open('sitemap.xml',encoding='utf-8',newline='').read()
o='best-things-to-do-in-chefchaouen.html</loc><lastmod>2026-11-09'; assert S.count(o)==1
open('sitemap.xml','w',encoding='utf-8',newline='').write(S.replace(o,o[:-10]+'2026-12-26'))
print(len(T),len(M))
