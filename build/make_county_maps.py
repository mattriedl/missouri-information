"""Works out where each county name fits on the Missouri county map and draws the two printable maps.

Writes  build/data/county_labels.json                                  label spots used on /counties/ (1000 x 900 map)
        build/static/downloads/missouri-county-map-names.pdf           US Letter, county names
        build/static/downloads/missouri-county-map-county-seats.pdf    US Letter, county names and seats
Run by hand after changing the county shapes, names or seats: python3 build/make_county_maps.py  (needs reportlab).
The site build itself only reads the results, so it still needs nothing beyond Python."""
import json, math, os, sys
from reportlab.pdfgen import canvas
from reportlab.pdfbase.pdfmetrics import stringWidth
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import generate_site as g  # noqa: E402

BOLD, REG = 'Helvetica-Bold', 'Helvetica'
STL = g.INDEPENDENT


def inside(x, y, ring):
    c = False
    for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c


def box_fits(cx, cy, w, h, ring):
    nx, ny = max(2, int(w / 3)), max(2, int(h / 3))
    pts = [(cx - w / 2 + w * i / nx, cy + s * h / 2) for i in range(nx + 1) for s in (-1, 1)]
    pts += [(cx + s * w / 2, cy - h / 2 + h * i / ny) for i in range(ny + 1) for s in (-1, 1)]
    return all(inside(x, y, ring) for x, y in pts)


def splits(name):
    p = name.split(' ')
    return [[name]] + ([[' '.join(p[:i]), ' '.join(p[i:])] for i in range(1, len(p))])


def place(ring, options, sizes, pad, dots=(), dot_r=0):
    """Largest text block that fits inside the ring. options: list of [(text, font, scale), ...]."""
    xs, ys = [p[0] for p in ring], [p[1] for p in ring]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    grid = sorted(((x0 + (x1 - x0) * i / 40, y0 + (y1 - y0) * j / 40) for i in range(1, 40) for j in range(1, 40)),
                  key=lambda p: math.hypot(p[0] - mx, p[1] - my))
    for s in sizes:
        for block in options:
            w = max(stringWidth(t, f, s * k) for t, f, k in block) * 1.04 + pad
            h = sum(s * k * 1.08 for _, _, k in block) + pad * .6
            if w > x1 - x0 or h > y1 - y0: continue
            for cx, cy in grid:
                if any(abs(dx - cx) < w / 2 + dot_r and abs(dy - cy) < h / 2 + dot_r for dx, dy in dots): continue
                if box_fits(cx, cy, w, h, ring): return s, block, cx, cy
    return None


def place_any(ring, options, sizes, pad, good, dots=(), dot_r=0):
    """Level text if it can be at least `good` in size, otherwise text turned to run up a narrow county."""
    got = place(ring, options, sizes, pad, dots, dot_r)
    if got and got[0] >= good: return (*got, 0)
    up = place([(-y, x) for x, y in ring], options, sizes, pad, [(-y, x) for x, y in dots], dot_r)
    if up and (not got or up[0] > got[0] + 1.5): return up[0], up[1], up[3], -up[2], 1
    return (*got, 0) if got else None


def rings(k, w, h):
    return [[g._xy(y, x, w, h) for x, y in r] for r in k['rings']]


def steps(a, b, d=.25):
    return [a - i * d for i in range(int((a - b) / d) + 1)]


def web_labels(w=1000, h=900):
    out = {}
    for k in g.GEO:
        if k['name'] == STL: continue
        r = max(rings(k, w, h), key=len)
        got = place_any(r, [[(t, BOLD, 1) for t in o] for o in splits(k['name'])], steps(13, 7), 3, 9)
        if not got: raise SystemExit(f'{k["name"]}: name does not fit')
        s, block, cx, cy, up = got
        out[k['name']] = {'x': round(cx, 1), 'y': round(cy, 1), 's': s, 'up': up, 't': [t for t, _, _ in block]}
    return out


def pdf(path, title, seats):
    W, H = 612, 792; mw, mh = 580, 522; ox, top = 16, H - 92
    c = canvas.Canvas(path, pagesize=(W, H), invariant=1)
    c.setTitle(title); c.setAuthor('Missouri Information'); c.setSubject('missouriinformation.com/counties/')
    c.setFont(BOLD, 21); c.drawCentredString(W / 2, H - 52, title)
    c.setFont(REG, 10); c.drawCentredString(W / 2, H - 70, '114 counties and the independent City of St. Louis')
    P = lambda x, y: (ox + x, top - y)
    small = []
    shapes = {k['name']: rings(k, mw, mh) for k in g.GEO}
    c.setLineWidth(.6); c.setStrokeGray(.35)
    for nm, rs in shapes.items():
        for r in rs:
            p = c.beginPath(); p.moveTo(*P(*r[0]))
            for q in r[1:]: p.lineTo(*P(*q))
            p.close(); c.setFillColorRGB(.965, .975, .99); c.drawPath(p, fill=1, stroke=1)
    c.setFillGray(0)
    for nm, rs in shapes.items():
        r = max(rs, key=len)
        if nm == STL:
            cx = sum(p[0] for p in r) / len(r); cy = sum(p[1] for p in r) / len(r)
            tx, ty = cx + 34, cy - 20
            c.setLineWidth(.5); c.setStrokeGray(0); c.line(*P(cx, cy), *P(tx - 2, ty)); c.setFont(BOLD, 7.5)
            c.drawString(*P(tx, ty + 2.5), 'City of St. Louis'); continue
        dots, seat = [], []
        if seats:
            seat = [g.COUNTY[nm]['seat']] + ([g.SECOND_SEAT[nm]] if nm in g.SECOND_SEAT else [])
            for s in seat:
                p = [x for x in g.PLACES if x['name'] == s and nm in [x['county']] + x.get('counties', [])]
                if len(p) != 1: raise SystemExit(f'{nm}: seat {s} matched {len(p)} places')
                dots.append(g._xy(p[0]['lat'], p[0]['lon'], mw, mh))
        base = [[(t, BOLD, 1) for t in o] for o in splits(nm)]
        opts = [b + [(t, REG, .9) for s in seat for t in o] for b in base for o in (splits(seat[0]) if len(seat) == 1 else [[None]])] if len(seat) == 1 else \
               [b + [(s, REG, .9) for s in seat] for b in base]
        got = place_any(r, opts, steps(8.5, 4.5), 2, 5.5, dots, 1.8) or place_any(r, opts, steps(6, 4), .4, 5.5, dots, 1)
        if not got: print(f'{nm}: label does not fit on the printed map'); continue
        s, block, cx, cy, up = got; small.append((s, nm))
        c.saveState(); c.translate(*P(cx, cy)); c.rotate(90 if up else 0)
        y = sum(s * k * 1.08 for _, _, k in block) / 2
        for t, f, k in block:
            y -= s * k * 1.08; c.setFont(f, s * k); c.drawCentredString(0, y + s * k * .27, t)
        c.restoreState()
        for d in dots: c.circle(*P(*d), 1.3, fill=1, stroke=0)
    c.setFont(REG, 9)
    if seats: c.drawCentredString(W / 2, 128, 'Bold: county. Below it: county seat, marked with a dot. Jackson County has two seats.')
    c.drawCentredString(W / 2, 112, 'Free to print and copy for school and personal use. missouriinformation.com/counties/')
    c.setFont(REG, 7.5); c.drawCentredString(W / 2, 98, 'County boundaries: U.S. Census Bureau.')
    c.save(); print(os.path.basename(path), 'smallest names:', sorted(small)[:6])


if __name__ == '__main__':
    json.dump(web_labels(), open(os.path.join(HERE, 'data', 'county_labels.json'), 'w'), indent=0, sort_keys=True)
    d = os.path.join(HERE, 'static', 'downloads'); os.makedirs(d, exist_ok=True)
    pdf(os.path.join(d, 'missouri-county-map-names.pdf'), 'Missouri County Map', False)
    pdf(os.path.join(d, 'missouri-county-map-county-seats.pdf'), 'Missouri County Map with County Seats', True)
