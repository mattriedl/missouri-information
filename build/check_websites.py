#!/usr/bin/env python3
"""Checks the official city and county website links for domains that have changed hands.

Expired government domains are often bought and turned into casino, betting or spam sites. For every website in
data/places.json and data/counties.json this fetches the page, follows redirects and flags it when the final
host differs from the link's host or the page reads like gambling or spam. Runs in GitHub Actions
(.github/workflows/check-websites.yml), because the build container can't reach most hosts.
Run: python3 build/check_websites.py   (writes website_check.json in the current folder)
"""
import concurrent.futures as cf, html, json, os, re, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
UA = 'Mozilla/5.0 (compatible; MissouriInformationBot/1.0; +https://missouriinformation.com)'
SPAM = re.compile(r'casino|slot|gacor|togel|judi|poker|betting|sportsbook|bet365|baccarat|roulette|jackpot|'
                  r'viagra|cialis|escort|payday loan|crypto|bitcoin|domain (is )?for sale|buy this domain|'
                  r'hugedomains|dan\.com|sedo|parked|afternic|godaddy', re.I)
GOV = re.compile(r'city|town|village|county|mayor|council|clerk|government|ordinance|municipal|alderm|commission', re.I)


def check(item):
    name, url = item
    out = {'name': name, 'url': url}
    try:
        req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html'})
        with urllib.request.urlopen(req, timeout=25) as r:
            out['status'] = r.status; out['final'] = r.geturl()
            body = r.read(400000).decode('utf-8', 'ignore')
    except Exception as e:
        out['error'] = f'{type(e).__name__}: {str(e)[:120]}'; return out
    t = re.search(r'<title[^>]*>(.*?)</title>', body, re.S | re.I)
    out['title'] = html.unescape(re.sub(r'\s+', ' ', t.group(1))).strip()[:150] if t else ''
    text = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', body, flags=re.S | re.I)))
    hits = sorted({m.group(0).lower() for m in SPAM.finditer(out['title'] + ' ' + text[:20000])})
    h0 = urllib.parse.urlparse(url).hostname or ''; h1 = urllib.parse.urlparse(out['final']).hostname or ''
    strip = lambda h: h[4:] if h.startswith('www.') else h
    out['moved'] = strip(h0) != strip(h1)
    out['spam_words'] = hits
    out['gov_words'] = len(GOV.findall(text[:20000]))
    out['flag'] = bool(hits) or out['moved'] or out['gov_words'] < 3
    return out


places = json.load(open(os.path.join(HERE, 'data', 'places.json'), encoding='utf-8'))
counties = json.load(open(os.path.join(HERE, 'data', 'counties.json'), encoding='utf-8'))
items = [(p['name'], p['website']) for p in places if p.get('website')] + \
        [(c['name'] + ' County', c['website']) for c in counties if c.get('website')]
with cf.ThreadPoolExecutor(16) as ex:
    res = list(ex.map(check, items))
json.dump(res, open('website_check.json', 'w'), indent=1)
for r in sorted(res, key=lambda r: (not r.get('flag'), 'error' not in r, r['name'])):
    if r.get('flag') or 'error' in r:
        print(f"FLAG {r['name']} | {r['url']} -> {r.get('final', '')} | {r.get('title', r.get('error', ''))} | spam={r.get('spam_words')} gov={r.get('gov_words')}")
print(f"{len(res)} links checked, {sum(1 for r in res if r.get('flag'))} flagged, {sum(1 for r in res if 'error' in r)} errors")
