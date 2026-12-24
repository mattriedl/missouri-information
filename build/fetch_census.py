#!/usr/bin/env python3
"""Downloads the public data the Missouri site is built from, into build/sources/:

  census_raw.json   2020 Gazetteer places (land area, internal point), 2020 Census counts (P1), 2010 Census counts,
                    Vintage 2024 estimates, and the Census place-by-county list
  place_county_pop.json  2020 Census and Vintage 2024 population of each place by county part
  county_gaz.json   2020 Gazetteer counties (Missouri's 114 counties and the independent City of St. Louis)
  zcta_place.json   2020 ZCTA-to-place relationship rows for Missouri places (ZIP codes per place)
  schools.json      NCES public school locations (EDGE administrative data)
  wd.json           Wikidata per GNIS ID: Wikipedia article, image, official website, inception, elevation, county seat, Commons category

Runs in GitHub Actions (.github/workflows/refresh-sources.yml), because the build container can't reach these hosts.
Each file is only downloaded when missing, so delete a file to refresh it. Run: python3 build/fetch_census.py
"""
import csv, io, json, os, re, sys, time, urllib.parse, urllib.request, zipfile

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources')
UA = 'MissouriInformationBot/1.0 (https://missouriinformation.com; site build script)'
ST = '29'


def get(url, data=None, headers=None, tries=6):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers={'User-Agent': UA, **(headers or {})})
            return urllib.request.urlopen(req, timeout=180).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            print(f'  HTTP {e.code} for {url[:90]}, retrying', flush=True)
        except Exception as e:
            print(f'  {type(e).__name__} for {url[:90]}, retrying', flush=True)
        time.sleep(10 * (i + 1))
    return None


def tsv(raw):
    rows = list(csv.reader(io.StringIO(raw.decode('latin-1')), delimiter='\t'))
    head = [h.strip() for h in rows[0]]
    return [dict(zip(head, [c.strip() for c in r])) for r in rows[1:] if r]


def save(name, obj):
    json.dump(obj, open(os.path.join(SRC, name), 'w', encoding='utf-8'), ensure_ascii=False)
    print('wrote', name, flush=True)


def have(name): return os.path.exists(os.path.join(SRC, name))


GAZ = 'https://www2.census.gov/geo/docs/maps-data/data/gazetteer/2020_Gazetteer/'

# ---------------------------------------------------------------- Census
if not have('census_raw.json'):
    places = tsv(get(GAZ + f'2020_gaz_place_{ST}.txt'))
    for p in places:   # the Gazetteer's square-mile columns are named ALAND_SQMI / AWATER_SQMI
        p['ALAND_SQMI'] = p.get('ALAND_SQMI') or str(round(int(p['ALAND']) / 2589988.11, 3))
        p['AWATER_SQMI'] = p.get('AWATER_SQMI') or str(round(int(p['AWATER']) / 2589988.11, 3))
    out = {'places': places, 'pop20': {}, 'pop10': {}, 'est': {}, 'place_county': {}}
    # 2020 Census counts (P1_001N) from the PL 94-171 redistricting files (the Census API now needs a key)
    z = zipfile.ZipFile(io.BytesIO(get('https://www2.census.gov/programs-surveys/decennial/2020/data/'
                                       '01-Redistricting_File--PL_94-171/Missouri/mo2020.pl.zip')))
    geo = {}
    for line in z.read('mogeo2020.pl').decode('latin-1').splitlines():
        f = line.split('|')
        gid = next((x for x in f if re.match(r'^\d{3}0000US\d+$', x)), '')
        if f[2] in ('160', '050') and gid: geo[f[7]] = (gid.split('US')[1], f[2])
    for line in z.read('mo000012020.pl').decode('latin-1').splitlines():
        f = line.split('|')
        if f[4] in geo: out['pop20'][geo[f[4]][0]] = [int(f[5]), geo[f[4]][1]]
    # 2010 Census counts from the 2010 Gazetteer files
    for url, key in (('https://www2.census.gov/geo/docs/maps-data/data/gazetteer/Gaz_places_national.zip', 'places'),
                     ('https://www2.census.gov/geo/docs/maps-data/data/gazetteer/Gaz_counties_national.zip', 'counties')):
        z = zipfile.ZipFile(io.BytesIO(get(url)))
        for r in tsv(z.read(z.namelist()[0])):
            if r['GEOID'].startswith(ST): out['pop10'][r['GEOID']] = [int(r['POP10']), r['NAME']]
    est = get(f'https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/cities/totals/sub-est2024_{ST}.csv')
    for r in csv.DictReader(io.StringIO(est.decode('latin-1'))):
        if r['SUMLEV'] == '162':
            out['est'][ST + r['PLACE']] = [int(r['POPESTIMATE2024']), r['NAME']]
        elif r['SUMLEV'] == '050':
            out['est'][ST + r['COUNTY']] = [int(r['POPESTIMATE2024']), r['NAME']]
    pbc = get(f'https://www2.census.gov/geo/docs/reference/codes2020/place_by_cou/st{ST}_mo_place_by_county2020.txt')
    for r in csv.DictReader(io.StringIO(pbc.decode('latin-1')), delimiter='|'):
        g = r['STATEFP'] + r['PLACEFP']
        out['place_county'].setdefault(g, []).append(r['COUNTYNAME'])
    save('census_raw.json', out)

# ---------------------------------------------------------------- Population of each place by county part
# Summary level 155 (place within county) from the 2020 PL 94-171 file, and level 157 (place part in county)
# from the Vintage 2024 estimates, so county pages can count the part of a city that lies in each county.
if not have('place_county_pop.json'):
    out = {'pop20': {}, 'est24': {}}
    z = zipfile.ZipFile(io.BytesIO(get('https://www2.census.gov/programs-surveys/decennial/2020/data/'
                                       '01-Redistricting_File--PL_94-171/Missouri/mo2020.pl.zip')))
    geo = {}
    for line in z.read('mogeo2020.pl').decode('latin-1').splitlines():
        f = line.split('|')
        gid = next((x for x in f if re.match(r'^1550000US\d{10}$', x)), '')
        if f[2] == '155' and f[4] == '00' and gid:
            d = gid.split('US')[1]; geo[f[7]] = (d[:7], d[:2] + d[7:])
    for line in z.read('mo000012020.pl').decode('latin-1').splitlines():
        f = line.split('|')
        if f[4] in geo:
            pl, co = geo[f[4]]; out['pop20'].setdefault(pl, {})[co] = int(f[5])
    est = get(f'https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/cities/totals/sub-est2024_{ST}.csv')
    for r in csv.DictReader(io.StringIO(est.decode('latin-1'))):
        if r['SUMLEV'] == '157' and r['PLACE'] not in ('', '00000', '99990'):
            out['est24'].setdefault(ST + r['PLACE'], {})[ST + r['COUNTY']] = int(r['POPESTIMATE2024'])
    print('place parts:', len(out['pop20']), 'places (2020),', len(out['est24']), 'places (2024)', flush=True)
    if out['pop20']: save('place_county_pop.json', out)

if not have('county_gaz.json'):
    save('county_gaz.json', tsv(get(GAZ + f'2020_gaz_counties_{ST}.txt')))

# ---------------------------------------------------------------- ZIP codes (ZCTA to place relationship, 2020)
if not have('zcta_place.json'):
    raw = get('https://www2.census.gov/geo/docs/maps-data/data/rel2020/zcta520/tab20_zcta520_place20_natl.txt')
    rows = list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig')), delimiter='|'))
    keep = []
    for r in rows:
        g = r.get('GEOID_PLACE_20') or ''
        z = r.get('GEOID_ZCTA5_20') or ''
        if g.startswith(ST) and z:
            keep.append({'zip': z, 'place': g, 'land_part': int(r.get('AREALAND_PART') or 0),
                         'land_zcta': int(r.get('AREALAND_ZCTA5_20') or 0), 'land_place': int(r.get('AREALAND_PLACE_20') or 0)})
    save('zcta_place.json', keep)

# ---------------------------------------------------------------- NCES public schools
if not have('schools.json'):
    URL = 'https://nces.ed.gov/opengis/rest/services/K12_School_Locations/EDGE_ADMINDATA_PUBLICSCH_2324/MapServer/1/query'
    F = 'NCESSCH,LEAID,LEA_NAME,SCH_NAME,LCITY,LZIP,CNTY,CHARTER_TEXT,VIRTUAL,GSLO,GSHI,SCHOOL_LEVEL,SY_STATUS_TEXT,SCHOOL_TYPE_TEXT,MEMBER'
    rows, off = [], 0
    while True:
        q = urllib.parse.urlencode({'where': "LSTATE='MO'", 'outFields': F, 'returnGeometry': 'true', 'outSR': 4326,
                                    'resultOffset': off, 'resultRecordCount': 2000, 'f': 'json'})
        d = json.loads(get(URL + '?' + q))
        feats = d.get('features', []); rows += feats; off += len(feats)
        if not feats or not d.get('exceededTransferLimit'): break
    out = []
    for f in rows:
        a = f['attributes']; g = f.get('geometry') or {}
        a['latitude'], a['longitude'] = g.get('y'), g.get('x')
        out.append(a)
    save('schools.json', out)

# ---------------------------------------------------------------- Wikidata, by GNIS ID (ANSI code)
if not have('wd.json'):
    raw = json.load(open(os.path.join(SRC, 'census_raw.json')))
    cg = json.load(open(os.path.join(SRC, 'county_gaz.json')))
    ids = sorted({str(int(p['ANSICODE'])) for p in raw['places']} | {str(int(c['ANSICODE'])) for c in cg})
    wd = {}
    for i in range(0, len(ids), 300):
        vals = ' '.join(f'"{x}"' for x in ids[i:i + 300])
        q = f'''SELECT ?gnis ?item ?article ?image ?website ?inception ?elev ?commons ?seatLabel WHERE {{
          VALUES ?gnis {{ {vals} }}
          ?item wdt:P590 ?gnis .
          OPTIONAL {{ ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> . }}
          OPTIONAL {{ ?item wdt:P18 ?image . }}
          OPTIONAL {{ ?item wdt:P856 ?website . }}
          OPTIONAL {{ ?item wdt:P571 ?inception . }}
          OPTIONAL {{ ?item p:P2044/psn:P2044/wikibase:quantityAmount ?elev . }}
          OPTIONAL {{ ?item wdt:P373 ?commons . }}
          OPTIONAL {{ ?item wdt:P36 ?seat . }}
          SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }}
        }}'''
        d = get('https://query.wikidata.org/sparql', data=urllib.parse.urlencode({'query': q}).encode(),
                headers={'Accept': 'application/sparql-results+json', 'Content-Type': 'application/x-www-form-urlencoded'})
        if d is None: sys.exit('Wikidata query failed')
        for b in json.loads(d)['results']['bindings']:
            g = b['gnis']['value']; o = wd.setdefault(g, {})
            for k in ('item', 'article', 'image', 'website', 'inception', 'elev', 'commons', 'seatLabel'):
                if k in b and k not in o: o[k] = b[k]['value']
        print('wikidata', i, len(wd), flush=True); time.sleep(2)
    save('wd.json', wd)
print('done')
