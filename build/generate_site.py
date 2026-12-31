#!/usr/bin/env python3
"""Missouri Information - static site generator.

Reads build/data/*.json (made by build/assemble.py) and build/content.py, and writes the whole
site into public/: home, Missouri facts, moving and visiting guides, 8 region pages, 115 county pages,
a page for every incorporated city and census-designated place, the A-Z directory, ZIP code and
area code pages, about/contact/privacy/advertise, 404, sitemap.xml, robots.txt and server config.

Run from the repo root:  python3 build/generate_site.py
"""
import hashlib, html, json, math, os, re, shutil, sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'public')
sys.path.insert(0, HERE)
from content import (REGIONS, REGION_OF, ELECTRIC_COUNTY, DEFAULT_ELECTRIC, MUNICIPAL_ELECTRIC, GAS_COUNTY, TRANSIT,  # noqa: E402
                     AREA_CODE_COUNTY, DEFAULT_AREA, L, STATE_LINKS, CUSTOM)
import pages  # noqa: E402  hand-written long-form pages (home, moving, visiting, Missouri facts)
import local_guide  # noqa: E402
import photo_filter  # noqa: E402  drops off-topic or upsetting gallery photos  researched local guides for the largest cities
import lakes  # noqa: E402  /lakes/ level pages (data refreshed daily)
import blog  # noqa: E402  blog articles, index and cross-links
ARTS = blog.load()
CITY_POSTS = blog.city_posts(ARTS)

BASE_URL = 'https://missouriinformation.com'
SITE_NAME = 'Missouri Information'
CONTACT_EMAIL = 'contact@missouriinformation.com'
# Analytics: Matt's Missouri Tag Manager container and GA4 property (sent Dec 12, 2026).
# The snippet goes on every page; GA4 is configured inside the GTM container.
ANALYTICS_ID = 'G-WBJLDR2WH4'   # GA4 property, configured inside the Tag Manager container below
GTM_ID       = 'GTM-WL9CM57Z'   # Google Tag Manager container (loads GA4 G-WBJLDR2WH4); snippet as supplied by Matt
GTM_HEAD     = (f'<script async src="https://www.googletagmanager.com/gtm.js?id={GTM_ID}"></script>'
                '<script>window.dataLayer = window.dataLayer || [];function gtag(){dataLayer.push(arguments);}gtag(\'js\', new Date());</script>') if GTM_ID else ''
INDEXNOW_KEY = 'b7e2c94f1a3d4e8f9c6a2d5b8e1f4a7c'   # IndexNow key file served at /<key>.txt
INDEXNOW_KEYS_EXTRA = ['b7c896ee57d14e1796c31a178d8fac2d']   # OpenSEO's IndexNow key, also served at /<key>.txt
YEAR = date.today().year
TODAY = date.today().isoformat()

D = lambda f: json.load(open(os.path.join(HERE, 'data', f), encoding='utf-8'))
PLACES = D('places.json')
COUNTIES = D('counties.json')
ZIPS = D('place_zips.json')
ZIP_COUNTIES = D('zip_counties.json')['zips']   # Census 2020 ZCTA-to-county land overlap, for the ZIP tables
COUNTY_LABELS = D('county_labels.json')         # where each name fits on the big county map (build/make_county_maps.py)
# 64152 (Platte County, USPS city Kansas City) covers 2.4 sq mi of Kansas City but only 8% of the ZIP code, just under the 10% rule in assemble.py.
ZIP_EXTRA = {'2938000': ['64152']}
ZIP_ROW_MAX = 14   # longer ZIP lists get their own table
SCHOOLS = D('schools.json')
GEO = D('missouri_counties_geo.json')['counties']
# Year each county was organized, from the Missouri Secretary of State's "Origin of Missouri Counties"
# (sos.mo.gov/archives/history/counties, checked Dec. 24, 2026). Year of the act; Wikidata's inception years differ for some.
COUNTY_ORGANIZED = {'Adair': '1841', 'Andrew': '1841', 'Atchison': '1845', 'Audrain': '1836', 'Barry': '1835', 'Barton': '1855', 'Bates': '1841', 'Benton': '1835', 'Bollinger': '1851', 'Boone': '1820', 'Buchanan': '1838', 'Butler': '1849', 'Caldwell': '1836', 'Callaway': '1820', 'Camden': '1841', 'Cape Girardeau': '1812', 'Carroll': '1833', 'Carter': '1859', 'Cass': '1835', 'Cedar': '1845', 'Chariton': '1820', 'Christian': '1859', 'Clark': '1836', 'Clay': '1822', 'Clinton': '1833', 'Cole': '1820', 'Cooper': '1818', 'Crawford': '1829', 'Dade': '1841', 'Dallas': '1841', 'Daviess': '1836', 'DeKalb': '1845', 'Dent': '1851', 'Douglas': '1857', 'Dunklin': '1845', 'Franklin': '1818', 'Gasconade': '1820', 'Gentry': '1845', 'Greene': '1833', 'Grundy': '1841', 'Harrison': '1845', 'Henry': '1834', 'Hickory': '1845', 'Holt': '1841', 'Howard': '1816', 'Howell': '1857', 'Iron': '1857', 'Jackson': '1826', 'Jasper': '1841', 'Jefferson': '1818', 'Johnson': '1834', 'Knox': '1845', 'Laclede': '1849', 'Lafayette': '1820', 'Lawrence': '1845', 'Lewis': '1833', 'Lincoln': '1818', 'Linn': '1837', 'Livingston': '1837', 'McDonald': '1849', 'Macon': '1837', 'Madison': '1818', 'Maries': '1855', 'Marion': '1826', 'Mercer': '1845', 'Miller': '1837', 'Mississippi': '1845', 'Moniteau': '1845', 'Monroe': '1831', 'Montgomery': '1818', 'Morgan': '1833', 'New Madrid': '1812', 'Newton': '1838', 'Nodaway': '1845', 'Oregon': '1845', 'Osage': '1841', 'Ozark': '1841', 'Pemiscot': '1851', 'Perry': '1820', 'Pettis': '1833', 'Phelps': '1857', 'Pike': '1818', 'Platte': '1838', 'Polk': '1835', 'Pulaski': '1833', 'Putnam': '1845', 'Ralls': '1820', 'Randolph': '1829', 'Ray': '1820', 'Reynolds': '1845', 'Ripley': '1833', 'St. Charles': '1812', 'St. Clair': '1841', 'St. Francois': '1821', 'St. Louis City': '1876', 'St. Louis': '1812', 'Ste. Genevieve': '1812', 'Saline': '1820', 'Schuyler': '1845', 'Scotland': '1841', 'Scott': '1821', 'Shannon': '1841', 'Shelby': '1835', 'Stoddard': '1835', 'Stone': '1851', 'Sullivan': '1845', 'Taney': '1837', 'Texas': '1845', 'Vernon': '1855', 'Warren': '1833', 'Washington': '1813', 'Wayne': '1818', 'Webster': '1855', 'Worth': '1861', 'Wright': '1841'}
for k in COUNTIES:
    if k['name'] == 'St. Louis City': k['seat'] = 'St. Louis'
    k['est'] = COUNTY_ORGANIZED.get(k['name'], k['est'])
# Jackson County has two county seats: Independence and Kansas City (Missouri Secretary of State; Jackson County government).
SECOND_SEAT = {'Jackson': 'Kansas City'}


def seat_words(k):
    s2 = SECOND_SEAT.get(k['name'])
    return f"{k['seat']} and {s2}" if s2 and k['seat'] else k['seat']
COUNTY = {k['name']: k for k in COUNTIES}
STATE_POP2020 = 6154913      # 2020 Census, Missouri (P1_001N)
STATE = 'Missouri'
INDEPENDENT = 'St. Louis City'   # county-equivalent: the independent City of St. Louis


# ================================================================ helpers
def e(t): return html.escape(str(t), quote=True)
def n(v):
    try: return f'{int(float(v)):,}'
    except (TypeError, ValueError): return ''
def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower().replace("'", '')).strip('-')
def host(u): return re.sub(r'^https?://(www\.)?', '', u or '').rstrip('/')
def ordinal(k): return f"{k}{'th' if 10 <= k % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(k % 10, 'th')}"
EXT = ' target="_blank" rel="noopener"'
def a_ext(url, text): return f'<a href="{e(url)}"{EXT}>{text}</a>'


def miles(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a['lat'], a['lon'], b['lat'], b['lon']))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 3958.8 * 2 * math.asin(math.sqrt(h))


FILLERS = ('Free, independent guide.', 'Sources cited.', 'Updated regularly.', 'Plan a move or a visit.', 'Free guide.', 'With FAQs.')


def fit_desc(*parts):
    """Meta description of 150-160 characters: add parts while they fit, then short fillers to reach 150."""
    out = ''
    for p in parts:
        if not p: continue
        if not out: out = p; continue
        if len(out) + 1 + len(p) <= 160: out += ' ' + p
    if len(out) > 160: out = out[:157].rsplit(' ', 1)[0].rstrip(',;:') + '...'
    for f in FILLERS:
        if len(out) >= 150: break
        if f not in out and len(out) + 1 + len(f) <= 160: out += ' ' + f
    return out


def summary_html(text, limit=1200):
    text = re.sub(r' \((?=[^)]*(?:/|ː|listen|pronounced|;| or ))[^)]*\)', '', text or '')   # pronunciation guides, alternate names
    text = re.sub(r'\(\s*\)', '', text); text = re.sub(r'\s+([,.;])', r'\1', text)
    out, total = [], 0
    for para in [p.strip() for p in text.split('\n') if p.strip()]:
        if total + len(para) > limit and out: break
        if len(para) > limit:
            cut = para[:limit]; para = cut[:cut.rfind('. ') + 1] if '. ' in cut else cut
        out.append(para); total += len(para)
    return ''.join(f'<p>{e(p)}</p>' for p in out)



PLACE_ABOUT = json.load(open(os.path.join(HERE, 'data', 'place_about.json'), encoding='utf-8'))
COMPASS = ['north', 'northeast', 'east', 'southeast', 'south', 'southwest', 'west', 'northwest']


def bearing(a, b):
    import math
    la1, la2 = math.radians(a['lat']), math.radians(b['lat']); dl = math.radians(b['lon'] - a['lon'])
    x = math.sin(dl) * math.cos(la2); y = math.cos(la1) * math.sin(la2) - math.sin(la1) * math.cos(la2) * math.cos(dl)
    return COMPASS[round((math.degrees(math.atan2(x, y)) % 360) / 45) % 8]


def place_story(p, cty):
    """Original data paragraph: setting, elevation, population trend. Built only from our own data."""
    nm = p['name']; out = []
    hubs = [o for o in PLACES if o is not p and o['type'] == 'city' and o['pop2020'] >= max(2500, 2 * p['pop2020'])]
    hub = min(hubs, key=lambda o: miles(p, o)) if hubs else None
    if hub and miles(p, hub) <= 150 and p['pop2020'] < 100000:
        d = miles(p, hub)
        where = (f'about {d:.0f} miles {bearing(hub, p)} of <a href="/cities/{hub["slug"]}/">{e(hub["name"])}</a>' if d >= 3 else f'next to <a href="/cities/{hub["slug"]}/">{e(hub["name"])}</a>')
        elev = f' at an elevation of about {n(round(p["elev_ft"], -1))} feet' if p.get('elev_ft') else ''
        out.append(f'{e(nm)} lies {where}{elev}.')
    elif p.get('elev_ft'):
        out.append(f'{e(nm)} sits at an elevation of about {n(round(p["elev_ft"], -1))} feet.')
    a, b, c = p.get('pop2010'), p.get('pop2020'), p.get('est2025')
    if a and b and a >= 50:
        ch = (b - a) / a * 100
        verb = 'grew' if ch >= 3 else 'fell' if ch <= -3 else 'held roughly steady'
        trend = (f'Its population {verb} from {n(a)} in 2010 to {n(b)} in 2020' + (f' ({ch:+.0f}%)' if verb != 'held roughly steady' else ''))
        if c and b >= 1000:
            trend += f', and the Census Bureau estimated {n(c)} residents in 2025'
        out.append(trend + '.')
    if p['land_sqmi'] > 0 and b and b >= 2000:
        dens = b / p['land_sqmi']
        feel = ('densely built' if dens >= 4000 else 'suburban in density' if dens >= 1000 else 'spread out' if dens >= 100 else 'very rural')
        out.append(f'With about {dens:,.0f} people per square mile, it is {feel}.')
    return ' '.join(out)

def wiki_credit(url):
    return (f'<p class="src">Background adapted from {a_ext(url, "Wikipedia")}, available under '
            f'{a_ext("https://creativecommons.org/licenses/by-sa/4.0/", "CC BY-SA 4.0")}.</p>') if url else ''


# ================================================================ visuals
def hills(seed, layers=4, w=1200, h=150):
    """Rolling Ozark hills seeded from the page name: soft, rounded ridgelines in layers, with a river
    winding through the lowest valley, so each page gets its own horizon."""
    hsh = hashlib.sha256(seed.encode()).digest() * 4
    k = [0]
    def r():
        k[0] += 1
        return hsh[k[0] % len(hsh)] / 255
    fills = ['#2a5381', '#3d6d9f', '#3f7a55', '#2f6145']
    paths = []
    for L_ in range(layers):
        base = h * (0.42 + 0.15 * L_)           # average height of this ridgeline
        amp = h * (0.16 - 0.025 * L_)            # how high the hills rise above it
        x, pts = -40.0, []
        while x < w + 120:
            pts.append((x, base - amp * (0.25 + 0.75 * r())))
            x += w * (0.07 + 0.08 * r())
        d = f'M0 {h} L{pts[0][0]:.0f} {pts[0][1]:.0f}'
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):     # smooth curve through the crests
            mx = (x0 + x1) / 2
            d += f' C{mx:.0f} {y0:.0f} {mx:.0f} {y1:.0f} {x1:.0f} {y1:.0f}'
        paths.append(f'<path d="{d} L{w} {h}Z" fill="{fills[L_]}"/>')
        if L_ == layers - 2:   # a river ribbon in the valley in front of the third ridge
            y = h * (0.80 + 0.06 * r()); amp2 = h * 0.03
            rv = f'M-10 {y:.0f}' + ''.join(f' Q{(i + 0.5) * w / 6:.0f} {y + (amp2 if i % 2 else -amp2):.0f} {(i + 1) * w / 6:.0f} {y:.0f}' for i in range(6))
            paths.append(f'<path d="{rv}" fill="none" stroke="#8fb4d9" stroke-opacity=".55" stroke-width="5" stroke-linecap="round"/>')
    return f'<svg class="ridges" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true" focusable="false">{"".join(paths)}</svg>'


ridges = hills   # pages.py and blog.py call it by the shared name
BBOX = (35.95, 40.66, -95.82, -89.05)
MAP_LAT = 38.3


def _xy(lat, lon, w, h, pad=6):
    la0, la1, lo0, lo1 = BBOX
    kx = math.cos(math.radians(MAP_LAT))
    sx = (w - 2 * pad) / ((lo1 - lo0) * kx); sy = (h - 2 * pad) / (la1 - la0)
    s = min(sx, sy)
    ox = (w - (lo1 - lo0) * kx * s) / 2; oy = (h - (la1 - la0) * s) / 2
    return (lon - lo0) * kx * s + ox, (la1 - lat) * s + oy


def county_paths(w, h, highlight=(), link=True, up=''):
    out = []
    for k in GEO:
        d = ''.join('M' + ' L'.join('%.1f %.1f' % _xy(y, x, w, h) for x, y in r) + 'Z' for r in k['rings'])
        cls = 'cty on' if k['name'] in highlight else 'cty'
        p = f'<path class="{cls}" d="{d}"><title>{e(county_label(k["name"]))}</title></path>'
        out.append(f'<a href="/counties/{slug(k["name"])}/">{p}</a>' if link else p)
    return ''.join(out)


def locator_map(lat, lon, label, county):
    w, h = 260, 236
    x, y = _xy(lat, lon, w, h)
    return (f'<figure class="loc"><svg viewBox="0 0 {w} {h}" role="img" aria-label="Map of Missouri showing where {e(label)} is">'
            f'{county_paths(w, h, (county,), link=False)}<circle cx="{x:.1f}" cy="{y:.1f}" r="6" class="dot"/></svg>'
            f'<figcaption>{e(county_label(county))} highlighted</figcaption></figure>')


def county_map_named():
    """Large clickable county map with every name printed on it."""
    w, h = 1000, 900
    lab = ''
    for k, v in COUNTY_LABELS.items():
        lh = v['s'] * 1.08; y0 = v['y'] - lh * (len(v['t']) - 1) / 2 + v['s'] * .36
        turn = f' transform="rotate(-90 {v["x"]} {v["y"]})"' if v['up'] else ''
        lab += f'<text class="cnm" font-size="{v["s"]:g}"{turn}>' + ''.join(f'<tspan x="{v["x"]}" y="{y0 + i * lh:.1f}">{e(t)}</tspan>' for i, t in enumerate(v['t'])) + '</text>'
    x, y = _xy(COUNTY[INDEPENDENT]['lat'], COUNTY[INDEPENDENT]['lon'], w, h)
    lab += (f'<path class="lead" d="M{x:.0f} {y:.0f} L{x + 52:.0f} {y - 34:.0f}"/><a href="/counties/{slug(INDEPENDENT)}/">'
            f'<text class="cnm out" font-size="13" x="{x + 56:.0f}" y="{y - 32:.0f}">City of St. Louis</text></a>')
    return (f'<figure class="cmap big"><div class="scroll" tabindex="0" role="region" aria-label="Missouri county map"><svg viewBox="0 0 {w} {h}" role="img" aria-label="Map of the 114 counties of Missouri and the City of St. Louis, with names">'
            f'{county_paths(w, h)}{lab}</svg></div><figcaption>Select a county to open its guide.</figcaption></figure>')


def county_map(highlight=(), w=620, h=560, labels=False):
    lab = ''
    if labels:
        for k in COUNTIES:
            if k['name'] in highlight:
                x, y = _xy(k['lat'], k['lon'], w, h)
                lab += f'<text x="{x:.0f}" y="{y:.0f}" class="clab">{e(k["name"])}</text>'
    return (f'<figure class="cmap"><svg viewBox="0 0 {w} {h}" role="img" aria-label="Map of the 114 counties of Missouri and the City of St. Louis">'
            f'{county_paths(w, h, highlight)}{lab}</svg><figcaption>Select a county to open its guide.</figcaption></figure>')


# ================================================================ page chrome
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;1,7..72,400&display=swap" rel="stylesheet">')
CSS = open(os.path.join(HERE, 'site.css'), encoding='utf-8').read()


# Scrolling fun-facts bar under the header on every page, like the other state sites.
# Each page shows a rotating window of TICKER_PER_PAGE facts (seeded by its path).
MO_TICKER_FACTS = [
 "Missouri became the 24th state on August 10, 1821 🎉",
 "Missouri is known as the Show-Me State 👀",
 "The Gateway Arch in St. Louis is 630 feet tall, the tallest human-made monument in the United States 🌈",
 "Missouri borders eight states, tied with Tennessee for the most of any state 🗺",
 "The Missouri River, which crosses the state, is the longest river in the United States 🌊",
 "The Mississippi River forms Missouri's entire eastern border 🚢",
 "Missouri has more than 7,000 known caves, earning it the nickname the Cave State 🦇",
 "Taum Sauk Mountain, at 1,772 feet, is the highest point in Missouri ⛰",
 "Missouri has 114 counties plus the independent City of St. Louis 🏛",
 "Jefferson City, the state capital, is named for Thomas Jefferson 🏛",
 "St. Charles was Missouri's first state capital, from 1821 to 1826 🏠",
 "Mark Twain was born in Florida, Missouri, in 1835 and grew up in Hannibal 📚",
 "President Harry S. Truman was born in Lamar and lived most of his life in Independence 🇺🇸",
 "Walt Disney spent part of his childhood in Marceline 🐭",
 "Laura Ingalls Wilder wrote the Little House books at her farm in Mansfield 🏡",
 "The Pony Express started in St. Joseph on April 3, 1860 🐎",
 "St. Louis hosted the 1904 World's Fair and the first Olympic Games held in the United States 🏅",
 "The ice cream cone is Missouri's official state dessert 🍦",
 "The New Madrid earthquakes of 1811 and 1812 were among the strongest in U.S. history 🌍",
 "The Katy Trail runs about 240 miles across Missouri on an old railroad line 🚲",
 "The Lake of the Ozarks has more than 1,100 miles of shoreline 🛶",
 "Springfield is known as the birthplace of Route 66 🛣",
 "Kansas City calls itself the City of Fountains ⛲",
 "The University of Missouri opened the world's first journalism school in 1908 📰",
 "Ste. Genevieve, founded by French colonists, is Missouri's oldest European settlement ⚜️",
 "The eastern bluebird is Missouri's state bird 🐦",
 "The white hawthorn blossom is Missouri's state flower 🌸",
 "The flowering dogwood is Missouri's state tree 🌳",
 "The Missouri mule is the state animal 🫏",
 "The Missouri fox trotter is the state horse 🐴",
 "The crinoid, an ancient sea animal, is Missouri's state fossil 🦕",
 "Galena, a lead ore, is Missouri's state mineral, and Missouri has long been a top U.S. lead producer ⛏",
 "Mozarkite is Missouri's state rock 🪨",
 "The channel catfish is Missouri's state fish 🐟",
 "Missouri's state motto is Salus populi suprema lex esto: let the welfare of the people be the supreme law 📜",
 "The Missouri Waltz is the official state song 🎶",
 "The Ozark National Scenic Riverways was the first national park area set up to protect a river system 🏞",
 "George Washington Carver was born near Diamond, Missouri 🥜",
]

TICKER_PER_PAGE = 16
_PAGE = {'path': ''}   # set by head() so header() can seed the facts bar for the page being built


def ticker(seed=''):
    """Facts bar that scrolls with CSS only; the facts are written twice so translateX(-50%) loops seamlessly."""
    facts = MO_TICKER_FACTS
    if seed:
        start = sum(ord(ch) * (i + 1) for i, ch in enumerate(seed)) % len(facts)
        facts = (facts[start:] + facts[:start])[:TICKER_PER_PAGE]
    spans = ''.join(f'<span>{e(f)}</span>' for f in facts)
    dup = ''.join(f'<span aria-hidden="true">{e(f)}</span>' for f in facts)   # second copy for the loop; screen readers skip it
    dur = max(60, round(0.2 * sum(len(f) for f in facts)))
    return (f'<div class="ticker" role="region" aria-label="Missouri fun facts"><div class="ticker-track" style="animation-duration:{dur}s">'
            f'{spans}{dup}</div></div>')


# Pages for very small places are mostly the shared template, so they stay on the site for visitors but are kept out of
# Google (noindex, follow) and out of the sitemap. A place counts as small when both its 2020 Census count and its latest
# Census estimate are under SMALL_PLACE_POP. Raise or lower the line here; the sitemap and the page tag follow it.
SMALL_PLACE_POP = 500
def is_small_place(p):
    return max(p.get('pop2020') or 0, p.get('est2025') or 0) < SMALL_PLACE_POP


def head(title, desc, path, og_type='website', image=None, ld_objs=(), noindex=False):
    url = BASE_URL + path
    _PAGE['path'] = path
    ga = GTM_HEAD   # Tag Manager sends the GA4 page view; empty until the Missouri IDs are set
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>' for o in ld_objs)
    img = image or f'{BASE_URL}/assets/og-image.png'
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{e(title)}</title><meta name="description" content="{e(desc)}">'
            + ('<meta name="robots" content="noindex, follow">' if noindex else '') +
            f'<link rel="canonical" href="{url}"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">'
            f'<meta name="theme-color" content="#153b66">'
            f'<meta property="og:site_name" content="{SITE_NAME}"><meta property="og:locale" content="en_US"><meta property="og:type" content="{og_type}">'
            f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">'
            f'<meta property="og:image" content="{e(img)}"><meta name="twitter:card" content="summary_large_image">'
            f'{FONTS}<link rel="stylesheet" href="/assets/site.css?v={hashlib.md5(CSS.encode()).hexdigest()[:8]}">{lds}{ga}</head><body>'
            '<a class="skip" href="#main">Skip to content</a>')


NAV = [('Moving', '/moving-to-missouri/'), ('Visiting', '/visit-missouri/'), ('Lakes', '/lakes/'), ('Regions', '/regions/'),
       ('Counties', '/counties/'), ('Cities &amp; towns', '/cities/')] + ([('Blog', '/blog/')] if ARTS else [])
ARCH = ('<svg viewBox="0 0 32 28" aria-hidden="true"><path d="M3 27C3 9 9 2 16 2s13 7 13 25" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>'
        '<path d="M8.5 27C8.5 13 12 7.5 16 7.5S23.5 13 23.5 27" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" opacity=".55"/></svg>')


def header(active=''):
    links = ''.join(f'<li><a href="{u}"{" aria-current=\"page\"" if u == active else ""}>{t}</a></li>' for t, u in NAV)
    return (f'<header class="hd"><div class="wrap hd-in"><a class="logo" href="/">{ARCH}'
            f'<span>Missouri Information</span></a><nav aria-label="Main"><ul>{links}</ul></nav></div></header>' + ticker(_PAGE['path']))


def footer(note=''):
    return (f'<footer class="ft"><div class="wrap"><nav aria-label="Footer"><a href="/missouri/">Missouri facts</a><a href="/regions/">Regions</a>'
            f'<a href="/counties/">Counties</a><a href="/cities/">Cities &amp; towns</a><a href="/missouri-zip-codes/">ZIP codes</a>'
            f'<a href="/missouri-area-codes/">Area codes</a>' + ('<a href="/blog/">Blog</a>' if ARTS else '') + '<a href="/about/">About</a><a href="/contact/">Contact</a>'
            f'<a href="/privacy/">Privacy</a><a href="/advertise/">Advertise</a></nav>'
            f'<p>&copy; {YEAR} Missouri Information. An independent guide, not affiliated with the State of Missouri.{note}</p></div></footer>'
            + WX_JS + '</body></html>')


def hero(h1, sub='', pills='', seed='', crumbs=None):
    cr = ''
    if crumbs:
        cr = '<nav class="crumbs" aria-label="Breadcrumb">' + ' <span aria-hidden="true">/</span> '.join(
            f'<a href="{u}">{e(t)}</a>' if u else f'<span aria-current="page">{e(t)}</span>' for t, u in crumbs) + '</nav>'
    return (f'<div class="hero"><div class="wrap">{cr}<h1>{h1}</h1>' + (f'<p class="sub">{sub}</p>' if sub else '')
            + (f'<div class="pills">{pills}</div>' if pills else '') + f'</div>{hills(seed or h1)}</div>')


def crumbs_ld(items):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i, 'name': t, 'item': BASE_URL + u} for i, (t, u) in enumerate(items, 1)]}


def faq_block(fq, title):
    det = ''.join(f'<details><summary>{e(q)}</summary><p>{h or e(a)}</p></details>' for q, a, h in fq)
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a, _ in fq]}
    return f'<h2 id="faq">{title}</h2><div class="faq">{det}</div>', ld


GALLERY_CURATED = json.load(open(os.path.join(HERE, 'data', 'gallery_curated.json'), encoding='utf-8'))


def photo_credit(a):
    """Photographer's name without the wiki boilerplate Commons wraps around it."""
    a = (a or '').strip()
    m = re.match(r'No machine-readable author provided\.\s*(.+?) assumed\b', a) or re.match(r'https?://\S*?title=User:([^&]+)', a)
    if m: return m.group(1).replace('_', ' ')
    m = re.match(r'https?://www\.flickr\.com/photos/([^/]+)/?$', a)
    if m: return f'{m.group(1)} on Flickr'
    if re.match(r'(Anonymous)?Unknown (author|artist)', a): return 'Unknown ' + ('artist' if 'artist' in a else 'author')
    a = re.sub(r'\s*\((talk|Uploads|talk \| contribs)\)', '', a)
    a = re.sub(r'^(w:en:|User:)', '', a)
    a = re.sub(r'^own work\b\s*(\([^)]*\))?\s*[,:]?\s*', '', a, flags=re.I)
    return a.strip(' ,;') or 'Wikimedia Commons'


def gallery(item, name):
    curated = GALLERY_CURATED.get(slug(name))
    if curated is not None:       # hand-picked, license-checked photos for the biggest places
        photos = curated
    else:
        photos = [p for p in item.get('photos') or [] if p.get('src')]
        skip = ('map', 'locator', 'seal', 'flag', 'logo', 'sign', 'diagram', 'chart', 'grave', 'cemetery')
        photos = [p for p in photos if not any(s in (p['file'] + ' ' + p.get('caption', '')).lower() for s in skip)]
        photos = [p for p in photos if p.get('w', 0) >= p.get('h', 0)]   # landscape only
        photos = photo_filter.pick(photos, name, lambda p: (p.get('file', ''), p.get('caption', '')), limit=6)
    if not photos: return ''
    figs = []
    for p in photos:
        cap = re.split(r'\s+Keywords:', photo_filter.tidy(p.get('caption') or p['file']))[0]
        if len(cap) > 110: cap = cap[:108].rsplit(' ', 1)[0].rstrip(',;:') + '...'
        if re.match(r'^[\w-]*\d{5,}', cap): cap = f'{name}, Missouri'
        credit = e(photo_credit(p.get('artist'))) + (f', {e(p["license"])}' if p.get('license') else '')
        figs.append(f'<figure><img src="{e(p["src"])}" alt="{e(cap if name.lower() in cap.lower() else cap + " in " + name + ", Missouri")}" '
                    f'loading="lazy" width="960" height="640"><figcaption>{e(cap)}<small>Photo: {credit}, {a_ext(p["page"], "source")}</small></figcaption></figure>')
    return f'<h2 id="photos">{e(name)} in pictures</h2><div class="gallery">{"".join(figs)}</div>'


# ================================================================ weather (Open-Meteo, no key)
WX_JS = ("<script>(function(){var c={0:'Clear',1:'Mostly clear',2:'Partly cloudy',3:'Overcast',45:'Fog',48:'Freezing fog',51:'Light drizzle',53:'Drizzle',55:'Heavy drizzle',"
         "61:'Light rain',63:'Rain',65:'Heavy rain',71:'Light snow',73:'Snow',75:'Heavy snow',77:'Snow grains',80:'Showers',81:'Heavy showers',82:'Violent showers',"
         "85:'Snow showers',86:'Heavy snow showers',95:'Thunderstorm',96:'Thunderstorm, hail',99:'Thunderstorm, hail'};"
         "document.querySelectorAll('[data-wx]').forEach(function(el){var p=el.dataset.wx.split(',');"
         "fetch('https://api.open-meteo.com/v1/forecast?latitude='+p[0]+'&longitude='+p[1]+'&current=temperature_2m,weather_code,wind_speed_10m,relative_humidity_2m"
         "&daily=temperature_2m_max,temperature_2m_min,weather_code&temperature_unit=fahrenheit&wind_speed_unit=mph&timezone='+encodeURIComponent(p[2])+'&forecast_days=7')"
         ".then(function(r){return r.json()}).then(function(d){var k=d.current,y=d.daily,days=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];"
         "var h='<p class=\"wx-now\"><b>'+Math.round(k.temperature_2m)+'&deg;F</b> '+(c[k.weather_code]||'')+'<span>Wind '+Math.round(k.wind_speed_10m)+' mph, humidity '+Math.round(k.relative_humidity_2m)+'%</span></p><ol class=\"wx-days\">';"
         "for(var i=1;i<7;i++){var t=new Date(y.time[i]+'T12:00:00');h+='<li><b>'+days[t.getDay()]+'</b><span>'+Math.round(y.temperature_2m_max[i])+'&deg; / '+Math.round(y.temperature_2m_min[i])+'&deg;</span><small>'+(c[y.weather_code[i]]||'')+'</small></li>'}"
         "el.innerHTML=h+'</ol><p class=\"src\">Forecast from <a href=\"https://open-meteo.com/\" target=\"_blank\" rel=\"noopener\">Open-Meteo</a>, loaded when you open this page.</p>'})"
         ".catch(function(){el.innerHTML='<p>Forecast unavailable right now. Try <a href=\"https://forecast.weather.gov/\">weather.gov</a>.</p>'})})})();</script>")


def weather(name, lat, lon, tz):
    return (f'<h2 id="weather">Weather in {e(name)}</h2><div class="wx" data-wx="{lat:.4f},{lon:.4f},{tz}">'
            f'<p>Loading the 7-day forecast&hellip;</p></div>')


# ================================================================ place data helpers
TZ_NAME = {'America/Chicago': 'Central Time'}


def plink(p, text=None): return f'<a href="/cities/{p["slug"]}/">{e(text or p["name"])}</a>'


def zips_for(p):
    z = ZIPS.get(p['geoid'], {})
    return sorted(set(z.get('zips', [])) | set(ZIP_EXTRA.get(p['geoid'], []))), ['America/Chicago']


def zip_table(p):
    """Every ZIP code of a place with a long list, grouped by the county that holds most of each one."""
    zl, _ = zips_for(p)
    if len(zl) <= ZIP_ROW_MAX: return ''
    nm, by, notes = p['name'], {}, []
    for z in zl:
        land = ZIP_COUNTIES[z]; tot = sum(land.values()); main = max(land, key=land.get)
        by.setdefault(main, []).append(z)
        rest = [c for c in land if c != main and land[c] / tot >= .05]
        if rest: notes.append(f'{z} also reaches into {join_and([("the " if c == INDEPENDENT else "") + county_label(c) for c in rest])}.')
    rows = ''.join(f'<tr><th scope="row">{county_link(c)}</th><td class="r">{len(v)}</td><td>{", ".join(v)}</td></tr>'
                   for c, v in sorted(by.items(), key=lambda t: (t[0] != p['county'], -len(t[1]))))
    tail = {'Kansas City': 'Kansas City, Kansas, is a separate city across the state line, and its ZIP codes begin with 661.',
            'St. Louis': 'Many addresses in St. Louis County also say St. Louis, even though they are outside the city.'}.get(nm, '')
    return (f'<h2 id="zip-codes">{e(nm)}, Missouri ZIP codes by county</h2>'
            f'<div class="prose"><p>{len(zl)} ZIP codes cover all or part of {e(nm)}. Each one is listed under the county that holds most of its land.</p></div>'
            f'<div class="tbl-wrap"><table class="tbl ziptbl"><thead><tr><th>County</th><th class="r">Count</th><th>ZIP codes</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<div class="prose"><p>{" ".join(notes + [tail])}</p><p class="src">Based on the Census Bureau&rsquo;s 2020 ZIP code areas. ZIP codes that only touch the edge of the city, or that serve only P.O. boxes or a single organization, may not be listed. '
            f'Confirm an address with <a href="https://tools.usps.com/zip-code-lookup.htm"{EXT}>USPS</a>. See also <a href="/missouri-zip-codes/">every Missouri ZIP code by town</a>.</p></div>')


def area_codes(county): return AREA_CODE_COUNTY.get(county, DEFAULT_AREA)


# Town-level area codes from the primary city of each telephone prefix (build/sources/exchange_area_codes.json).
_AC_FAMILY = {'314': ['314', '557'], '636': ['636'], '816': ['816', '975'], '660': ['660'], '573': ['573', '235'], '417': ['417']}


def _ac_norm(n):
    n = n.lower().replace('st. ', 'saint ').replace('ste. ', 'sainte ').replace("'", '').replace('.', '').replace('-', ' ')
    return ' '.join(n.split())


_AC_TOWN = {}
for _k, _v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources', 'exchange_area_codes.json'))).items():
    if not _k.startswith('_'):
        for _c in _v.split(','): _AC_TOWN.setdefault(_ac_norm(_c), set()).add(_k)


def place_area_codes(p):
    s = _AC_TOWN.get(_ac_norm(p['name']))
    if s and len(s) == 1: return _AC_FAMILY[next(iter(s))]
    return area_codes(p['county'])


def area_text(codes):
    return ' and '.join(codes) if len(codes) <= 2 else ', '.join(codes[:-1]) + ' and ' + codes[-1]


def electric(p):
    m = MUNICIPAL_ELECTRIC.get(p['name']) if p['type'] == 'city' else None
    if m == 'muni':
        return [(f'City of {p["name"]} municipal electric utility', p.get('website') or None)]
    if m: return [m]
    opts = ELECTRIC_COUNTY.get(p['county'], DEFAULT_ELECTRIC)
    if len(opts) > 1 and p['land_sqmi'] > 0 and p['pop2020'] / p['land_sqmi'] >= 800:   # built-up suburbs: the cooperative serves the rural fringe only
        opts = [o for o in opts if o[0] != 'a rural electric cooperative'] or opts[:1]   # keep every investor-owned utility the county has; only the address tells which
    return opts


def gas(county):
    g = GAS_COUNTY.get(county)
    if g: return ' or '.join(a_ext(u, e(t)) for t, u in g) + ' where lines reach, otherwise propane'
    return 'a local gas company where lines reach (Spire, Ameren Missouri, Liberty and others serve parts of the state), otherwise propane'


# Places the 2020 Census Gazetteer lists with an inactive government (FUNCSTAT I).
INACTIVE_GOV = {'2902152', '2903034', '2924760', '2928000', '2939638', '2940142', '2940448', '2957926', '2972376'}


def place_kind(p):
    if p['name'] == 'St. Louis' and p['county'] == INDEPENDENT: return 'independent city'
    if p['geoid'] in INACTIVE_GOV: return f'incorporated {p.get("kind", "city")} whose government the Census Bureau lists as inactive'
    return f'incorporated {p.get("kind", "city")}' if p['type'] == 'city' else 'unincorporated community (census-designated place)'


REGULAR = [s for s in SCHOOLS if s.get('school_type') == 1 and not s.get('virtual') and s.get('latitude') and 'YOUTH SERVICE' not in s['lea_name']]


def nearby_high_schools(p, k=4):
    hs = [s for s in REGULAR if s['school_level'] == 3 and (s.get('enrollment') or 0) > 0]   # small rural high schools count too (Bosworth has 14 students)
    ranked = sorted(((miles(p, {'lat': s['latitude'], 'lon': s['longitude']}), s) for s in hs), key=lambda t: t[0])
    return [(d, s) for d, s in ranked[:k] if d < 30]


def title_case_school(s):
    s = s.title()
    for a, b in ((' Hs', ' High School'), ("'S", "'s"), (' Jr/Sr', ' Jr./Sr.'), (' Of ', ' of '), (' Sr High', ' Senior High'), (' Sr. High', ' Senior High')): s = s.replace(a, b)
    return re.sub(r'\b([IVXL]{1,6})\b', lambda m: m.group(1).upper(), re.sub(r'\b([ivxl]+)\b', lambda m: m.group(1).upper(), s, flags=re.I))


# NCES abbreviations that title case can't fix.
DISTRICT_FULL = {'SPECL. SCH. DST. ST. LOUIS CO.': 'Special School District of St. Louis County',
                 'PEMISCOT CO. SPEC. SCH. DIST.': 'Pemiscot County Special School District'}


def district_name(s):
    if s.upper() in DISTRICT_FULL: return DISTRICT_FULL[s.upper()]
    t = re.sub(r'\b(R|C|Rr)-([IVXLC]+|\d+)\b', lambda m: m.group(1).upper() + '-' + m.group(2).upper(), s.title(), flags=re.I)
    t = re.sub(r'\b([IVXL]{2,6})\b', lambda m: m.group(1).upper(), t, flags=re.I)
    t = t.replace("'S", "'s").replace(' Of ', ' of ')
    return t if re.search(r'school|district|academy|charter|schools', t, re.I) else t + ' School District'


def districts_near(p):
    """School districts with schools inside or close to the place, most schools first."""
    rad = max(1.2, math.sqrt(max(p['land_sqmi'], 0.1) / math.pi) * 1.1)
    pub = [s for s in REGULAR if not s.get('charter')]
    near = [s for s in pub if miles(p, {'lat': s['latitude'], 'lon': s['longitude']}) <= rad]
    if not near:
        near = sorted(pub, key=lambda s: miles(p, {'lat': s['latitude'], 'lon': s['longitude']}))[:1]
    cnt = {}
    for s in near: cnt.setdefault(s['lea_id'], [0, s['lea_name']])[0] += 1
    return [(nm, lid) for lid, (c, nm) in sorted(cnt.items(), key=lambda t: -t[1][0])]


def district_link(nm, lid): return a_ext(L['nces_district'] + lid, e(district_name(nm)))


def county_districts(k):
    cnt = {}
    for s in REGULAR:
        if s.get('county_code') == k['geoid'] and not s.get('charter'):
            cnt.setdefault(s['lea_id'], [0, s['lea_name']])[0] += 1
    return [(nm, lid) for lid, (c, nm) in sorted(cnt.items(), key=lambda t: (-t[1][0], t[1][1]))]


def county_label(c): return 'City of St. Louis' if c == INDEPENDENT else f'{c} County'


def county_link(c): return f'<a href="/counties/{slug(c)}/">{e(county_label(c))}</a>'


def region_link(r): return f'<a href="/regions/{REGIONS[r]["slug"]}/">{e(r)}</a>'


def join_and(xs): return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]


# ================================================================ city / town pages
RANKED = sorted(PLACES, key=lambda x: -x['pop2020'])
RANK = {p['geoid']: i for i, p in enumerate(RANKED, 1)}
BY_NAME = {}
for _p in RANKED: BY_NAME.setdefault(_p['name'], _p)


def place_title(p, nz):
    nm = p['display']
    z = 'ZIP Code' if nz == 1 else 'ZIP Codes'
    opts = (f'{nm}, Missouri: Population, {z}, Schools & Weather', f'{nm}, Missouri: Population, {z} & Weather',
            f'{nm}, MO: Population, {z} & Weather', f'{nm}, MO: Population & {z}', f'{nm}, Missouri Guide', f'{nm}, MO')
    if nz == 0: opts = (f'{nm}, Missouri: Population, Schools & Weather', f'{nm}, MO: Population, Schools & Weather', f'{nm}, Missouri Guide', f'{nm}, MO')
    for t in opts:
        if len(t) <= 60: return t
    return opts[-1]


def place_faq(p, near):
    nm, cty = p['name'], p['county']; reg = REGION_OF[cty]; fq = []
    pop = n(p['pop2020'])
    a = f"{nm} had {pop} residents at the 2020 U.S. Census"
    if p.get('pop2010') and p['type'] == 'city': a += f" ({'up' if p['pop2020'] >= p['pop2010'] else 'down'} from {n(p['pop2010'])} in 2010)"
    a += '.'
    if p.get('est2025'): a += f" The Census Bureau estimated {n(p['est2025'])} residents in mid-2025."
    fq.append((f'What is the population of {nm}, Missouri?', a, None))
    rk = RANK[p['geoid']]
    a = f"{nm} covers about {p['land_sqmi']:,.1f} square miles of land"
    if p['land_sqmi'] > 0 and p['pop2020']: a += f", about {p['pop2020'] / p['land_sqmi']:,.0f} people per square mile"
    a += '. ' + ('It is the largest place in Missouri by population.' if rk == 1 else
                 f"By 2020 population it ranks {ordinal(rk)} of the {len(PLACES):,} cities, towns, villages and census-designated places in Missouri.")
    fq.append((f'How big is {nm}, Missouri?', a, None))
    if cty == INDEPENDENT:
        a = "St. Louis is an independent city: since 1876 it has been separate from St. Louis County and serves as its own county-equivalent."
    else:
        others = [c for c in p.get('counties', []) if c != cty]
        a = f"{nm} is in {county_label(cty)}" + (f", with parts in {join_and([county_label(c) for c in others])}" if others else '') + f", in the {reg} region."
        if p['type'] == 'cdp':
            a += f" It is unincorporated, so {county_label(cty)} provides local government services."
        seat = COUNTY[cty]['seat']
        if SECOND_SEAT.get(cty) and nm in (seat, SECOND_SEAT[cty]): a += f" {nm} is one of its two county seats, with {SECOND_SEAT[cty] if nm == seat else seat}."
        elif SECOND_SEAT.get(cty): a += f" Its county seats are {seat_words(COUNTY[cty])}."
        elif seat and seat != nm: a += f" The county seat is {seat}."
        elif seat == nm: a += f" {nm} is the county seat."
    fq.append((f'What county is {nm}, Missouri in?', a, None))
    zl, tzs = zips_for(p)
    if zl:
        a = (f"The ZIP code covering {nm} is {zl[0]}." if len(zl) == 1 else
             (f"ZIP codes that cover part of {nm} include {', '.join(zl[:12])} and {len(zl) - 12} more." if len(zl) > 12 else f"ZIP codes that cover part of {nm} are {join_and(zl)}."))
        a += ' Mailing addresses do not always match town boundaries, so confirm a specific address with USPS.'
        h = e(a).replace(f'and {len(zl) - 12} more', f'<a href="#zip-codes">and {len(zl) - 12} more</a>') if len(zl) > ZIP_ROW_MAX else None
        fq.append((f'What is the ZIP code for {nm}, Missouri?', a, h))
    ac = place_area_codes(p)
    a = (f"{nm} is in the {area_text(ac)} area code{'s' if len(ac) > 1 else ''}."
         + (' Where two area codes overlay the same area, local calls need all ten digits.' if len(ac) > 1 else '')
         + ' Area code lines follow old telephone exchanges, so numbers near a boundary can differ.')
    fq.append((f'What area code does {nm} use?', a, None))
    hubs = [BY_NAME[h] for h in ('Kansas City', 'St. Louis', 'Springfield') if h in BY_NAME and h != nm]
    if hubs:
        h = min(hubs, key=lambda x: miles(p, x)); d = miles(p, h)
        if d > 3:
            fq.append((f'How far is {nm} from {h["name"]}?', f"{nm} is about {d:.0f} miles from {h['name']} in a straight line. Driving distance is longer and depends on the route.", None))
    if near:
        d, o = near[0]
        fq.append((f'What towns are near {nm}?', f"The closest is {o['name']}, about {d:.0f} miles away. Others nearby include {join_and([x['name'] for _, x in near[1:4]])}.", None))
    dist = districts_near(p)
    if dist:
        if len(dist) == 1:
            a = f"Public schools in and around {nm} are run by the {district_name(dist[0][0])}."
            h = f"Public schools in and around {e(nm)} are run by the {district_link(*dist[0])}."
        else:
            names = [district_name(x[0]) for x in dist[:4]]
            a = f"Several districts have schools in or near {nm}, including the {join_and(names)}."
            h = f"Several districts have schools in or near {e(nm)}, including the {join_and([district_link(*x) for x in dist[:4]])}."
        tail = ' Missouri has more than 500 school districts, and their lines do not always follow city limits, so check the district for a specific address.'
        fq.append((f'What school district serves {nm}?', a + tail, h + tail))
    a = ("Missouri taxes income at graduated rates with a top rate of 4.7%. The state sales tax is 4.225%, and city, county and special-district "
         "taxes are added on top. Counties also tax vehicles and other personal property every year. Housing is the biggest cost difference between towns.")
    fq.append((f'What is the cost of living in {nm}, Missouri?', a + ' See our moving guide for more on taxes and costs.',
               e(a) + ' See our <a href="/moving-to-missouri/#costs">Missouri moving guide</a> for more on taxes and costs.'))
    fq.append((f'How soon do I need a Missouri license and plates after moving to {nm}?',
               "Missouri asks new residents to apply for a Missouri driver license as soon as they establish residency, and to title their vehicles within 30 days.", None))
    return fq


def place_page(p):
    nm, cty = p['name'], p['county']; reg = REGION_OF[cty]; x = CUSTOM.get(nm, {}) if BY_NAME.get(nm) is p else {}
    path = f'/cities/{p["slug"]}/'
    zl, tzs = zips_for(p)
    near = sorted(((miles(p, o), o) for o in PLACES if o is not p), key=lambda t: t[0])[:8]
    pop = n(p['pop2020'])
    multi = [c for c in p.get('counties', []) if c != cty]
    rows = [('County', 'Independent city (county-equivalent)' if cty == INDEPENDENT else county_link(cty) + (' (also ' + ', '.join(county_link(c) for c in multi) + ')' if multi else '')),
            ('Region', region_link(reg)), ('Type', e(place_kind(p))[:1].upper() + e(place_kind(p))[1:]), ('Population (2020 Census)', pop)]
    if p.get('est2025'): rows.append(('Population estimate (2025)', n(p['est2025'])))
    if p.get('pop2010') and p['type'] == 'city': rows.append(('Population (2010 Census)', f"{n(p['pop2010'])} ({e(p['change'])} by 2020)"))
    rows.append(('Land area', f"{p['land_sqmi']:,.1f} sq mi"))
    if p['land_sqmi'] > 0: rows.append(('Density', f"{p['pop2020'] / p['land_sqmi']:,.0f} people per sq mi"))
    if p.get('elev_ft'): rows.append(('Elevation', f"{n(p['elev_ft'])} ft"))
    # Wikidata 'inception' mixes founding and incorporation dates, so no year is shown here.
    if zl: rows.append(('ZIP code' if len(zl) == 1 else 'ZIP codes', ', '.join(zl[:ZIP_ROW_MAX]) + (f' <a href="#zip-codes">and {len(zl) - ZIP_ROW_MAX} more</a>' if len(zl) > ZIP_ROW_MAX else '')))
    ac = place_area_codes(p)
    rows.append(('Area code' if len(ac) == 1 else 'Area codes', area_text(ac) + ' (<a href="/missouri-area-codes/">Missouri area codes</a>)'))
    rows.append(('Time zone', 'Central Time'))
    if p.get('website'): rows.append(('Official website', a_ext(p['website'], e(host(p['website'])))))
    if TRANSIT.get(cty) and (p['pop2020'] >= 2000): rows.append(('Public transit', a_ext(TRANSIT[cty][1], e(TRANSIT[cty][0]))))
    facts = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows)

    if cty == INDEPENDENT:
        lead = (f'St. Louis is an independent city on the Mississippi River in the {region_link(reg)} region, separate from St. Louis County, '
                f'with {pop} residents at the 2020 Census.')
    else:
        lead = (f'{e(nm)} is an {e(place_kind(p))} in {county_link(cty)}, in the {region_link(reg)} region of Missouri, '
                f'with {pop} residents at the 2020 Census.')
    if p['type'] == 'cdp':
        lead += f' Because it is not incorporated, {e(county_label(cty))} runs local services such as roads, policing and planning.'
    bg = PLACE_ABOUT.get(p['slug']) or (PLACE_ABOUT.get(nm) if BY_NAME.get(nm) is p else None)
    about = f'<p>{lead}</p>' + (f'<p>{bg}</p>' if bg else '') + f'<p>{place_story(p, cty)}</p>'

    el = electric(p)
    _els = [a_ext(u, e(t)) if u else e(t) for t, u in el]
    el_html = _els[0] if len(_els) == 1 else ', '.join(_els[:-1]) + ' or ' + _els[-1]
    dist = districts_near(p)
    hs = nearby_high_schools(p)
    hs_html = ''.join(f'<li>{a_ext("https://nces.ed.gov/ccd/schoolsearch/school_detail.asp?ID=" + s["ncessch"], e(title_case_school(s["school_name"])))}'
                      f' <span class="m">{d:.1f} mi{", charter" if s.get("charter") == 1 else ""}</span></li>' for d, s in hs)
    attractions = ''
    if x.get('attractions'):
        attractions = (f'<h2 id="things-to-do">Things to do in {e(nm)}</h2><ul class="list">' + ''.join(
            f'<li>{a_ext(u, e(t)) if u else "<strong>" + e(t) + "</strong>"}<span>{e(dsc)}</span></li>' for t, u, dsc in x['attractions']) + '</ul>')
    employers = x.get('employers')
    emis = cty in ('St. Louis City', 'St. Louis', 'St. Charles', 'Jefferson')
    moving = (f'<h2 id="moving">Moving to {e(nm)}</h2><div class="ledger">'
              f'<section><h3>Utilities</h3><ul><li>Electricity: {el_html} (confirm by address)</li><li>Natural gas: {gas(cty)}</li>'
              f'<li>Water, sewer and trash: {"the City of " + e(nm) + " or a local water district" if p["type"] == "city" else "a public water supply district or private provider"}</li>'
              f'<li>Internet: compare providers on the {a_ext(L["fcc"], "FCC broadband map")}</li></ul></section>'
              f'<section><h3>Schools</h3><ul>'
              + (f'<li>District{"s" if len(dist) > 1 else ""}: {", ".join(district_link(*d_) for d_ in dist[:3])}</li>' if dist else '')
              + (f'<li>Nearest public high schools:<ul class="sub">{hs_html}</ul></li>' if hs_html else '')
              + f'<li>{a_ext(L["nces"], "Look up the schools for an address (NCES)")}</li></ul></section>'
              f'<section><h3>Car and license</h3><ul><li>Apply for a Missouri driver license once you live here, and title vehicles within <strong>30 days</strong></li>'
              f'<li>{a_ext(L["dor_new"], "Department of Revenue new resident checklist")}</li>'
              + ('<li>Emissions inspection required in this county (St. Louis area)</li>' if emis else '')
              + '<li>Older vehicles may need a safety inspection; check current rules</li><li>Bring a personal property tax receipt or statement of non-assessment</li></ul></section>'
              f'<section><h3>Jobs</h3><ul>' + (f'<li>Major employers: {e(employers)}</li>' if employers else '')
              + f'<li>{a_ext(L["jobs"], "MoJobs")} (state job center)</li></ul></section>'
              f'<section><h3>Voting</h3><ul><li>{a_ext(L["register"], "Register to vote online")}</li>'
              + (f'<li>{a_ext(COUNTY[cty]["website"], e(county_label(cty)) + " website")} (county offices and elections)</li>' if COUNTY[cty].get('website') else '')
              + f'</ul></section>'
              f'<section><h3>Help and health care</h3><ul><li>{a_ext(L["mydss"], "myDSS")} for SNAP and MO HealthNet</li>'
              f'<li>{a_ext(L["healthcare"], "HealthCare.gov")} for health insurance</li><li>{a_ext(L["mo211"], "Missouri 211")}, or dial 211</li></ul></section></div>')
    near_html = ''.join(f'<li>{plink(o)}<span>{d:.0f} mi, pop. {n(o["pop2020"])}</span></li>' for d, o in near[:6])
    fq = place_faq(p, near)
    fq = fq + local_guide.faq(p['slug'])
    faq_html, faq_ld = faq_block(fq, f'{e(nm)}, Missouri: common questions')
    local = []
    if p.get('website'): local.append(a_ext(p['website'], f'{(p.get("kind") or "city").capitalize() if p["type"] == "city" else "Community"} of {e(nm)} official website'))
    if COUNTY[cty].get('website') and cty != INDEPENDENT: local.append(a_ext(COUNTY[cty]['website'], f'{e(county_label(cty))} official website'))
    if p.get('wiki_url'): local.append(a_ext(p['wiki_url'], f'{e(nm)} on Wikipedia'))
    links = '<ul class="links">' + ''.join(f'<li>{x_}</li>' for x_ in local + [a_ext(u, t) for t, u in STATE_LINKS]) + '</ul>'

    tagline = x.get('tagline') or f'{place_kind(p)[:1].upper()}{place_kind(p)[1:]} in {county_label(cty)}'
    pills = (f'<span>Pop. {pop}</span><span>{e(county_label(cty))}</span>' +
             ('<span>State capital</span>' if nm == 'Jefferson City' else '<span>County seat</span>' if (COUNTY[cty]['seat'] == nm or SECOND_SEAT.get(cty) == nm) and cty != INDEPENDENT else ''))
    nz = len(zl)
    title = place_title(p, nz)
    desc = fit_desc(f'{p["display"]}, Missouri: {pop} residents (2020 Census), {county_label(cty)}.',
                    f'ZIP code{"s" if nz != 1 else ""}, schools, weather,' if nz else 'Schools, weather,',
                    'things to do,' if x.get('attractions') else '', 'nearby towns and moving tips.', f'Updated guide to {nm}, MO.')
    crumbs = [('Home', '/'), ('Cities & towns', '/cities/'), (county_label(cty), f'/counties/{slug(cty)}/'), (nm, path)]
    ld_city = {'@context': 'https://schema.org', '@type': 'City' if p['type'] == 'city' else 'Place', 'name': f'{nm}, Missouri', 'url': BASE_URL + path,
               'geo': {'@type': 'GeoCoordinates', 'latitude': p['lat'], 'longitude': p['lon']},
               'containedInPlace': {'@type': 'AdministrativeArea', 'name': f'{county_label(cty)}, Missouri'}}
    same = [u for u in (p.get('wiki_url'), p.get('website')) if u]
    if same: ld_city['sameAs'] = same
    gal = gallery(p, nm)
    ztab = zip_table(p)
    toc = [('About', 'about'), ('Quick facts', 'facts')] + ([('ZIP codes', 'zip-codes')] if ztab else []) + [('Weather', 'weather')] + ([('Photos', 'photos')] if gal else []) \
        + local_guide.toc(p['slug'], nm) \
        + ([('Things to do', 'things-to-do')] if attractions else []) + [('Moving', 'moving'), ('Nearby', 'nearby'), ('FAQ', 'faq')]
    return (head(title, desc, path, 'article', p.get('image'), (ld_city, crumbs_ld(crumbs), faq_ld), noindex=is_small_place(p))
            + header('/cities/') + hero(f'{e(p["display"])}, Missouri', e(tagline), pills, nm + p['geoid'], crumbs)
            + '<main id="main" class="wrap page">' + toc_html(toc)
            + f'<div class="body"><h2 id="about">About {e(nm)}</h2><div class="prose">{about}</div>'
            + f'<h2 id="facts">Quick facts</h2><div class="facts"><table>{facts}</table>{locator_map(p["lat"], p["lon"], nm, cty)}</div>'
            + ztab + weather(nm, p['lat'], p['lon'], tzs[0]) + gal + local_guide.render(p['slug'], e(nm), h2_class='lg') + attractions + moving
            + (f'<h2 id="guides">{e(nm)} in our guides</h2>' + blog.cards(CITY_POSTS[p['slug']][:4], e) if CITY_POSTS.get(p['slug']) else '')
            + lakes.town_block(p['slug'], e)
            + f'<h2 id="nearby">Towns near {e(nm)}</h2><ul class="near">{near_html}</ul>'
            + faq_html + f'<h2 id="links">Official links</h2>{links}</div></main>'
            + footer(' Population: U.S. Census Bureau. Schools: NCES Common Core of Data.'))


def toc_html(items):
    return '<nav class="toc" aria-label="On this page"><p>On this page</p><ol>' + ''.join(f'<li><a href="#{a}">{t}</a></li>' for t, a in items) + '</ol></nav>'


# ================================================================ county pages
def county_page(k):
    nm = k['name']; lab = county_label(nm); reg = REGION_OF[nm]
    path = f'/counties/{slug(nm)}/'
    own = [p for p in PLACES if p['county'] == nm]
    part = [p for p in PLACES if p['county'] != nm and nm in p['counties']]   # places that reach in from a neighbor

    def here(p):   # residents of place p who live in this county (2020), or None if the split isn't known
        if len(p['counties']) == 1: return p['pop2020']
        return (p.get('county_pop') or {}).get(nm)
    members = sorted(own + part, key=lambda x: -(here(x) if here(x) is not None else (x['pop2020'] if x in own else 0)))
    split_known = all(here(p) is not None for p in members)
    in_places = sum(here(p) or 0 for p in members)
    dists = county_districts(k)
    seat_p = BY_NAME.get(k['seat']) if k['seat'] else None
    rows = [('Region', region_link(reg)),
            ('County seat' + ('s' if SECOND_SEAT.get(nm) else ''), 'Independent city' if nm == INDEPENDENT else ((plink(seat_p) if seat_p and seat_p['county'] == nm else e(k['seat'])) + (' and ' + plink(BY_NAME[SECOND_SEAT[nm]]) if SECOND_SEAT.get(nm) else '')) or 'n/a'),
            ('Organized', e(k['est']) or 'n/a'), ('Population (2020 Census)', n(k['pop2020']))]
    if k.get('est2025'): rows.append(('Population estimate (2025)', n(k['est2025'])))
    ac = list(area_codes(nm))
    for _p in own:
        ac += [c for c in place_area_codes(_p) if c not in ac]
    rows += [('Share of Missouri', f"{k['pop2020'] / STATE_POP2020 * 100:.1f}%"), ('Land area', f"{n(k['land_sqmi'])} sq mi"),
             ('Density', f"{k['pop2020'] / k['land_sqmi']:,.{0 if k['pop2020'] / k['land_sqmi'] >= 100 else 1}f} people per sq mi"),
             ('Cities and towns', f'{len(members)} ({sum(p["type"] == "city" for p in members)} incorporated'
              + (f', {len(part)} of them partly in the county)' if part else ')')),
             ('School districts', f'{len(dists)} with schools in the county' if dists else 'n/a'),
             ('Area code' if len(ac) == 1 else 'Area codes', area_text(ac))]
    if k.get('website'): rows.append(('Official website', a_ext(k['website'], e(host(k['website'])))))
    facts = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows)
    def pop_note(p):
        if len(p['counties']) == 1: return f'pop. {n(p["pop2020"])}'
        h = here(p)
        if h == p['pop2020']: return f'pop. {n(h)}'
        if h == 0: return f'pop. {n(p["pop2020"])}, all outside {e(lab)}'
        return (f'pop. {n(h)} in {e(lab)} ({n(p["pop2020"])} in all)' if h is not None
                else f'pop. {n(p["pop2020"])}, ' + ('partly in other counties' if p in own else f'mostly in {e(county_label(p["county"]))}'))
    lst = ''.join(f'<li>{plink(p)}<span>{p.get("kind", "city") if p["type"] == "city" else "community"}, {pop_note(p)}</span></li>' for p in members)
    dl = ''.join(f'<li>{district_link(d, lid)}</li>' for d, lid in dists)
    rank = sorted(COUNTIES, key=lambda c: -c['pop2020']).index(k) + 1
    area_rank = sorted(COUNTIES, key=lambda c: -c['land_sqmi']).index(k) + 1
    total = len(COUNTIES)
    fq = [(f'What is the population of {lab}, Missouri?', f"{lab} had {n(k['pop2020'])} residents at the 2020 Census, {'the most' if rank == 1 else 'the ' + ordinal(rank) + ' most'} of Missouri's {total} counties and county-equivalents."
           + (f" The 2025 estimate is {n(k['est2025'])}." if k.get('est2025') else ''), None),
          (f'What is the county seat of {lab}?', 'The City of St. Louis is an independent city, not part of any county, and governs itself.' if nm == INDEPENDENT
           else (f"{lab} has two county seats, {seat_words(k)}." if SECOND_SEAT.get(nm) else f"The county seat is {k['seat']}.") if k['seat'] else f"See the {lab} website for county offices.", None),
          (f'How big is {lab}?', f"{lab} covers about {n(k['land_sqmi'])} square miles of land, {'the smallest' if area_rank == total else 'the largest' if area_rank == 1 else 'the ' + ordinal(area_rank) + ' largest'} of Missouri's {total} county areas.", None),
          (f'What cities and towns are in {lab}?', (f"{lab} includes {join_and([p['name'] for p in members[:8]] + ([f'{len(members) - 8} other communities'] if len(members) > 8 else []))}.") if members else 'None are listed.', None)]
    if dists:
        fq.append((f'What school districts are in {lab}?', f"{len(dists)} public school district{'s have' if len(dists) > 1 else ' has'} schools in {lab}, including the {join_and([district_name(d) for d, _ in dists[:4]])}. District lines do not follow county lines exactly.", None))
    if members and nm != INDEPENDENT and split_known:
        fq.append((f'How many people in {lab} live in a city or town?', f"About {in_places / k['pop2020'] * 100:.0f}% of residents live inside a city, town, village or census-designated place; the rest live in unincorporated rural areas.", None))
    faq_html, faq_ld = faq_block(fq, f'{e(lab)}: common questions')
    bg = PLACE_ABOUT.get('County:' + nm)
    about = (f'<p>{e(lab)} is in the {region_link(reg)} region of Missouri' + (f', with {e(seat_words(k))} as its county seat{"s" if SECOND_SEAT.get(nm) else ""}' if k['seat'] and nm != INDEPENDENT else '')
             + f'. It had {n(k["pop2020"])} residents at the 2020 Census across {n(k["land_sqmi"])} square miles.</p>' + (f'<p>{bg}</p>' if bg else ''))
    for t in (f'{lab}, Missouri: Towns, Population, Schools & Map', f'{lab}, MO: Towns, Population & Map', f'{lab}, Missouri Guide'):
        if len(t) <= 60: break
    title = t
    desc = fit_desc(f'{lab}, Missouri guide: {n(k["pop2020"])} residents at the 2020 Census' + (f', county seat{"s" if SECOND_SEAT.get(nm) else ""} {seat_words(k)}.' if k['seat'] and nm != INDEPENDENT else '.'),
                    f'All {len(members)} cities and towns, school districts, map, facts and FAQs.' if len(members) > 1 else 'Towns, school districts, map, facts and FAQs.', 'Plan a move or a visit.')
    crumbs = [('Home', '/'), ('Counties', '/counties/'), (lab, path)]
    others = ''.join(f'<li><a href="/counties/{slug(c)}/">{e(county_label(c))}</a></li>' for c in REGIONS[reg]['counties'] if c != nm)
    toc = [('About', 'about'), ('Facts', 'facts'), ('Towns', 'towns')] + ([('Schools', 'schools')] if dists else []) + [('FAQ', 'faq')]
    out = (head(title, desc, path, 'article', k.get('image'), ({'@context': 'https://schema.org', '@type': 'AdministrativeArea', 'name': f'{lab}, Missouri', 'url': BASE_URL + path, 'description': desc,
                 'geo': {'@type': 'GeoCoordinates', 'latitude': k['lat'], 'longitude': k['lon']}, 'containedInPlace': {'@type': 'State', 'name': 'Missouri', 'url': BASE_URL + '/missouri/'}}, crumbs_ld(crumbs), faq_ld))
            + header('/counties/') + hero(f'{e(lab)}, Missouri', f'{e(n(k["pop2020"]))} residents, {e(reg)}', '', nm + ' county', crumbs)
            + '<main id="main" class="wrap page">' + toc_html(toc)
            + f'<div class="body"><h2 id="about">About {e(lab)}</h2><div class="prose">{about}</div>'
            + f'<h2 id="facts">Quick facts</h2><div class="facts"><table>{facts}</table>{locator_map(k["lat"], k["lon"], lab, nm)}</div>'
            + f'<h2 id="towns">Cities and towns in {e(lab)}</h2>' + (f'<ul class="near">{lst}</ul>' if lst else '<p>No incorporated places or census-designated places.</p>')
            + (f'<h2 id="schools">School districts in {e(lab)}</h2><ul class="links">{dl}</ul><p class="src">Districts with at least one regular public school in the county, from NCES. Charter schools are not listed.</p>' if dl else '')
            + faq_html + (f'<h2>Other counties in the {e(reg)} region</h2><ul class="links">{others}</ul>' if others else '') + '</div></main>'
            + footer(' Population and area: U.S. Census Bureau. Schools: NCES.'))
    if nm == INDEPENDENT:   # read "the City of St. Louis" in running text
        for a, b in (('>City of St. Louis is in', '>The City of St. Louis is in'), ('>City of St. Louis had', '>The City of St. Louis had'),
                     ('of City of St. Louis', 'of the City of St. Louis'), ('in City of St. Louis', 'in the City of St. Louis'),
                     ('How big is City', 'How big is the City'), ('>City of St. Louis covers', '>The City of St. Louis covers'),
                     ('>City of St. Louis includes', '>The City of St. Louis includes'), ('"City of St. Louis had', '"The City of St. Louis had'),
                     ('"City of St. Louis covers', '"The City of St. Louis covers'), ('"City of St. Louis includes', '"The City of St. Louis includes')):
            out = out.replace(a, b)
    return out


# ================================================================ index pages
def cities_index():
    letters = sorted({p['name'][0] for p in PLACES})
    groups = ''.join(f'<h2 id="l-{c}">{c}</h2><ul class="near az">' + ''.join(
        f'<li data-n="{e(p["name"].lower())}">{plink(p, p["display"])}<span>{e(county_label(p["county"]))}, pop. {n(p["pop2020"])}</span></li>'
        for p in PLACES if p['name'][0] == c) + '</ul>' for c in letters)
    alpha = ''.join(f'<a href="#l-{c}">{c}</a>' for c in letters)
    top = ''.join(f'<tr><td>{i}</td><td>{plink(p)}</td><td>{e(county_label(p["county"]))}</td><td>{(p.get("kind") or "city").capitalize() if p["type"] == "city" else "CDP"}</td><td class="r">{n(p["pop2020"])}</td></tr>'
                  for i, p in enumerate(RANKED[:25], 1))
    js = ("<script>(function(){var q=document.getElementById('q');q.addEventListener('input',function(){var v=q.value.trim().toLowerCase();"
          "document.querySelectorAll('.az li').forEach(function(li){li.hidden=v&&li.dataset.n.indexOf(v)<0});"
          "document.querySelectorAll('.az').forEach(function(u){var h=u.previousElementSibling;var any=[].some.call(u.children,function(l){return !l.hidden});u.hidden=!any;h.hidden=!any})})})();</script>")
    nc = sum(p['type'] == 'city' for p in PLACES)
    kinds = {k_: sum(1 for p in PLACES if p['type'] == 'city' and p.get('kind') == k_) for k_ in ('city', 'town', 'village')}
    title = f'List of Cities in Missouri: All {len(PLACES):,} Cities & Towns A–Z'
    desc = fit_desc(f'Every Missouri city, town and village: {nc:,} incorporated places and {len(PLACES) - nc} census-designated places, with population, county and a guide to each.', 'Search by name.')
    crumbs = [('Home', '/'), ('Cities & towns', '/cities/')]
    body = (f'<div class="prose"><p>Missouri has {nc:,} incorporated places: {kinds["city"]:,} cities, {kinds["villages" if False else "village"]:,} villages and {kinds["town"]:,} towns. '
            f'The Census Bureau also counts {len(PLACES) - nc} census-designated places (CDPs), unincorporated communities such as Mehlville, Oakville and Spanish Lake in St. Louis County '
            f'that are run by their county. This directory covers all {len(PLACES):,} of them.</p></div>'
            f'<label class="search"><span>Find a city or town</span><input id="q" type="search" autocomplete="off" placeholder="Type a name, e.g. Hermann"></label>'
            f'<nav class="alpha" aria-label="Jump to letter">{alpha}</nav>{groups}'
            f'<h2 id="largest">The 25 largest places in Missouri</h2><div class="tbl-wrap"><table class="tbl"><thead><tr><th>#</th><th>Name</th><th>County</th><th>Type</th><th class="r">Population (2020)</th></tr></thead><tbody>{top}</tbody></table></div>')
    items = [{'@type': 'ListItem', 'position': i, 'name': f'{p["display"]}, Missouri', 'url': f'{BASE_URL}/cities/{p["slug"]}/'} for i, p in enumerate(PLACES, 1)]
    coll = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'List of Cities in Missouri', 'description': desc, 'url': BASE_URL + '/cities/',
            'about': {'@type': 'State', 'name': 'Missouri', 'url': BASE_URL + '/missouri/'}, 'mainEntity': {'@type': 'ItemList', 'name': 'Cities and towns in Missouri', 'numberOfItems': len(items), 'itemListElement': items}}
    return (head(title, desc, '/cities/', ld_objs=(coll, crumbs_ld(crumbs))) + header('/cities/')
            + hero('List of Cities and Towns in Missouri (A–Z)', f'{len(PLACES):,} places, from Kansas City to the smallest Ozark village', '', 'cities index', crumbs)
            + f'<main id="main" class="wrap narrow">{body}</main>' + js + footer(' Population: U.S. Census Bureau, 2020 Census.'))


def counties_index():
    rows = ''.join(f'<tr><td><a href="/counties/{slug(k["name"])}/">{e(county_label(k["name"]))}</a></td><td>{e(seat_words(k)) if k["name"] != INDEPENDENT else "&mdash;"}</td><td>{e(REGION_OF[k["name"]])}</td>'
                   f'<td class="r">{n(k["pop2020"])}</td><td class="r">{n(k["land_sqmi"])}</td></tr>' for k in sorted(COUNTIES, key=lambda c: -c['pop2020']))
    title = "Missouri County Map: All 114 Counties & County Seats"
    desc = fit_desc("Missouri county map with names: all 114 counties and the City of St. Louis, with county seats, population and land area.", 'Free printable PDF maps.')
    crumbs = [('Home', '/'), ('Counties', '/counties/')]
    big = sorted(COUNTIES, key=lambda c: -c['pop2020'])
    small = big[-1]
    body = (f'{county_map_named()}'
            '<p class="dl"><a href="/downloads/missouri-county-map-names.pdf">Printable Missouri county map with names (PDF)</a>'
            '<a href="/downloads/missouri-county-map-county-seats.pdf">Printable Missouri county map with county seats (PDF)</a></p>'
            f'<div class="prose"><p>Missouri is divided into 114 counties plus the City of St. Louis, which split from St. Louis County in 1876 '
            f'and serves as its own county-equivalent. {e(county_label(big[0]["name"]))} is the most populous, with {n(big[0]["pop2020"])} residents at the 2020 Census; '
            f'{e(county_label(small["name"]))}, the least populous, had {n(small["pop2020"])}.</p>'
            f'<p>School districts in Missouri are separate from counties, and the state has more than 500 of them, so each county page lists the districts with schools in that county.</p></div>'
            f'<h2 id="list">List of Missouri counties and county seats</h2>'
            f'<div class="tbl-wrap"><table class="tbl"><thead><tr><th>County</th><th>Seat</th><th>Region</th><th class="r">Population (2020)</th><th class="r">Land (sq mi)</th></tr></thead><tbody>{rows}</tbody></table></div>')
    return (head(title, desc, '/counties/', ld_objs=(crumbs_ld(crumbs),)) + header('/counties/')
            + hero('Missouri County Map: All 114 Counties and St. Louis City', 'County names, seats, population and land area', '', 'counties index', crumbs)
            + f'<main id="main" class="wrap">{body}</main>' + footer(' Population and area: U.S. Census Bureau.'))


def region_page(r):
    v = REGIONS[r]; path = f'/regions/{v["slug"]}/'
    full = r if 'Missouri' in r else f'{r}, Missouri'
    members = sorted([p for p in PLACES if REGION_OF[p['county']] == r], key=lambda x: -x['pop2020'])
    pop = sum(COUNTY[c]['pop2020'] for c in v['counties'])
    land = sum(COUNTY[c]['land_sqmi'] for c in v['counties'])
    ncity = sum(p['type'] == 'city' for p in members)
    lst = ''.join(f'<li>{plink(p)}<span>{e(county_label(p["county"]))}, pop. {n(p["pop2020"])}</span></li>' for p in members)
    cts = ''.join(f'<li><a href="/counties/{slug(c)}/">{e(county_label(c))}</a><span>pop. {n(COUNTY[c]["pop2020"])}</span></li>' for c in v['counties'])
    title = next(t for t in (f'{full}: Cities, Counties & Travel Guide', f'{full}: Region Guide', full) if len(t) <= 60)
    desc = fit_desc(f'{r} region of Missouri: {n(pop)} residents across {len(v["counties"])} counties and {len(members)} cities and towns.',
                    'What living here is like, what to see and a guide to every town.')
    crumbs = [('Home', '/'), ('Regions', '/regions/'), (r, path)]
    cnames = [county_label(c) for c in v['counties']]
    fq = [(f'What counties are in the {r} region?', f"The {r} region covers {join_and(cnames)}.", None),
          (f'What is the population of the {r} region?', f"About {n(pop)} people lived in the region at the 2020 Census, about {pop / STATE_POP2020 * 100:.1f}% of Missouri's population.", None),
          (f'How big is the {r} region?', f"Its counties cover about {n(land)} square miles of land.", None)]
    if members:
        top = members[0]
        fq.append((f'What is the largest city or town in the {r} region?',
                   f"{top['name']} is the largest, with {n(top['pop2020'])} residents at the 2020 Census"
                   + (", though it is an unincorporated community rather than a city." if top['type'] != 'city' else '.'), None))
        fq.append((f'How many cities and towns are in the {r} region?',
                   f"This guide lists {len(members)}: {ncity} incorporated cities, towns and villages and {len(members) - ncity} census-designated places.", None))
    faq_html, faq_ld = faq_block(fq, f'{e(r)}: common questions')
    place_ld = {'@context': 'https://schema.org', '@type': 'Place', 'name': full, 'url': BASE_URL + path, 'description': desc,
                'containedInPlace': {'@type': 'State', 'name': 'Missouri', 'url': BASE_URL + '/missouri/'},
                'containsPlace': [{'@type': 'AdministrativeArea', 'name': f'{c}, Missouri', 'url': f'{BASE_URL}/counties/{slug(c0)}/'} for c, c0 in zip(cnames, v['counties'])]}
    return (head(title, desc, path, ld_objs=(place_ld, crumbs_ld(crumbs), faq_ld)) + header('/regions/')
            + hero(e(full), f'{n(pop)} residents, {len(members)} cities and towns', '', r, crumbs)
            + f'<main id="main" class="wrap"><div class="split">{county_map(v["counties"])}<div class="prose"><p>{e(v["desc"])}</p>'
            + f'<h2>Living in the {e(r)} region</h2><p>{e(v["living"])}</p><h2>Visiting</h2><p>{e(v["visit"])}</p></div></div>'
            + f'<h2>Counties in this region</h2><ul class="near">{cts}</ul><h2>Cities and towns in this region</h2><ul class="near">{lst}</ul>'
            + faq_html + '</main>'
            + footer(' Population and area: U.S. Census Bureau, 2020 Census.'))


def regions_index():
    cards = ''
    for r, v in REGIONS.items():
        pop = sum(COUNTY[c]['pop2020'] for c in v['counties'])
        cards += (f'<li><a href="/regions/{v["slug"]}/"><b>{e(r)}</b></a><span>{n(pop)} residents, {len(v["counties"])} counties</span>'
                  f'<p>{e(v["desc"].split(". ")[0])}.</p></li>')
    crumbs = [('Home', '/'), ('Regions', '/regions/')]
    return (head('Regions of Missouri: Eight Areas to Live and Explore', fit_desc('The eight regions of Missouri, from St. Louis and Kansas City to the Ozarks, the Bootheel and the farm country of north Missouri.', 'Cities, counties and what each area is like.'),
                 '/regions/', ld_objs=(crumbs_ld(crumbs),)) + header('/regions/')
            + hero('Regions of Missouri', 'Eight regions, each built from whole counties', '', 'regions', crumbs)
            + f'<main id="main" class="wrap"><div class="split">{county_map()}<ul class="regions">{cards}</ul></div></main>' + footer())


def zip_page():
    rows = ''
    for p in PLACES:
        zl, _ = zips_for(p)
        if zl: rows += f'<tr><td>{plink(p, p["display"])}</td><td>{e(county_label(p["county"]))}</td><td>{", ".join(zl)}</td></tr>'
    allz = sorted({z for v in ZIPS.values() for z in v['zips']})
    fq = [('What ZIP codes does Missouri use?', 'Missouri ZIP codes begin with 630 through 658. St. Louis-area codes start with 630 and 631, Kansas City-area codes with 640 and 641, and Springfield-area codes with 656 to 658.', None),
          ('Why does my mailing address name a different town?', 'The Postal Service names the post office that delivers the mail, so homes in unincorporated areas and small suburbs often have a nearby city\'s name in their address. In St. Louis County, many addresses say St. Louis even outside the city limits.', None),
          ('How were these ZIP codes matched to towns?', 'We used the Census Bureau\'s 2020 relationship file between ZIP Code Tabulation Areas and places, listing a ZIP code when a meaningful share of it falls inside the town. Always confirm an address with USPS.', None)]
    faq_html, faq_ld = faq_block(fq, 'Missouri ZIP code questions')
    crumbs = [('Home', '/'), ('ZIP codes', '/missouri-zip-codes/')]
    return (head('Missouri ZIP Codes by City and Town', fit_desc('Missouri ZIP codes for every city, town, village and census-designated place, from Kansas City and St. Louis to Springfield and Branson.', 'Look up a town to see its ZIP codes.'),
                 '/missouri-zip-codes/', ld_objs=(crumbs_ld(crumbs), faq_ld)) + header()
            + hero('Missouri ZIP codes', f'{len(allz)} ZIP codes across {sum(1 for p in PLACES if zips_for(p)[0]):,} cities and towns', '', 'zip', crumbs)
            + f'<main id="main" class="wrap narrow"><div class="tbl-wrap"><table class="tbl"><thead><tr><th>City or town</th><th>County</th><th>ZIP codes</th></tr></thead><tbody>{rows}</tbody></table></div>{faq_html}</main>'
            + footer(' ZIP-to-place matching: U.S. Census Bureau 2020 ZCTA relationship file.'))


def area_code_page():
    lnk = lambda ps: ', '.join(plink(p) for p in ps)
    def biggest(codes, k=8): return [p for p in RANKED if place_area_codes(p) == codes][:k]
    fq = [('What are the area codes in Missouri?', 'Missouri has nine: 314 and 557 for St. Louis, 636 for the St. Louis suburbs to the west and south, 816 and 975 for Kansas City and St. Joseph, 573 and 235 for eastern, central and southeastern Missouri, 417 for the southwest and 660 for the north and west-central part of the state.', None),
          ('Which area codes are overlays?', '557 overlays 314, 975 overlays 816 and 235 overlays 573. In those areas new numbers can get either code, and local calls need all ten digits.', None),
          ('What area code is Springfield, Missouri?', 'Springfield, Branson, Joplin and the rest of southwest Missouri use area code 417.', None),
          ('What area code is Columbia or Jefferson City?', 'Both are in area code 573, which also covers Cape Girardeau, Rolla, Hannibal and the Lake of the Ozarks, with 235 as its overlay.', None)]
    faq_html, faq_ld = faq_block(fq, 'Missouri area code questions')
    crumbs = [('Home', '/'), ('Area codes', '/missouri-area-codes/')]
    sec = [('314 and 557: St. Louis', ['314', '557'], 'The City of St. Louis and the inner part of St. Louis County.'),
           ('636: the outer St. Louis area', ['636'], 'St. Charles, Jefferson, Franklin, Warren and Lincoln counties and western St. Louis County.'),
           ('816 and 975: Kansas City and St. Joseph', ['816', '975'], 'Kansas City and its Missouri suburbs, north to St. Joseph.'),
           ('660: north and west-central Missouri', ['660'], 'Sedalia, Warrensburg, Marshall, Kirksville, Maryville, Chillicothe and the farm country of northern Missouri.'),
           ('573 and 235: eastern, central and southeastern Missouri', DEFAULT_AREA, 'Columbia, Jefferson City, Rolla, Hannibal, Cape Girardeau, the Lake of the Ozarks and the Bootheel.'),
           ('417: southwest Missouri', ['417'], 'Springfield, Joplin, Branson, Lebanon, West Plains and the Ozarks of the southwest.')]
    body = ''.join(f'<h2>{e(t)}</h2><p>{e(dsc)}' + (f' Largest places: {lnk(biggest(codes))}.' if biggest(codes) else '') + '</p>' for t, codes, dsc in sec)
    return (head('Missouri Area Codes: Map and Cities for All Nine Codes', fit_desc('Missouri area codes explained: 314 and 557 for St. Louis, 636, 816 and 975 for Kansas City, 573 and 235, 417 for Springfield and 660.', 'See which code each town uses.'),
                 '/missouri-area-codes/', ld_objs=(crumbs_ld(crumbs), faq_ld)) + header()
            + hero('Missouri area codes', 'Nine area codes, three of them overlays', '', 'area codes', crumbs)
            + f'<main id="main" class="wrap narrow prose">{body}<p class="src">Town lists use the area code of each town&rsquo;s own telephone exchange where we could match it, otherwise the county&rsquo;s main code; numbers near an area code boundary can differ.</p>{faq_html}</main>'
            + footer())


def simple_page(path, title, desc, h1, sub, body, typ='WebPage'):
    crumbs = [('Home', '/'), (h1, path)]
    return (head(title, desc, path, ld_objs=({'@context': 'https://schema.org', '@type': typ, 'name': title, 'url': BASE_URL + path}, crumbs_ld(crumbs)))
            + header() + hero(e(h1), sub, '', h1, crumbs) + f'<main id="main" class="wrap narrow prose">{body}</main>' + footer())


ABOUT = f'''<p>Missouri Information is an independent guide to the State of Missouri. It has a page for every incorporated city, town and village and every census-designated place in the state, each of the 114 counties and the City of St. Louis, and eight regions, plus guides for people moving to or visiting Missouri.</p>
<h2>Where the information comes from</h2><p>Population, land area and ZIP code boundaries come from the U.S. Census Bureau (2010 and 2020 Censuses and the Vintage 2025 estimates). School data comes from the National Center for Education Statistics. Background text is written by our editors from public sources, and photos come from Wikimedia Commons with the photographer and license shown under each one. Weather forecasts load live from Open-Meteo.</p>
<h2>What we are not</h2><p>We are not part of, or endorsed by, the State of Missouri or any city or county government. For official business, follow the government links on each page.</p>
<h2>Corrections</h2><p>If something is out of date or wrong, <a href="/contact/">tell us</a> and we will fix it.</p>'''
CONTACT = f'''<p>Questions, corrections and suggestions about any Missouri city, county or guide are welcome.</p>
<p>Email: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></p>
<p>When reporting a correction, include the page address and, if you can, a source for the right information.</p>'''
ADVERTISE = f'''<p>Missouri Information reaches people researching a move to Missouri or planning a trip, town by town. Banner placements and sponsorships are available on city, county, region and guide pages.</p>
<p>Email <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> with the area and audience you want to reach.</p>'''
PRIVACY = f'''<p><em>Last updated: December 12, 2026</em></p>
<h2>Information we collect</h2><p>This site has no accounts or sign-up forms. If you email us, we keep your message and address only to reply.</p>
<h2>Weather and fonts</h2><p>City pages request a forecast from Open-Meteo using the town's coordinates, not your location. Fonts load from Google Fonts, which receives your IP address as part of the request.</p>
<h2>Analytics</h2><p>We may use Google Analytics, loaded through Google Tag Manager, to count visits and see which pages are useful. It sets cookies and collects data such as your browser, approximate location and the pages you view. You can opt out with the <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">Google Analytics opt-out add-on</a> or by blocking cookies.</p>
<h2>Advertising</h2><p>If we show ads, advertisers or ad networks may use cookies to measure them. We do not sell personal information.</p>
<h2>Children</h2><p>This site is not directed at children under 13, and we do not knowingly collect their information.</p>
<h2>Contact</h2><p>Questions about this policy: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>.</p>'''


def not_found():
    big = ''.join(f'<li>{plink(p)}</li>' for p in RANKED[:8])
    return (head('Page Not Found | Missouri Information', 'This page does not exist. Find a Missouri city, town or county from the directory.', '/404.html', noindex=True)
            + header() + hero('That page isn\'t here', 'The address may be mistyped, or the page may have moved.', '', '404')
            + f'<main id="main" class="wrap narrow prose"><p>Try the <a href="/cities/">cities and towns directory</a> or the <a href="/counties/">county list</a>. Popular towns:</p><ul class="links">{big}</ul></main>' + footer())


# ================================================================ server config
HTACCESS = r'''# Missouri Information - Apache config (only if the site is ever served by Apache). Cloudflare uses worker/index.js and _headers.
Options -Indexes
ErrorDocument 404 /404.html
<IfModule mod_rewrite.c>
RewriteEngine On
RewriteCond %{HTTP_HOST} ^www\. [NC,OR]
RewriteCond %{HTTP:X-Forwarded-Proto} !https
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://missouriinformation.com/$1 [R=301,L]
RewriteCond %{THE_REQUEST} \s/+(.*?/)?index\.html[\s?]
RewriteRule ^ /%1 [R=301,L,NE]
</IfModule>
<IfModule mod_headers.c>
Header set Cache-Control "public, max-age=600, no-transform"
<FilesMatch "\.(css|svg|png|jpg|ico|woff2)$">
Header set Cache-Control "public, max-age=2592000"
</FilesMatch>
Header set X-Content-Type-Options "nosniff"
Header set Referrer-Policy "strict-origin-when-cross-origin"
</IfModule>
'''
HEADERS = '''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Strict-Transport-Security: max-age=31536000
  Cache-Control: public, max-age=600, no-transform
/assets/*
  Cache-Control: public, max-age=2592000
'''


# ================================================================ build
def write(rel, content):
    p = os.path.join(OUT, rel.lstrip('/'))
    if p.endswith('/'): p += 'index.html'
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(content)


def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(os.path.join(HERE, 'static'), OUT)
    os.makedirs(os.path.join(OUT, 'assets'), exist_ok=True)
    open(os.path.join(OUT, 'assets', 'site.css'), 'w').write(CSS)
    urls = []
    hashes = {}
    hidden = set()   # pages tagged noindex: built and kept in lastmod.json, but left out of the sitemap
    def put(path, html_):
        write(path, html_); urls.append(path)
        if 'content="noindex' in html_[:3000]: hidden.add(path)
        hashes[path] = hashlib.sha256(html_.encode('utf-8')).hexdigest()
    ctx = dict(PLACES=PLACES, COUNTIES=COUNTIES, COUNTY=COUNTY, RANKED=RANKED, REGIONS=REGIONS, REGION_OF=REGION_OF, STATE_POP2020=STATE_POP2020,
               head=head, header=header, footer=footer, hero=hero, crumbs_ld=crumbs_ld, faq_block=faq_block, toc_html=toc_html, county_map=county_map,
               fit_desc=fit_desc, e=e, n=n, slug=slug, a_ext=a_ext, county_label=county_label, L=L, CUSTOM=CUSTOM, ridges=hills, BASE_URL=BASE_URL, ARTS=ARTS,
               plink=plink, BY_NAME=BY_NAME, INDEPENDENT=INDEPENDENT, blog_block=lambda arts, title, k=4: blog.block(arts, title, e, k))
    put('/', pages.home(ctx))
    put('/missouri/', pages.missouri(ctx))
    put('/moving-to-missouri/', pages.moving(ctx))
    put('/visit-missouri/', pages.visiting(ctx))
    if ARTS:
        put('/blog/', blog.index_page(ARTS, ctx))
        for a in ARTS: put(f'/blog/{a["slug"]}/', blog.article_page(a, ARTS, ctx))
    put('/lakes/', lakes.index_page(ctx))
    for k in lakes.LAKES: put(f'/lakes/{k}/', lakes.lake_page(k, ctx))
    put('/regions/', regions_index())
    for r in REGIONS: put(f'/regions/{REGIONS[r]["slug"]}/', region_page(r))
    put('/counties/', counties_index())
    for k in COUNTIES: put(f'/counties/{slug(k["name"])}/', county_page(k))
    put('/cities/', cities_index())
    for p in PLACES: put(f'/cities/{p["slug"]}/', place_page(p))
    put('/missouri-zip-codes/', zip_page())
    put('/missouri-area-codes/', area_code_page())
    put('/about/', simple_page('/about/', 'About Missouri Information | Independent Missouri Guide', fit_desc('About Missouri Information: an independent, free guide to every Missouri city, town and county, with sources for every figure.', 'Who we are and how the site works.'), 'About Missouri Information', 'An independent, plain-language guide to Missouri.', ABOUT, 'AboutPage'))
    put('/contact/', simple_page('/contact/', 'Contact Missouri Information', fit_desc('Contact Missouri Information with questions, corrections or suggestions about any Missouri city, town, county or guide.', 'We read every message.'), 'Contact us', 'Questions and corrections are welcome.', CONTACT, 'ContactPage'))
    put('/privacy/', simple_page('/privacy/', 'Privacy Policy | Missouri Information', fit_desc('Privacy policy for missouriinformation.com: what information we collect, how cookies, analytics and third-party services are used, and your choices.'), 'Privacy policy', 'How missouriinformation.com handles information.', PRIVACY))
    put('/advertise/', simple_page('/advertise/', 'Advertise on Missouri Information', fit_desc('Advertise on Missouri Information and reach people researching a move to Missouri or planning a trip, with placements on city, county and region pages.'), 'Advertise with us', 'Reach people planning a Missouri move or trip.', ADVERTISE))
    write('/404.html', not_found())
    # lastmod = the day a page's HTML last changed (not the build date). State is kept in build/data/lastmod.json.
    state_path = os.path.join(HERE, 'data', 'lastmod.json')
    try: state = json.load(open(state_path, encoding='utf-8'))
    except (OSError, ValueError): state = {}
    new_state = {}
    for u in urls:
        old = state.get(u)
        new_state[u] = old if old and old[0] == hashes[u] else [hashes[u], TODAY]
    json.dump(new_state, open(state_path, 'w', encoding='utf-8'), indent=0, sort_keys=True)
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'  <url><loc>{BASE_URL}{u}</loc><lastmod>{new_state[u][1]}</lastmod></url>\n' for u in urls if u not in hidden) + '</urlset>\n'
    write('/sitemap.xml', sm)
    write('/robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n')
    write('/.htaccess', HTACCESS)
    write('/.assetsignore', '.htaccess\n')   # Cloudflare: don't serve the Apache config
    write('/_headers', HEADERS)
    write(f'/{INDEXNOW_KEY}.txt', INDEXNOW_KEY)
    for extra_key in INDEXNOW_KEYS_EXTRA:
        write(f'/{extra_key}.txt', extra_key)
    print(f'Left {len(hidden)} small-place pages out of the sitemap (noindex).')
    print(f'Built {len(urls)} pages into public/ ({len(PLACES)} cities and towns, {len(COUNTIES)} counties, {len(REGIONS)} regions).')


if __name__ == '__main__':
    main()
