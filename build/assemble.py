#!/usr/bin/env python3
"""Missouri Information - data assembler.

Combines the raw downloads in build/sources/ into the data files the site generator reads:
  data/places.json       every incorporated city, town and village and every census-designated place
  data/counties.json     114 counties and the independent City of St. Louis
  data/place_zips.json   ZIP codes per place (2020 ZCTA-to-place relationship file)
  data/schools.json      NCES public schools, normalized
  data/place_about.json  hand-written background paragraphs (from data/place_about_src.py)

Raw sources (re-download with build/fetch_census.py and build/fetch_sources.py, which run in GitHub Actions):
  census_raw.json   2020 Census P1 counts, 2010 Gazetteer counts, Vintage 2024 estimates, 2020 Gazetteer places,
                    place-by-county list
  county_gaz.json   2020 Gazetteer counties
  zcta_place.json   2020 ZCTA-to-place land overlap
  schools.json      NCES EDGE public school locations (2023-24)
  wd.json           Wikidata per GNIS ID: Wikipedia article, image, website, inception, elevation, seat
  wiki.json         Wikipedia lead text
  images.json       Wikimedia Commons photos per place (author + license)
Run: python3 build/assemble.py
"""
import json, os, re, sys
from urllib.parse import unquote, quote

HERE = os.path.dirname(os.path.abspath(__file__))
SRC, DATA = os.path.join(HERE, 'sources'), os.path.join(HERE, 'data')
sys.path.insert(0, DATA)


def load(name, default=None):
    p = os.path.join(SRC, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default


raw = load('census_raw.json')
wd = load('wd.json', {})
wiki = load('wiki.json', {})
images = load('images.json', {})
cgaz = load('county_gaz.json', [])
zcta = load('zcta_place.json', [])
schools_raw = load('schools.json', [])
parts = load('place_county_pop.json', {})
geo = json.load(open(os.path.join(DATA, 'missouri_counties_geo.json')))['counties']
GEO_NAME = {k['fips']: k['name'] for k in geo}          # 29510 -> 'St. Louis City', 29189 -> 'St. Louis'
GAZ_NAME = {r['NAME']: GEO_NAME[r['GEOID']] for r in cgaz}  # 'Adair County' -> 'Adair', 'St. Louis city' -> 'St. Louis City'

KIND = {'25': 'city', '43': 'town', '47': 'village'}
# Wikidata fixes. '' drops a site that the link check found dead (Dec 2026); a URL replaces it.
WEBSITE_FIX = {
    'St. Louis': 'https://www.stlouis-mo.gov/',   # Wikidata lists a business group's site for the city
    'Kearney': 'https://www.kearneymo.us/', 'Washington': 'https://www.washmo.gov/',
    'Crestwood': 'https://www.cityofcrestwood.org/', 'West Plains': 'https://westplains.gov/',
    'Crystal City': 'https://crystalcitymo.gov/',   # old .org redirects here
    # Dec 18 2026: Wikidata gave Hurley and Reeds Spring the City of Crane's site, Sarcoxie a travel
    # directory and Noel a tourism site, none of them the town's own government site
    **{n: '' for n in ('Hurley', 'Reeds Spring', 'Sarcoxie', 'Noel')},
    **{n: '' for n in ('Adrian', 'Bethel', 'Brookfield', 'Butler', 'Charlack', 'Deepwater', 'Forsyth',
                       'Hallsville', 'Iron Mountain Lake', 'Kinloch', 'Laurie', 'Lilbourn', 'Monett',
                       'Northwoods', 'Oakland', 'Palmyra', 'Paris', 'Seligman', 'St. James', 'Twin Oaks',
                       'Wood Heights')},
    # Dec 24 2026 website check (build/check_websites.py run in Actions, then searched for each government's own site):
    # these domains now show casino, betting or spam pages, or are parked or for sale.
    'Battlefield': 'https://battlefieldmo.gov/', 'Buffalo': 'https://cityofbuffalomo.gov/', 'Marceline': 'https://marcelinemo.us/',
    'Pagedale': 'https://cityofpagedalemo.gov/', 'Marshall': 'https://marshall-mo.com/', 'St. Charles': 'https://www.stcharlescitymo.gov/',
    'Wentzville': 'https://www.wentzvillemo.gov/', 'Fayette': 'https://cityoffayettemo.com/',
    **{n: '' for n in ('Carrollton', 'Plattsburg', 'Wellington', 'Augusta', 'Eagleville', 'Glasgow', 'Breckenridge Hills',
                       'Grant City', 'Beverly Hills')},
    # old addresses that now redirect to the government's new site
    'Blue Springs': 'https://www.bluespringsmo.gov/', 'Branson': 'https://www.bransonmo.gov/', 'Clarksville': 'https://clarksville-mo.gov/',
    'Clever': 'https://www.clevermo.gov/', 'Creve Coeur': 'https://www.crevecoeurmo.gov/', 'Dardenne Prairie': 'https://www.dardenneprairie.gov/',
    'Desloge': 'https://www.desloge-mo.gov/', 'Festus': 'https://www.festusmo.gov/', 'Fulton': 'https://www.fultonmo.gov/',
    'Gladstone': 'https://www.gladstonemo.gov/', 'Hillsboro': 'https://hillsboromo.gov/', 'Jackson': 'https://www.cityofjacksonmo.gov/',
    'Joplin': 'https://www.joplinmo.gov/', 'Lathrop': 'https://www.cityoflathropmo.org/', "Lee's Summit": 'https://cityofls.net/',
    'Liberty': 'https://www.libertymissouri.gov/', 'Louisiana': 'https://louisianamo.gov/', 'Maplewood': 'https://www.maplewoodmo.gov/',
    'Maryville': 'https://www.maryvillemo.gov/', 'Neosho': 'https://www.neoshomo.gov/', "O'Fallon": 'https://www.ofallonmo.gov/',
    'Pacific': 'https://www.pacificmo.gov/', 'Park Hills': 'https://parkhillsmo.gov/', 'Sedalia': 'https://www.sedalia.com/',
    'Ste. Genevieve': 'https://www.stegenevieve.gov/', 'Union': 'https://www.unionmissouri.gov/', 'Warsaw': 'https://www.warsawmo.gov/',
    'Webster Groves': 'https://www.webstergrovesmo.gov/', 'Cameron': 'https://www.cameronmo.com/',
}
COUNTY_SITE_FIX = {
    'St. Louis City': 'https://www.stlouis-mo.gov/', 'St. Louis': 'https://stlouiscountymo.gov/',
    'Christian': 'https://www.christiancountymo.gov/', 'Warren': 'https://warrencountymo.org/',
    **{n: '' for n in ('Miller', 'Texas', 'Lewis', 'Wright', 'Putnam')},
    # Dec 18 2026: Ozark's was a genealogy site, Stoddard's a parked domain for sale, Dallas's a chamber of commerce
    **{n: '' for n in ('Ozark', 'Stoddard', 'Dallas')},
    # Dec 24 2026 website check: Morgan, Shannon and Worth now show gambling pages, DeKalb and Schuyler are parked,
    # Stone moved, Carter's link was a sheriff page under maintenance; others redirect to new county sites
    'Morgan': 'https://www.morgancountymo.gov/', 'Shannon': 'https://www.shannoncounty.gov/', 'Stone': 'https://stonecountymo.gov/',
    'DeKalb': 'https://dekalbcountymo.com/', **{n: '' for n in ('Worth', 'Schuyler', 'Carter')},
    'Dunklin': 'https://dunklincounty.gov/', 'Franklin': 'https://www.franklinmo.gov/', 'Greene': 'https://greenecountymo.gov/',
    'Holt': 'https://holtcountymo.gov/', 'Howell': 'https://howellcountymo.gov/', 'Jefferson': 'https://www.jeffcomo.gov/',
    'Johnson': 'https://www.jocomo.gov/', 'Lafayette': 'https://www.lafayettecountymo.gov/', 'Lincoln': 'https://www.lincolncomo.gov/',
    'Livingston': 'https://www.livingstoncountymo.gov/', 'Marion': 'https://marioncounty-mo.gov/', 'Pettis': 'https://pettiscomo.gov/',
    'Saline': 'https://www.salinecountymo.gov/', 'St. Francois': 'https://stfrancoiscounty.gov/',
}


def inside(lon, lat, ring):
    c = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]; xj, yj = ring[j]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi + 1e-12) + xi:
            c = not c
        j = i
    return c


def county_of(lon, lat):
    for k in geo:
        if any(inside(lon, lat, r) for r in k['rings']):
            return k['name']
    best = min(((x - lon) ** 2 + (y - lat) ** 2, k['name']) for k in geo for r in k['rings'] for x, y in r)
    return best[1]


def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower().replace("'", '')).strip('-')


def wiki_for(item):
    art = item.get('article')
    if not art: return {}, None
    t = unquote(art.split('/wiki/')[1]).replace('_', ' ')
    return wiki.get(t, {}), art


def commons_main(item):
    img = item.get('image')
    if not img: return None, None
    f = unquote(img.split('Special:FilePath/')[-1]).replace('_', ' ')
    return f'https://commons.wikimedia.org/wiki/Special:FilePath/{quote(f.replace(" ", "_"))}?width=960', f


def year(v):
    m = re.match(r'^-?(\d{4})', v or '')
    return m.group(1) if m else ''


def clean_name(n): return re.sub(r' (city|town|village|CDP)$', '', n)



# Elevation (Dec 2026 fact check): wd.json keeps Wikidata's number without its unit, and some places are
# recorded in feet, others in metres. build/fetch_elev.py saves each value with its unit, plus the USGS ground
# elevation at the place's map point. Use Wikidata's figure when it is within 300 ft of USGS, otherwise USGS.
_ELEV = json.load(open(os.path.join(SRC, 'elev_check.json'))) if os.path.exists(os.path.join(SRC, 'elev_check.json')) else {}
ELEV_LOG = {'wikidata': 0, 'usgs': 0, 'none': 0}


def pick_elev(geoid):
    r = _ELEV.get(geoid) or {}
    wd, ref = r.get('wd_ft'), r.get('usgs_wd_ft') if r.get('usgs_wd_ft') is not None else r.get('usgs_census_ft')
    if wd is not None and (ref is None or abs(wd - ref) <= 300):
        ELEV_LOG['wikidata'] += 1; return wd
    if ref is not None:
        if wd is not None: print(f"  elevation: {r.get('name')} Wikidata {wd} ft vs USGS {ref} ft, using USGS")
        ELEV_LOG['usgs'] += 1; return ref
    ELEV_LOG['none'] += 1; return None


places = []
for p in raw['places']:
    g = p['GEOID']; gn = str(int(p['ANSICODE']))
    item = wd.get(gn, {})
    name = clean_name(p['NAME'])
    lat, lon = float(p['INTPTLAT']), float(p['INTPTLONG'])
    w, art = wiki_for(item)
    img, imgfile = commons_main(item)
    pop20 = raw['pop20'].get(g, [0])[0]
    pop10 = raw['pop10'].get(g, [None])[0]
    est = raw['est'].get(g, [None])[0]
    change = f'{(pop20 - pop10) / pop10 * 100:+.1f}%' if pop10 else ''
    inc = p['LSAD'] in KIND
    main = county_of(lon, lat)
    allc = [GAZ_NAME.get(c, c) for c in raw['place_county'].get(g, [])]
    if main not in allc and allc and len(allc) == 1: main = allc[0]
    if name == 'St. Louis': main = 'St. Louis City'
    places.append({
        'name': name, 'display': name, 'slug': slug(name), 'geoid': g, 'type': 'city' if inc else 'cdp', 'kind': KIND.get(p['LSAD'], 'cdp'),
        'county': main, 'counties': [main] + sorted(c for c in allc if c != main),
        'pop2020': pop20, 'pop2010': pop10, 'change': change, 'est2024': est,
        'land_sqmi': float(p['ALAND_SQMI']), 'water_sqmi': float(p['AWATER_SQMI'] or 0), 'lat': lat, 'lon': lon,
        'incorporated': year(item.get('inception')) if inc else '',
        'elev_ft': pick_elev(g),
        'website': WEBSITE_FIX.get(name, item.get('website', '') if inc else ''), 'wiki_url': art or '',   # CDP sites are neighborhood groups, not governments
        'summary': w.get('extract') or '', 'image': img, 'image_file': imgfile,
        'photos': images.get(gn, []), 'tz_override': None,
        # population in each county, for places that cross county lines (2020 Census and 2024 estimate)
        'county_pop': {GEO_NAME[c]: v for c, v in parts.get('pop20', {}).get(g, {}).items()} if len(allc) > 1 else {},
        'county_est': {GEO_NAME[c]: v for c, v in parts.get('est24', {}).get(g, {}).items()} if len(allc) > 1 else {},
    })
# slugs must be unique; add the county if two places share a name
seen = {}
for p in places: seen.setdefault(p['slug'], []).append(p)
for s, ps in seen.items():
    if len(ps) > 1:
        for p in ps:
            p['slug'] = slug(f'{p["name"]} {p["county"]}'); p['display'] = f'{p["name"]} ({p["county"]} County)'

pops = {k: v for k, v in raw['pop20'].items() if len(k) == 5}
counties = []
for r in cgaz:
    g = r['GEOID']; gn = str(int(r['ANSICODE']))
    item = wd.get(gn, {})
    name = GEO_NAME[g]
    w, art = wiki_for(item)
    img, imgfile = commons_main(item)
    counties.append({
        'name': name, 'geoid': g, 'pop2020': pops.get(g, [0])[0], 'est2024': raw['est'].get(g, [None])[0],
        'land_sqmi': float(r['ALAND_SQMI']), 'lat': float(r['INTPTLAT']), 'lon': float(r['INTPTLONG']),
        'est': '1876' if g == '29510' else year(item.get('inception')), 'seat': 'St. Louis' if g == '29510' else item.get('seatLabel', ''),
        'website': COUNTY_SITE_FIX.get(name, item.get('website', '')), 'wiki_url': art or '', 'summary': w.get('extract') or '', 'image': img, 'image_file': imgfile,
    })
CFIPS = {c['name']: c['geoid'] for c in counties}

# ZIPs: keep a ZCTA when a meaningful share of it, or of the place, overlaps
place_zips = {}
for z in zcta:
    if not z['land_zcta'] or not z['land_place']: continue
    if z['land_part'] / z['land_zcta'] >= 0.1 or z['land_part'] / z['land_place'] >= 0.25:
        place_zips.setdefault(z['place'], set()).add(z['zip'])
place_zips = {g: {'zips': sorted(v), 'timezones': ['America/Chicago']} for g, v in place_zips.items()}

schools = []
for s in schools_raw:
    if not s.get('latitude') or s.get('SY_STATUS_TEXT') not in ('Currently operational', 'New school'): continue
    schools.append({
        'ncessch': s['NCESSCH'], 'school_name': s['SCH_NAME'], 'lea_name': s['LEA_NAME'], 'lea_id': s['LEAID'],
        'city_location': (s.get('LCITY') or '').title(), 'latitude': s['latitude'], 'longitude': s['longitude'],
        'school_level': 3 if s.get('SCHOOL_LEVEL') in ('High', 'Secondary') else 2 if s.get('SCHOOL_LEVEL') == 'Middle' else 1,
        'charter': 1 if s.get('CHARTER_TEXT') == 'Yes' else 0, 'virtual': 'full' in (s.get('VIRTUAL') or '').lower(),
        'enrollment': s.get('MEMBER') if isinstance(s.get('MEMBER'), int) and s['MEMBER'] >= 0 else None,
        'school_type': 1 if s.get('SCHOOL_TYPE_TEXT') == 'Regular School' else 4,
        'county_code': CFIPS[county_of(s['longitude'], s['latitude'])],
    })

try:
    import place_about_src
    about = place_about_src.ABOUT
except ImportError:
    about = {}


def dump(name, obj):
    json.dump(obj, open(os.path.join(DATA, name), 'w', encoding='utf-8'), indent=1, ensure_ascii=False, sort_keys=isinstance(obj, dict))


dump('places.json', sorted(places, key=lambda x: (x['name'], x['county'])))
dump('counties.json', sorted(counties, key=lambda x: x['name']))
dump('place_zips.json', place_zips)
dump('schools.json', schools)
dump('place_about.json', about)
if not os.path.exists(os.path.join(DATA, 'gallery_curated.json')): dump('gallery_curated.json', {})
print(f'{len(places)} places ({sum(p["type"] == "city" for p in places)} incorporated), {len(counties)} counties, '
      f'{len(place_zips)} places with ZIPs, {len(schools)} schools; {sum(1 for p in places if p["summary"])} summaries, '
      f'{sum(1 for p in places if p["photos"])} with photos')
print(f"elevations: {ELEV_LOG['wikidata']} from Wikidata, {ELEV_LOG['usgs']} from USGS, {ELEV_LOG['none']} without a figure")
