"""Missouri lakes section: /lakes/ (levels at 13 lakes) and a level page each for Table Rock, Truman and Lake of the Ozarks.

Numbers come from build/data/lakes.json, refreshed daily by build/fetch_lakes.py (U.S. Army Corps of Engineers readings).
`daily` holds one median level per day since Jan 1, 2016; every average, high and low on the pages is worked out from it."""
import json, os, statistics
from datetime import date, datetime, timedelta

DATA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'lakes.json'), encoding='utf-8'))
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


# ---------------------------------------------------------------- pool levels that change with the season (Corps, Little Rock District)
def _curve(points):
    """points = [((month, day), feet)...] covering the year; straight lines in between."""
    def f(d):
        xs = [((date(2023, m, dd) - date(2023, 1, 1)).days, v) for (m, dd), v in points]
        x = (date(2023, d.month, min(d.day, 28) if d.month == 2 else d.day) - date(2023, 1, 1)).days
        for (a, va), (b, vb) in zip(xs, xs[1:]):
            if a <= x <= b: return va + (vb - va) * (x - a) / (b - a) if b > a else vb
        return xs[-1][1]
    return f


POOL = {
    'table-rock-lake': _curve([((1, 1), 915), ((4, 30), 915), ((5, 1), 916), ((6, 1), 917), ((11, 30), 917), ((12, 1), 915), ((12, 31), 915)]),
    'truman-lake': lambda d: 706,
    'lake-of-the-ozarks': lambda d: 660,
    'Bull Shoals Lake': _curve([((1, 1), 659), ((4, 30), 659), ((5, 1), 660), ((5, 15), 662), ((6, 15), 662), ((7, 15), 661), ((9, 30), 661), ((10, 1), 659), ((12, 31), 659)]),
    'Clearwater Lake': _curve([((1, 1), 494), ((4, 30), 494), ((5, 1), 498), ((6, 1), 498), ((9, 15), 496.5), ((10, 8), 494), ((12, 31), 494)]),
    'Stockton Lake': lambda d: 867, 'Pomme de Terre Lake': lambda d: 839, 'Mark Twain Lake': lambda d: 606,
    'Smithville Lake': lambda d: 864.2, 'Long Branch Lake': lambda d: 791, 'Longview Lake': lambda d: 891, 'Blue Springs Lake': lambda d: 802,
}
OTHER = [  # name, nearest town with a page, what it dams, Corps page
    ('Stockton Lake', 'stockton', 'Sac River', 'nwk/locations/ston'), ('Pomme de Terre Lake', 'hermitage', 'Pomme de Terre River', 'nwk/locations/podt'),
    ('Mark Twain Lake', 'perry', 'Salt River', 'mvs/locations/mark%20twain%20lk'), ('Bull Shoals Lake', 'theodosia', 'White River', 'swl/locations/bull_shoals_dam'),
    ('Wappapello Lake', 'poplar-bluff', 'St. Francis River', 'mvs/locations/wappapello%20lk'), ('Clearwater Lake', 'piedmont', 'Black River', 'swl/locations/clearwater_dam'),
    ('Smithville Lake', 'smithville', 'Little Platte River', 'nwk/locations/smie'), ('Long Branch Lake', 'macon', 'East Fork of the Little Chariton River', 'nwk/locations/lngb'),
    ('Longview Lake', 'lees-summit', 'Little Blue River', 'nwk/locations/lgvm'), ('Blue Springs Lake', 'blue-springs', 'East Fork of the Little Blue River', 'nwk/locations/bspm')]
CORPS = 'https://water.usace.army.mil/overview/'

LAKES = {
    'table-rock-lake': {
        'name': 'Table Rock Lake', 'the': 'Table Rock Lake', 'pool_name': 'normal pool', 'flood': 931,
        'towns': ['branson', 'indian-point', 'kimberling-city', 'branson-west', 'reeds-spring', 'shell-knob', 'eagle-rock', 'blue-eye', 'hollister'], 'counties': ['Stone', 'Taney', 'Barry'],
        'title': 'Table Rock Lake Level Today: Water Level, Chart & History', 'h1': 'Table Rock Lake level',
        'desc': ('Table Rock Lake level today from the Corps of Engineers, how far it is from normal pool, a 12-month chart, monthly averages, and yearly highs and lows.',)},
    'truman-lake': {
        'name': 'Truman Lake', 'the': 'Truman Lake', 'pool_name': 'normal pool', 'flood': 739.6,
        'towns': ['warsaw', 'clinton', 'osceola', 'tightwad', 'deepwater', 'lowry-city', 'lincoln'], 'counties': ['Benton', 'Henry', 'St. Clair'],
        'title': 'Truman Lake Level Today: Water Level, Chart & History', 'h1': 'Truman Lake level',
        'desc': ('Truman Lake level today from the Corps of Engineers, how far it is from the normal 706 feet, a 12-month chart, monthly averages, and yearly highs and lows.',)},
    'lake-of-the-ozarks': {
        'name': 'Lake of the Ozarks', 'the': 'the Lake of the Ozarks', 'pool_name': 'full pool', 'flood': 665,
        'towns': ['lake-ozark', 'osage-beach', 'camdenton', 'sunrise-beach', 'laurie', 'gravois-mills', 'linn-creek', 'village-of-four-seasons', 'warsaw'], 'counties': ['Camden', 'Miller', 'Morgan', 'Benton'],
        'title': 'Lake of the Ozarks Water Level Today: Chart & Drawdown', 'h1': 'Lake of the Ozarks water level',
        'desc': ('Lake of the Ozarks water level today at Bagnell Dam, feet below full pool, a 12-month chart, the winter drawdown explained, and yearly highs and lows.',)},
}
PHOTO = {
    'table-rock-lake': ('https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e3/Lake_Taneycomo_-_Table_Rock_Dam.jpg/960px-Lake_Taneycomo_-_Table_Rock_Dam.jpg', 960, 651,
                        'Table Rock Dam above Lake Taneycomo, seen from the overlook on Route 165', 'Tequask', 'CC BY-SA 4.0', 'https://commons.wikimedia.org/wiki/File:Lake_Taneycomo_-_Table_Rock_Dam.jpg'),
    'lake-of-the-ozarks': ('https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1f/Lake_of_the_Ozarks_47_mile_marker_-_panoramio.jpg/960px-Lake_of_the_Ozarks_47_mile_marker_-_panoramio.jpg', 960, 720,
                           'The Lake of the Ozarks at the 47 mile marker', 'Mike Trinastich', 'CC BY-SA 3.0', 'https://commons.wikimedia.org/wiki/File:Lake_of_the_Ozarks_47_mile_marker_-_panoramio.jpg'),
}
TOWN_LAKES = {}
for _k, _v in LAKES.items():
    for _s in _v['towns']: TOWN_LAKES.setdefault(_s, []).append(_k)


# ---------------------------------------------------------------- numbers
def ft(v): return f'{v:,.1f}'
def nice(d): return f'{MONTHS[d.month - 1]} {d.day}, {d.year}'
def when(iso):
    t = datetime.fromisoformat(iso); h = t.hour % 12 or 12
    return f'{t.strftime("%A")}, {nice(t.date())}, {h} {"a.m." if t.hour < 12 else "p.m."} Central'


def gap(diff, pool_name):
    """'6.5 feet below normal pool'"""
    if abs(diff) < 0.05: return f'right at {pool_name}'
    a = ft(abs(diff)); return f'{a} {"foot" if a == "1.0" else "feet"} {"above" if diff > 0 else "below"} {pool_name}'


def change(v):
    if v is None: return 'not available'
    if abs(v) < 0.05: return 'no change'
    return f'{"up" if v > 0 else "down"} {ft(abs(v))} ft'


def series(key):
    m = DATA['main'][key]; s = date.fromisoformat(m['start'])
    return [(s + timedelta(days=i), v) for i, v in enumerate(m['daily']) if v is not None]


def stats(key):
    s = series(key); last = s[-1][0]; full = last.year - 1          # averages use complete years only
    by_m = {m: [v for d, v in s if d.month == m and d.year <= full] for m in range(1, 13)}
    years = {}
    for d, v in s: years.setdefault(d.year, []).append((v, d))
    return {'series': s, 'full': full, 'typ': {m: (statistics.median(v), min(v), max(v)) for m, v in by_m.items()},
            'years': {y: (max(v, key=lambda x: x[0]), min(v, key=lambda x: x[0])) for y, v in years.items()},
            'hi': max(s, key=lambda x: x[1]), 'lo': min(s, key=lambda x: x[1])}


def chart(key, st, name):
    """12-month line with the pool level (dashed) and the ten-year typical level for each month (grey)."""
    end = st['series'][-1][0]; begin = end - timedelta(days=365); pts = [(d, v) for d, v in st['series'] if d >= begin]
    W, H, L, R, T, B = 720, 300, 46, 10, 14, 34
    typ = [(d, st['typ'][d.month][0]) for d in (begin + timedelta(days=i) for i in range(366))]
    pool = [(d, POOL[key](d)) for d, _ in typ]
    lo = min(v for s in (pts, typ, pool) for _, v in s); hi = max(v for s in (pts, typ, pool) for _, v in s)
    step = next(s for s in (1, 2, 5, 10, 20) if (hi - lo) / s <= 6)
    y0 = int(lo // step) * step; y1 = (int(hi // step) + 1) * step
    X = lambda d: L + (d - begin).days / 365 * (W - L - R)
    Y = lambda v: T + (y1 - v) / (y1 - y0) * (H - T - B)
    path = lambda s: 'M' + 'L'.join(f'{X(d):.1f} {Y(v):.1f}' for d, v in s)
    grid = ''.join(f'<line x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" class="lk-g"/><text x="{L - 7}" y="{Y(v) + 4:.1f}" text-anchor="end">{v}</text>' for v in range(y0, y1 + 1, step))
    firsts = [d for d, _ in typ if d.day == 1]
    grid += ''.join(f'<text x="{X(d):.1f}" y="{H - 12}" text-anchor="middle"{" class=\"lk-alt\"" if i % 2 else ""}>{MONTHS[d.month - 1][:3]}</text>' for i, d in enumerate(firsts) if X(d) < W - 16)
    ex, ev = pts[-1]
    return (f'<figure class="lk-chart"><svg viewBox="0 0 {W} {H}" role="img" aria-label="{name} level from {nice(begin)} to {nice(end)}: from {ft(pts[0][1])} to {ft(ev)} feet">'
            f'{grid}<path d="{path(typ)}" class="lk-typ"/><path d="{path(pool)}" class="lk-pool"/><path d="{path(pts)}" class="lk-line"/>'
            f'<circle cx="{X(ex):.1f}" cy="{Y(ev):.1f}" r="4.5" class="lk-dot"/></svg>'
            f'<figcaption><span class="k1">Lake level</span><span class="k2">{LAKES[key]["pool_name"].capitalize()}</span><span class="k3">Typical for the month, 2016 to {st["full"]}</span>'
            f'<small>Feet above sea level, one reading per day, {nice(begin)} to {nice(end)}.</small></figcaption></figure>')


def level_card(key):
    L, lt = LAKES[key], DATA['main'][key]['latest']; d = date.fromisoformat(lt['time'][:10]); pool = POOL[key](d)
    return (f'<div class="lk-now" data-lk="{lt["time"]}"><p class="lk-big"><b>{ft(lt["level"])}</b> feet</p><p class="lk-gap">{gap(lt["level"] - pool, L["pool_name"])} ({pool:g} feet{" at this time of year" if key == "table-rock-lake" else ""})</p>'
            f'<dl><div><dt>Past 24 hours</dt><dd>{change(lt["d1"])}</dd></div><div><dt>Past 7 days</dt><dd>{change(lt["d7"])}</dd></div><div><dt>Room below flood-pool top</dt><dd>{ft(L["flood"] - lt["level"])} ft</dd></div></dl>'
            f'<p class="src">Reading from {when(lt["time"])}. This page updates daily.</p></div>')


STALE_JS = ("<script>(function(){document.querySelectorAll('[data-lk]').forEach(function(el){var a=(Date.now()-new Date(el.dataset.lk+':00-06:00'))/864e5;"
            "if(a>2){var p=document.createElement('p');p.className='lk-old';p.textContent='This reading is '+Math.floor(a)+' days old. Check the official source linked below for the latest level.';el.appendChild(p)}})})();</script>")
CSS = ('<style>.lk-now{border:1px solid var(--line);border-top:4px solid var(--sage);border-radius:8px;background:#fff;padding:18px 20px;font-family:var(--head);margin:1rem 0}'
       '.lk-now p{margin:0}.lk-big{font-size:1.2rem;color:var(--mute)}.lk-big b{font-size:clamp(2.6rem,9vw,3.6rem);line-height:1.05;font-weight:800;color:var(--night);letter-spacing:-.02em}'
       '.lk-now .lk-gap{font-weight:700;font-size:1.1rem;color:var(--dusk);margin:.2rem 0 1rem}.lk-now dl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;border-top:1px solid var(--line);padding:12px 0}'
       '.lk-now dt{font-size:.85rem;color:var(--mute)}.lk-now dd{margin:0;font-weight:800;color:var(--night)}.lk-now .lk-old{margin-top:10px;padding:10px 12px;background:#fff4dc;border-radius:6px;font-weight:600}'
       '.lk-d{white-space:nowrap}.lk-chart{margin:1rem 0}.lk-chart svg{width:100%;height:auto;display:block}.lk-chart text{font:500 13px var(--head);fill:var(--mute)}.lk-g{stroke:var(--line)}'
       '.lk-line{fill:none;stroke:var(--sage-d);stroke-width:2.6;stroke-linejoin:round}.lk-pool{fill:none;stroke:var(--dusk);stroke-width:1.8;stroke-dasharray:7 5}.lk-typ{fill:none;stroke:#8c99a8;stroke-width:1.6}.lk-dot{fill:var(--sage-d);stroke:#fff;stroke-width:2}'
       '.lk-chart figcaption{font:600 .88rem/1.5 var(--head);display:flex;flex-wrap:wrap;gap:4px 20px}.lk-chart figcaption small{flex-basis:100%;font-weight:400;color:var(--mute)}'
       '.lk-chart span::before{content:"";display:inline-block;width:22px;vertical-align:middle;margin-right:7px;border-top:3px solid var(--sage-d)}.lk-chart .k2::before{border-top:2px dashed var(--dusk)}.lk-chart .k3::before{border-top:2px solid #8c99a8}'
       '@media(max-width:640px){.lk-now dl{grid-template-columns:1fr 1fr}.lk-chart text{font-size:19px}.lk-alt{display:none}}</style>')


# ---------------------------------------------------------------- text that differs by lake
def lake_text(key, st, c):
    """(intro, [(elevation, meaning)...], 'how it works' section, extra FAQ, sources)"""
    a = c['a_ext']; lt = DATA['main'][key]['latest']; hi, lo = st['hi'], st['lo']; typ = st['typ']
    if key == 'table-rock-lake':
        intro = ('Table Rock Lake is the reservoir behind Table Rock Dam on the White River, southwest of Branson. The Corps of Engineers runs the dam, and the lake rises and falls with rain, power generation and flood storage.')
        table = [('931', 'Top of the flood pool. The lake spreads to about 52,000 acres.'), ('917', 'Normal pool, June through November'), ('915', 'Normal pool, December through April. The lake covers about 42,400 acres.'), ('881', 'Bottom of the power pool')]
        how = ('<h2 id="how">Why the level changes</h2><p>Table Rock is one of a chain of Corps reservoirs on the upper White River, along with Beaver Lake upstream and Bull Shoals Lake downstream. The Corps holds back heavy rain in the space between normal pool and 931 feet, then lets it out through the turbines and, when needed, the spillway gates.</p>'
               '<p>The target itself moves: 915 feet from December through April, 916 to 917 during May, and 917 feet from June through November. That is why a reading of 915 can be right on target in winter and two feet low in July. Some websites compare against one figure all year.</p>'
               f'<p>Big swings can come fast. On April 29, 2017 the lake averaged 920.6 feet; two days later it was at {ft(hi[1])}, its highest daily level since 2016. In dry stretches it falls slowly: the lowest was {ft(lo[1])} feet on {nice(lo[0])}.</p>'
               f'<h2 id="ramps">Boat ramps and docks at low water</h2><p>Ramps end at different depths, so some stop being usable before others as the lake drops, and docks may need to be moved out. Before you tow a boat, check the {a("https://corpslakes.erdc.dren.mil/visitors/projects.cfm?Id=M418030", "Corps list of Table Rock parks and ramps")}, which marks areas as open, partly open or closed.</p>')
        faq = [('What is the normal level of Table Rock Lake?', 'Normal pool is 915 feet above sea level from December through April and 917 feet from June through November, stepping up during May. The top of the flood pool is 931 feet.', None),
               ('How big is Table Rock Lake?', 'At 915 feet the lake covers about 42,400 acres with about 715 miles of shoreline, according to a 2020 U.S. Geological Survey mapping study. At the top of the flood pool, 931 feet, it covers about 52,000 acres.', None)]
        src = [('U.S. Army Corps of Engineers, Little Rock District: Table Rock Lake hourly data and seasonal pool', 'https://www.swl-wc.usace.army.mil/pages/data/tabular/htm/tabrock.htm'), ('Corps of Engineers: Table Rock Dam water data', CORPS + 'swl/locations/table_rock_dam'),
               ('U.S. Geological Survey: Table Rock Lake surface area and capacity, 2020', 'https://pubs.usgs.gov/publication/sim3499/full')]
    elif key == 'truman-lake':
        intro = ('Truman Lake, officially Harry S. Truman Reservoir, is held back by Truman Dam on the Osage River just northwest of Warsaw. It is Missouri&rsquo;s largest flood-control reservoir, so its level can climb far above normal in a wet spring.')
        table = [('739.6', 'Top of the flood pool. The lake can spread to more than 200,000 acres.'), ('706', 'Normal pool. The lake covers about 55,600 acres.'), ('692.3', 'Crest of the dam&rsquo;s spillway'), ('626', 'Old riverbed at the dam')]
        how = ('<h2 id="how">Why the level changes</h2><p>Truman Dam was built mainly for flood control. In heavy rain the Corps stores water behind it to protect the lower Osage, Missouri and Mississippi rivers, then releases it over weeks. Small day-to-day changes come from power generation, since the plant runs mostly when electricity demand peaks.</p>'
               f'<p>The difference between seasons is large. The typical May level since 2016 is {ft(typ[5][0])} feet, but the typical October level is {ft(typ[10][0])}. In June 2019 the lake reached {ft(hi[1])} feet, at the very top of its flood pool and more than 33 feet above normal.</p>'
               '<p>Water released from Truman flows straight into the <a href="/lakes/lake-of-the-ozarks/">Lake of the Ozarks</a>. The Corps coordinates releases with Ameren Missouri, which runs Bagnell Dam, but says it does not operate Truman to hold the lower lake at a set level.</p>')
        nw = DATA.get('nws_truman'); same = nw and next((v for d, v in reversed(st['series']) if d.isoformat() == nw['date']), None)
        if same and abs(same - nw['level']) >= 1:
            how += (f'<h2 id="mismatch">Why some sites show a different Truman Lake level</h2><p>On {nice(date.fromisoformat(nw["date"]))}, the National Weather Service&rsquo;s daily lake summary listed Truman at {ft(nw["level"])} feet, while the Corps of Engineers, which runs the dam, had it at {ft(same)}. '
                    'Many lake-level websites and apps repeat the weather service figure. ' + ('The gap opened on October 29, 2026, when the weather service number dropped about two feet overnight and the Corps reading did not. ' if nw['date'] < '2027-07-01' and nw['level'] < same else '') + 'We use the Corps reading.</p>')
        faq = [('What is the normal level of Truman Lake?', 'Normal pool is 706 feet above sea level. The top of the flood pool is 739.6 feet, so the lake is built to rise more than 33 feet above normal to hold back floods.', None),
               ('How deep is Truman Lake?', 'At normal pool the water is about 80 feet deep at the dam, the difference between the 706-foot surface and the 626-foot streambed listed by the Corps of Engineers. Most of the lake is shallower.', None),
               ('How big is Truman Lake?', 'Truman Lake covers about 55,600 acres at its normal level of 706 feet. At the top of the flood pool it can spread to more than 200,000 acres.', None)]
        src = [('U.S. Army Corps of Engineers, Kansas City District: Truman Dam water data', CORPS + 'nwk/locations/hast'), ('Corps of Engineers: Learn about Harry S. Truman Lake (archived)', 'https://webarchive.library.unt.edu/web/20130216202300/http://www.nwk.usace.army.mil/Locations/DistrictLakes/HarrySTrumanLake/Learnaboutthelake.aspx'),
               ('National Inventory of Dams: Harry S. Truman Dam', 'https://nid.sec.usace.army.mil/nid/#/dams/system/MO20725/summary'), ('Corps of Engineers: Osage River basin operations and Truman Reservoir', 'https://www.dvidshub.net/news/266214/water-management-overview-osage-river-basin-operations-and-rainfall-events-harry-s-truman-reservoir')]
        if same and abs(same - nw['level']) >= 1: src.append(('National Weather Service Springfield: daily hydrologic summary', 'https://forecast.weather.gov/product.php?site=SGF&issuedby=SGF&product=RVA'))
    else:
        intro = ('The Lake of the Ozarks is held back by Bagnell Dam on the Osage River, which Ameren Missouri runs as a hydroelectric plant. The level is steady through summer, then drops several feet every winter on purpose.')
        lows = [v[1] for y, v in st['years'].items() if y <= st['full']]
        table = [('665', 'Top of the flood pool'), ('660', 'Full pool. Summer levels usually run between 659 and 660.'), ('654', 'Ameren&rsquo;s usual winter drawdown target'), ('650', 'Lowest level the federal license allows in normal conditions (645 in an emergency)')]
        how = ('<h2 id="drawdown">The winter drawdown</h2><p>Each winter Ameren Missouri gradually lowers the lake to about 654 feet, six feet below full. The empty space helps absorb spring rain. Ameren adjusts the pace for weather and power demand, so there is no fixed calendar date, and it has said levels as low as 651 feet are possible.</p>'
               f'<p>The record shows when to expect it. Since 2016 the typical level is {ft(typ[1][0])} feet in January, {ft(typ[2][0])} in February and {ft(typ[3][0])} in March, the lowest month. It is back to {ft(typ[5][0])} in May and {ft(typ[6][0])} in June. In every year from 2016 through {st["full"]}, the lowest day fell between {nice(min(lows, key=lambda x: (x[1].month, x[1].day))[1]).rsplit(",", 1)[0]} and {nice(max(lows, key=lambda x: (x[1].month, x[1].day))[1]).rsplit(",", 1)[0]}.</p>'
               '<p><strong>If you own a dock:</strong> before the drawdown, check that cables and ramps have enough slack and that the dock won&rsquo;t settle on the bottom or on a slope. In spring, watch for the lake coming back up.</p>'
               '<h2 id="how">What else moves the level</h2><p>Water released from <a href="/lakes/truman-lake/">Truman Lake</a>, just upstream, flows into the Lake of the Ozarks, so a wet spring in western Missouri can raise it days later. Ameren&rsquo;s hour-to-hour power generation causes smaller changes, usually a few tenths of a foot.</p>'
               f'<p>Even so, this lake stays in a narrow band. Its highest daily level since 2016 was {ft(hi[1])} feet on {nice(hi[0])}, during major flooding, and its lowest was {ft(lo[1])} on {nice(lo[0])}.</p>')
        faq = [('What is full pool at the Lake of the Ozarks?', 'Full pool is 660 feet above sea level, measured at Bagnell Dam. In summer the lake usually runs between 659 and 660 feet.', None),
               ('When is the Lake of the Ozarks lowered in winter?', f'Ameren Missouri draws the lake down gradually over the winter to about 654 feet. Since 2016 the lowest levels have usually come in February, March or early April, and the lake is typically back near {ft(typ[5][0])} feet in May.', None),
               ('How deep is the Lake of the Ozarks?', 'Ameren Missouri puts the deepest point at a little more than 100 feet. At Bagnell Dam, the Corps of Engineers lists the old streambed at 547 feet above sea level, about 113 feet below full pool.', None),
               ('Is there a phone number for the lake level?', 'Yes. Ameren Missouri has a recorded daily lake level report at 573-365-9205.', None)]
        src = [('U.S. Army Corps of Engineers, Kansas City District: Bagnell Dam water data', CORPS + 'nwk/locations/bagl'), ('Ameren Missouri: Lake of the Ozarks', 'https://www.ameren.com/lakeoftheozarks'),
               ('Ameren Missouri: how the lake level fluctuates', 'https://www.ameren.com/missouri/home-old/residential/lake-of-the-ozarks/fluctuation'), ('Ameren Missouri: Bagnell Dam facts', 'https://ameren.com/missouri/lake-of-the-ozarks/bagnell-dam'),
               ('Ameren Missouri: advice to dock owners on winter lake levels', 'https://ameren.mediaroom.com/news-releases?item=1246'), ('KY3: winter drawdown notice, December 2026', 'https://www.ky3.com/2026/12/16/ameren-missouri-urges-dock-owners-prepare-lake-ozarks-winter-drawdown/')]
    return intro, table, how, faq, src


# ---------------------------------------------------------------- pages
def lake_page(key, c):
    L = LAKES[key]; e = c['e']; st = stats(key); lt = DATA['main'][key]['latest']; d = date.fromisoformat(lt['time'][:10]); pool = POOL[key](d)
    path = f'/lakes/{key}/'; intro, elev, how, faq, src = lake_text(key, st, c); typ = st['typ'][d.month][0]
    g = gap(lt['level'] - pool, L['pool_name']); Name = L['the'][0].upper() + L['the'][1:]
    vs = lt['level'] - typ; mon = MONTHS[d.month - 1]
    lead = (f'<p><strong>{Name} is at {ft(lt["level"])} feet above sea level, {g}.</strong> ' + (f'That is about average for {mon}.' if abs(vs) < 0.3 else f'That is {ft(abs(vs))} feet {"higher" if vs > 0 else "lower"} than a typical {mon} day since 2016.') + f'</p><p>{intro}</p>')
    faq = [(f'What is the water level at {L["the"]} today?', f'{Name} was at {ft(lt["level"])} feet above sea level on {when(lt["time"])}, {g}.', None)] + faq + [
        (f'What is the highest {L["the"]} has been in recent years?', f'The highest daily level since the start of 2016 was {ft(st["hi"][1])} feet on {nice(st["hi"][0])}. The lowest was {ft(st["lo"][1])} feet on {nice(st["lo"][0])}.', None)]
    faq_html, faq_ld = c['faq_block'](faq, f'{e(L["name"])}: common questions')
    elev_t = '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Feet</th><th>What it means</th></tr></thead><tbody>' + ''.join(f'<tr><td><strong>{a}</strong></td><td>{b}</td></tr>' for a, b in elev) + '</tbody></table></div>'
    this = {}
    for dd, v in st['series']:
        if dd.year == d.year: this.setdefault(dd.month, []).append(v)
    mon_t = (f'<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Month</th><th class="r">Typical</th><th class="r">Lowest</th><th class="r">Highest</th><th class="r">{d.year}</th></tr></thead><tbody>'
             + ''.join(f'<tr><td>{MONTHS[m - 1]}</td>' + ''.join(f'<td class="r">{ft(v)}</td>' for v in st['typ'][m]) + f'<td class="r">{ft(statistics.median(this[m])) if m in this else "&ndash;"}</td></tr>' for m in range(1, 13)) + '</tbody></table></div>')
    short = lambda x: f'{MONTHS[x.month - 1][:3]} {x.day}'
    yr_t = ('<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Year</th><th class="r">High (feet)</th><th>Date</th><th class="r">Low (feet)</th><th>Date</th></tr></thead><tbody>'
            + ''.join(f'<tr><td>{y}{" so far" if y == d.year else ""}</td><td class="r">{ft(h[0])}</td><td class="lk-d">{short(h[1])}</td><td class="r">{ft(l[0])}</td><td class="lk-d">{short(l[1])}</td></tr>' for y, (h, l) in sorted(st['years'].items(), reverse=True)) + '</tbody></table></div>')
    fig = ''
    if key in PHOTO:
        s, w, h, alt, who, lic, page = PHOTO[key]
        fig = f'<figure class="photo"><img src="{s}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"><figcaption>{e(alt)}. <small>Photo: {c["a_ext"](page, e(who))}, {lic}, via Wikimedia Commons</small></figcaption></figure>'
    by = {p['slug']: p for p in c['PLACES']}
    towns = '<ul class="near">' + ''.join(f'<li>{c["plink"](by[s])}<span>{e(c["county_label"](by[s]["county"]))}, pop. {c["n"](by[s]["pop2020"])}</span></li>' for s in L['towns']) + '</ul>'
    counties = ', '.join(f'<a href="/counties/{c["slug"](x)}/">{e(x)} County</a>' for x in L['counties'])
    others = ''.join(f'<li><a href="/lakes/{k}/">{e(v["name"])} level</a></li>' for k, v in LAKES.items() if k != key) + '<li><a href="/lakes/">All Missouri lake levels</a></li>'
    toc = [('Level today', 'today'), ('12-month chart', 'chart'), ('What the numbers mean', 'elevations')] + ([('Winter drawdown', 'drawdown')] if 'id="drawdown"' in how else []) + [('Why it changes', 'how')] \
        + ([('Boat ramps', 'ramps')] if 'id="ramps"' in how else []) + ([('Why sites differ', 'mismatch')] if 'id="mismatch"' in how else []) + [('By month', 'months'), ('By year', 'years'), ('Nearby towns', 'towns'), ('FAQ', 'faq'), ('Sources', 'sources')]
    crumbs = [('Home', '/'), ('Lakes', '/lakes/'), (L['name'], path)]
    ld = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': L['title'], 'url': c['BASE_URL'] + path, 'dateModified': lt['time'][:10],
          'about': {'@type': 'LakeBodyOfWater', 'name': L['name'], 'containedInPlace': {'@type': 'State', 'name': 'Missouri'}}}
    return (c['head'](L['title'], c['fit_desc'](*L['desc']), path, 'article', ld_objs=(ld, c['crumbs_ld'](crumbs), faq_ld)) + CSS + c['header']('/lakes/')
            + c['hero'](e(L['h1']), f'{ft(lt["level"])} feet, {g}', '', key, crumbs)
            + f'<main id="main" class="wrap page">{c["toc_html"](toc)}<div class="body prose"><h2 id="today">{e(L["name"])} level today</h2>{level_card(key)}{lead}'
            + f'<h2 id="chart">{e(L["name"])} level over the past 12 months</h2>{chart(key, st, e(L["name"]))}'
            + f'<h2 id="elevations">What the numbers mean</h2><p>Lake levels are given as the height of the water surface above sea level, not the depth of the lake.</p>{elev_t}{fig}{how}'
            + f'<h2 id="months">Typical level by month</h2><p>The first three columns cover every day from 2016 through {st["full"]}; &ldquo;typical&rdquo; is the middle value. The last column is the middle value for each month of {d.year}.</p>{mon_t}'
            + f'<h2 id="years">Highs and lows by year</h2>{yr_t}<p class="src">Worked out by Missouri Information from hourly Corps of Engineers readings, using one middle value per day, so a brief peak within a day can be slightly higher.</p>'
            + f'<h2 id="towns">Towns near {e(L["the"])}</h2>{towns}<p>County guides: {counties}.</p>'
            + faq_html + f'<h2>More lake levels</h2><ul class="links">{others}</ul>'
            + '<h2 id="sources">Sources</h2><ul class="links">' + ''.join(f'<li>{c["a_ext"](u, t)}</li>' for t, u in src) + '</ul>'
            + '<p class="src">Readings are provisional and can be corrected later. Don&rsquo;t rely on this page for flood safety or navigation; follow the National Weather Service and the agency that runs the dam.</p></div></main>'
            + STALE_JS + c['footer'](' Lake levels: U.S. Army Corps of Engineers.'))


def index_page(c):
    e = c['e']; by = {p['slug']: p for p in c['PLACES']}; rows = []; newest = max(m['latest']['time'] for m in DATA['main'].values())
    def row(name, link, lt, pool, town, river):
        diff = lt['level'] - pool if pool is not None else None
        return (f'<tr><td>{link}</td><td class="r"><strong>{ft(lt["level"])}</strong></td><td class="r">{f"{pool:g}" if pool is not None else "354.7 to 359.7"}</td>'
                f'<td class="r">{"varies" if diff is None else "0.0" if abs(diff) < 0.05 else f"{diff:+.1f}".replace("-", "&minus;")}</td><td>{change(lt["d7"])}</td><td>{c["plink"](by[town])}</td></tr>')
    for k, L in LAKES.items():
        lt = DATA['main'][k]['latest']; rows.append(row(L['name'], f'<a href="/lakes/{k}/"><strong>{e(L["name"])}</strong></a>', lt, POOL[k](date.fromisoformat(lt['time'][:10])), L['towns'][0], ''))
    for nm, town, river, corps in OTHER:
        lt = DATA['other'].get(nm)
        if not lt: continue
        rows.append(row(nm, c['a_ext'](CORPS + corps, e(nm)), lt, POOL[nm](date.fromisoformat(lt['time'][:10])) if nm in POOL else None, town, river))
        newest = max(newest, lt['time'])
    cards = ''
    for k, L in LAKES.items():
        lt = DATA['main'][k]['latest']; pool = POOL[k](date.fromisoformat(lt['time'][:10]))
        cards += (f'<li><a href="/lakes/{k}/"><b>{e(L["name"])}</b></a><span>{ft(lt["level"])} feet, {gap(lt["level"] - pool, L["pool_name"])}</span><p>'
                  + {'table-rock-lake': 'White River reservoir near Branson, about 42,400 acres at normal pool. See the chart, seasonal pool levels and highs and lows.',
                     'truman-lake': 'Missouri&rsquo;s largest flood-control reservoir, on the Osage River at Warsaw, about 55,600 acres at normal pool.',
                     'lake-of-the-ozarks': 'Ameren&rsquo;s lake behind Bagnell Dam. See the chart and how the winter drawdown works.'}[k] + '</p></li>')
    fq = [('Where do these lake levels come from?', 'From hourly readings published by the U.S. Army Corps of Engineers, which runs every dam in the table except Bagnell Dam at the Lake of the Ozarks. Ameren Missouri runs that one, and the Corps publishes its level too.', None),
          ('What does normal pool mean?', 'Normal pool is the level a lake\'s operator aims for when it isn\'t storing floodwater. At the Lake of the Ozarks the same idea is called full pool. Table Rock, Bull Shoals, Clearwater and Wappapello have targets that change with the season.', None),
          ('What is the largest lake in Missouri?', 'By surface area at normal level, Truman Lake at about 55,600 acres and the Lake of the Ozarks at about 86 square miles, or roughly 55,000 acres, are nearly the same size. When Truman fills its flood pool it is far larger, at more than 200,000 acres.', None),
          ('Does a lake level tell me how deep the water is?', 'No. It is the height of the water surface above sea level. A reading of 915 feet at Table Rock Lake does not mean the lake is 915 feet deep.', None)]
    faq_html, faq_ld = c['faq_block'](fq, 'Missouri lake levels: common questions')
    crumbs = [('Home', '/'), ('Lakes', '/lakes/')]; title = 'Missouri Lake Levels Today: Table Rock, Truman, Ozarks & More'
    desc = c['fit_desc']('Missouri lake levels today for 13 lakes, including Table Rock, Truman, Lake of the Ozarks, Stockton and Mark Twain, compared with normal pool.', 'Updated daily.')
    toc = [('All levels', 'levels'), ('Lake guides', 'guides'), ('Reading the table', 'reading'), ('FAQ', 'faq'), ('Sources', 'sources')]
    return (c['head'](title, desc, '/lakes/', ld_objs=({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'url': c['BASE_URL'] + '/lakes/', 'dateModified': newest[:10]}, c['crumbs_ld'](crumbs), faq_ld)) + CSS + c['header']('/lakes/')
            + c['hero']('Missouri lake levels', f'Water levels at {len(rows)} lakes, compared with normal', '', 'lakes', crumbs)
            + f'<main id="main" class="wrap page">{c["toc_html"](toc)}<div class="body prose"><h2 id="levels">Lake levels today</h2>'
            + f'<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Lake</th><th class="r">Level (ft)</th><th class="r">Normal (ft)</th><th class="r">Difference</th><th>Past 7 days</th><th>Nearby town</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>'
            + f'<p class="src" data-lk="{newest}">Latest reading {when(newest)}. Updated daily from the U.S. Army Corps of Engineers.</p>'
            + f'<h2 id="guides">Lake guides</h2><ul class="regions">{cards}</ul>'
            + '<h2 id="reading">How to read the table</h2><p>Levels are feet above sea level. &ldquo;Normal&rdquo; is the target for today&rsquo;s date, so it shifts through the year at Table Rock, Bull Shoals and Clearwater. Wappapello is held near 354.7 feet in winter and 359.7 in the recreation season.</p>'
            + '<p>A minus sign means the lake is below normal. That is common in dry spells, and at the Lake of the Ozarks it happens every winter by design. A lake well above normal is usually holding back floodwater.</p>'
            + faq_html + f'<h2 id="sources">Sources</h2><ul class="links"><li>{c["a_ext"]("https://water.usace.army.mil/", "U.S. Army Corps of Engineers: Access to Water")}</li><li>{c["a_ext"]("https://dnr.mo.gov/water/hows-water/monitoring-data/levels/lake", "Missouri Department of Natural Resources: lake level links")}</li></ul>'
            + '<p class="src">Readings are provisional. Don&rsquo;t rely on this page for flood safety or navigation.</p></div></main>' + STALE_JS + c['footer'](' Lake levels: U.S. Army Corps of Engineers.'))


def town_block(slug, e):
    """Link from a lakeside town's page. No live numbers here, so town pages don't change every day."""
    ks = TOWN_LAKES.get(slug)
    if not ks: return ''
    return '<h2 id="lake">Lake levels nearby</h2><p>' + ' and '.join(f'<a href="/lakes/{k}/">{e(LAKES[k]["name"])} level today</a>' for k in ks) + ', with a 12-month chart, normal pool and yearly highs and lows.</p>'
