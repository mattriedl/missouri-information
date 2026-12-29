"""Hand-written long-form pages: home, Missouri facts, moving guide, visiting guide.
Each function takes the generator's context dict (helpers + data) and returns HTML.
Figures here are evergreen or cited; update the sources list when a number changes."""
import json

STATE_AREA_SQMI = 69707       # total area, land + water (21st-largest state)


def _src(c, items):
    return '<h2 id="sources">Sources</h2><ul class="links">' + ''.join(f'<li>{c["a_ext"](u, t)}</li>' for t, u in items) + '</ul>'


def _est(c):
    return sum(k.get('est2025') or 0 for k in c['COUNTIES'])


HOME_CSS = (
    '.hm-hero{position:relative;overflow:hidden;color:#fff;padding:64px 0 0;'
    'background:radial-gradient(ellipse at 78% 18%,rgba(88,150,214,.38),transparent 55%),linear-gradient(160deg,#0d2643 0%,#153b66 45%,#2a5c8f 100%)}'
    '.hm-hero .wrap{position:relative;z-index:2;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:32px;align-items:center;padding-bottom:28px}'
    '.hm-hero h1{color:#fff;font-size:clamp(2rem,5vw,3.3rem);font-weight:800;letter-spacing:-.01em;text-shadow:0 2px 12px rgba(0,0,0,.35)}'
    '.hm-eye{font:700 .8rem var(--head);text-transform:uppercase;letter-spacing:.18em;color:#f2c879;margin-bottom:14px}'
    '@media(max-width:480px){.hm-eye{font-size:.7rem;letter-spacing:.1em}}'
    '.hm-sub{font:400 clamp(1rem,2vw,1.18rem)/1.55 var(--head);color:#dbe5f0;margin:16px 0 0;max-width:38em}'
    '.hm-cta{display:flex;flex-wrap:wrap;gap:12px;margin:26px 0 0}'
    '.hm-cta a{display:inline-block;padding:12px 24px;border-radius:999px;font:700 1rem var(--head);text-decoration:none;transition:transform .15s,background .15s}'
    '.hm-cta .go1{background:#b3263a;color:#fff}.hm-cta .go1:hover{background:#c5334a;transform:translateY(-2px)}'
    '.hm-cta .go2{border:2px solid rgba(255,255,255,.7);color:#fff}.hm-cta .go2:hover{background:rgba(255,255,255,.12);border-color:#fff}'
    '.hm-state{width:100%;max-width:300px;justify-self:center;fill:rgba(255,255,255,.06);stroke:rgba(255,255,255,.55);stroke-width:2}'
    '.hm-hero .ridges{display:block;position:relative;z-index:1;margin-top:8px}'
    '.hm-find{background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 10px 30px rgba(21,59,102,.12);padding:18px 20px 8px;margin:-34px auto 0;position:relative;z-index:3;max-width:760px}'
    '.hm-find .search{margin:0 0 10px}.hm-find .search input{border-radius:8px;border-width:1px}'
    '.hm h2.st{border-top:0;padding:0 0 8px 16px;margin:44px 0 16px;font-size:1.5rem;position:relative;border-bottom:3px solid var(--dusk)}'
    '.hm h2.st:before{content:"";position:absolute;left:0;top:2px;bottom:12px;height:auto;margin:0;width:5px;border-radius:3px;background:var(--sage)}'
    '.hm .prose p{max-width:none}'
    '.hm-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:16px;margin:20px 0}'
    '.hm-stats div{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:18px;text-align:center;font-family:var(--head)}'
    '.hm-stats b{display:block;font-size:1.7rem;font-weight:800;color:var(--dusk)}.hm-stats span{font-size:.88rem;font-weight:600;color:var(--mute)}'
    '.hm-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:18px;margin:20px 0}'
    '.hm-card{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-top:4px solid var(--sage);border-radius:10px;padding:20px;text-decoration:none;color:var(--ink);transition:transform .15s,box-shadow .15s}'
    '.hm-card:hover,.hm-city:hover,.hm-reg:hover,.hm-post:hover{transform:translateY(-2px);box-shadow:0 8px 22px rgba(21,59,102,.14)}'
    '.hm-card h3{font-size:1.05rem;margin-bottom:8px}.hm-card p{font-size:.95rem;flex:1;margin:0}'
    '.hm-go{display:block;margin-top:10px;font:700 .9rem var(--head);color:var(--link)}'
    '.hm-cities{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:18px 0}'
    '.hm-city{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px;text-decoration:none;transition:transform .15s,box-shadow .15s}'
    '.hm-city h3{font-size:1.05rem;color:var(--link);margin:0}.hm-city p{font:400 .86rem/1.45 var(--head);color:var(--mute);margin:4px 0 0}'
    '.hm-more{font:700 .95rem var(--head)}'
    '.hm-regions{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:28px;align-items:start;margin-top:18px}'
    '.hm-regions .cmap{max-width:400px}'
    '.hm-rgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}'
    '.hm-reg{background:#fff;border:1px solid var(--line);border-left:4px solid var(--dusk);border-radius:10px;padding:14px 16px;text-decoration:none;color:var(--ink);transition:transform .15s,box-shadow .15s}'
    '.hm-reg h3{font-size:1.02rem;color:var(--link);margin:0 0 2px}.hm-reg span{display:block;font:600 .8rem var(--head);color:var(--mute);margin-bottom:6px}.hm-reg p{font-size:.9rem;margin:0}'
    '.hm-blog{background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin-top:48px;padding:6px 0 30px}'
    '.hm-blog h2.st{margin-top:30px}'
    '.hm-posts{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px;margin:20px 0}'
    '.hm-post{display:flex;flex-direction:column;gap:8px;background:#fff;border:1px solid var(--line);border-top:4px solid var(--dusk);border-radius:10px;padding:22px;text-decoration:none;color:var(--ink);transition:transform .15s,box-shadow .15s}'
    '.hm-post small{font:700 .72rem var(--head);text-transform:uppercase;letter-spacing:.12em;color:#b3263a}'
    '.hm-post h3{font-size:1.1rem;margin:0}.hm-post p{font-size:.93rem;color:var(--mute);flex:1;margin:0}'
    '.hm .faq details{background:#fff;border:1px solid var(--line);border-radius:8px;margin:9px 0;padding:0 16px}'
    '.hm .faq summary{padding:13px 28px 13px 0}.hm .faq p{font-size:.95rem}'
    '.hm-end{margin-bottom:48px}'
    '@media(max-width:820px){.hm-hero .wrap{grid-template-columns:1fr}.hm-state{display:none}.hm-regions{grid-template-columns:1fr}.hm-regions .cmap{max-width:360px}}'
    '@media(prefers-reduced-motion:reduce){.hm-card,.hm-city,.hm-reg,.hm-post,.hm-cta a{transition:none}}'
)

# Missouri's border, as (lat, lon), for the outline drawn in the home page hero (simplified)
MO_OUTLINE = [(40.58, -95.77), (40.61, -91.73), (40.38, -91.42), (39.85, -91.36), (39.40, -90.90), (38.95, -90.20),
              (38.60, -90.18), (38.20, -90.36), (37.85, -89.95), (37.60, -89.52), (37.00, -89.13), (36.55, -89.50),
              (36.00, -89.70), (36.00, -90.37), (36.50, -90.15), (36.50, -94.62), (39.10, -94.60), (39.55, -95.10),
              (40.00, -95.30)]


def _state_svg():
    la0, la1, lo0, lo1 = 35.9, 40.7, -95.9, -89.0
    kx = 0.79; w = (lo1 - lo0) * kx * 40; h = (la1 - la0) * 40
    pts = ' '.join(f'{(lo - lo0) * kx * 40:.1f},{(la1 - la) * 40:.1f}' for la, lo in MO_OUTLINE)
    return f'<svg class="hm-state" viewBox="0 0 {w:.0f} {h:.0f}" aria-hidden="true"><polygon points="{pts}" stroke-linejoin="round"/></svg>'


def home(c):
    e, n = c['e'], c['n']
    custom = c.get('CUSTOM', {})
    names = [{'n': p['display'], 's': p['slug'], 'c': c['county_label'](p['county']), 'p': p['pop2020']} for p in c['RANKED']]
    places = len(c['PLACES'])
    inc = sum(p['type'] == 'city' for p in c['PLACES'])
    cdps = places - inc
    counties = len(c['COUNTIES'])
    nreg = len(c['REGIONS'])
    pop = c['STATE_POP2020']
    stl = sum(c['COUNTY'][k]['pop2020'] for k in c['REGIONS']['Greater St. Louis']['counties']) / pop * 100
    kc = sum(c['COUNTY'][k]['pop2020'] for k in c['REGIONS']['Kansas City Metro']['counties']) / pop * 100
    big12 = c['RANKED'][:12]
    regions = ''.join(f'<a class="hm-reg" href="/regions/{v["slug"]}/"><h3>{e(r)}</h3><span>{len(v["counties"])} counties</span>'
                      f'<p>{e(v["desc"].split(". ")[0])}.</p></a>' for r, v in c['REGIONS'].items())
    posts = ''.join(f'<a class="hm-post" href="/blog/{a["slug"]}/"><small>{e(a["category"])}</small><h3>{e(a["title"])}</h3>'
                    f'<p>{e(a.get("excerpt") or a["description"])}</p><span class="hm-go">Read the guide &rarr;</span></a>' for a in c['ARTS'][:6])

    def city_note(p):
        tag = custom.get(p['name'], {}).get('tagline')
        base = f'{c["county_label"](p["county"])}, pop. {n(p["pop2020"])}'
        if tag: return f'{e(tag)}. {e(base)}'
        return f'Unincorporated community. {e(base)}' if p['type'] != 'city' else e(base)
    big = ''.join(f'<a class="hm-city" href="/cities/{p["slug"]}/"><h3>{e(p["display"])}</h3><p>{city_note(p)}</p></a>' for p in big12)
    word = {8: 'eight', 7: 'seven', 9: 'nine'}.get(nreg, str(nreg))
    js = ("<script>(function(){var D=" + json.dumps(names, separators=(',', ':')) + ",q=document.getElementById('hq'),o=document.getElementById('hr');"
          "q.addEventListener('input',function(){var v=q.value.trim().toLowerCase();o.innerHTML='';if(!v)return;"
          "D.filter(function(x){return x.n.toLowerCase().indexOf(v)===0}).concat(D.filter(function(x){var i=x.n.toLowerCase().indexOf(v);return i>0}))"
          ".slice(0,8).forEach(function(x){var li=document.createElement('li'),a=document.createElement('a');a.href='/cities/'+x.s+'/';a.textContent=x.n;"
          "var s=document.createElement('span');s.textContent=x.c+', pop. '+x.p.toLocaleString();li.appendChild(a);li.appendChild(s);o.appendChild(li)});"
          "if(!o.children.length){o.innerHTML='<li>No town by that name. Try the <a href=\"/cities/\">full list</a>.</li>'}});"
          "q.form.addEventListener('submit',function(ev){ev.preventDefault();var f=o.querySelector('a');if(f)location.href=f.href})})();</script>")

    intro = ('<h2 class="st">Missouri Information for Residents, Visitors and Newcomers</h2><section class="prose">'
             f'<p>Missouri Information is a free, independent guide to the State of Missouri. Each of Missouri&rsquo;s {n(places)} cities, towns, villages and census-designated places has its own page with 2020 Census population, '
             'the county it belongs to, nearby public school districts and high schools, electric and gas providers, live weather, ZIP and area codes, and links to official city and county websites. '
             f'You can also browse all 114 counties and the City of St. Louis, and the state&rsquo;s {word} regions, from Greater St. Louis and Kansas City to the Ozarks, the Bootheel and the farm towns of north Missouri.</p>'
             f'<p>Missouri has {n(inc)} incorporated places, many of them small villages, and the Census Bureau counts {cdps} unincorporated communities such as Mehlville, Oakville, Spanish Lake and Imperial. '
             'This site covers every one of them, so you can look up the place on a mailing address even when it is not a city.</p>'
             '<p>Thinking about relocating? The <a href="/moving-to-missouri/">moving to Missouri guide</a> covers income, sales and personal property tax, licenses and titles, utilities, schools and how to pick a town. '
             'Planning a trip? The <a href="/visit-missouri/">Visit Missouri guide</a> covers the Gateway Arch, the Ozark rivers, the Lake of the Ozarks, Branson, Hannibal and the Katy Trail. '
             'Looking up an address? See every <a href="/missouri-zip-codes/">Missouri ZIP code</a> and <a href="/missouri-area-codes/">area code</a>.</p></section>')
    glance = ('<h2 class="st">Missouri at a Glance</h2><div class="hm-stats">'
              f'<div><b>{pop / 1e6:.2f}M</b><span>Population (2020 Census)</span></div>'
              f'<div><b>{n(STATE_AREA_SQMI)}</b><span>Square miles</span></div>'
              '<div><b>Jefferson City</b><span>Capital</span></div>'
              '<div><b>1821</b><span>Statehood (24th state)</span></div></div>'
              f'<p>Missouri sits near the center of the country where the Missouri River meets the Mississippi. About {stl:.0f}% of residents live in the Greater St. Louis region and about {kc:.0f}% in the Kansas City area, '
              'while the Ozark Plateau covers most of the south with forests, springs and caves. More in <a href="/missouri/">Missouri facts</a>.</p>')
    paths = ('<h2 class="st">Explore by Topic</h2><div class="hm-cards">'
             '<a class="hm-card" href="/moving-to-missouri/"><h3>Moving to Missouri</h3><p>Income and sales tax, the yearly personal property tax, licenses, titles, inspections, utilities and schools.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             '<a class="hm-card" href="/visit-missouri/"><h3>Visiting Missouri</h3><p>The Gateway Arch, float trips on Ozark rivers, Lake of the Ozarks, Branson, Hannibal and the Katy Trail.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             '<a class="hm-card" href="/missouri/"><h3>Missouri facts</h3><p>Statehood, geography, population, state symbols, time zone and area codes.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             '<a class="hm-card" href="/counties/"><h3>Missouri counties</h3><p>A clickable map of all 114 counties and the City of St. Louis, with county seats, population, towns and school districts.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             f'<a class="hm-card" href="/cities/"><h3>Every Missouri city and town</h3><p>All {n(places)} places A to Z, each with population, schools, utilities, weather and nearby towns.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             '<a class="hm-card" href="/missouri-zip-codes/"><h3>ZIP codes and area codes</h3><p>Missouri ZIP codes matched to each town, plus all nine area codes, from 235 to 975.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             '<a class="hm-card" href="/lakes/"><h3>Missouri lake levels</h3><p>Daily water levels for Table Rock, Truman, the Lake of the Ozarks and ten more lakes, compared with normal.</p><span class="hm-go">See lake levels &rarr;</span></a></div>')
    rk = [p for p in c['RANKED'] if p['type'] == 'city']
    fq = [('What is the capital of Missouri?', 'Jefferson City is the capital of Missouri. Kansas City is the largest city, and St. Louis is the second largest.', None),
          ('How many cities and counties are in Missouri?',
           f'Missouri has {n(inc)} incorporated cities, towns and villages and 114 counties, plus the independent City of St. Louis, which is not part of any county. '
           f'This site also covers {cdps} census-designated places, for {n(places)} places in all, grouped into {nreg} regions.',
           f'Missouri has {n(inc)} incorporated cities, towns and villages and 114 counties, plus the independent City of St. Louis, which is not part of any county. '
           f'This site also covers {cdps} census-designated places, for {n(places)} places in all, grouped into <a href="/regions/">{nreg} regions</a>.'),
          ('What is the population of Missouri?', f'Missouri had {n(pop)} residents at the 2020 Census, and the Census Bureau estimated {n(_est(c))} in mid-2025.', None),
          ('What are the largest cities in Missouri?',
           'By 2020 Census population, the largest cities are ' + ', '.join(f'{p["name"]} ({n(p["pop2020"])})' for p in rk[:4]) + f' and {rk[4]["name"]} ({n(rk[4]["pop2020"])}).', None),
          ('Does Missouri have a state income tax?',
           'Yes. Missouri taxes income at graduated rates, with a top rate of 4.7%. Individuals can subtract all of their capital gains. The state sales tax is 4.225%, and local taxes are added on top.',
           'Yes. Missouri taxes income at graduated rates, with a top rate of 4.7%. Individuals can subtract all of their capital gains. The state sales tax is 4.225%, and local taxes are added on top. See the <a href="/moving-to-missouri/#costs">moving guide</a> for property and personal property tax.'),
          ('What time zone is Missouri in?', 'All of Missouri is on Central Time and observes daylight saving time.', None)]
    faq_html, faq_ld = c['faq_block'](fq, 'Missouri Quick Facts: Frequently Asked Questions')
    faq_html = faq_html.replace('<h2 id="faq">', '<h2 id="faq" class="st">')
    desc = c['fit_desc'](f'Free guide to Missouri: all {n(places)} cities and towns, 114 counties and {nreg} regions, with population, ZIP codes, schools and weather, plus moving and travel guides.')
    base = c['BASE_URL'] + '/'
    ld = ({'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Missouri Information', 'url': base,
           'description': f'Free guide to the State of Missouri: all {n(places)} cities and towns, 114 counties and {nreg} regions, plus moving and travel guides.'},
          {'@context': 'https://schema.org', '@type': 'Organization', '@id': base + '#organization', 'name': 'Missouri Information', 'url': base,
           'logo': base + 'assets/og-image.png', 'areaServed': {'@type': 'State', 'name': 'Missouri'}},
          faq_ld)
    hero = ('<div class="hm-hero"><div class="wrap"><div>'
            '<p class="hm-eye">&#10022; The Show-Me State &middot; Statehood 1821 &#10022;</p>'
            '<h1>Missouri Information: Your Guide to Every Missouri City, Town &amp; County</h1>'
            f'<p class="hm-sub">Facts, figures and official links for the State of Missouri and all {n(places)} cities and towns, 114 counties and {word} regions, for residents, visitors and everyone moving to Missouri.</p>'
            f'<p class="hm-cta"><a class="go1" href="/cities/">Explore Missouri cities &rarr;</a><a class="go2" href="/regions/">Browse the {word} regions</a></p>'
            f'</div>{_state_svg()}</div>{c["ridges"]("Missouri home")}</div>')
    return (c['head']('Missouri Information: Guide to Every Missouri City & County', desc, '/', ld_objs=ld) + c['header']()
            + f'<style>{HOME_CSS}</style>' + hero
            + '<main id="main" class="hm"><div class="wrap">'
            + '<div class="hm-find"><form class="search" role="search"><label for="hq">Find a city or town</label><input id="hq" type="search" autocomplete="off" placeholder="Columbia, Branson, Hermann&hellip;"></form>'
            + '<ul id="hr" class="near" aria-live="polite"></ul></div>'
            + intro + glance + paths
            + f'<h2 class="st">Largest Cities and Towns in Missouri</h2><div class="hm-cities">{big}</div>'
            + f'<p class="hm-more"><a href="/cities/">See all {n(places)} Missouri cities and towns A to Z &rarr;</a> &nbsp; <a href="/counties/">Browse by county &rarr;</a></p>'
            + f'<h2 class="st">Explore Missouri&rsquo;s {word.capitalize()} Regions</h2><p>From the river cities to the Ozark hills and the Bootheel, each region has its own guide with towns, counties and things to see.</p>'
            + f'<div class="hm-regions">{c["county_map"]()}<div class="hm-rgrid">{regions}</div></div></div>'
            + ('<section class="hm-blog"><div class="wrap"><h2 class="st">Latest Missouri Guides from Our Blog</h2><p>In-depth articles on moving to, living in and exploring Missouri.</p>'
               f'<div class="hm-posts">{posts}</div><p class="hm-more"><a href="/blog/">See all Missouri Information blog articles &rarr;</a></p></div></section>' if c['ARTS'] else '')
            + f'<div class="wrap hm-end">{faq_html}<p>More state facts, symbols and history are on the <a href="/missouri/">Missouri facts</a> page.</p></div>'
            + '</main>' + js + c['footer'](' Population: U.S. Census Bureau.'))


def missouri(c):
    e, n = c['e'], c['n']
    rows = [('Statehood', 'August 10, 1821 (24th state)'), ('Capital', '<a href="/cities/jefferson-city/">Jefferson City</a>'),
            ('Largest city', '<a href="/cities/kansas-city/">Kansas City</a>'), ('Population (2020 Census)', n(c['STATE_POP2020'])),
            ('Population estimate (2025)', n(_est(c))), ('Total area', f'{n(STATE_AREA_SQMI)} sq mi (21st-largest state)'),
            ('Counties', '<a href="/counties/">114, plus the independent City of St. Louis</a>'),
            ('Nickname', 'The Show-Me State'), ('Motto', 'Salus populi suprema lex esto (Let the welfare of the people be the supreme law)'),
            ('Highest point', 'Taum Sauk Mountain, 1,772 ft'), ('Lowest point', 'St. Francis River in the Bootheel, about 230 ft'),
            ('Bordering states', 'Iowa, Illinois, Kentucky, Tennessee, Arkansas, Oklahoma, Kansas and Nebraska'),
            ('Time zone', 'Central Time'), ('Area codes', '<a href="/missouri-area-codes/">235, 314, 417, 557, 573, 636, 660, 816, 975</a>')]
    facts = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows)
    sym = [('State bird', 'Eastern bluebird'), ('State flower', 'White hawthorn blossom'), ('State tree', 'Flowering dogwood'),
           ('State animal', 'Missouri mule'), ('State horse', 'Missouri fox trotter'), ('State fish', 'Channel catfish'), ('State fossil', 'Crinoid'),
           ('State mineral', 'Galena'), ('State rock', 'Mozarkite'), ('State dessert', 'Ice cream cone'), ('State song', 'The Missouri Waltz')]
    symt = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in sym)
    pop = c['STATE_POP2020']
    stl = sum(c['COUNTY'][k]['pop2020'] for k in c['REGIONS']['Greater St. Louis']['counties']) / pop * 100
    kc = sum(c['COUNTY'][k]['pop2020'] for k in c['REGIONS']['Kansas City Metro']['counties']) / pop * 100
    fq = [('When did Missouri become a state?', 'Missouri was admitted to the Union on August 10, 1821, as the 24th state, under the Missouri Compromise. St. Charles served as the first capital until Jefferson City took over in 1826.', None),
          ('What is the capital of Missouri?', 'Jefferson City, on the Missouri River in the middle of the state. Kansas City is the largest city.', None),
          ('How many people live in Missouri?', f'Missouri had {n(pop)} residents at the 2020 Census, and the Census Bureau estimated {n(_est(c))} in mid-2025. About {stl:.0f}% live in the Greater St. Louis region and {kc:.0f}% in the Kansas City area.', None),
          ('Why is Missouri called the Show-Me State?', 'The nickname is usually traced to Congressman Willard Vandiver, who said in an 1899 speech that "I\'m from Missouri, and you have got to show me." It came to stand for a skeptical, practical streak.', None),
          ('How many states border Missouri?', 'Eight: Iowa, Illinois, Kentucky, Tennessee, Arkansas, Oklahoma, Kansas and Nebraska. Only Tennessee also borders eight.', None),
          ('What time zone is Missouri in?', 'All of Missouri is on Central Time.', None)]
    faq_html, faq_ld = c['faq_block'](fq, 'Missouri facts: common questions')
    crumbs = [('Home', '/'), ('Missouri facts', '/missouri/')]
    body = (c['toc_html']([('Overview', 'overview'), ('Quick facts', 'facts'), ('People', 'people'), ('Land and water', 'land'), ('Symbols', 'symbols'), ('FAQ', 'faq')])
            + '<div class="body prose"><h2 id="overview">Overview</h2>'
            + '<p>Missouri lies near the center of the United States. The Mississippi River forms its whole eastern border, and the Missouri River crosses the state from Kansas City to St. Louis, where the two rivers meet. '
            + 'North of the Missouri River the land is rolling prairie and farmland; south of it the Ozark Plateau rises in forested hills, and the flat, fertile Bootheel reaches down into the Mississippi delta.</p>'
            + '<p>French settlers founded Ste. Genevieve and St. Louis in the 1700s, and the land came to the United States with the Louisiana Purchase in 1803. St. Louis was the starting point for Lewis and Clark, and Independence and St. Joseph launched the Santa Fe, Oregon and California trails and the Pony Express.</p>'
            + f'<h2 id="facts">Quick facts</h2><div class="facts" style="grid-template-columns:1fr"><table>{facts}</table></div>'
            + f'<h2 id="people">People</h2><p>About {stl:.0f}% of Missourians live in the Greater St. Louis region and about {kc:.0f}% in the Kansas City area. Springfield and Columbia are the next largest cities, and hundreds of small towns and villages spread across the rest of the state. '
            + 'See the <a href="/cities/">full list of cities and towns</a>.</p>'
            + '<h2 id="land">Land and water</h2><p>Missouri has more than 7,000 known caves and some of the largest springs in the country, many of them in the Ozarks along the Current and Jacks Fork rivers. '
            + 'Big reservoirs such as the Lake of the Ozarks, Table Rock Lake and Truman Lake were built in the 1900s, and the Mark Twain National Forest covers about 1.5 million acres of the southern half of the state.</p>'
            + f'<h2 id="symbols">State symbols</h2><div class="facts" style="grid-template-columns:1fr"><table>{symt}</table></div>'
            + faq_html + _src(c, [('U.S. Census Bureau: 2020 Census and Vintage 2025 estimates', 'https://www.census.gov/'),
                                  ('Missouri Secretary of State: Official Manual, state symbols', 'https://www.sos.mo.gov/symbols'),
                                  ('Missouri Department of Conservation', 'https://mdc.mo.gov/'),
                                  ('USDA Forest Service: Mark Twain National Forest', 'https://www.fs.usda.gov/r09/marktwain')]) + '</div>')
    desc = c['fit_desc']('Missouri facts: statehood in 1821, capital Jefferson City, population, counties, geography, time zone, area codes and state symbols, with sources.', 'A quick reference.')
    state_ld = {'@context': 'https://schema.org', '@type': 'State', 'name': 'Missouri', 'url': c['BASE_URL'] + '/missouri/', 'description': desc,
                'alternateName': ['The Show-Me State'], 'containedInPlace': {'@type': 'Country', 'name': 'United States'}}
    return (c['head']('Missouri Facts: Capital, Population, Geography & Symbols', desc, '/missouri/', 'article', ld_objs=(state_ld, c['crumbs_ld'](crumbs), faq_ld))
            + c['header']() + c['hero']('Missouri Facts: Capital, Population &amp; Geography', 'The Show-Me State in figures', '', 'Missouri facts', crumbs)
            + f'<main id="main" class="wrap page">{body}</main>' + c['footer']())


def moving(c):
    e, n = c['e'], c['n']
    big = ''.join(f'<li><a href="/cities/{p["slug"]}/">{e(p["name"])}</a><span>{e(c["county_label"](p["county"]))}, pop. {n(p["pop2020"])}</span></li>'
                  for p in c['RANKED'] if p['type'] == 'city' and p['pop2020'] > 40000)
    fq = [('Does Missouri have a state income tax?', 'Yes. Missouri taxes income at graduated rates with a top rate of 4.7%. Individuals can subtract 100% of their capital gains, and Social Security benefits are not taxed by the state.', None),
          ('How soon do I need a Missouri driver license after moving?', 'The Department of Revenue asks new residents to apply for a Missouri license as soon as they establish residency. You will need to pass a vision and road-sign test, and you may be asked to take the written and driving tests.', None),
          ('How long do I have to title my car in Missouri?', 'New residents have 30 days to title and register their vehicles with the Department of Revenue. Bring your out-of-state title, a safety inspection certificate if your vehicle needs one, an emissions certificate in the St. Louis area, proof of insurance and a personal property tax receipt or statement of non-assessment.', None),
          ('What is the personal property tax in Missouri?', 'Counties tax cars, trucks, boats and other personal property every year. Vehicles are assessed at one-third of their value, and you need the receipt to renew your plates. Register with your county assessor soon after you move.', None),
          ('What is the sales tax in Missouri?', 'The state rate is 4.225%, or 1.225% on most groceries. Cities, counties and special districts add their own taxes, so combined rates in many towns run several points higher.', None),
          ('Do I need a vehicle inspection in Missouri?', 'Vehicles more than 10 years old or with 150,000 miles or more need a safety inspection to be titled or registered. Vehicles in the City of St. Louis and St. Louis, St. Charles and Jefferson counties also need an emissions test. Lawmakers have debated ending safety inspections, so check current rules with the Department of Revenue.', None)]
    faq_html, faq_ld = c['faq_block'](fq, 'Moving to Missouri: common questions')
    crumbs = [('Home', '/'), ('Moving to Missouri', '/moving-to-missouri/')]
    a = c['a_ext']; L = c['L']
    body = (c['toc_html']([('Checklist', 'checklist'), ('Taxes and costs', 'costs'), ('Choosing a town', 'towns'), ('Climate', 'climate'), ('Utilities', 'utilities'), ('Schools', 'schools'), ('FAQ', 'faq')])
            + '<div class="body prose">'
            + '<p>Missouri draws newcomers with low housing costs, two big-city job markets in St. Louis and Kansas City, college towns and the lakes and rivers of the Ozarks. This guide covers the deadlines and costs that catch people out, and how to pick a town.</p>'
            + '<h2 id="checklist">First 30 days checklist</h2><ol>'
            + f'<li><strong>Driver license:</strong> apply for a Missouri license as soon as you establish residency, at a license office run for the Department of Revenue ({a(L["dor_dl"], "driver license information")}).</li>'
            + f'<li><strong>Personal property tax:</strong> contact your county assessor (the City of St. Louis has its own) to be added to the rolls. To title your car you need a receipt from your old county or a <em>statement of non-assessment</em> showing you were not taxed in Missouri last year.</li>'
            + f'<li><strong>Title and plates:</strong> title your vehicles within 30 days ({a(L["dor_new"], "Department of Revenue new resident checklist")}). Older vehicles need a safety inspection first, and vehicles in the St. Louis area need an emissions test.</li>'
            + f'<li><strong>Voter registration:</strong> register online or at your local election authority ({a(L["register"], "register to vote")}). Missouri asks for a photo ID at the polls.</li>'
            + '<li><strong>Utilities and schools:</strong> set up electricity, gas, water and trash before move-in day, and enroll children with the school district that serves your address.</li></ol>'
            + '<h2 id="costs">Taxes and costs</h2>'
            + '<p><strong>Income tax.</strong> Missouri taxes income at graduated rates up to 4.7%. Individuals can subtract all of their capital gains, and Social Security benefits are exempt. Kansas City and St. Louis also charge a 1% earnings tax on people who live or work in the city.</p>'
            + '<p><strong>Sales tax.</strong> The state rate is 4.225% (1.225% on most groceries), and cities, counties and special districts add their own, so check the combined rate for your address.</p>'
            + '<p><strong>Property tax.</strong> Homes are assessed at 19% of their market value, and the tax rate is set by your school district, county, city and other local districts, so bills differ a lot from one town to the next. Real estate and personal property tax bills are due by December 31.</p>'
            + '<p><strong>Personal property tax.</strong> Unlike many states, Missouri taxes cars, trucks, boats and RVs every year, assessed at one-third of their value. You need a paid receipt to renew your plates.</p>'
            + f'<p>Check current rates with the {a(L["dor_tax"], "Missouri Department of Revenue")} and your county assessor and collector.</p>'
            + '<h2 id="towns">Choosing a town</h2>'
            + '<p><strong>Greater St. Louis</strong> offers old brick city neighborhoods, inner suburbs such as Kirkwood, Webster Groves and University City, and fast-growing St. Charles County (O&rsquo;Fallon, Wentzville). St. Louis County alone has close to 90 cities. See <a href="/regions/greater-st-louis/">Greater St. Louis</a>.</p>'
            + '<p><strong>Kansas City</strong> spreads across several counties, with suburbs such as Lee&rsquo;s Summit, Independence, Blue Springs and Liberty, and the Kansas side of the metro next door. See <a href="/regions/kansas-city-metro/">Kansas City Metro</a>.</p>'
            + '<p><strong>Springfield, Columbia and Jefferson City</strong> are mid-sized cities with universities, hospitals and state government jobs. The <strong>Ozarks</strong> and the <strong>Lake of the Ozarks</strong> attract retirees and remote workers, while small towns across north and southeast Missouri have some of the lowest housing costs in the country, with longer drives to specialists and shopping.</p>'
            + f'<p>Missouri cities with more than 40,000 residents:</p><ul class="near">{big}</ul>'
            + '<h2 id="climate">Climate</h2><p>Missouri has four distinct seasons: hot, humid summers, cold winters with some snow and ice, and stormy springs. Severe thunderstorms and tornadoes are most common from March to June, so learn where to shelter and sign up for local alerts. '
            + 'The south is a little milder than the north, and the Bootheel has the longest growing season.</p>'
            + '<h2 id="utilities">Utilities</h2><p>Ameren Missouri provides electricity across much of eastern and central Missouri, including St. Louis; Evergy serves Kansas City and St. Joseph; and Liberty serves much of the southwest around Joplin. '
            + 'Springfield (City Utilities), Columbia, Independence and dozens of other towns run their own electric systems, and rural areas are served by about 40 electric cooperatives. '
            + 'Spire supplies natural gas in the St. Louis and Kansas City areas, with Ameren, Liberty and others elsewhere; many rural homes use propane. Each <a href="/cities/">city and town page</a> lists the likely providers for that area.</p>'
            + f'<h2 id="schools">Schools</h2><p>Missouri has more than 500 public school districts, and their lines do not follow city or county limits, so the district depends on your exact address. Some districts are named for their towns; rural ones often carry letters and numbers such as R-II or C-4. '
            + f'Charter schools operate in Kansas City and St. Louis. Look up schools with the {a(L["nces"], "NCES school search")} and district report cards from the {a(L["dese"], "Missouri Department of Elementary and Secondary Education")}.</p>'
            + c['blog_block']([x for x in c['ARTS'] if x['cta'] == 'moving'], 'More guides for moving to Missouri')
            + faq_html + _src(c, [('Missouri Department of Revenue: new residents', L['dor_new']), ('Missouri Department of Revenue: taxation', L['dor_tax']),
                                  ('Missouri State Tax Commission', 'https://stc.mo.gov/'), ('Gateway Vehicle Inspection Program', 'https://gatewayvip.mo.gov/'),
                                  ('Missouri Secretary of State: elections', L['sos_elections']), ('U.S. Census Bureau: 2020 Census', 'https://www.census.gov/')]) + '</div>')
    desc = c['fit_desc']('Moving to Missouri: driver license and 30-day title rules, income, sales and personal property tax, inspections, utilities, schools, climate and how to choose a town.')
    return (c['head']('Moving to Missouri: Taxes, Licenses, Utilities & Best Towns', desc, '/moving-to-missouri/', 'article', ld_objs=(c['crumbs_ld'](crumbs), faq_ld))
            + c['header']('/moving-to-missouri/') + c['hero']('Moving to Missouri', 'Deadlines, taxes, utilities and how to pick a town', '', 'moving', crumbs)
            + f'<main id="main" class="wrap page">{body}</main>' + c['footer']())


VISIT_SPOTS = [
    ('Gateway Arch National Park', 'https://www.nps.gov/jeff/', 'st-louis', 'St. Louis', 'Ride the tram to the top of the 630-foot arch on the riverfront, and visit the museum and the Old Courthouse.'),
    ('Forest Park', 'https://www.forestparkforever.org/', 'st-louis', 'St. Louis', 'A huge city park with the free Saint Louis Zoo, Art Museum, Science Center and Missouri History Museum.'),
    ('Kansas City museums and barbecue', 'https://www.visitkc.com/', 'kansas-city', 'Kansas City', 'The National WWI Museum, the Nelson-Atkins Museum of Art, the 18th and Vine Jazz District and a barbecue tradition all its own.'),
    ('Ozark National Scenic Riverways', 'https://www.nps.gov/ozar/', 'eminence', 'Eminence', 'Float, canoe or tube the spring-fed Current and Jacks Fork rivers, and see Alley Mill and Big Spring.'),
    ('Lake of the Ozarks', 'https://mostateparks.com/park/lake-ozarks-state-park', 'osage-beach', 'Osage Beach', 'Boating, swimming and lakeside resorts on more than 1,100 miles of shoreline, with Ha Ha Tonka State Park&rsquo;s castle ruins nearby.'),
    ('Branson and Table Rock Lake', 'https://www.explorebranson.com/', 'branson', 'Branson', 'Live shows, Silver Dollar City and lake days in the Ozark hills of southwest Missouri.'),
    ('Johnson&rsquo;s Shut-Ins and Elephant Rocks', 'https://mostateparks.com/park/johnsons-shut-ins-state-park', 'ironton', 'Ironton', 'Natural water slides through ancient volcanic rock, giant granite boulders and Missouri&rsquo;s highest point at Taum Sauk Mountain.'),
    ('Hannibal', 'https://www.visithannibal.com/', 'hannibal', 'Hannibal', 'Mark Twain&rsquo;s boyhood home on the Mississippi, with the museum, the cave and riverboat rides.'),
    ('Katy Trail State Park', 'https://mostateparks.com/park/katy-trail-state-park', 'hermann', 'Hermann', 'About 240 miles of flat, crushed-stone trail on an old rail line, passing river bluffs and the wineries around Hermann and Augusta.'),
    ('Ste. Genevieve', 'https://www.nps.gov/stge/', 'ste-genevieve', 'Ste. Genevieve', 'Missouri&rsquo;s oldest European town, with French colonial houses protected as a national historical park.'),
]


def visiting(c):
    a = c['a_ext']; L = c['L']
    slugs = {p['slug'] for p in c['PLACES']}
    items = ''.join(f'<li>{a(u, t) if u else "<strong>" + t + "</strong>"}<span>{d}' + (f' Nearest town: <a href="/cities/{s}/">{c["e"](tn)}</a>.' if s in slugs else '') + '</span></li>'
                    for t, u, s, tn, d in VISIT_SPOTS)
    fq = [('When is the best time to visit Missouri?', 'Spring (April to early June) and fall (September to November) are the most comfortable. Fall color in the Ozarks usually peaks in mid to late October. Summer is the season for float trips and lake days but can be hot and humid.', None),
          ('How tall is the Gateway Arch?', 'The Gateway Arch is 630 feet tall and 630 feet wide at its base, the tallest human-made monument in the United States. Tram tickets to the top often sell out, so book ahead.', None),
          ('Where can I go on a float trip in Missouri?', 'The Current and Jacks Fork rivers in the Ozark National Scenic Riverways are the best known, and outfitters also rent canoes and rafts on the Meramec, Huzzah, Elk, Eleven Point and other Ozark streams.', None),
          ('How do I check road conditions in Missouri?', 'Use the MoDOT Traveler Information Map for closures, work zones and winter road conditions across the state.', None)]
    faq_html, faq_ld = c['faq_block'](fq, 'Visiting Missouri: common questions')
    crumbs = [('Home', '/'), ('Visiting Missouri', '/visit-missouri/')]
    body = (c['toc_html']([('Where to go', 'where'), ('When to go', 'when'), ('Getting around', 'driving'), ('FAQ', 'faq')])
            + '<div class="body prose"><p>Missouri packs two big river cities, the clear streams and caves of the Ozarks, lake resorts, wine country and small river towns into a state you can cross in about four hours on Interstate 70.</p>'
            + f'<h2 id="where">Where to go</h2><ul class="list">{items}</ul>'
            + '<h2 id="when">When to go</h2><p>Spring brings dogwood blossoms and high water on the rivers; summer is the season for float trips, lakes and baseball; fall brings color to the Ozarks and harvest festivals in wine country. '
            + 'Winter is quiet and often cold, with occasional ice storms, but city museums stay open and bald eagles gather along the Mississippi and at lakes such as Truman and Table Rock.</p><p>Bringing a boat? Check <a href="/lakes/">Missouri lake levels</a> for <a href="/lakes/table-rock-lake/">Table Rock Lake</a>, <a href="/lakes/truman-lake/">Truman Lake</a> and the <a href="/lakes/lake-of-the-ozarks/">Lake of the Ozarks</a>, which is lowered several feet every winter.</p>'
            + f'<h2 id="driving">Getting around</h2><ul><li>Interstate 70 links Kansas City, Columbia and St. Louis; Interstate 44 runs southwest from St. Louis to Springfield and Joplin along much of old Route 66.</li>'
            + f'<li>Check the {a(L["modot"], "MoDOT Traveler Information Map")} before winter drives and during spring flooding.</li>'
            + '<li>Ozark roads are hilly and winding, and cell service fades in river valleys, so download maps before a float trip.</li>'
            + f'<li>Find more ideas at {a(L["travel"], "Visit Missouri")}, {a(L["parks"], "Missouri State Parks")} and the {a(L["mdc"], "Missouri Department of Conservation")}.</li></ul>'
            + c['blog_block']([x for x in c['ARTS'] if x['cta'] == 'visiting'], 'Missouri travel guides from our blog')
            + faq_html + _src(c, [('National Park Service: Gateway Arch National Park', 'https://www.nps.gov/jeff/'), ('National Park Service: Ozark National Scenic Riverways', 'https://www.nps.gov/ozar/'),
                                  ('Missouri State Parks', L['parks']), ('Visit Missouri', L['travel']), ('MoDOT Traveler Information Map', L['modot'])]) + '</div>')
    desc = c['fit_desc']('Visiting Missouri: the Gateway Arch, Kansas City, Ozark float trips, Lake of the Ozarks, Branson, Hannibal, the Katy Trail and Ste. Genevieve, plus when to go.', 'Plan your trip.')
    return (c['head']('Visit Missouri: Best Places to Go & Trip Planning Tips', desc, '/visit-missouri/', 'article', ld_objs=(c['crumbs_ld'](crumbs), faq_ld))
            + c['header']('/visit-missouri/') + c['hero']('Visiting Missouri', 'River cities, Ozark streams and the small towns between them', '', 'visiting', crumbs)
            + f'<main id="main" class="wrap page">{body}</main>' + c['footer']())
