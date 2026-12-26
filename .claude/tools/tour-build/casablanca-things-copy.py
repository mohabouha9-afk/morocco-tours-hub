# Built blog/best-things-to-do-in-casablanca.html on 2026-12-26 from the Essaouira post layout. Never re-run.
import re, json
from PIL import Image
SRC='blog/best-things-to-do-in-essaouira.html'; F='blog/best-things-to-do-in-casablanca.html'
s=open(SRC,encoding='utf-8').read()
E=open('.claude/tools/tour-build/essaouira-things-copy.py',encoding='utf-8').read()
exec(E[E.index('def P('):E.index('def K(')])  # same block helpers as the Essaouira post
I='assets/images/'
im=Image.open(I+'casablanca.webp').convert('RGB'); w,h=im.size
im.crop((0,h-round(w*2/3),w,h) if False else (0,0,w,round(w*2/3))).resize((1600,1067),Image.LANCZOS).save(I+'casablanca-hassan-ii-mosque-evening-hero.webp','WEBP',quality=80)
cw=1500; x=round(w*.62)-cw//2; im.crop((x,60,x+cw,1060)).resize((900,600),Image.LANCZOS).save(I+'casablanca-minaret-detail-fig.webp','WEBP',quality=78)
T='Best Things to Do in Casablanca: What Is Open and When'
M='Best things to do in Casablanca, with prices and opening days: Hassan II Mosque, Habous, Art Deco streets, the market, evenings and what to skip.'
def K(a,b,c): return P(f'<strong>When:</strong> {a}. <strong>Allow:</strong> {b}. <strong>Cost:</strong> {c}.')

b=''
b+=P('The best things to do in Casablanca are the Hassan II Mosque, the old medina, the Art Deco centre, a fish lunch at the market and the Habous quarter.','You can see all five in one day.')
b+=P('Start with the mosque, because it opens to visitors only at set times. On our city tour we pick guests up at 08:30 for the 09:00 visit.','Everything else in Casablanca is easier to move around.')
b+=H2('few-hours-or-one-day','What to Do in Casablanca in a Few Hours, One Day or Two')
b+=TB(['Your time','What to do','How to do it'],[
 ['A few hours','The mosque inside, the old medina, a drive through the centre and the Habous',f'Our {A("tours/hassan-ii-mosque-casablanca-city-tour.html","private half-day tour")}, from €60 per person'],
 ['One day','All of that, then lunch at the market and the sunset by the mosque','The same tour in the morning, then the tram or a taxi'],
 ['Two days','Casablanca first, then Rabat',f'Our {A("tours/rabat-private-city-tour.html","Rabat city tour")}. Ask us for the price from Casablanca']])
b+=P('Did you land late, with Marrakech as your next stop? Sleep in Casablanca and see the mosque in the morning.','You can still be in Marrakech for dinner. The drive takes about 3 hours.')
b+=H2('top-10','Top 10 Things to Do in Casablanca')
b+=P('Numbers 1 to 7 follow the order of a good day. Prices are from December 2026.')
b+=H3('1. Go inside the Hassan II Mosque')
b+=K('09:00 or 10:00, every day','1 hour','140 MAD for an adult')
b+=P('The mosque stands partly over the ocean, and non-Muslims can go inside with a mosque guide. You see the prayer hall, then the marble fountains of the ablution hall below.')
b+=P(f'The mosque’s {X("https://www.fmh2.ma/en/mosque/visits/paid-guided-tour","English page")} and {X("https://www.fmh2.ma/fr/mosqu%C3%A9e/visites/visites-guid%C3%A9es-payantes","French page")} give different afternoon times.','Both list 09:00 and 10:00 every day, Fridays included. Choose one of those.')
b+=P('Cover your shoulders and knees. Bring socks, because you take off your shoes and the floor is cold in winter.')
b+=FIG('casablanca-minaret-detail-fig.webp','Carved stone and green tiles on the minaret of the Hassan II Mosque in Casablanca')
b+=H3('2. Walk the old medina to the Sqala')
b+=K('late morning','45 minutes','free')
b+=P('This medina is small, and it sells more phone covers than carpets. Come to see daily life, not to shop.','Go in by Bab Marrakech and walk down towards the port. That is the way our guides take.')
b+=P('You come out at the Sqala, a sea bastion from the 18th century. Its cannons still point at the port, and there is a garden restaurant inside the walls.')
b+=H3('3. Eat fish at the Marché Central')
b+=K('12:00 to 14:00','1 hour','about 50 to 100 MAD a person')
b+=P('Buy your fish at a stall, and a small kitchen beside it grills it for you.','Ask the price per kilo and the grilling charge before you say yes.')
b+=P('The market is being renovated, but it is still open. Some fish kitchens close on Friday, others on Monday.')
b+=H3('4. Look up at the Art Deco centre')
b+=K('after lunch, by daylight','1 hour','free')
b+=P('Walk along Boulevard Mohammed V, beside the market. Most ground floors are ordinary shops, so look above them.','You will see carved balconies, tiled bands and round corners from the 1920s and 1930s.')
b+=P('Continue to Mohammed V Square, about 1.3 km away. The law courts, the main post office and the fountain stand around it.')
b+=P('An Art Deco exhibition is on at La Coupole, in the Arab League Park, until 18 February 2027.')
b+=H3('5. Step inside the Sacré-Cœur')
b+=K('8:00 to 18:30, last entry 18:15','30 minutes','50 MAD')
b+=P('This tall white building was a cathedral. Today it is used for exhibitions and events. It stands beside the Arab League Park, a short walk from Mohammed V Square.')
b+=P(f'An event can close it to visitors. Check the {X("https://www.sacre-coeur.ma/en/visiter/individuels","Sacré-Cœur website")} on the day. If you are short of time, the outside is enough.')
b+=H3('6. Buy pastries in the Habous')
b+=K('late morning or late afternoon','1 hour','free')
b+=P('The Habous was built in the last century as a new medina, with stone arcades and straight lanes.','It is calmer than the old one, and better for shopping. Come for almond pastries, olives, books and leather slippers.')
b+=P('The Royal Palace is next door. You can look at the gates, but nobody goes in. Do not photograph the guards.')
b+=H3('7. Come back to the mosque for sunset')
b+=K('30 minutes before sunset','45 minutes','free')
b+=P('The big square around the mosque is open without a ticket. Stand by the sea wall and look back at the minaret. When the sky turns dark blue, the lights come on.')
b+=P('The sun sets at about 17:30 in late December, 18:45 in late March and 19:45 in late June.')
b+=H3('8. Visit the Museum of Moroccan Judaism')
b+=K('Sunday to Friday, from 10:00, or 11:00 on Sunday','1 hour','50 MAD')
b+=P(f'This small {X("https://www.jewishmuseumcasa.com/","museum")} is in Oasis, a quiet area in the south of the city. It keeps lamps, wedding clothes and Torah cases from Jewish families all over Morocco.')
b+=P('Go by taxi and have the address ready: 81 rue Chasseur Jules Gros. We can add it to our city tour.')
b+=H3('9. Walk by the ocean in Ain Diab')
b+=K('late afternoon','1 to 2 hours','free')
b+=P('Ain Diab is the beach side of the city. Families walk, boys play football on the sand, and the cafés face the waves. Tram line T2 ends here.')
b+=P(f'In April 2026 the city began to {X("https://fr.le360.ma/societe/corniche-de-casablanca-debut-de-loperation-coup-de-poing-contre-des-etablissements-emblematiques_CBBBCKKM2RFI5APU54GANSIDBM/","clear illegal buildings")} from this seafront, some beach clubs among them.','Call before you go to a club that an old guide recommends.')
b+=H3('10. Have dinner at Rick’s Café')
b+=K('from 18:30, or lunch from 12:00','2 hours','main dishes 190 to 235 MAD')
b+=P('It is a copy of the bar in the film, with arches, lamps and a piano. You pay for the setting as much as for the food.','Book a table. The bar takes people without a booking.')
b+=P(f'Shorts, sportswear and flip-flops are refused at dinner. {X("https://www.rickscafe.ma/en/reservation/","Rick’s Café")} is closed from 1 to 5 January 2027.')
b+=H2('what-is-open','What Is Open in Casablanca on Friday, Sunday or a Rainy Day')
b+=P('Casablanca never closes completely. These are the hours to plan around.')
b+=TB(['Place','Friday','Saturday','Sunday'],[
 ['Hassan II Mosque','09:00 and 10:00 visits','09:00, 10:00 and 11:00 visits','09:00, 10:00 and 11:00 visits'],
 ['Sacré-Cœur','8:00 to 18:30','8:00 to 18:30','8:00 to 18:30'],
 ['Marché Central','Go before 14:00','Open, busy','Open, busy'],
 ['Museum of Moroccan Judaism','10:00 to 17:00','No visits listed','11:00 to 16:00']])
b+=P('On Friday, many small shops close for the midday prayer. Do the mosque first, then have a long lunch.','Hours change in Ramadan, expected from about 8 February to 9 March 2027.')
b+=P('For a rainy day, stay indoors in this order:')
b+=UL('<strong>Morning:</strong> the mosque, then its own museum (30 MAD, closed from 13:30 to 14:30)','<strong>Midday:</strong> lunch under the roof of the market','<strong>Afternoon:</strong> the Sacré-Cœur or the Museum of Moroccan Judaism','<strong>Late:</strong> pastries in the Habous, where the arcades keep you dry')
b+=H2('at-night','Things to Do in Casablanca at Night')
b+=P('An evening in Casablanca means dinner and the ocean, not a night market. This is a simple plan:')
b+=UL('<strong>Sunset:</strong> the square by the mosque','<strong>Dinner:</strong> Rick’s Café, or fish in Ain Diab','<strong>After:</strong> a taxi to your hotel door')
b+=P('The mosque, the medina and the market look close on a map. After dark, do not walk between them.','Avoid the streets around Bab Marrakech and the road from the mosque to the port. A short taxi ride solves it.')
b+=H2('getting-around','Getting Around Casablanca by Tram, Taxi and on Foot')
b+=UL('<strong>Tram:</strong> 8 MAD a ride. T1 stops at the Marché Central and Mohammed V Square. T2 goes to Ain Diab. T3 links Casa Port station with the Habous. No line stops at the mosque.','<strong>Red taxi:</strong> three passengers at most. Ask for the meter before you sit down. If the driver says no, take the next one. Night rides cost more.','<strong>On foot:</strong> the old medina to the market takes 15 minutes, and the market to Mohammed V Square 17 minutes.','<strong>Too far to walk:</strong> the mosque to the Habous is about 6 km. The mosque to Ain Diab beach is about 4 km.')
b+=P('Leave extra time between 17:00 and 19:00, when the whole city drives home.')
b+=H2('what-to-skip','What to Skip in Casablanca')
b+=TB(['Skip','Why','Do this instead'],[
 ['A stranger who offers to take you to the mosque','They ask for money at the end, or stop at a shop','Tickets are sold at the desk by the mosque'],
 ['Souvenirs in the old medina','Few crafts, many everyday goods','The Habous'],
 ['The Mahkama du Pacha as a special trip','It is a working office, and visitors are often turned away','Look at the outside while you are in the Habous'],
 ['A second day in the city, if your trip is short','You have seen the best of it',f'Drive on to Rabat, Fes or {A("blog/best-things-to-do-in-marrakech.html","Marrakech")}']])
b+=P(f'Road works for the {X("https://www.infomediaire.net/casablanca-lavenue-royale-entre-dans-sa-phase-dexecution/","Avenue Royale")}, between the centre and the mosque, are planned to last three years. A street on your map may be closed.')
b+=P(f'For layovers, cruise stops and the weather, open our {A("destinations/casablanca.html","Casablanca travel page")}.',f'Or send us your flight times on {X("https://wa.me/212621460083","WhatsApp")}, and we tell you what fits.')
FAQ=[('Is Casablanca good for children?','Yes, for a day. Children like the tram ride and the sand at Ain Diab. The Arab League Park is free and has room to run.'),
('Does Casablanca have a beach where you can swim?','Yes, at Ain Diab. The water is cool and the waves can be strong, so swim only near lifeguards. For a beach holiday, choose Agadir.'),
('Was the film Casablanca made in Casablanca?','No. It was filmed in California in 1942, mostly in a studio. Rick’s Café opened many years later as a tribute to the film.'),
('What food should we try in Casablanca?','Fish first: grilled sardines, fried squid or a fish tagine. Then almond pastries in the Habous. On Friday, look for couscous at lunch.'),
('Do we need a guide in Casablanca?','Not for the market or Ain Diab. The mosque ticket includes a mosque guide. A private tour helps most when you have only a few hours.')]
toc.append(('casablanca-faq','Things to Do in Casablanca FAQ'))
b+='      <section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="casablanca-faq"><span class="bar"></span> Things to Do in Casablanca FAQ</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{a}</p></details>' for q,a in FAQ)+'\n      </section>\n'

i=s.index('<article class="detail__main article">\n')+len('<article class="detail__main article">\n'); j=s.index('    </article>',i)
s=s[:i]+b+s[j:]
s=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda m:m[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in toc)+m[2],s,flags=re.S)
uls=list(re.finditer(r'<ul class="article__related">.*?</ul>',s,re.S)); assert len(uls)==2
arrow=re.search(r'<svg.*?</svg>',uls[0][0],re.S)[0]
def rel(L): return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{arrow}<span>{t}</span></a></li>' for u,t in L)+'</ul>'
t=rel([('tours/hassan-ii-mosque-casablanca-city-tour.html','Hassan II Mosque and Casablanca City Tour'),('tours/casablanca-to-marrakech-transfer.html','Casablanca to Marrakech Transfer'),('tours/7-day-morocco-tour-from-casablanca.html','7-Day Morocco Tour from Casablanca'),('tours/morocco-tours-from-casablanca.html','All Tours from Casablanca')])
g=rel([('blog/best-things-to-do-in-marrakech.html','Best Things to Do in Marrakech'),('blog/best-things-to-do-in-fes.html','Best Things to Do in Fes'),('blog/best-things-to-do-in-essaouira.html','Best Things to Do in Essaouira'),('blog/is-morocco-safe-for-tourists.html','Is Morocco Safe for Tourists?')])
s=s[:uls[0].start()]+t+s[uls[0].end():uls[1].start()]+g+s[uls[1].end():]
def R(a,c,n=1):
    global s
    assert s.count(a)>=n,(a,s.count(a)); s=s.replace(a,c)
R('<img src="/assets/images/essaouira-ramparts-hero.webp" alt="Best things to do in Essaouira: the Skala de la Ville sea wall with its old cannons" width="1920" height="1280"','<img src="/assets/images/casablanca-hassan-ii-mosque-evening-hero.webp" alt="Best things to do in Casablanca: the Hassan II Mosque lit up beside the ocean" width="1600" height="1067"')
R('essaouira-ramparts-hero.webp','casablanca-hassan-ii-mosque-evening-hero.webp')
R('17 February 2026','6 February 2026'); R('"datePublished":"2026-02-17"','"datePublished":"2026-02-06"')
R('src="/assets/images/essaouira-sea-walls-dusk.webp" alt="Sea walls of Essaouira and the port at dusk" width="1920" height="1280"','src="/assets/images/casablanca-hassan-ii-sunset-1600.webp" alt="Hassan II Mosque in Casablanca at sunset, seen from the rocks" width="1600" height="1200"')
R('See Essaouira with a Local Guide','See Casablanca with a Local Guide')
R('Tell us your dates and if you want a day or a night by the sea. We answer with a private plan and a clear price.','Tell us your date and your hotel, flight or ship. We answer with a private plan and a clear price.')
R('Plan Your Essaouira Trip','Plan Your Casablanca Visit')
R('Best Things to Do in Essaouira, Hour by Hour, with Prices',T,3)
R('Best things to do in Essaouira by the hour: port, walls at sunset, beach and Sidi Kaouki, with prices, a plan for windy days and what to skip.',M,4)
R('best things to do in essaouira, things to do in essaouira in one day, free things to do in essaouira, essaouira at night, what to do in essaouira when it rains','best things to do in casablanca, things to do in casablanca, top 10 things to do in casablanca, things to do in casablanca for a day, things to do in casablanca at night')
related=s.count('../blog/best-things-to-do-in-essaouira.html')
s=s.replace('../blog/best-things-to-do-in-essaouira.html','@@E@@'); R('best-things-to-do-in-essaouira.html','best-things-to-do-in-casablanca.html'); s=s.replace('@@E@@','../blog/best-things-to-do-in-essaouira.html')
for x in ('<h1>%s</h1>','"headline":"%s"','"position":3,"name":"%s"'): R(x%'Best Things to Do in Essaouira',x%'Best Things to Do in Casablanca')
f={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
s=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(f,ensure_ascii=False,separators=(',',':'))+'</script>',s,flags=re.S)
B=open('blog.html',encoding='utf-8',newline='').read()
o1="Morocco's modern Atlantic metropolis — the vast Hassan II Mosque, the Corniche, the Habous quarter and striking Art Deco architecture. The best things to do in Casablanca."
o2='<img src="/assets/images/casablanca.webp" alt="Best Things to Do in Casablanca" width="1200" height="800"'
assert B.count(o1)==1 and B.count(o2)==1
S=open('sitemap.xml',encoding='utf-8',newline='').read()
o='best-things-to-do-in-casablanca.html</loc><lastmod>2026-11-09'; assert S.count(o)==1
open(F,'w',encoding='utf-8',newline='').write(s)
open('blog.html','w',encoding='utf-8',newline='').write(B.replace(o1,'Which visits run on which day, what each place costs, the evening plan and what to skip in the city.').replace(o2,'<img src="/assets/images/casablanca-card.webp" alt="Hassan II Mosque in Casablanca in the evening" width="900" height="675"'))
open('sitemap.xml','w',encoding='utf-8',newline='').write(S.replace(o,o[:-10]+'2026-12-26'))
print('ok',len(T),len(M),related)
