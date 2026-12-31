# missouriinformation.com

Static guide to every Missouri city, town, village, census-designated place, county and region. Sister site to
oregoninformation.com, washingtoninformation.com and nevadainformation.com, with its own Missouri look
(state-flag blue, flag red, bluebird blue, Ozark green and Arch gold, Archivo and Literata type, rolling-hills headers and a Gateway Arch mark).

The deployable site is in **`public/`** (committed, so any host can serve it as-is). Everything that makes it is in `build/`.

## Build

```
python3 build/assemble.py       # build/sources/*.json  ->  build/data/places.json, counties.json, place_zips.json, schools.json
python3 build/generate_site.py  # build/data + content  ->  public/
python3 build/check_site.py     # internal links, title/description lengths, one h1 (add --external to test outside links)
```

No dependencies beyond Python 3.

## Where things live

| File | What it holds |
|---|---|
| `build/content.py` | Regions, electric and gas providers, transit, area codes, statewide links, attractions and taglines for larger towns |
| `build/pages.py` | Hand-written pages: home, Missouri facts, moving guide, visiting guide |
| `build/generate_site.py` | Templates for city/town, county, region, A-Z, ZIP and area-code pages; sitemap, robots, `.htaccess`, `_headers` |
| `build/site.css` | All styles |
| `build/sources/` | Raw data: Census (2010/2020, Vintage 2025, ZCTA relationship file), NCES schools, Wikidata, Wikipedia text, Commons photos |
| `build/data/` | Assembled data, county boundaries, `lastmod.json` (the date each page last changed, for the sitemap) |

## Small places kept out of Google

City pages for places under `SMALL_PLACE_POP` (500) people in both the 2020 Census and the latest estimate are tagged
`noindex, follow` and left out of `sitemap.xml`. They stay on the site and in its links. Change the line in `build/generate_site.py`.

## County maps and ZIP tables

`/counties/` prints every county's name on the map. The label spots (`build/data/county_labels.json`) and the two printable PDFs
(`build/static/downloads/`) come from `python3 build/make_county_maps.py` (needs reportlab). Run it only when shapes, names or seats change.
Places with more than 14 ZIP codes (Kansas City, St. Louis) get a "ZIP codes by county" table. The county split is the Census 2020
ZCTA-to-county file, saved for those ZIP codes in `build/data/zip_counties.json`. If another place passes 14, add its ZIP codes there.

## Blog

Articles live in `build/data/blog_articles.json` (metadata) and `build/blog_content/<slug>.html` (body); `build/blog.py`
builds `/blog/` and links articles from city pages and guides. A scheduled task publishes one researched article twice a week.
Rules: `docs/blog/WRITING-GUIDE.md`. Keyword backlog (OpenSEO research): `docs/blog/topics.md`. Gate: `python3 build/check_blog.py <slug>`.

## Lake levels

`/lakes/` and the Table Rock, Truman and Lake of the Ozarks pages are built by `build/lakes.py` from `build/data/lakes.json`.
The **Update lake levels** GitHub Action (`.github/workflows/lake-levels.yml`) runs `build/fetch_lakes.py` every day (hourly
U.S. Army Corps of Engineers readings), rebuilds `public/` and commits. A lake that can't be read keeps its last reading and date.
The Truman page adds a "why some sites differ" note by itself whenever the National Weather Service figure is 1 foot or more off.
Don't put live levels on other pages: it would change their sitemap date every day.

## Data refresh

The build container can't reach census.gov, NCES or Wikimedia, so all downloads run in the
**Refresh source data** GitHub Action (`.github/workflows/refresh-sources.yml`). It runs weekly, on changes to the
fetch/assemble scripts, or by hand from the Actions tab, then rebuilds `public/` and commits.
**Check links** (`.github/workflows/check-links.yml`) tests every outside link from GitHub's runners.

## Analytics

`GTM_ID` and `ANALYTICS_ID` at the top of `build/generate_site.py` are empty until Missouri's own Google Tag Manager
and GA4 IDs are set. The tag is added to every page only when `GTM_ID` is filled in.

## Hosting

- **Cloudflare:** Workers Builds deploys every push to `main` using `wrangler.jsonc`: the static site in `public/`,
  with `worker/index.js` sending www, http and non-slash URLs to https://missouriinformation.com and marking the
  workers.dev preview noindex. Add the custom-domain routes in `wrangler.jsonc` once the domain is a zone in Cloudflare.
- **Apache (VPS):** point the document root at `public/`. `public/.htaccess` handles https/www redirects and caching.
- **IndexNow:** the key file is `public/b7e2c94f1a3d4e8f9c6a2d5b8e1f4a7c.txt`.
