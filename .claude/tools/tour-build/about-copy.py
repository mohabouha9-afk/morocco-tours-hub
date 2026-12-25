# About page rewrite, 2026-12-24. Ran once: never re-run on the finished page.
import re, json, html
P='about.html'
s=open(P,encoding='utf8',newline='').read()
nl='\r\n' if '\r\n' in s else '\n'
s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
def between(a,b,new):
    global s
    assert s.count(a)==1,a[:80]
    i=s.index(a)+len(a); j=s.index(b,i); s=s[:i]+new+s[j:]

T='About Us: Local Morocco Tour Company | Morocco Tours Hub'
D='Meet the people behind Morocco Tours Hub, a local Morocco tour company in Marrakech: who plans your trip, who drives you and how your deposit works.'
rep('About Us | Local Morocco Tour Experts',T,3)
s,n=re.subn(r'(<meta (?:name="(?:twitter:)?description"|property="og:description") content=")[^"]*',lambda m:m[1]+D,s); assert n==3
rep('Private Morocco tours and custom Morocco tour itineraries designed by local experts — desert, imperial cities, mountains and coast.','Local Morocco tour company in Marrakech. Private tours of the Sahara desert, the imperial cities, the Atlas Mountains and the coast.')

# hero
rep('<img src="/assets/images/happy-group.jpeg" alt="Happy travelers in Morocco" loading="lazy" >','<img src="/assets/images/happy-group.jpeg" alt="Travellers with our local Morocco tour company team beside a 4x4 in the desert" width="1368" height="912" fetchpriority="high">')
rep('>Why Choose Morocco Tours Hub</p>','>About Morocco Tours Hub</p>')
rep('Your Trusted Partner<span class="script">in Morocco</span>','Local Morocco Tour Company <span class="script">in Marrakech</span>')

# who we are
between('<h2 id="astory-title">Who We Are</h2>\n','          <ul class="habout__offers">','''          <p>Morocco Tours Hub is a local Morocco tour company based in Marrakech. Said founded it and runs it with a small Moroccan team. Every tour is private, so you share the car only with the people you came with.</p>
          <p>The <a class="link-inline" href="sahara-desert-tours.html">Sahara desert</a> is what we know best. We also run <a class="link-inline" href="tours/index.html">tours of the imperial cities, the Atlas and the coast</a>, and <a class="link-inline" href="day-trips.html">day trips</a> from the main cities.</p>
''')
rep('<p>happy travellers</p>','<p>travellers hosted</p>')
rep('<p>from our guests</p>','<p>out of 5, on average</p>')
rep('src="/assets/images/nomad-tent-tea.jpg" alt="A smiling guest sharing mint tea with our local guide inside a nomad tent"','src="/assets/images/nomad-tent-tea.webp" alt="A traveller drinking mint tea with our local guide in a nomad tent"')
rep('Private tours,<br>local Moroccan team','Private tours,<br>Moroccan team')

# story
between('<h2 id="aorigin-title">','      <p class="aorigin__sign">','''How Morocco Tours Hub Started</h2>
      <p class="aorigin__lead">Morocco can stand beside the best destinations in the world. So why do so few people really know it?</p>
      <p class="m-paras"><span>It began in an English class. The teacher was talking about Moroccan culture, and the whole room was listening.</span> <span>They spoke of how rich it is, how different, and how far back its history goes. Said was one of the students.</span></p>
      <p class="m-paras"><span>Then came a question that stayed with him. Morocco has so much to offer, so why does its tourism still struggle to compete?</span> <span>Said thought too few people had seen the real country. That day he decided to show it to the world.</span></p>
      <p>Morocco Tours Hub grew from that decision, and today it is a team. The dream has not changed: that everybody knows the real Morocco, starting with the Sahara desert.</p>
''')

# team
rep('<h2 id="ateam-title">Our Team</h2>','<h2 id="ateam-title">Our Team in Morocco</h2>')
team=[('founder.jpg','Said','Founder &amp; Travel Designer','Started the company and designs our routes, from the Sahara dunes to the Atlantic coast.',440),
('team-tour-manager.jpg','Mostafa','Tour Manager','Books your riads and desert camps. Plans the time for each stop, so you are not rushed.',520),
('team-driver-guide.jpg','Brahim','Lead Driver-Guide','Knows the mountain passes, the kasbahs and the desert tracks. Also makes the best mint tea.',520),
('team-travel-consultant.jpg','Youssef','Travel Consultant','Answers your first message. Changes the plan with you until it fits your trip.',520)]
between('<div class="team-grid">\n','    </div>\n  </div></section>','\n'.join(f'      <div class="card team-card"><span class="team-ava"><img src="/assets/images/{f}" alt="{n}, {r.lower()} at Morocco Tours Hub" width="{w}" height="{w}" loading="lazy"></span><h3>{n}</h3><p class="team-role">{r}</p><p class="team-bio">{b}</p></div>' for f,n,r,b,w in team)+'\n')

# mission, vision
between('<h2>Our Mission</h2>\n','        </article>','          <p>We show you Morocco privately, honestly and at your pace. The team that plans your trip stays in touch until you fly home.</p>\n')
between('<h2>Our Vision</h2>\n','        </article>','          <p>We want to be the team you recommend to a friend. So we keep our promises, charge fair prices and answer when you write.</p>\n')

# cards
def ic(p): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
rep('What Makes Us Different','How Our Local Team Runs Your Trip')
oldcards=re.findall(r'<h3>[^<]*</h3>\n          <p>[^<]*</p>\n        </article></li>',s); assert len(oldcards)==6
six=[('Moroccan Driver-Guides','Your driver-guide was born here. Ask about the food, the school run or the harvest, and you get a first-hand answer.'),
('A Route Around Your Dates','Your trip starts on the day you choose. If you like a village, stay longer. Tell your driver-guide and the day moves with you.'),
('Booked Direct','We deal with the drivers, riads and camps ourselves. No agency abroad stands between you and the people you meet.'),
('Riads and Camps We Know','We work with riads, kasbah hotels and desert camps we know. We look for clean rooms, comfort and a kind welcome.'),
('One Team on WhatsApp','A real person answers in English, day and night. If your flight is late or your plans change, one message is enough.'),
('Time with Local People','Drink mint tea with a nomad family. Eat lunch in a Berber village. Stop at the cafés Moroccans use on the road.')]
for o,(h,p) in zip(oldcards,six): rep(o,f'<h3>{h}</h3>\n          <p>{p}</p>\n        </article></li>')

vals=[('Written Plan','Each day in writing: the route, the stops, what is included and what you pay yourself.','<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>'),
('Named Hotels','You know where you sleep before you book. Look up each riad and camp first.','<path d="M3 19V6M3 15h18v4M21 15v-2a4 4 0 0 0-4-4h-6v6"/><circle cx="7" cy="11" r="2"/>'),
('Small Deposit','20–30% by bank transfer confirms your tour. Pay the rest in Morocco, in cash or by card.','<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18M7 14.5h3"/>'),
('Free Cancellation','Cancel up to 24 hours before the start. We refund your deposit in full.','<rect x="4" y="5" width="16" height="16" rx="2"/><path d="M8 3v4M16 3v4M4 10h16M9 15.5l2 2 4-4"/>')]
rep('<h2 id="avalues-title">Our Values</h2>','<h2 id="avalues-title">What We Agree Before You Pay</h2>')
between('<ul class="avalues__list">\n','      </ul>',''.join(f'''        <li class="avalue">
          <span class="avalue__ic">{ic(p)}</span>
          <h3>{h}</h3>
          <p>{t}</p>
        </li>
''' for h,t,p in vals))

# FAQ
faq=[('Are you a local company or a reseller?','We are a local company in Marrakech, not a booking platform. We plan your route, book your stays and arrange your driver-guide. You write to the same team before the trip and on the road.'),
('Who will be my driver-guide?','One English-speaking Moroccan driver-guide stays with you from pick-up to the last day. In an old city such as Fes, a local guide joins you for the walk. If you need another language, ask us before you book.'),
('Is my deposit safe?','You get a written confirmation once the deposit arrives. If you cancel 24 hours or more before the start, all of it goes back to the account you paid from. After that we keep the deposit, but you never owe the balance. The full rules are in our <a href="terms.html">terms</a>.'),
('What happens if something goes wrong on the road?','Tell your driver-guide, or write to us on WhatsApp at any hour. If a road closes, we look for another way. If you feel ill, we slow the day down or change a stop. You do not have to solve it alone.'),
('Do you take solo travellers, women alone and families?','Yes, all of them. Alone, you have the car and the driver-guide to yourself, but you do not split the cost, so a shorter tour helps. Our <a href="blog/morocco-travel-guide-solo-travelers.html">solo travel guide</a> has more advice. Families can start with the <a href="tours/6-day-morocco-family-tour-marrakech-merzouga.html">6-day family tour</a>.')]
item='''          <details class="hfaq-item"{o}>
            <summary><h3>{q}</h3><span class="hfaq-item__ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg></span></summary>
            <div class="hfaq-item__a"><p>{a}</p></div>
          </details>
'''
sec='''  <section class="hfaq" aria-labelledby="hfaq-title">
    <div class="wrap">
      <div class="hfaq__faq">
        <header class="hrev__head hfaq__head">
          <h2 id="hfaq-title">Morocco Tours Hub FAQ</h2>
        </header>
        <div class="hfaq__list">
'''+''.join(item.format(o=' open' if i==0 else '',q=q,a=a) for i,(q,a) in enumerate(faq))+'''        </div>
        <div class="hdest__more hfaq__more"><a class="hdest__btn" href="reviews.html">Read Our Reviews</a></div>
      </div>
    </div>
  </section>
'''
rep('  <section class="hcta" ',sec+'  <section class="hcta" ')

# banner
rep('/assets/images/erg-chebbi-caravan-sunset.jpg','/assets/images/erg-chebbi-caravan-sunset-banner.webp')
rep('Your Morocco, Planned by Locals','Plan Your Trip with Our Team')
rep('Tell us your dates and ideas. We’ll send a tailor-made plan with one clear price — no obligation.','Send us your dates and how many you are. You get a day-by-day plan with one price, and you pay nothing for it.')

# schema
strip=lambda t: html.unescape(re.sub('<[^>]+>','',t))
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://moroccotourshub.com/"},{"@type":"ListItem","position":2,"name":"About Us","item":"https://moroccotourshub.com/about.html"}]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in faq]}
ld=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False,separators=(",",":"))}</script>\n' for x in (bc,fq))
i=s.index('</head>'); s=s[:i]+ld+s[i:]
open(P,'w',encoding='utf8',newline='').write(s.replace('\n',nl))
