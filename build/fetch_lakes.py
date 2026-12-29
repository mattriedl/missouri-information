#!/usr/bin/env python3
"""Updates build/data/lakes.json with the latest lake levels for the /lakes/ pages.

Source: U.S. Army Corps of Engineers hourly readings (https://water.usace.army.mil/), the agency that runs the dams.
Bagnell Dam (Lake of the Ozarks) belongs to Ameren, but the Corps' Kansas City District publishes its level too.
Run daily by .github/workflows/lake-levels.yml, then generate_site.py rebuilds the pages. Standard library only.

  python3 build/fetch_lakes.py             # last 10 days
  python3 build/fetch_lakes.py --days 400  # refill a longer gap

A lake that can't be read keeps its last good reading (its page shows that reading's date). The script exits with an
error only when none of the three lakes with their own page could be read."""
import json, os, re, statistics, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'lakes.json')
API = 'https://water.usace.army.mil/cda/reporting/providers/'
CT = ZoneInfo('America/Chicago')
UA = {'User-Agent': 'MissouriInformation/1.0 (https://missouriinformation.com; contact@missouriinformation.com)'}
MAIN = {'table-rock-lake': ('swl', 'Table_Rock_Dam-Headwater.Elev.Inst.1Hour.0.Decodes-rev', 880, 948),
        'truman-lake': ('nwk', 'HAST.Elev.Inst.1Hour.0.Best-NWK', 690, 757),
        'lake-of-the-ozarks': ('nwk', 'BAGL.Elev.Inst.1Hour.0.Best-NWK', 640, 671)}
# Only the latest reading is kept for these: (provider, series, lowest and highest believable level)
OTHER = {'Stockton Lake': ('nwk', 'STON.Elev.Inst.1Hour.0.Best-NWK', 840, 911),
         'Pomme de Terre Lake': ('nwk', 'PODT.Elev.Inst.1Hour.0.Best-NWK', 815, 905),
         'Bull Shoals Lake': ('swl', 'Bull_Shoals_Dam-Headwater.Elev.Inst.1Hour.0.Decodes-rev', 620, 708),
         'Clearwater Lake': ('swl', 'Clearwater_Dam-Headwater.Elev.Inst.1Hour.0.Decodes-rev', 470, 608),
         'Mark Twain Lake': ('mvs', 'Mark Twain Lk-Salt.Stage.Inst.30Minutes.0.29', 580, 653),
         'Wappapello Lake': ('mvs', 'Wappapello Lk-St Francis.Stage.Inst.30Minutes.0.29', 338, 420),
         'Smithville Lake': ('nwk', 'SMIE.Elev.Inst.1Hour.0.Best-NWK', 840, 895),
         'Long Branch Lake': ('nwk', 'LNGB.Elev.Inst.1Hour.0.Best-NWK', 770, 826),
         'Longview Lake': ('nwk', 'LGVM.Elev.Inst.1Hour.0.Best-NWK', 870, 926),
         'Blue Springs Lake': ('nwk', 'BSPM.Elev.Inst.1Hour.0.Best-NWK', 780, 840)}


def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r: return r.read().decode('utf-8', 'replace')
        except Exception as ex:
            err = ex; time.sleep(3 * (i + 1))
    raise RuntimeError(f'{url}: {err}')


def readings(src, days):
    """[(UTC datetime, feet)], oldest first, without gaps, out-of-range values or one-off sensor spikes."""
    prov, series, lo, hi = src
    now = datetime.now(timezone.utc)
    q = urllib.parse.urlencode({'name': series, 'begin': (now - timedelta(days=days)).strftime('%Y-%m-%dT00:00:00Z'), 'end': (now + timedelta(hours=1)).strftime('%Y-%m-%dT%H:00:00Z')},
                               quote_via=urllib.parse.quote)
    text = get(f'{API}{prov}/timeseries?{q}')
    # read with a pattern, not json.loads: the service sometimes returns slightly malformed JSON on long ranges
    rows = [(datetime.fromisoformat(t.replace('Z', '+00:00')), float(v)) for t, v in re.findall(r'\["(\d{4}-\d\d-\d\dT[\d:]+Z)",\s*(-?\d+(?:\.\d+)?)', text)]
    rows = sorted((t, v) for t, v in rows if lo <= v <= hi and t <= now)
    out = []
    for i, (t, v) in enumerate(rows):
        near = [x for _, x in rows[max(0, i - 4):i + 5]]
        if abs(v - statistics.median(near)) <= 2.5: out.append((t, v))
    if not out: raise RuntimeError(f'{series}: no usable readings')
    return out


def latest(rows):
    t, v = rows[-1]
    def ago(hours):
        want = t - timedelta(hours=hours)
        best = min(rows, key=lambda r: abs(r[0] - want))
        return round(v - best[1], 2) if abs(best[0] - want) <= timedelta(hours=3) else None
    return {'time': t.astimezone(CT).strftime('%Y-%m-%dT%H:%M'), 'level': round(v, 2), 'd1': ago(24), 'd7': ago(168)}


def nws_truman():
    """Truman's level in the National Weather Service daily summary, which many lake-level sites repeat."""
    items = json.loads(get('https://api.weather.gov/products/types/RVA/locations/SGF', 2))['@graph']
    text = json.loads(get(items[0]['@id'], 2))['productText']
    m = re.search(r'Truman Lake\s+(\d{3}\.\d+)', text)
    return {'date': datetime.fromisoformat(items[0]['issuanceTime']).astimezone(CT).date().isoformat(), 'level': float(m.group(1))} if m else None


def main():
    days = int(sys.argv[sys.argv.index('--days') + 1]) if '--days' in sys.argv else 10
    data = json.load(open(PATH, encoding='utf-8'))
    def one(kv):
        try: return kv[0], readings(kv[1], days), None
        except Exception as ex: return kv[0], None, str(ex)
    with ThreadPoolExecutor(4) as ex: got = list(ex.map(one, list(MAIN.items()) + list(OTHER.items())))
    ok = 0
    for key, rows, err in got:
        if err: print('SKIPPED', key, err); continue
        if key in MAIN:
            ok += 1
            lake = data['main'][key]; lake['latest'] = latest(rows)
            start = date.fromisoformat(lake['start']); by_day = {}
            for t, v in rows: by_day.setdefault(t.astimezone(CT).date(), []).append(v)
            first = min(by_day)
            for d, vals in sorted(by_day.items()):
                if d == first: continue                       # the first day of the window is partial
                i = (d - start).days
                while len(lake['daily']) <= i: lake['daily'].append(None)
                lake['daily'][i] = round(statistics.median(vals), 2)
        else: data['other'][key] = latest(rows)
        print(key, (data['main'].get(key) or {}).get('latest') or data['other'].get(key))
    try: data['nws_truman'] = nws_truman()
    except Exception as ex: data['nws_truman'] = None; print('SKIPPED NWS comparison', ex)
    if not ok: sys.exit('No lake level could be read; nothing saved.')
    json.dump(data, open(PATH, 'w', encoding='utf-8'), separators=(',', ':'))


if __name__ == '__main__': main()
