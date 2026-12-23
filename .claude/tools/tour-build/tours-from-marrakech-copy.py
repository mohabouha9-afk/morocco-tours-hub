# One-off: rewrote tours/morocco-tours-from-marrakech.html on 2026-12-23. Copy the idea, never re-run.
import re, json, html, os
from PIL import Image
F='tours/morocco-tours-from-marrakech.html'
raw=open(F,encoding='utf8',newline='').read()
nl='\r\n' if '\r\n' in raw else '\n'
h=raw.replace('\r\n','\n')
def rx(p,b,n=1):
    global h
    h,c=re.subn(p,(b if callable(b) else (lambda m:b)),h,flags=re.S); assert c==n,(c,p[:90])
def P(*s): return ' '.join('<span>%s</span>'%x for x in s)
def L(u,t): return '<a class="sdh-link" href="%s">%s</a>'%(u,t)
D='assets/images/'
def pic(src,alt,out=None,width=900,cap=150):
    out=out or os.path.splitext(src)[0]+'-card.webp'
    if not os.path.exists(D+out):
        im=Image.open(D+src).convert('RGB')
        if im.width>width: im=im.resize((width,round(im.height*width/im.width)),Image.LANCZOS)
        for q in (80,74,68,62,55,48,40):
            im.save(D+out,'WEBP',quality=q,method=6)
            if os.path.getsize(D+out)<=cap*1024: break
        print('new',out,im.size,os.path.getsize(D+out)//1024,'KB')
    w,g=Image.open(D+out).size
    return 'src="/assets/images/%s" alt="%s" width="%d" height="%d"'%(out,html.escape(alt),w,g)

# head
URL='https://moroccotourshub.com/tours/morocco-tours-from-marrakech.html'
T='Morocco Tours from Marrakech | Private Trips, 1 to 18 Days'
M='Private Morocco tours from Marrakech, 1 to 18 days: Sahara, Fes, Chefchaouen and Essaouira. Return to Marrakech or end in Fes, Tangier or Casablanca.'
h=h.replace('Morocco Tours from Marrakech | Private Desert &amp; City Tours',T).replace('Morocco Tours from Marrakech | Private Desert & City Tours',T)
rx(r'Private Morocco tours starting in Marrakech —[^"]*',M,3)

# hero
rx(r'(<section class="page-hero.*?<img[^>]*?)src="[^"]*" alt="[^"]*" width="\d+" height="\d+"',lambda m:m[1]+pic('marrakech-koutoubia-atlas-rooftops.webp','Morocco tours from Marrakech: the Koutoubia minaret, the city rooftops and the High Atlas','marrakech-koutoubia-rooftops-banner.webp'))
rx(r'Private tours from one day to 18 days, with pick-up at your Marrakech riad or hotel\. Come back here or finish in another city\.','Your driver-guide meets you near your riad, and the road is yours. Cross the Atlas to the Sahara, follow the coast or go north to Fes. Take one day or eighteen.')

def sec(i,title,paras):
    global h
    a=h.index('id="%s"'%i); b=h.index('</div>',a)
    s=h[a:b]
    s,c=re.subn(r'(<h2 class="cstart__title"[^>]*>).*?</h2>',lambda m:m[1]+title+'</h2>',s,flags=re.S); assert c==1
    j=s.index('</h2>')+5
    s=s[:j]+''.join('\n      <p class="m-paras">%s</p>'%p for p in paras)+'\n    '
    h=h[:a]+s+h[b:]

# intro
rx(r'(id="mk-intro-title">).*?</p>',lambda m:m[1]+'Private Tours from Marrakech</h2>\n      <p class="m-paras">'+P(
 'Marrakech sits between the mountains, the desert and the sea.',
 'Drive south and you cross the High Atlas to the <a href="../desert-tours-from-marrakech.html">Sahara</a>. Drive west and you reach the Atlantic at Essaouira.',
 'All our Morocco tours from Marrakech start where you sleep, with a car and a driver-guide for your group only.',
 'You choose where the road ends: back in Marrakech, or in Fes, Tangier or Casablanca for your flight home.')+'</p>')

sec('desert','Sahara Tours from Marrakech, 2 to 6 Days',[P(
 'Real dunes start on the far side of the Atlas, so every Sahara tour begins with the Tizi n’Tichka pass.',
 'Most of these tours go to Merzouga and its high orange dunes. The 4-day Erg Chigaga tour goes to wilder sand that only a 4×4 can reach.',
 'Three of them carry on to Fes, so you never drive the same road back.')])
sec('grand','Morocco Tours of 7 to 15 Days',[P(
 'A week or more joins the desert to the old cities of the north.',
 'Every tour here crosses the Atlas, sleeps in a desert camp and gives you a guided day in Fes.',
 'All but one also stay in blue Chefchaouen. From 12 days there is time for Essaouira and the sea.')])
sec('coast','Marrakech to Essaouira, Agadir and Dakhla',[P(
 'The Atlantic is about 3 hours from Marrakech, on an easy road with no mountain pass.',
 'Come for grilled fish at the port in Essaouira, surf villages and long empty beaches.',
 'Three days give you one night by the sea. Eighteen days take you all the way down to the lagoon at Dakhla.')])
sec('student','Student and Group Tours from Marrakech',[P(
 'Erasmus friends, a university class or a school group: the vehicle and the guide are only for you.',
 'Four of these tours are private for your group. The last one is shared, and it suits solo travellers who want company.',
 'Compare routes for bigger groups on our '+L('../tours/morocco-student-tours.html','Morocco student tours')+' page.')])
sec('travellers','Family, Honeymoon and Yoga Tours',[P(
 'These three tours go to the dunes at a softer pace.',
 'Families get short first days and a hotel pool. Couples get romantic riads and a luxury camp. Yoga lovers stay five nights by the sand.')])
sec('daytrip','Day Tours from Marrakech',[P(
 'Keep your riad and see the country in one day.',
 'Agafay and the Atlas valleys are within 1.5 hours. Ouzoud and Essaouira take 2.5 to 3 hours each way, and Aït Ben Haddou about 3.5.',
 'Want a night in the mountains? Climb North Africa’s highest peak on our '+L('toubkal-2-day-trek-from-marrakech.html','2-day Toubkal trek')+'.')])

# desert cards: swap 8, 10, 12 days for 2-day, 4-day Merzouga, 4-day Fes; shortest first
a=h.index('<ul class="htours__list">',h.index('id="desert"')); b=h.index('</ul>',a)
lis=re.findall(r'<li><article.*?</article></li>',h[a:b],re.S); assert len(lis)==8
by={re.search(r'href="\.\./tours/([^"]+)\.html"',x)[1]:x for x in lis}
base=by['4-day-marrakech-erg-chigaga-tour']
def clone(slug,name,days,end):
    x=base.replace('4-day-marrakech-erg-chigaga-tour',slug)
    x,c=re.subn(r'(htour__title">).*?</h3>',lambda m:m[1]+name+'</h3>',x); assert c==1
    x,c=re.subn(r'(</svg>)4 Days',lambda m:m[1]+'%d Days'%days,x); assert c==1
    x,c=re.subn(r'(<b>End:</b> )Marrakech',lambda m:m[1]+end,x); assert c==1
    return x
by['m2']=clone('2-day-marrakech-to-merzouga-desert-tour','2-Day Marrakech to Merzouga Desert Tour',2,'Marrakech')
by['m4']=clone('4-day-marrakech-to-merzouga-desert-tour','4-Day Marrakech to Merzouga Desert Tour',4,'Marrakech')
by['f4']=clone('4-day-marrakech-to-fes-desert-tour-via-merzouga','4-Day Marrakech to Fes Desert Tour via Merzouga',4,'Fes')
order=['m2','3-days-desert-tour-marrakech-to-merzouga','3-day-marrakech-to-fes-desert-tour','m4','f4','4-day-marrakech-erg-chigaga-tour','5-day-marrakech-to-fes-sahara-desert-tour','6-day-marrakech-zagora-ouzina-merzouga-tour']
h=h[:a]+'<ul class="htours__list">\n        '+'\n        '.join(by[k] for k in order)+'\n    '+h[b:]

# cards: slug -> photo, alt, text
C={
'2-day-marrakech-to-merzouga-desert-tour':('merzouga-dune-walk-red.jpg','Walker on a dune ridge at Merzouga','The fast way to the big dunes, with one night in a camp.'),
'3-days-desert-tour-marrakech-to-merzouga':('hero-desert-caravan.webp','Camel caravan in the Merzouga dunes','Two gorges, a sunset camel ride and a night in the dunes.'),
'3-day-marrakech-to-fes-desert-tour':('dades-valley-red-green.jpg','Red cliffs above green fields in the Dades Valley','Sleep in the dunes on the way to Fes. No drive back.'),
'4-day-marrakech-to-merzouga-desert-tour':('erg-chebbi-camel-caravan-big-dune.jpg','Camels below the big dune of Erg Chebbi','Six hours in the car at most, and a new road home.'),
'4-day-marrakech-to-fes-desert-tour-via-merzouga':('dades-red-valley.jpg','The red rock of the Dades Valley','A full day by 4×4 around the dunes, then on to Fes.'),
'4-day-marrakech-erg-chigaga-tour':('desert-mesa.jpg','Flat-topped hill in the desert south of Zagora','Zagora, M’Hamid and a camp far from any paved road.'),
'5-day-marrakech-to-fes-sahara-desert-tour':('ait-ben-haddou-walk.jpg','Travellers walking up through Aït Ben Haddou','Camp, a 4×4 day in the desert and a guided day in Fes.'),
'6-day-marrakech-zagora-ouzina-merzouga-tour':('grand-desert-plateau.jpg','Travellers on a stony desert plateau','Desert tracks from Zagora to Ouzina, then Merzouga.'),
'15-day-marrakech-to-casablanca-tour':('tetouan-white-medina.webp','The white medina of Tetouan on its hill','Sea, Sahara and Fes, then Tangier, Asilah and Rabat.'),
'14-day-morocco-tour-from-marrakech':('bahia-palace-courtyard.webp','Tiled courtyard of the Bahia Palace in Marrakech','A full circle: out over the Atlas, home along the ocean.'),
'12-day-marrakech-to-casablanca-tour':('spice-market-pyramids.jpg','Pyramids of spices on a market stall','Two nights in Essaouira before you turn to the desert.'),
'10-day-morocco-tour-marrakech-to-tangier':('moulay-idriss-zerhoun-town.webp','The hill town of Moulay Idriss','Desert to Strait, ending at your ferry, train or flight.'),
'10-day-marrakech-to-casablanca-tour':('camel-dune-ridge.jpg','Two camels and their guide on a Merzouga dune','Starts with a guided medina walk, ends by the big mosque.'),
'8-day-marrakech-to-casablanca-tour':('dades-valley-green.webp','Green gardens under red cliffs in the Dades Valley','One camp night, then two each in Fes and Chefchaouen.'),
'7-days-morocco-tour':('erg-chebbi-caravan-sunset.jpg','Camel caravan on Erg Chebbi at sunset','Aït Ben Haddou, two desert nights and a day in Fes.'),
'7-day-marrakech-to-tangier-tour':('tangier-kasbah-walls-sea.webp','Kasbah walls above the sea in Tangier','Dunes, Fes and the blue town, then your ferry or flight.'),
'3-day-marrakech-essaouira-tour':('essaouira-sea-walls-dusk.webp','Sea walls of Essaouira at dusk','A guided medina day, then a night inside the port walls.'),
'4-day-marrakech-essaouira-agadir-tour':('taghazout-porch-surf-view.jpg','Taghazout bay seen from a seafront porch','Down the coast one way, with a night in a surf village.'),
'7-day-coastal-morocco-tour-from-marrakech':('taghazout-surfers-sunset.jpg','Surfers at sunset in Taghazout','Six nights by the ocean and never more than 3 hours’ drive.'),
'18-day-atlantic-morocco-tour-marrakech-to-dakhla':('tafraoute-painted-rocks-pexels.webp','Painted rocks near Tafraoute','The long road south, with five nights by the lagoon.'),
'3-day-marrakech-merzouga-student-tour':('sahara-sunset-camp-friends.jpg','Friends watching the sunset at a desert camp','Camel ride and camp night for your class or friends.'),
'3-day-marrakech-to-fes-student-tour':('sandboarding.jpg','Sandboarding down a Merzouga dune','Marrakech, the dunes and Fes in one long weekend.'),
'4-day-marrakech-merzouga-student-tour':('quad-merzouga.webp','Quad riders on the Merzouga dunes','A night in Ouarzazate makes the last day a short one.'),
'5-day-morocco-student-desert-tour-marrakech':('sahara-sand-sunset.jpg','Sand running through a hand at sunset','Airport to airport, with two nights by the dunes.'),
'3-day-marrakech-merzouga-group-tour':('sahara-camel-group.jpg','Travellers on camels in the Merzouga dunes','Book one seat in a small minibus and meet new people.'),
'6-day-morocco-family-tour-marrakech-merzouga':('erg-chebbi-dune-walkers.jpg','Two people walking down an Erg Chebbi dune','A gentle camel ride, one camp night and a hotel pool.'),
'9-day-morocco-honeymoon-tour-from-marrakech':('sahara-couple-sunset.jpg','Couple watching the sunset over the dunes','A luxury camp, quiet riads and two slow days by the dunes.'),
'morocco-yoga-retreat-sahara-desert':('merzouga-dune-red-dress.jpg','Walker in a red dress on a dune near Merzouga','Daily yoga at your own level, with the dunes outside.'),
}
TR={ # day trips: photo, alt, text, hours, three facts
'marrakech-agafay-desert-day-trip':('agafay-domes.jpg','Camp domes in the stony Agafay desert','A camel ride, lunch and a pool with a view of the hills.','about 8 hours',('One-hour camel ride','Lunch at a camp','Sunset before the drive back')),
'marrakech-ourika-valley-day-trip':('ourika-river-village-hero.jpg','The Ourika river below a Berber village','Follow the river up to the waterfalls of Setti Fatma.','about 8 hours',('Local mountain guide','Waterfall walk','1 to 1.5 hours each way')),
'marrakech-atlas-mountains-day-trip':('atlas-berber-village.jpg','Berber village on a High Atlas slope','Walk between walnut trees and villages below Toubkal.','about 8.5 hours',('Imlil at 1,740 m','A walk of 1 to 3 hours','1.5 hours each way')),
'marrakech-three-valleys-day-trip':('lalla-takerkoust-lake-atlas.jpg','Lake Lalla Takerkoust below the High Atlas','Berber tea, a high plateau and a lake in one loop.','about 9 hours',('Tea in Ourika','The Kik plateau','Easy, short walks')),
'marrakech-to-ouzoud-waterfalls-day-trip':('ouzoud-falls.jpg','The Ouzoud waterfalls','A 110-metre waterfall, with wild monkeys on the path.','about 10 hours',('About 2 hours on foot','Barbary macaques','Boat ride (optional)')),
'marrakech-to-essaouira-day-trip':('essaouira-skala-port.jpg','The ramparts and harbour of Essaouira','Sea air, blue boats and fresh fish at the port.','about 11 hours',('About 5 hours in town','Local guide','Flat, easy road')),
'marrakech-to-ait-ben-haddou-day-trip':('ait-ben-haddou-ksar-palms.jpg','The ksar of Aït Ben Haddou behind palm trees','Over a 2,260-metre pass to a film-famous mud village.','about 12 hours',('2 hours in the ksar','UNESCO site','Atlas Film Studios (optional)')),
}
used=set()
def card(m):
    x=m[0]; slug=re.search(r'href="\.\./tours/([^"]+)\.html"',x)[1]; used.add(slug)
    src,alt,txt=(C.get(slug) or TR[slug])[:3]
    x,c=re.subn(r'<img src="[^"]*" alt="[^"]*" width="\d+" height="\d+"',lambda k:'<img '+pic(src,alt),x); assert c==1,slug
    x,c=re.subn(r'(htour__desc">).*?</p>',lambda k:k[1]+txt+'</p>',x,flags=re.S); assert c==1
    if not 43<=len(txt)<=60: print('LEN',len(txt),slug)
    if slug in TR:
        x,c=re.subn(r'(1 day \()about [\d.]+ hours',lambda k:k[1]+TR[slug][3],x); assert c==1,slug
        it=iter(TR[slug][4])
        x,c=re.subn(r'(<span class="htour__fact"><svg.*?</svg>)[^<]*</span>',lambda k:k[1]+next(it)+'</span>',x,flags=re.S); assert c==3,(slug,c)
    return x
h=re.sub(r'<li><article class="htour.*?</article></li>',card,h,flags=re.S)
assert used==set(C)|set(TR),used^(set(C)|set(TR))

# jump bar
rx(r'(<nav class="cat-nav".*?>)(<div class="wrap">).*?</div></nav>',lambda m:m[1]+m[2]+'<a href="#desert">Sahara Tours</a><a href="#grand">7 to 15 Days</a><a href="#coast">Essaouira &amp; Coast</a><a href="#student">Student &amp; Group</a><a href="#travellers">Family, Honeymoon &amp; Yoga</a><a href="#daytrip">Day Tours</a></div></nav>')

# how many days (new) + why private
def lead(b,*s): return '      <p class="m-paras"><b class="mk-fit__lead">%s</b>%s</p>\n'%(b,P(*s))
t='%s.html'
NEW='''<section class="section cstart mz-intro mk-tours mk-priv mk-intro mk-fit" id="how-many-days" aria-labelledby="mk-days-title"><div class="wrap">
    <div class="cstart__intro">
      <h2 class="cstart__title" id="mk-days-title">How Many Days for a Tour from Marrakech?</h2>
'''+lead('2 days:','Enough to sleep one night in the Merzouga dunes with the '+L(t%'2-day-marrakech-to-merzouga-desert-tour','2-day desert tour')+'.','You spend 9 to 10 hours on the road each day, so take 3 days if you can.')\
+lead('3 or 4 days:','The usual choice for the Sahara.','The '+L(t%'3-days-desert-tour-marrakech-to-merzouga','3-day round trip')+' ends with one long drive home. The '+L(t%'4-day-marrakech-to-merzouga-desert-tour','4-day tour')+' splits that road in two and sleeps in Ouarzazate.')\
+lead('5 or 6 days:','Time to slow down.','Add a guided day in Fes with the '+L(t%'5-day-marrakech-to-fes-sahara-desert-tour','5-day tour')+', or drive the old Paris–Dakar track on the '+L(t%'6-day-marrakech-zagora-ouzina-merzouga-tour','6-day 4×4 tour')+'.')\
+lead('7 to 10 days:','The desert and the north in one trip.','Finish in '+L(t%'7-days-morocco-tour','Fes after 7 days')+', in '+L(t%'8-day-marrakech-to-casablanca-tour','Casablanca after 8')+' or in '+L(t%'10-day-morocco-tour-marrakech-to-tangier','Tangier after 10')+'.')\
+lead('12 days or more:','Morocco without rushing.','The '+L(t%'12-day-marrakech-to-casablanca-tour','12-day tour')+' goes to the sea at Essaouira first. The '+L(t%'13-day-marrakech-to-casablanca-tour','13-day tour')+' adds Meknes and a night in Rabat.')\
+lead('One hotel:','You prefer to unpack once?','Our '+L(t%'6-day-marrakech-surroundings-tour','6-day Marrakech itinerary')+' keeps the same riad and goes out to Ourika, Ouzoud and Aït Ben Haddou. '+L('#enquiry','Send us your dates')+' if you are not sure.')\
+'''    </div>
  </div></section>

  '''
i=h.index('<section class="section cstart mz-intro mk-tours mk-priv" id="why-private"'); h=h[:i]+NEW+h[i:]
sec('why-private','Why Book a Private Tour with Us',[
 P('Nobody else is in the car.','You leave when you are ready, stop for the photo you want and stay longer where you like it.'),
 P('One driver-guide stays with you for the whole trip.','They speak English, know the road and tell you what you are looking at. On longer tours your hotels and the meals listed are already arranged.'),
 P('The desert is our home ground.','We are a local agency run by desert people, and we know the dunes, the camps and the tracks between them.')])

# FAQ
rx(r'(id="tm-faq-title">).*?</h2>',lambda m:m[1]+'Morocco Tours from Marrakech FAQ</h2>')
Q=[
('Which Marrakech tour is best for a first visit?','With 3 or 4 days, go to the dunes at Merzouga and back. With 8 days, take the '+L('8-day-marrakech-to-casablanca-tour.html','tour to Casablanca')+'. It shows you the Sahara, Fes and Chefchaouen in one trip.'),
('Can a tour from Marrakech end in Fes, Casablanca or Tangier?','Yes. Tours to Fes take 3 to 7 days, tours to Tangier 7 or 10, and tours to Casablanca 8 to 15. Book your flight home from the last city and you save the drive back.'),
('How long are the driving days?','The first day to the Dades Valley takes 6 to 7 hours with stops. Merzouga to Fes takes 8 to 9, and Merzouga to Marrakech in one day 9 to 10. For shorter days, choose the 4-day round trip, with about 6 hours at most.'),
('Are the tours private or shared?','They are private, with one exception. The '+L('3-day-marrakech-merzouga-group-tour.html','3-day group tour')+' to Merzouga is shared, and you pay for one seat. On every other tour the car carries only your group.'),
('What is included in the price?','Your vehicle, fuel, an English-speaking driver-guide and pick-up at your hotel. Longer tours include the nights and the meals listed on their page. Lunches, drinks and entrance fees are usually extra.'),
('Where do you pick us up in the medina, and what about our bags?','Cars cannot enter the narrow lanes. Your driver waits at the nearest gate to your riad. On the camp night you only need a small bag, and your big bags can stay in the car.'),
('Can snow close the road over the Atlas?','Sometimes, between December and February. The Tizi n’Tichka pass usually opens again after a few hours. We follow the road news, then wait or change the plan for that day.'),
('Can we add days or change the route?','Yes. Add a night in Marrakech, a second night in the desert or another city at the end. Send us your dates and your must-see places, and we will plan the days around them.'),
('How do I book and pay?','Write to us with the form or on WhatsApp. A deposit of 20 to 30% by bank transfer confirms your dates. You pay the rest on arrival, by card or in cash (EUR, USD or MAD). Cancellation is free up to 24 hours before.'),
]
a=h.index('<div class="hfaq__list">'); 
ic=re.search(r'<span class="hfaq-item__ic">.*?</span>',h[a:],re.S)[0]
end=h.rindex('</details>',a,h.index('</section>',a))+len('</details>')
h=h[:a]+'<div class="hfaq__list">'+''.join('''
            <details class="hfaq-item"%s>
              <summary><h3>%s</h3>%s</summary>
              <div class="hfaq-item__a"><p>%s</p></div>
            </details>'''%(' open' if k==0 else '',q,ic,x) for k,(q,x) in enumerate(Q))+h[end:]
strip=lambda x:html.unescape(re.sub('<[^>]+>','',x))
J=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
faq=J({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":strip(x)}} for q,x in Q]})
seen=[]
for s,n in re.findall(r'htour__link" href="\.\./tours/([^"]+)".*?htour__title">(.*?)</h3>',h,re.S): seen.append((s,strip(n)))
assert len(seen)==len(set(seen))==35,len(seen)
col=J({"@context":"https://schema.org","@type":"CollectionPage","name":T,"description":M,"url":URL,"mainEntity":{"@type":"ItemList","name":"Private Morocco tours and day tours from Marrakech","itemListElement":[{"@type":"ListItem","position":k+1,"url":"https://moroccotourshub.com/tours/"+s,"name":n} for k,(s,n) in enumerate(seen)]}})
bc=J({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://moroccotourshub.com/"},{"@type":"ListItem","position":2,"name":"Tours","item":"https://moroccotourshub.com/tours/index.html"},{"@type":"ListItem","position":3,"name":"From Marrakech","item":URL}]})
rx(r'<script type="application/ld\+json">\{"@context":\s*"https://schema.org",\s*"@type":\s*"FAQPage".*?</script>',faq+'\n'+col+'\n'+bc)

# other cities + banner
rx(r'(id="cother-title">).*?</h2>\s*<p class="cother__sub">.*?</p>',lambda m:m[1]+'Tours from Other Moroccan Cities</h2>\n      <p class="cother__sub">Is your flight or ferry landing somewhere else? Start from Casablanca, Tangier, Fes, Errachidia or Agadir with the same team.</p>')
rx(r'(<img class="hcta__bg" )src="[^"]*" alt="[^"]*" width="\d+" height="\d+"',lambda m:m[1]+pic('','A green High Atlas valley with Berber villages, south of Marrakech','high-atlas-valley-aerial.webp'))
rx(r'(id="hcta-title">).*?</h2>\s*<p class="hcta__sub">.*?</p>',lambda m:m[1]+'Plan Your Tour from Marrakech</h2>\n      <p class="hcta__sub">Tell us your dates, your group and the city you fly home from. We will send you a route.</p>')
open(F,'w',encoding='utf8',newline='').write(h.replace('\n',nl))
print('ok',len(T),len(M))
