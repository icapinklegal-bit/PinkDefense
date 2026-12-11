"""Local photo gallery (added 2026-12-11). All photos were taken by Ishmael Pink for the firm (May 2026).
One catalog drives: the image files' embedded metadata (built by the workspace script make_landmarks.py),
alt text, captions, the gallery page at /resources/houston-fort-bend-photo-gallery/, the photo rows on the
city pages ({{fig:loc-*}}), schema.org ImageObject data and the image sitemap.
Writing rule (same as p_local): no dashes or hyphens in visible text."""
from mk import P
import data_common as C

IMG = '/assets/img/places/'
GALLERY = '/resources/houston-fort-bend-photo-gallery/'
CJC_NOTE = 'Harris County Criminal Justice Center, 1201 Franklin St'

# slug, source file, (w, h) of the 1200 version, title (caption), alt/description, city, sublocation, date taken, keywords
def _ph(slug, src, size, title, alt, city, sub, date, kw):
    return dict(slug=slug, src=src, size=size, title=title, alt=alt, city=city, sub=sub, date=date, kw=kw)

PHOTOS = {p['slug']: p for p in [
    _ph('houston-skyline-post-houston-rooftop-garden', 'Houston Skyline from Post.heif', (1200, 900),
        'Downtown Houston skyline from the rooftop park at POST Houston',
        'Downtown Houston skyline behind purple wildflowers and a shallow pool in the rooftop park at POST Houston.',
        'Houston', 'POST Houston, 401 Franklin St', '2026-05-04T14:00:00', ['Houston skyline', 'downtown Houston', 'POST Houston']),
    _ph('houston-skyline-post-houston', 'Houston Skyline_.heif', (1200, 900),
        'Downtown Houston skyline from POST Houston',
        'Downtown Houston skyline under a blue sky with scattered clouds, seen from the rooftop at POST Houston.',
        'Houston', 'POST Houston, 401 Franklin St', '2026-05-04T14:00:09', ['Houston skyline', 'downtown Houston', 'POST Houston']),
    _ph('downtown-houston-rounded-glass-towers', 'Twin buildings Houston.heif', (1200, 1600),
        'Rounded glass towers in downtown Houston',
        'Two rounded blue glass office towers rising against a blue sky in downtown Houston.',
        'Houston', 'Downtown Houston', '2026-05-13T11:25:15', ['downtown Houston', 'Houston skyscrapers']),
    _ph('downtown-houston-circular-skybridge', 'Houston Downtown.heif', (1200, 1600),
        'Circular skybridge in downtown Houston',
        'A circular glass skybridge linking office towers, seen from above in downtown Houston.',
        'Houston', 'Downtown Houston', '2026-05-13T11:28:51', ['downtown Houston', 'Houston skyscrapers']),
    _ph('downtown-houston-curved-glass-tower', 'Houston Buildings.heif', (1200, 1600),
        'Curved glass tower in downtown Houston',
        'A tall curved glass skyscraper beside a dark brown tower and smaller office buildings in downtown Houston.',
        'Houston', 'Downtown Houston', '2026-05-04T14:19:04', ['downtown Houston', 'Houston skyscrapers']),
    _ph('downtown-houston-office-tower', 'Building with Augustin Car.heif', (1200, 1474),
        'Downtown Houston office tower',
        'A tall office tower with a grid of square windows, seen from a parking garage rooftop in downtown Houston, with an SUV parked nearby.',
        'Houston', 'Downtown Houston', '2026-05-13T11:25:23', ['downtown Houston', 'Houston skyscrapers']),
    _ph('downtown-houston-towers-from-rooftop', 'City Buildings with Augustin Car.heif', (1200, 1600),
        'Downtown Houston towers from a garage rooftop',
        'A gray SUV parked on a parking garage rooftop in downtown Houston, with office towers and a curved glass building behind it.',
        'Houston', 'Downtown Houston', '2026-05-13T11:24:33', ['downtown Houston', 'Houston skyscrapers']),
    _ph('sam-houston-monument-hermann-park', 'IMG_9306.HEIC', (1200, 1600),
        'Sam Houston Monument, Hermann Park',
        'Statue of Sam Houston on horseback atop a stone arch at Hermann Park in Houston, against a bright blue sky.',
        'Houston', 'Hermann Park', '2026-05-13T12:27:03', ['Sam Houston Monument', 'Hermann Park', 'Houston landmarks']),
    _ph('mcgovern-centennial-gardens-hermann-park', 'Hill_Fountain Houston park.heif', (1200, 1600),
        'McGovern Centennial Gardens, Hermann Park',
        'Water cascading down a terraced grass hill into a reflecting pool at McGovern Centennial Gardens in Hermann Park, Houston.',
        'Houston', 'McGovern Centennial Gardens, Hermann Park', '2026-05-13T12:14:49', ['Hermann Park', 'McGovern Centennial Gardens', 'Houston parks']),
    _ph('uptown-park-houston', 'Post Oak Town Center, Texas.jpg', (1200, 1600),
        'Uptown Park in the Uptown district',
        'The Uptown Park arch and fountain lit at night in the Uptown district of Houston, near Post Oak Boulevard.',
        'Houston', 'Uptown Park', '2026-05-09T20:44:39', ['Uptown Park', 'Uptown Houston', 'Galleria area', 'Post Oak']),
    _ph('sltx-sign-sugar-land-town-square', 'SLTX Sign.heif', (1200, 1600),
        'SLTX sign at Sugar Land Town Square',
        'Red marquee letters spelling SLTX lit up at night at Sugar Land Town Square in Sugar Land, Texas.',
        'Sugar Land', 'Sugar Land Town Square', '2026-05-05T21:28:06', ['Sugar Land', 'Sugar Land Town Square', 'Fort Bend County']),
    _ph('greetings-from-sugar-land-mural', 'Sugar Land Sign.heif', (1200, 976),
        'Greetings from Sugar Land mural',
        'Colorful mural reading Greetings from Sugar Land, The Sweetest City in Texas, painted on a roll up door at Sugar Land Town Square.',
        'Sugar Land', 'Sugar Land Town Square', '2026-05-05T21:30:09', ['Sugar Land', 'Sugar Land Town Square', 'Fort Bend County']),
    _ph('first-colony-mall-sugar-land', 'First Colony Sign Fort Bend.heif', (1200, 1600),
        'First Colony Mall, Sugar Land',
        'First Colony Mall sign on a dark wall beside a domed entrance tower lit in pink at night in Sugar Land, Texas.',
        'Sugar Land', 'First Colony Mall', '2026-05-05T21:34:16', ['First Colony Mall', 'Sugar Land', 'Fort Bend County']),
    _ph('fort-bend-county-bird-mural', 'Fort Bend, Texas Art.heif', (1200, 1600),
        'Bird mural in Fort Bend County',
        'A tall storefront painted with a bright mural of a crested bird, flowers, clouds and a sun, lit at night in Fort Bend County, Texas.',
        'Fort Bend County', None, '2026-05-05T21:14:06', ['Fort Bend County', 'public art', 'mural']),
    _ph('pearland-town-center-sign', 'Pearland, Texas Town Center(1).heif', (1200, 900),
        'Pearland Town Center sign',
        'The Pearland Town Center sign above a landscaped median at night in Pearland, Texas.',
        'Pearland', 'Pearland Town Center', '2026-05-10T21:25:44', ['Pearland', 'Pearland Town Center']),
    _ph('pearland-town-center-pavilion', 'Pearland, Texas Town Center.heif', (1200, 1600),
        'Pavilion at Pearland Town Center',
        'A lit open air pavilion with a Methodist sign at Pearland Town Center at night, Pearland, Texas.',
        'Pearland', 'Pearland Town Center', '2026-05-10T21:19:43', ['Pearland', 'Pearland Town Center']),
]}

# Courthouse photo already on the site (built with the court guides).
CJC = dict(slug='cjc', title='Harris County Criminal Justice Center',
           alt='The Harris County Criminal Justice Center tower at 1201 Franklin Street in downtown Houston against a blue sky.',
           city='Houston', sub=CJC_NOTE, date='2026-05-04T14:35:59')

STYLE = ('<style>.pgal{columns:3 210px;column-gap:16px;margin:22px 0 8px}.pgal.c2{columns:2 240px}'
         '.pgal .fig{display:block;margin:0 0 16px;break-inside:avoid}.pgal .fig figcaption{margin-top:8px}'
         '.pgal-note{font-size:.9rem;margin:0 0 22px}</style>')

def _pic(p):
    w, h = p['size']; b = IMG + p['slug']
    return (f'<picture><source type="image/webp" srcset="{b}-600.webp 600w, {b}-1200.webp 1200w" sizes="(max-width:760px) 100vw, 380px">'
            f'<img src="{b}-1200.jpg" width="{w}" height="{h}" alt="{C.esc(p["alt"])}" loading="lazy" decoding="async"></picture>')

def _cjc_pic():
    b = '/assets/img/harris-county-criminal-justice-center'
    return (f'<picture><source type="image/webp" srcset="{b}-600.webp 600w, {b}-900.webp 900w" sizes="(max-width:760px) 100vw, 380px">'
            f'<img src="{b}-900.jpg" width="900" height="1200" alt="{C.esc(CJC["alt"])}" loading="lazy" decoding="async"></picture>')

def _fig(slug):
    if slug == 'cjc':
        return (f'<figure class="fig"><a class="fig-img" href="/assets/img/harris-county-criminal-justice-center-900.jpg">{_cjc_pic()}</a>'
                f'<figcaption>{C.esc(CJC["title"])}. PinkDefense photo.</figcaption></figure>')
    p = PHOTOS[slug]
    return (f'<figure class="fig"><a class="fig-img" href="{IMG}{slug}-1200.jpg">{_pic(p)}</a>'
            f'<figcaption>{C.esc(p["title"])}. PinkDefense photo.</figcaption></figure>')

def _group(slugs, note=None, two=False):
    cls = 'pgal c2' if two else 'pgal'
    out = STYLE + f'<div class="{cls}">' + ''.join(_fig(s) for s in slugs) + '</div>'
    if note: out += f'<p class="pgal-note">{note}</p>'
    return out

_MORE = f'More local photos are in our <a href="{GALLERY}">Houston and Fort Bend County photo gallery</a>.'

# ---------- city page rows ----------
C.FIGS['loc-hub'] = _group(['houston-skyline-post-houston-rooftop-garden', 'sam-houston-monument-hermann-park', 'greetings-from-sugar-land-mural'], _MORE)
C.FIGS['loc-sugar-land'] = _group(['sltx-sign-sugar-land-town-square', 'greetings-from-sugar-land-mural', 'first-colony-mall-sugar-land'], _MORE)
C.FIGS['loc-pearland'] = _group(['pearland-town-center-sign', 'pearland-town-center-pavilion'], _MORE, two=True)
C.FIGS['loc-uptown'] = _group(['uptown-park-houston'], _MORE, two=True)

# ---------- gallery page sections ----------
SECTIONS = [
    ('gal-downtown', ['cjc', 'houston-skyline-post-houston-rooftop-garden', 'houston-skyline-post-houston', 'downtown-houston-rounded-glass-towers',
                      'downtown-houston-circular-skybridge', 'downtown-houston-curved-glass-tower', 'downtown-houston-office-tower',
                      'downtown-houston-towers-from-rooftop']),
    ('gal-hermann', ['sam-houston-monument-hermann-park', 'mcgovern-centennial-gardens-hermann-park']),
    ('gal-uptown', ['uptown-park-houston']),
    ('gal-sugar-land', ['sltx-sign-sugar-land-town-square', 'greetings-from-sugar-land-mural', 'first-colony-mall-sugar-land']),
    ('gal-pearland', ['pearland-town-center-sign', 'pearland-town-center-pavilion']),
    ('gal-fort-bend', ['fort-bend-county-bird-mural']),
]
for key, slugs in SECTIONS:
    C.FIGS[key] = _group(slugs, two=len(slugs) <= 2)

GALLERY_BODY = """
Every photo on this page was taken by our team around Houston, Harris County and Fort Bend County. These are the places our clients live, work and drive through every day, along with the courthouse where Harris County criminal cases are heard. Each section links to our page for that part of town.

## Downtown Houston and the Harris County Criminal Justice Center
Harris County criminal cases are heard at the Harris County Criminal Justice Center at 1201 Franklin Street downtown. If you have a court date there, read [Can I Use My Phone in Court?](/texas-criminal-process/can-i-use-my-phone-in-court/) and [Can I Record in Court?](/texas-criminal-process/can-i-record-in-court/) before you go.

{{fig:gal-downtown}}

## Hermann Park
Hermann Park is next to the Museum District and the Texas Medical Center, a short drive from downtown.

{{fig:gal-hermann}}

## Galleria and Uptown
Our office is at 1717 St. James Place in the Galleria area. Learn how cases from this part of Houston are handled on our [Galleria and Uptown page](/locations/galleria-uptown-criminal-defense-lawyer/).

{{fig:gal-uptown}}

## Sugar Land
Most Sugar Land cases are filed in Fort Bend County and heard at the Justice Center in Richmond. Read more on our [Sugar Land page](/locations/sugar-land-criminal-defense-lawyer/).

{{fig:gal-sugar-land}}

## Pearland
Pearland reaches into Brazoria, Harris and Fort Bend County, so the first step in any Pearland case is confirming which court it is in. Read more on our [Pearland page](/locations/pearland-criminal-defense-lawyer/).

{{fig:gal-pearland}}

## Fort Bend County
We handle cases across Fort Bend County, including Sugar Land, Missouri City, Richmond, Rosenberg, Stafford and Fulshear. See [all the locations we serve](/locations/).

{{fig:gal-fort-bend}}
"""

def _abs(u): return 'https://www.pinkdefensegroup.com' + u

def _imgobj(p, url):
    loc = {'@type': 'Place', 'name': p['sub'] or p['city'],
           'address': {'@type': 'PostalAddress', 'addressLocality': p['city'] if p['city'] != 'Fort Bend County' else None,
                       'addressRegion': 'TX', 'addressCountry': 'US'}}
    loc['address'] = {k: v for k, v in loc['address'].items() if v}
    return {'@type': 'ImageObject', 'contentUrl': _abs(url), 'name': p['title'], 'caption': p['title'], 'description': p['alt'],
            'creator': {'@type': 'Organization', 'name': 'Pink Law Enterprise'}, 'creditText': 'PinkDefense, a division of Pink Law Enterprise',
            'copyrightNotice': '© 2026 Pink Law Enterprise. All rights reserved.', 'dateCreated': p['date'], 'contentLocation': loc}

ALL_URLS = ['/assets/img/harris-county-criminal-justice-center-900.jpg'] + [f'{IMG}{s}-1200.jpg' for s in PHOTOS]
GALLERY_SCHEMA = {
    'headline': 'Houston and Fort Bend County Photo Gallery',
    'about': [{'@type': 'Place', 'name': 'Houston, Texas'}, {'@type': 'Place', 'name': 'Fort Bend County, Texas'}],
    'associatedMedia': [_imgobj(CJC, ALL_URLS[0])] + [_imgobj(p, f'{IMG}{s}-1200.jpg') for s, p in PHOTOS.items()],
}

PAGES = [
    P('resources/houston-fort-bend-photo-gallery', 'Houston and Fort Bend County Photo Gallery',
      'Original photos of Houston and Fort Bend County landmarks taken by our team, from the Criminal Justice Center downtown to Sugar Land Town Square.',
      GALLERY_BODY, kind='info', cat='resources', schema_type='ImageGallery',
      h1='Houston and Fort Bend County Photo Gallery', title_tag='Houston & Fort Bend Photo Gallery | PinkDefense',
      schema_extra=GALLERY_SCHEMA, og_image=IMG + 'gallery-og.jpg', sitemap_images=ALL_URLS),
]

# Images for the sitemap on pages that show these photos.
SITEMAP_IMAGES = {
    'locations': [f'{IMG}{s}-1200.jpg' for s in ('houston-skyline-post-houston-rooftop-garden', 'sam-houston-monument-hermann-park', 'greetings-from-sugar-land-mural')],
    'locations/sugar-land-criminal-defense-lawyer': [f'{IMG}{s}-1200.jpg' for s in ('sltx-sign-sugar-land-town-square', 'greetings-from-sugar-land-mural', 'first-colony-mall-sugar-land')],
    'locations/pearland-criminal-defense-lawyer': [f'{IMG}{s}-1200.jpg' for s in ('pearland-town-center-sign', 'pearland-town-center-pavilion')],
    'locations/galleria-uptown-criminal-defense-lawyer': [f'{IMG}uptown-park-houston-1200.jpg'],
    'texas-criminal-process/can-i-record-in-court': ['/assets/img/harris-county-criminal-justice-center-night-1200.jpg', '/assets/img/harris-county-courtroom-device-sign-1200.jpg'],
    'texas-criminal-process/can-i-use-my-phone-in-court': ['/assets/img/harris-county-criminal-justice-center-900.jpg', '/assets/img/harris-county-courtroom-device-sign-1200.jpg'],
}

C.SITEMAP_IMAGES = SITEMAP_IMAGES

# ---------- Articles & Resources page: link the gallery ----------
import p_core as _core
for _p in _core.PAGES:
    if _p['path'] == 'resources' and not _p.get('hub'):
        _p['body'] = _p['body'].rstrip() + f'\n- [Houston and Fort Bend County Photo Gallery]({GALLERY})\n'
