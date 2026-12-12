#!/usr/bin/env python3
"""Downloads Wikipedia lead text and Wikimedia Commons photos for every place and county listed in
build/sources/wd.json, into build/sources/wiki.json and build/sources/images.json.

Resumable: entries already downloaded are skipped, so re-running only fills gaps. Wikipedia text is fetched
20 articles per request through the MediaWiki API to keep the run short.
Runs in GitHub Actions (.github/workflows/refresh-sources.yml) because Wikimedia rate-limits shared
cloud IPs heavily. Run locally: python3 build/fetch_sources.py
"""
import html as H, json, os, re, time, urllib.parse, urllib.request
from urllib.parse import unquote

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources')
UA = 'MissouriInformationBot/1.0 (https://missouriinformation.com; site build script)'
wd = json.load(open(os.path.join(SRC, 'wd.json')))
WIKI, IMGS = os.path.join(SRC, 'wiki.json'), os.path.join(SRC, 'images.json')
wiki = json.load(open(WIKI)) if os.path.exists(WIKI) else {}
imgs = json.load(open(IMGS)) if os.path.exists(IMGS) else {}
DEADLINE = time.time() + float(os.environ.get('FETCH_MINUTES', '120')) * 60


def get(url):
    for attempt in range(8):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=60).read().decode()
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            wait = int(e.headers.get('Retry-After') or 0) or 20 * (attempt + 1)
            print(f'  HTTP {e.code}, waiting {wait}s', flush=True); time.sleep(min(wait, 300))
        except Exception as e:
            print(f'  {type(e).__name__}, retrying', flush=True); time.sleep(10)
    return None


def clean(s): return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', '', s or ''))).strip()


titles = sorted({unquote(v['article'].split('/wiki/')[1]).replace('_', ' ') for v in wd.values() if v.get('article')})
todo = [t for t in titles if wiki.get(t, {}).get('extract') is None]
for i in range(0, len(todo), 20):
    if time.time() > DEADLINE: break
    batch = todo[i:i + 20]
    q = {'action': 'query', 'prop': 'extracts', 'exintro': 1, 'explaintext': 1, 'redirects': 1, 'format': 'json', 'formatversion': 2,
         'titles': '|'.join(batch)}
    d = get('https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode(q))
    if d is None: continue
    d = json.loads(d)['query']
    back = {r['to']: r['from'] for r in d.get('redirects', [])}
    back.update({r['to']: r['from'] for r in d.get('normalized', [])})
    for pg in d.get('pages', []):
        t = back.get(pg['title'], pg['title'])
        text = re.sub(r'\[\d+\]', '', pg.get('extract') or '')
        wiki[t] = {'extract': '\n'.join(x.strip() for x in text.split('\n') if len(x.strip()) > 40)}
    json.dump(wiki, open(WIKI, 'w'), ensure_ascii=False)
    print('wiki batch', i, flush=True); time.sleep(1)

for g, v in wd.items():
    if time.time() > DEADLINE: break
    cat = v.get('commons')
    if not cat or g in imgs: continue
    q = {'action': 'query', 'generator': 'categorymembers', 'gcmtitle': 'Category:' + cat, 'gcmtype': 'file', 'gcmlimit': 40,
         'prop': 'imageinfo', 'iiprop': 'url|extmetadata|size|mime', 'iiurlwidth': 960, 'format': 'json'}
    d = get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(q))
    if d is None: continue
    out = []
    for p in (json.loads(d).get('query', {}).get('pages', {}) or {}).values():
        ii = (p.get('imageinfo') or [{}])[0]
        if ii.get('mime') not in ('image/jpeg', 'image/png') or (ii.get('width') or 0) < 800: continue
        m = ii.get('extmetadata', {})
        out.append({'src': ii.get('thumburl'), 'file': p['title'][5:], 'page': ii.get('descriptionurl'),
                    'artist': clean(m.get('Artist', {}).get('value'))[:80], 'license': m.get('LicenseShortName', {}).get('value', ''),
                    'caption': clean(m.get('ImageDescription', {}).get('value'))[:200], 'w': ii.get('width'), 'h': ii.get('height')})
    imgs[g] = out
    json.dump(imgs, open(IMGS, 'w'), ensure_ascii=False)
    print('commons', cat, len(out), flush=True); time.sleep(0.5)

done_w = sum(1 for t in titles if wiki.get(t, {}).get('extract') is not None)
done_i = sum(1 for g, v in wd.items() if v.get('commons') and g in imgs)
print(f'Wikipedia: {done_w}/{len(titles)}  Commons: {done_i}/{sum(1 for v in wd.values() if v.get("commons"))}')
