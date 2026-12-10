"""Render gbp-post.html to /assets/img/bac-calculator-gbp-post.jpg (1200x900, for Google Business Profile posts)."""
import os
from playwright.sync_api import sync_playwright
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'static', 'assets', 'img', 'bac-calculator-gbp-post.jpg')
tmp = os.path.join(HERE, '_gbp.png')
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1200, 'height': 900}, device_scale_factor=2)
    pg.goto('file://' + os.path.join(HERE, 'gbp-post.html')); pg.wait_for_timeout(600)
    pg.screenshot(path=tmp); b.close()
Image.open(tmp).convert('RGB').resize((1200, 900), Image.LANCZOS).save(OUT, 'JPEG', quality=88, optimize=True, progressive=True)
os.remove(tmp); print(OUT, os.path.getsize(OUT))
