"""Draws build/static/assets/og-image.png, Missouri Information's 1200x630 share image (flag-blue palette).
Run: python3 build/make_og_image.py build/static/assets/og-image.png  (needs Pillow and DejaVu fonts)."""
import hashlib, sys
from PIL import Image, ImageDraw, ImageFont
S = 2; W, H = 1200 * S, 630 * S
img = Image.new('RGB', (W, H)); d = ImageDraw.Draw(img)
top, bot = (0x0d, 0x26, 0x43), (0x1f, 0x4a, 0x7c)
for y in range(H):
    t = y / H; d.line([(0, y), (W, y)], fill=tuple(round(a + (b - a) * t) for a, b in zip(top, bot)))
# Gateway Arch in gold, drawn before the hills so its feet sit behind them
import math
pts = []
for i in range(1201):
    x = -1 + 2 * i / 1200
    pts.append(((1066 + 82 * x) * S, (215 + 190 * (math.cosh(1.7 * x) - 1) / (math.cosh(1.7) - 1)) * S))
rad = 5.5 * S
for px, py in pts:
    d.ellipse([px - rad, py - rad, px + rad, py + rad], fill=(0xf2, 0xc8, 0x79))
# hills, same method as build/generate_site.py hills()
hsh = hashlib.sha256(b'og-image').digest() * 4; k = [0]
def r():
    k[0] += 1; return hsh[k[0] % len(hsh)] / 255
fills = ['#2a5381', '#3d6d9f', '#3f7a55', '#2f6145']
w, h, oy = 1200, 270, 360
def bez(p0, p1, p2, p3, n=24):
    return [tuple((1-t)**3*a + 3*(1-t)**2*t*b + 3*(1-t)*t**2*c + t**3*e for a, b, c, e in zip(p0, p1, p2, p3)) for t in (i / n for i in range(1, n + 1))]
for L in range(4):
    base = h * (0.10 + 0.24 * L); amp = h * (0.07 - 0.01 * L)
    x, cr = -40.0, []
    while x < w + 120:
        cr.append((x, base - amp * (0.25 + 0.75 * r()))); x += w * (0.07 + 0.08 * r())
    poly = [(0, h), cr[0]]
    for (x0, y0), (x1, y1) in zip(cr, cr[1:]):
        mx = (x0 + x1) / 2; poly += bez((x0, y0), (mx, y0), (mx, y1), (x1, y1))
    poly += [(w, h)]
    d.polygon([(px * S, (py + oy) * S) for px, py in poly], fill=fills[L])
d.rectangle([72 * S, 120 * S, 181 * S, 128 * S], fill='#d8394d')
B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; R = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
d.text((70 * S, 222 * S), 'Missouri Information', font=ImageFont.truetype(B, 74 * S), fill='#ffffff', anchor='ls')
d.text((72 * S, 285 * S), 'Every Missouri city, town and county', font=ImageFont.truetype(R, 35 * S), fill='#dbe5f0', anchor='ls')
d.text((72 * S, 324 * S), 'Population, ZIP codes, schools, weather, moving and travel guides', font=ImageFont.truetype(R, 23 * S), fill='#f2c879', anchor='ls')
img.resize((1200, 630), Image.LANCZOS).save(sys.argv[1], optimize=True)
