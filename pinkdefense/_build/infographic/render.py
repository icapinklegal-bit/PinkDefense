"""Render bac-infographic.html to /assets/img/bac-infographic-{1200.jpg,1200.webp,800.webp}."""
import os, sys
from playwright.sync_api import sync_playwright
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'static', 'assets', 'img')
src = os.path.join(HERE, 'bac-infographic.html')
tmp = os.path.join(HERE, '_render.png')
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1200, 'height': 2000}, device_scale_factor=2)
    pg.goto('file://' + src); pg.wait_for_timeout(500)
    h = pg.evaluate('document.documentElement.scrollHeight')
    print('content height', h)
    pg.screenshot(path=tmp, clip={'x': 0, 'y': 0, 'width': 1200, 'height': 2000})
    b.close()
im = Image.open(tmp).convert('RGB')
for w in (1200, 800):
    r = im.resize((w, int(w * 2000 / 1200)), Image.LANCZOS)
    r.save(os.path.join(OUT, f'bac-infographic-{w}.webp'), 'WEBP', quality=86, method=6)
    if w == 1200: r.save(os.path.join(OUT, 'bac-infographic-1200.jpg'), 'JPEG', quality=86, optimize=True, progressive=True)
os.remove(tmp)
print('ok')
