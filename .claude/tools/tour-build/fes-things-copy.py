# Built blog/best-things-to-do-in-fes.html on 2026-12-26 from the Marrakech post layout. Never re-run.
import re, json, html
from PIL import Image
SRC='blog/best-things-to-do-in-marrakech.html'; F='blog/best-things-to-do-in-fes.html'
s=open(SRC,encoding='utf-8').read()
# landscape crops for the article figures
def crop(src,out,top):
    im=Image.open('assets/images/'+src).convert('RGB'); w,h=im.size; ch=round(w*2/3); y=round((h-ch)*top)
    im.crop((0,y,w,y+ch)).resize((900,600)).save('assets/images/'+out,'WEBP',quality=68)
crop('grand-fes-blue-gate.jpg','fes-blue-gate-fig.webp',.35)
crop('fes-alley-bou-inania-minaret.jpg','fes-bou-inania-minaret-fig.webp',.12)

T='Best Things to Do in Fes: Prices, Hours and Closing Days'
M='Best things to do in Fes with entry fees, opening hours and closing days. See what to visit first, what to skip, and plans for Friday, one day or two.'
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
b+=P('The best things to do in Fes are the Blue Gate, the Bou Inania and Al-Attarine madrasas, the coppersmiths of Seffarine and the Chouara tannery.','All of them are in the old medina, and you can see them in one morning.')
b+=P('Start at the Blue Gate and walk down. From there to the tannery is about 2 km, and nearly all of it goes downhill.','We start our own walks at 09:00, because the dye pits are busiest before lunch.')
b+=H2('prices-and-hours','Fes Attractions: Entry Fees, Hours and Closing Days')
b+=P('Fees are for one foreign adult, in dirhams. We checked them on 26 December 2026. Pay in cash and carry small notes.')
b+=TB(['Place','Fee','Open','Usually closed'],[
 ['Bou Inania Madrasa','About 20 MAD','About 09:00–18:00','Friday, and at prayer times'],
 ['Al-Attarine Madrasa','About 20 MAD','About 09:00–18:00','Short stops at prayer times'],
 ['Nejjarine Museum','About 20 MAD','About 10:00–17:00','Ask your riad'],
 [X('https://fnm.ma/museums/44','Al Batha Museum'),'60 MAD','10:00–18:00','Tuesday'],
 ['Ibn Danan Synagogue','20 to 25 MAD','About 09:00–17:00','Saturday'],
 ['Jnan Sbil gardens','Free','About 09:00–18:00','Monday'],
 ['Chouara tannery','Free, from a shop terrace','Best in the morning','Open every day'],
 ['Marinid Tombs','Free','Open hillside','Never, but go by day']])
b+=P('Only the Al Batha Museum shows its hours and fee on an official page. For the others, our sources do not always agree.','If one place matters to you, ask your riad to call before you walk there.')
b+=H2('best-things-to-do-in-fes','11 Best Things to Do in Fes')
b+=P('Numbers 1 to 7 follow the walk downhill. Number 8 is back near the Blue Gate. For 9 to 11, take a taxi.')
b+=H3('1. Enter the medina through the Blue Gate')
b+=P('Bab Bou Jeloud is blue on the outside and green on the inside. Behind it, two lanes run down through the old city.','Take Talaa Kebira, the main one. You pass spice stalls, old fountains and ovens where families bring their bread to bake.')
b+=P('Remember one rule for later. If you lose your way, walk uphill, and you come back to the gate.')
b+=FIG('fes-blue-gate-fig.webp','Blue tiles and arches of Bab Bou Jeloud, the Blue Gate of the Fes medina')
b+=H3('2. Stand in the courtyard of Bou Inania')
b+=P('This 14th-century college is the grandest in Fes, and it has its own minaret. Look at the walls from the ground up: tiles, then plaster, then cedar.','Thirty minutes is enough.')
b+=P(f'In December 2026, the city asked for {X("https://fr.le360.ma/culture/a-fes-nouvelle-rehabilitation-en-vue-pour-la-medersa-bou-inania-chef-doeuvre-darchitecture-merinide_Y6KQNBOD5NA5ZHKRUHQJ55CCU4/","restoration studies (in French)")}. No closing date is announced. Ask before you go.')
b+=FIG('fes-bou-inania-minaret-fig.webp','Tiled minaret of Bou Inania Madrasa above the shops of a Fes medina lane')
b+=H3('3. See the woodwork at Nejjarine')
b+=P('Nejjarine means carpenters. On their square, a tiled fountain stands beside an 18th-century inn for merchants.','The inn is now a museum of wooden tools, doors and chests. Is your time short? The fountain is free, and it is the best part.')
b+=H3('4. Compare it with Al-Attarine Madrasa')
b+=P('Al-Attarine is much smaller than Bou Inania, and the detail is finer. Tiles and carved plaster cover it from floor to ceiling.','If you pay for only one madrasa on a Friday, make it this one.')
b+=H3('5. Look through the doors of the Qaraouiyine')
b+=P('The Qaraouiyine was founded in 859, and it is often called the oldest university in the world. Only Muslims go inside.','When a door is open, you can see the white courtyard from the lane. Stand to one side, and do not photograph people at prayer.')
b+=H3('6. Listen to the coppersmiths on Seffarine Square')
b+=P('You hear this square before you see it. Men hammer pots and trays by hand, out in the open.','Sit down for a mint tea and watch. The biggest cauldrons are for weddings.')
b+=FIG('grand-fes-coppersmith-fig.webp','Coppersmith working among copper pots at his shop in the Fes medina')
b+=H3('7. Look down on the Chouara tannery')
b+=P('Men stand in stone pits and work the hides by hand. You watch from the terrace of a leather shop, and the shop gives you mint for the smell.','The smell is strong. It gets worse as the day warms up.')
b+=P('You do not need a ticket or a guide to go up. You can leave without buying.')
b+=H3('8. Rest in the garden of the Al Batha Museum')
b+=P('This old palace opened again in February 2025 as a museum of Islamic arts. It shows Quran manuscripts, ceramics, carpets and metalwork.','More than half of it is an Andalusian garden with a huge oak. Come here after lunch, when your legs are tired.')
b+=H3('9. Photograph the Royal Palace doors')
b+=P('The tall brass doors shine on Place des Alaouites. The palace is closed to visitors, so this is a stop of ten minutes.','Go early, before the tour groups stand in front of them.')
b+=H3('10. Walk through the Mellah')
b+=P('The old Jewish quarter begins beside the palace. Its houses have wooden balconies over the street, which you do not see in the medina.','Go into the Ibn Danan Synagogue. A caretaker opens the door and takes the entry fee.')
b+=H3('11. Watch the sunset from the Marinid Tombs')
b+=P('The tombs are ruins on a hill north of the walls. You come for the view: the whole medina lies below you.','Go up by taxi and ask the driver to wait. Come down when the light goes, because the hill is empty after dark.')
b+=H2('free-things-to-do','Free Things to Do in Fes')
b+=P('The best of Fes is in the street, so a day without tickets is still a good one:')
b+=UL('The Blue Gate and the walk down Talaa Kebira','The Nejjarine fountain','Seffarine Square and its coppersmiths','The courtyard of the Qaraouiyine, seen from the door','The Royal Palace doors','Jnan Sbil, a shady garden between the palace and the Blue Gate')
b+=H2('fes-on-a-friday','What to Do in Fes on a Friday')
b+=P('Friday is the day of the big midday prayer. Many small shops close at about 13:00 and stay closed. The main sights are open, except Bou Inania.')
b+=UL('<strong>Morning:</strong> start at 09:00, while the workshops are open. When we walk on a Friday, we look at Bou Inania from the door and stay longer at Al-Attarine.','<strong>Lunch:</strong> eat couscous, the Friday dish. Some places cook it only on this day.','<strong>Afternoon:</strong> visit the Al Batha Museum, then the Jnan Sbil gardens.')
b+=P('Do you want to buy ceramics or leather? Shop on another day. Friday is also a good day to leave the city.')
b+=H2('at-night','Things to Do in Fes at Night')
b+=P('Fes goes to bed earlier than Marrakech. There is no big square with musicians, so plan a quiet evening.','The sun sets at about 17:20 in December and 19:40 in June.')
b+=UL('<strong>Before sunset:</strong> take a taxi up to the Marinid Tombs.','<strong>Dinner:</strong> choose a terrace near the Blue Gate, where the lanes stay busy, or eat in your riad. Riads often need your order in the morning.',f'<strong>On the plate:</strong> try pastilla, a sweet and salty pie that Fes is known for. Our guide to {A("blog/moroccan-food-dishes-to-try.html","Moroccan dishes")} tells you what else to order.')
b+=P('The lanes get dark and empty when the shops close.','Ask your riad to send someone to meet you at the nearest gate. Save the riad’s phone number before you go out.')
b+=H2('one-or-two-days','Fes in One or Two Days')
b+=H3('One day in Fes')
b+=UL('<strong>09:00:</strong> the Blue Gate, Bou Inania and Talaa Kebira.','<strong>10:45:</strong> Nejjarine, Al-Attarine and the Qaraouiyine doors.','<strong>11:45:</strong> Seffarine Square, then the tannery.','<strong>13:00:</strong> lunch in the medina.','<strong>15:00:</strong> a taxi from Bab Rcif, near the tannery, back up to the Al Batha Museum.','<strong>One hour before sunset:</strong> the Marinid Tombs.')
b+=P(f'The taxi after lunch saves you the climb. On our {A("tours/fes-medina-guided-tour.html","private Fes medina walk")}, a guide takes you through the morning part and the palace doors in 3 to 4 hours.','It costs from €45 per person for two travellers.')
b+=H3('Two days in Fes')
b+=P('On the second morning, see the Royal Palace doors, the Mellah and Jnan Sbil. They are close together. Then go back to the workshop you liked most.','If one medina day is enough for you, use day two for a trip outside the city.')
b+=H2('what-to-skip','What to Skip or Avoid in Fes')
b+=P('Visitors often complain online about the first three.')
b+=TB(['Skip or avoid','Why','Do this instead'],[
 ['A stranger who leads you to the tannery','He wants money, or a commission from the shop','Say “la, shukran”, then ask a shopkeeper the way'],
 ['A long carpet show','First tea, then strong pressure to buy','Go in only if you want a carpet, and set your limit first'],
 ['A guide without a badge','You may see more shops than sights','Ask for the official badge and agree the price and hours'],
 ['Four monuments before lunch','You stop looking','Two madrasas, then the workshops']])
b+=P(f'A guide should tell you before you start if there are shops on the route. Our page on {A("blog/is-morocco-safe-for-tourists.html","safety in Morocco")} explains the other tricks.')
b+=H2('day-trips','Day Trips from Fes')
b+=P('Two full days in the medina are tiring. A day outside helps. These are our own private trips, with our “From” price per person.')
b+=TB(['Day trip','Drive','Price','Best for'],[
 [A('tours/fes-volubilis-meknes-day-trip.html','Volubilis and Meknes'),'1.5 hours to Volubilis','From €85','Roman mosaics and an imperial city'],
 [A('tours/fes-middle-atlas-ifrane-azrou-day-trip.html','Ifrane and Azrou'),'1 hour 15 minutes to Ifrane','From €85','Cedar forest, wild monkeys, cool air'],
 [A('tours/fes-to-chefchaouen-day-trip.html','Chefchaouen'),'3.5 hours each way','From €100','The blue town, if you accept a long day']])
b+=P('The Sahara is too far for one day. Merzouga is 8 to 9 hours away with stops.',f'Our {A("desert-tours-from-fes.html","desert tours from Fes")} start at two days.')
b+=P(f'For the airport, the trains and the weather, open our {A("destinations/fes.html","Fes travel page")}.',f'Or send us your dates on {X("https://wa.me/212621460083","WhatsApp")}, and we plan your days with you.')
FAQ=[('Is Fes good for children?','Yes, for a short morning. Children like the donkeys, the coppersmiths and the bread ovens. Hold hands, because loaded donkeys and carts need the whole lane. After lunch, let them run in Jnan Sbil.'),
('Can you visit the Fes medina with a stroller or a wheelchair?','It is very hard. The lanes are steep, uneven and have steps. Bring a baby carrier. If you cannot walk far, see the palace doors, Jnan Sbil and the hill view by car.'),
('How much cash do you need for entry fees in Fes?','About 150 MAD per adult pays for every place in our table. For the morning walk alone, 60 MAD is enough. Add money for lunch and taxis.'),
('What changes in Fes during Ramadan 2027?','Ramadan should run from about 8 February to 9 March 2027, depending on the moon. Monuments may close earlier, and most cafés open after sunset. Visit in the morning, and eat lunch in your riad.'),
('What can you do in Fes when it rains?','Visit the Al Batha and Nejjarine museums, and take a long lunch. Wear shoes with a good grip, because the stone lanes get slippery. Keep the Marinid Tombs for a clear evening.')]
toc.append(('fes-faq','Things to Do in Fes FAQ'))
b+='      <section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="fes-faq"><span class="bar"></span> Things to Do in Fes FAQ</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{a}</p></details>' for q,a in FAQ)+'\n      </section>\n'

# article
i=s.index('<article class="detail__main article">\n')+len('<article class="detail__main article">\n'); j=s.index('    </article>',i)
s=s[:i]+b+s[j:]
# toc
s=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda m:m[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in toc)+m[2],s,flags=re.S)
# related
uls=list(re.finditer(r'<ul class="article__related">.*?</ul>',s,re.S)); assert len(uls)==2
arrow=re.search(r'<svg.*?</svg>',uls[0][0])[0]
def rel(L): return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{arrow}<span>{t}</span></a></li>' for u,t in L)+'</ul>'
g=rel([('blog/best-things-to-do-in-marrakech.html','Best Things to Do in Marrakech'),('blog/is-morocco-safe-for-tourists.html','Is Morocco Safe for Tourists?'),('blog/moroccan-food-dishes-to-try.html','Moroccan Food: Dishes to Try'),('blog/what-to-wear-in-morocco.html','What to Wear in Morocco')])
t=rel([('tours/fes-medina-guided-tour.html','Fes Guided Tour of the Medina'),('tours/fes-volubilis-meknes-day-trip.html','Volubilis Day Trip from Fes'),('tours/fes-to-chefchaouen-day-trip.html','Chefchaouen Day Trip from Fes'),('tours/3-day-fes-to-merzouga-desert-tour.html','3-Day Fes to Merzouga Desert Tour')])
s=s[:uls[0].start()]+t+s[uls[0].end():uls[1].start()]+g+s[uls[1].end():]
# hero, banner, head
def R(a,c,n=1):
    global s
    assert s.count(a)>=n,(a,s.count(a)); s=s.replace(a,c)
R('<img src="/assets/images/marrakech-spice-shop-hero.webp" alt="Best things to do in Marrakech: a traveller at a spice shop in the souks" width="1600" height="1106"','<img src="/assets/images/fes-chouara-tannery.jpg" alt="Best things to do in Fes: the dye pits of the Chouara tannery seen from above" width="830" height="984"')
R('marrakech-spice-shop-hero.webp','fes-chouara-tannery.jpg',3)
R('12 November 2025','17 November 2025'); R('"datePublished":"2025-11-12"','"datePublished":"2025-11-17"')
R('src="/assets/images/marrakech-koutoubia-rooftops-banner.webp" alt="Koutoubia minaret and the rooftops of Marrakech with the Atlas Mountains behind" width="1600" height="900"','src="/assets/images/fes-royal-palace-gates.jpg" alt="Royal Palace doors on Place des Alaouites in Fes" width="1300" height="866"')
R('See Marrakech with a Local Guide','See Fes with a Local Guide')
R('Tell us your dates and what you like. We answer with a plan for each day and a clear price.','Tell us when you arrive and how you like to walk. We answer with a route, a guide and a clear price.')
R('Plan Your Marrakech Days','Plan Your Fes Days')
R('Best Things to Do in Marrakech: Prices, Hours and Local Tips',T,3)
R('Best things to do in Marrakech with prices, opening hours and closing days. What is worth your time, what to skip, and plans for 1, 2 or 3 days.',M,4)
R('best things to do in marrakech, things to do in marrakech, free things to do in marrakech, things to do in marrakech at night, marrakech in 3 days','best things to do in fes, things to do in fes morocco, free things to do in fes, fes at night, fes on a friday')
R('best-things-to-do-in-marrakech.html','best-things-to-do-in-fes.html')
s=s.replace('../blog/best-things-to-do-in-fes.html"><svg','../blog/best-things-to-do-in-marrakech.html"><svg')
s=s.replace('<h1>Best Things to Do in Marrakech</h1>','<h1>Best Things to Do in Fes</h1>').replace('"headline":"Best Things to Do in Marrakech"','"headline":"Best Things to Do in Fes"').replace('"position":3,"name":"Best Things to Do in Marrakech"','"position":3,"name":"Best Things to Do in Fes"')
f={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
s=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(f,ensure_ascii=False,separators=(',',':'))+'</script>',s,flags=re.S)
open(F,'w',encoding='utf-8',newline='').write(s)
# blog card + sitemap
B=open('blog.html',encoding='utf-8',newline='').read()
o="A huge car-free medina, medieval madrasas, the famous tanneries and artisan souks — the best things to do in Fes, Morocco's spiritual and cultural capital."
assert B.count(o)==1
open('blog.html','w',encoding='utf-8',newline='').write(B.replace(o,'What each place costs, which day it is closed, and the best order to walk the medina, with plans for Friday and for one or two days.'))
S=open('sitemap.xml',encoding='utf-8',newline='').read()
o='best-things-to-do-in-fes.html</loc><lastmod>2026-11-09'; assert S.count(o)==1
open('sitemap.xml','w',encoding='utf-8',newline='').write(S.replace(o,o[:-10]+'2026-12-26'))
print(len(T),len(M))
