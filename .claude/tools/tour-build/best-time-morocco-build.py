# Build half of best-time-morocco-copy.py (2026-12-26). Never run alone, never re-run.
FH,FI='FAQ: When to Visit Morocco','best-time-faq'
faq=f'<section class="card faq" style="margin-top:36px">\n        <h2 class="sec-title" id="{FI}"><span class="bar"></span> {FH}</h2>\n        '+''.join(f'<details><summary>{q}<span class="plus"></span></summary><p>{x}</p></details>' for q,x in FAQ)+'\n      </section>'
TOC.append((FI,FH))
hw,hh=Image.open(I+HERO).size
s=open(F,encoding='utf8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
def sub(pat,rep,fl=0):
    global s
    s,n=re.subn(pat,rep,s,flags=fl); assert n==1,(pat,n)
art='<article class="detail__main article">\n      '+'\n      '.join(B)+'\n      '+faq+'\n    </article>'
for u in set(re.findall(r'href="\.\./([^"#]+)"',art)): assert os.path.exists(u),u
sub(r'<article class="detail__main article">.*?</article>',lambda m:art,re.S)
m=open('blog/best-things-to-do-in-merzouga.html',encoding='utf8').read().replace('\r\n','\n')
asd=re.search(r'<aside>.*?</aside>',s,re.S).group(0)
asd=re.sub(r'(<nav class="article__toc">).*?(</nav>)',lambda k:k[1]+''.join(f'<a href="#{i}">{t}</a>' for i,t in TOC)+k[2],asd,flags=re.S)
uls=re.findall(r'<ul class="article__related">.*?</ul>',asd,re.S); assert len(uls)==2
def rel(old,items):
    ic=re.search(r'<svg.*?</svg>',old,re.S).group(0)
    return '<ul class="article__related">'+''.join(f'<li><a href="../{u}">{ic}<span>{t}</span></a></li>' for u,t in items)+'</ul>'
asd=asd.replace(uls[0],rel(uls[0],[(T7,'7-Day Marrakech to Fes Tour'),(CO,'7-Day Coastal Morocco Tour'),(ES,'3-Day Marrakech and Essaouira Tour'),(TA,'8-Day Morocco Tour from Tangier')]))
asd=asd.replace(uls[1],rel(uls[1],[(SAH,'Best Time to Visit the Sahara Desert in Morocco'),(FT,'Morocco Itinerary for First-Time Visitors'),(B7,'One Week in Morocco: Which Itinerary to Choose'),(B10,'10 Days in Morocco: Where to Spend Your Nine Nights')]))
print('aside titles:',re.findall(r'<h3[^>]*>(?:<svg.*?</svg>)?\s*(.*?)</h3>',asd,re.S))
asd=asd.replace('Plan Your Desert Tour','Ask About Your Month')
sub(r'<aside>.*?</aside>',lambda k:asd,re.S)
sub(r'<img src="/assets/images/erg-chebbi-double-rainbow\.jpg"[^>]*>',f'<img src="/assets/images/{HERO}" alt="Best time to visit Morocco: a Berber village above green slopes near Tafraoute under a blue sky" width="@HW" height="@HH" loading="eager" fetchpriority="high">')
sub(r'<img class="hcta__bg"[^>]*>','<img class="hcta__bg" src="/assets/images/mosque-sunset-1600.webp" alt="Minaret above the medina rooftops at sunset" width="@W" height="@H" loading="lazy">')
w,h=Image.open(I+BAN).size; s=s.replace('@HW',str(hw)).replace('@HH',str(hh)); s=s.replace('"@W"',f'"{w}"').replace('"@H"',f'"{h}"')
sub(r'<h1>.*?</h1>',f'<h1>{H1}</h1>')
sub(r'(<p class="article__meta">.*?</svg>).*?</p>',lambda k:k[1]+' 31 May 2026 · Updated 26 December 2026 · Morocco Tours Hub team</p>',re.S)
sub(r'(<h2 id="hcta-title">).*?(</h2>)',lambda k:k[1]+'Plan Your Trip Around Your Month'+k[2])
sub(r'(<p class="hcta__sub">).*?(</p>)',lambda k:k[1]+'Tell us when you can travel. We will answer with the regions that suit that week, a route and a price.'+k[2],re.S)
sub(r'<title>.*?</title>',f'<title>{TITLE}</title>')
for k in ('name="description"','property="og:description"','name="twitter:description"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+DESC)
for k in ('property="og:title"','name="twitter:title"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+TITLE)
sub(r'<meta property="og:type" content="website">','<meta property="og:type" content="article">')
sub(r'(<meta name="keywords" content=")[^"]*',lambda z:z[1]+'best time to visit morocco, morocco weather by month, best month to visit morocco, visiting morocco during ramadan')
for k in ('property="og:image"','name="twitter:image"'): sub(rf'(<meta {k} content=")[^"]*',lambda z:z[1]+U+I+HERO)
ld=lambda d:'<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False,separators=(',',':'))+'</script>'
mb=json.loads(next(x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',m,re.S) if '"BlogPosting"' in x))
mb.update(headline=H1,description=DESC,image=U+I+HERO,datePublished='2026-05-31',dateModified='2026-12-26',mainEntityOfPage=url if isinstance(mb.get('mainEntityOfPage'),str) else {**mb['mainEntityOfPage'],'@id':url})
print('schema:',{k:v for k,v in mb.items() if k not in('author','publisher')})
bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":x} for i,(n,x) in enumerate([("Home",U),("Blog",U+"blog.html"),(H1,url)])]}
fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in FAQ]}
sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Article".*?</script>',lambda z:ld(mb)+'\n'+ld(bc)+'\n'+ld(fq))
out={F:s.replace('\n',nl)}
def edit(f,pairs):
    t=out.get(f) or open(f,encoding='utf8',newline='').read()
    for o,n in pairs: assert t.count(o)==1,(f,o,t.count(o)); t=t.replace(o,n)
    out[f]=t
OLD='The Best Time to Visit Morocco'
edit('blog.html',[(f'<img src="/assets/images/erg-chebbi-double-rainbow.jpg" alt="{OLD}" width="1200" height="800"',f'<img src="/assets/images/{HERO}" alt="Berber village above green slopes near Tafraoute" width="{hw}" height="{hh}"'),(f'<h3 class="htour__title">{OLD}</h3>',f'<h3 class="htour__title">{H1}</h3>'),('Spring and autumn bring the perfect balance of warm days and cool desert nights. A season-by-season and region-by-region guide to the best time to visit Morocco.','Day and night temperatures for the cities, coast, mountains and desert, with the region we would choose in each month.')])
edit('sitemap.xml',[(url+'</loc><lastmod>2026-11-09',url+'</loc><lastmod>2026-12-26')])
for f in glob.glob('blog/*.html'):
    f=f.replace('\\','/')
    if f==F: continue
    t=open(f,encoding='utf8',newline='').read()
    n=re.sub(r'(<a [^>]*best-time-to-visit-morocco\.html[^>]*>(?:(?!</a>).)*?)(?:The )?Best Time to Visit Morocco(?!, Month)',lambda z:z[1]+H1,t,flags=re.S)
    if n!=t: out[f]=n
for f,t in out.items(): open(f,'w',encoding='utf8',newline='').write(t)
print('written',len(out),list(out))
for q,x in FAQ: print(len(x.split()),q)
