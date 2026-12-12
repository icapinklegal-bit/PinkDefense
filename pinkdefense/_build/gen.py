#!/usr/bin/env python3
"""PinkDefense static site generator. Usage: SITE_URL=https://www.example.com python3 gen.py OUTDIR"""
import os, sys, re, json, html, shutil, hashlib, importlib, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'content'))

SITE_URL = os.environ.get('SITE_URL', 'https://www.pinkdefensegroup.com').rstrip('/')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..')
TODAY = datetime.date.today().isoformat()
SITE_LAUNCH = '2026-11-27'  # first publish date for pages that existed at launch
# Paste your Google Analytics / Tag Manager <script> snippet between the quotes to add it to every page.
ANALYTICS = os.environ.get('ANALYTICS_SNIPPET', '''<!-- Google tag (Google Tag Manager container GTM-MXWPBZTW). Loaded after the page renders so it never slows the first paint. -->
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  (function(w,d,id){var done=0;function load(){if(done)return;done=1;var s=d.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtm.js?id='+id;d.head.appendChild(s);}
  ['pointerdown','keydown','touchstart','scroll'].forEach(function(e){w.addEventListener(e,load,{once:true,passive:true});});
  if(d.readyState==='complete'){setTimeout(load,2500);}else{w.addEventListener('load',function(){setTimeout(load,2500);});}})(window,document,'GTM-MXWPBZTW');
</script>''')

FIRM = 'PinkDefense'
PHONE = '(832) 979-0882'
TEL = '+18329790882'
EMAIL = 'Ishmael@PinkEsquire.com'
STREET, SUITE, CITY, REGION, ZIP = '1717 St. James Place', 'Suite 690', 'Houston', 'TX', '77056'
ADDR_ONE = f'{STREET}, {SUITE}, {CITY}, {REGION} {ZIP}'
LAT, LNG = 29.7507, -95.4606
AFFIL = 'Affiliate of Walter J. Pink, Division of Pink Law Enterprise'
AFFIL_H = 'Affiliate of Walter J. Pink, Division of Pink Law Enterprise'
YT_CHANNEL = 'https://www.youtube.com/@walterj.pinkassociates9601'
INJURY_URL = 'https://www.pinkinjurygroup.com/'
BUSINESS_URL = 'https://www.pinkbusinessgroup.com/'
INJURY_A = f'<a href="{INJURY_URL}" target="_blank" rel="noopener">PinkInjuryGroup.com</a>'
BUSINESS_A = f'<a href="{BUSINESS_URL}" target="_blank" rel="noopener">PinkBusinessGroup.com</a>'
RESULTS_NOTE = 'Every case is different; a prior result does not guarantee a similar outcome. What we commit to and guarantee is relentless representation and a fight for your future.'
FORM_ACTION = f'https://formsubmit.co/{EMAIL}'
SMS = 'sms:' + TEL + '?&body=' + 'Hi%2C%20I%20would%20like%20to%20speak%20with%20an%20attorney%20about%20a%20case.'
SMS_ICON = '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" style="vertical-align:-3px;margin-right:6px"><path fill="currentColor" d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H8l-4 4V6a2 2 0 0 1 2-2z"/></svg>'
MAP_EMBED = 'https://www.google.com/maps?q=1717+St.+James+Place+Suite+690+Houston+TX+77056&output=embed'
GBP_URL = 'https://maps.app.goo.gl/2wBAhXsHYKtF9Q6r6'  # Google Business Profile: Pink Law Enterprise (DBA of Pink Law Group PLLC)
MAP_LINK = 'https://www.google.com/maps/search/?api=1&query=1717+St.+James+Place+Suite+690+Houston+TX+77056'

AREAS = ['Houston', 'Harris County', 'Fort Bend County', 'Sugar Land', 'Missouri City', 'Richmond', 'Rosenberg',
         'Stafford', 'Katy', 'Fulshear', 'Needville', 'Pearland', 'Bellaire', 'Pasadena', 'Galleria / Uptown']
KEYWORDS = ['PinkDefense', 'Pink Defense', 'Walter J. Pink', 'Walter J Pink', 'Walter J. Pink & Associates',
            'Pink Law', 'Pink Law Enterprise', 'Pink Law Group', 'Ishmael Pink', 'Ishmael G. A. Pink',
            'Augustin T. Pink', 'Augustin Pink', 'Clement B. Pink', 'Houston criminal defense lawyer',
            'Fort Bend County criminal defense attorney', 'Sugar Land criminal lawyer', 'Houston DWI lawyer',
            'Houston white-collar defense', 'Houston federal criminal defense', 'Harris County criminal lawyer', 'Houston healthcare fraud lawyer']

import data_common as C  # shared reviews/results/categories
PAGES = []
for mod in ['p_core', 'p_hcf', 'p_dwi', 'p_drugs', 'p_violent', 'p_dv', 'p_sex', 'p_theft', 'p_weapons', 'p_misc', 'p_people', 'p_local', 'p_ai', 'p_appeals']:
    PAGES += importlib.import_module(mod).PAGES
BY_PATH = {p['path']: p for p in PAGES}

esc = html.escape

def url(path):
    return '/' if path in ('', 'index') else f'/{path.strip("/")}/'

def absu(path):
    return SITE_URL + url(path)

# ---------- mini markdown ----------
# ---------- statute auto-links (official Texas statutes site) ----------
TXS = 'https://statutes.capitol.texas.gov/Docs'
CODES = {'Penal': 'PE', 'Transportation': 'TN', 'Health and Safety': 'HS', 'Health &amp; Safety': 'HS', 'Government': 'GV',
         'Family': 'FA', 'Alcoholic Beverage': 'AL', 'Civil Practice &amp; Remedies': 'CP', 'Code of Criminal Procedure': 'CR'}
CODE_RX = '|'.join(re.escape(k) for k in sorted(CODES, key=len, reverse=True) if k != 'Code of Criminal Procedure')

def _tx(code, ch, sec=None):
    return f'https://statutes.capitol.texas.gov/GetStatute.aspx?Code={code}&amp;Value={ch}' + (f'.{sec}' if sec else '')

XCODES = {'Civil Practice &amp; Remedies': 'CP', 'Civil Practice and Remedies': 'CP', 'Insurance': 'IN', 'Business Organizations': 'BO',
          'Alcoholic Beverage': 'AL', 'Business &amp; Commerce': 'BC', 'Business and Commerce': 'BC', 'Property': 'PR', 'Labor': 'LA', 'Finance': 'FI',
          'Penal': 'PE', 'Transportation': 'TN', 'Health and Safety': 'HS', 'Government': 'GV', 'Family': 'FA', 'Education': 'ED', 'Estates': 'ES', 'Tax': 'TX'}
XCODE_RX = '|'.join(re.escape(k) for k in sorted(XCODES, key=len, reverse=True))
STATUTE_RULES = [
    (re.compile(r'((?:Texas )?(' + CODE_RX + r') Code §§? ?(\d+[A-Z]?)\.(\d+[A-Z]?)(?:\([a-z0-9]+\))*)'), lambda m: _tx(CODES[m.group(2)], m.group(3), m.group(4))),
    (re.compile(r'((' + CODE_RX + r') Code Chapter (\d+[A-Z]?))'), lambda m: _tx(CODES[m.group(2)], m.group(3))),
    (re.compile(r'(Chapter (\d+[A-Z]?) of the (Penal Code|Code of Criminal Procedure|Health and Safety Code|Government Code|Transportation Code))'),
     lambda m: _tx({'Penal Code': 'PE', 'Code of Criminal Procedure': 'CR', 'Health and Safety Code': 'HS', 'Government Code': 'GV', 'Transportation Code': 'TN'}[m.group(3)], m.group(2))),
    (re.compile(r'(Article (\d+)\.(\d+[A-Z]?)(?: of the Code of Criminal Procedure)?)'), lambda m: _tx('CR', m.group(2), m.group(3))),
    (re.compile(r'(Article I, Section 9 of the Texas Constitution)'), lambda m: _tx('CN', '1', '9')),
    (re.compile(r'((\d+) U\.S\.C\. §§? ?(\d+[a-z]?(?:-\d+[a-z]?)?)(?:\([a-z0-9]+\))*)'), lambda m: f'https://www.govinfo.gov/link/uscode/{m.group(2)}/{m.group(3)}?link-type=html'),
    (re.compile(r'(Sentencing Guidelines)'), lambda m: 'https://www.ussc.gov/guidelines'),
    (re.compile(r'(Chapter (\d+[A-Z]?)(?:,| of the) (?:Texas )?(' + XCODE_RX + r') Code)'), lambda m: _tx(XCODES[m.group(3)], m.group(2))),
    (re.compile(r'((?:Texas )?(' + XCODE_RX + r') Code,? Chapter (\d+[A-Z]?))'), lambda m: _tx(XCODES[m.group(2)], m.group(3))),
    (re.compile(r'(Rule 506(?:\([bc]\))?)'), lambda m: 'https://www.ecfr.gov/current/title-17/section-230.506'),
    (re.compile(r'(Fourth Amendment)'), lambda m: 'https://constitution.congress.gov/constitution/amendment-4/'),
    (re.compile(r'((?<![A-Za-z] )(?:§|Section) (\d{1,2}[A-Z]?)\.(\d+[A-Z]?)(?:\([a-z0-9]+\))*)'), lambda m: _tx('PE', m.group(2), m.group(3))),
]

def link_statutes(s):
    for rx, fn in STATUTE_RULES:
        parts = re.split(r'(<a\b.*?</a>)', s, flags=re.S)
        for i in range(0, len(parts), 2):
            parts[i] = rx.sub(lambda m: f'<a href="{fn(m)}" target="_blank" rel="noopener">{m.group(1)}</a>', parts[i])
        s = ''.join(parts)
    return s

def inline(s):
    s = esc(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    def lk(m):
        h, t = m.group(2), m.group(1)
        ext = ' target="_blank" rel="noopener"' if h.startswith('http') else ''
        return f'<a href="{h}"{ext}>{t}</a>'
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lk, s)
    return link_statutes(s)

def slugify(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')[:60]

def md(text):
    out, heads, para, lst, ltype = [], [], [], [], None
    def flush():
        nonlocal para, lst, ltype
        if para:
            out.append('<p>' + inline(' '.join(para)) + '</p>'); para = []
        if lst:
            out.append(f'<{ltype}>' + ''.join(f'<li>{inline(i)}</li>' for i in lst) + f'</{ltype}>'); lst = []; ltype = None
    for raw in (text or '').strip().split('\n'):
        line = raw.strip()
        if not line:
            flush(); continue
        m = re.match(r'^\{\{fig:([a-z0-9-]+)\}\}$', line)
        if m:
            flush(); out.append(C.FIGS[m.group(1)]); continue
        m = re.match(r'^(#{2,3}) (.+)$', line)
        if m:
            flush(); lvl = len(m.group(1)); t = m.group(2); plain = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t); sid = slugify(plain)
            if lvl == 2: heads.append((sid, plain))
            out.append(f'<h{lvl} id="{sid}">{inline(t)}</h{lvl}>'); continue
        m = re.match(r'^(-|\d+\.) (.+)$', line)
        if m:
            if para: flush()
            t = 'ol' if m.group(1)[0].isdigit() else 'ul'
            if ltype and ltype != t: flush()
            ltype = t; lst.append(m.group(2)); continue
        if lst: flush()
        para.append(line)
    flush()
    return '\n'.join(out), heads

# ---------- shared fragments ----------
def nav_html(cur):
    items = C.NAV
    def li(it):
        href, label = it[0], it[1]
        subs = it[2] if len(it) > 2 else None
        ac = ' aria-current="page"' if href.strip('/') == cur.strip('/') else ''
        s = f'<li><a href="{href}"{ac}>{esc(label)}</a>'
        if subs:
            s += '<div class="sub">' + ''.join(f'<a href="{h}"' + (' target="_blank" rel="noopener"' if h.startswith('http') else '') + f'>{esc(l)}</a>' for h, l in subs) + '</div>'
        return s + '</li>'
    return '<ul>' + ''.join(li(i) for i in items) + '</ul>'

PIN = '<svg width="18" height="22" viewBox="0 0 24 30" aria-hidden="true"><path fill="#F6CDD0" d="M12 0C5.4 0 0 5.4 0 12c0 9 12 18 12 18s12-9 12-18C24 5.4 18.6 0 12 0zm0 17a5 5 0 110-10 5 5 0 010 10z"/></svg>'

def header(cur):
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="affil" role="note"><span>{AFFIL_H}</span></div>
<header class="site-head">
 <div class="head-row">
  <a class="logo" href="/" aria-label="{FIRM} home"><picture><source srcset="/assets/img/logo-emblem-172.webp" type="image/webp"><img src="/assets/img/logo-emblem-172.png" alt="{FIRM}, Houston and Fort Bend criminal defense attorneys" width="128" height="172"></picture></a>
  <div class="head-contact">
   <div class="head-addr">{PIN}<address style="font-style:normal">{STREET}, {SUITE}<br>{CITY}, {REGION} {ZIP}</address></div>
   <div class="head-phone"><small>Call or text an attorney</small><a href="tel:{TEL}">{PHONE}</a><a class="head-text" href="{SMS}">{SMS_ICON}Text an attorney</a></div>
   <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
  </div>
 </div>
 <nav class="nav" id="nav" aria-label="Main">{nav_html(cur)}</nav>
</header>'''

def form_html(idp, dark=True):
    lab = '' if dark else ''
    return f'''<form class="form" action="{FORM_ACTION}" method="POST" id="{idp}">
 <input type="hidden" name="_subject" value="New {FIRM} website inquiry">
 <input type="hidden" name="_next" value="{SITE_URL}/thank-you/">
 <input type="hidden" name="_captcha" value="false">
 <input type="hidden" name="_template" value="table">
 <input type="hidden" name="page" value="">
 <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off">
 <label for="{idp}-n">Name</label><input id="{idp}-n" name="name" required autocomplete="name">
 <label for="{idp}-p">Phone</label><input id="{idp}-p" name="phone" type="tel" required autocomplete="tel">
 <label for="{idp}-e">Email</label><input id="{idp}-e" name="email" type="email" required autocomplete="email">
 <label for="{idp}-c">County</label><select id="{idp}-c" name="county"><option>Harris County</option><option>Fort Bend County</option><option>Other Texas county</option><option>Federal case</option></select>
 <label for="{idp}-m">Briefly describe your situation</label><textarea id="{idp}-m" name="message" required></textarea>
 <fieldset class="optin"><legend>Communications Opt-in</legend>
  <label class="check" for="{idp}-sms"><input type="checkbox" id="{idp}-sms" name="sms_opt_in" value="Yes, I would like to receive communications.">
  <span>Yes, by checking this box, you agree to receive SMS messages from Pink Law Enterprise related to customer care SMS messages. You may reply STOP to opt out at any time. Reply HELP to {PHONE} for assistance. Messages and data rates may apply. Message frequency will vary. Learn more on our <a href="/privacy-policy/">Privacy Policy</a> page and <a href="/terms-and-conditions/">Terms &amp; Conditions</a>. I would like to receive communications.</span></label>
 </fieldset>
 <button class="btn btn-grad" type="submit">Schedule a Consultation</button>
</form>
<p class="fine">Sending this form does not create an attorney-client relationship. Please do not include confidential details. For urgent matters call or text <a href="tel:{TEL}">{PHONE}</a>.</p>'''

def review_box(seed):
    r = C.REVIEWS[seed % len(C.REVIEWS)]
    return f'''<div class="side-box"><h3>What Clients Say</h3><div class="sub">Reviews from our affiliates and divisions</div>
<div class="inner"><p>&ldquo;{esc(r[1])}&rdquo;</p><p style="text-align:center;margin:0">{esc(r[0])}, Google review</p></div>
<p class="fine">Reviews were left for Walter J. Pink &amp; Associates, PC.</p>
<a class="btn btn-grad" style="width:100%;text-align:center" href="/testimonials/">Read More Reviews</a></div>'''

def result_box(seed):
    r = C.RESULTS[seed % len(C.RESULTS)]
    return f'''<div class="side-box"><h3>Case Results</h3><div class="sub">A sample of family-firm outcomes*</div>
<div class="inner"><div class="verdict">{esc(r[1])}</div><p><b>Matter:</b> {esc(r[0])}</p>{f'<p><b>Detail:</b> {esc(r[2])}</p>' if r[2] else ''}</div>
<p class="fine">*Results obtained by Walter J. Pink &amp; Associates, PC. {RESULTS_NOTE}</p>
<a class="btn btn-grad" style="width:100%;text-align:center" href="/case-results/">More Results</a></div>'''

def sidebar(path):
    seed = int(hashlib.md5(path.encode()).hexdigest(), 16)
    return f'''<aside class="side" aria-label="Contact and highlights">
<div class="side-box"><h3>Battle-Tested Since 1972</h3><div class="sub">Three generations of Pink trial lawyers</div>
<p style="font-size:.95rem;margin:0 0 14px">Your attorney spends time on evidence, motions, negotiation and trial. AI workflows handle the paperwork that slows other firms down.</p>
<a class="btn btn-grad" style="width:100%;text-align:center" href="tel:{TEL}">Call {PHONE}</a>
<a class="btn btn-text" style="width:100%;text-align:center;margin-top:10px" href="{SMS}">{SMS_ICON}Text an Attorney</a></div>
<div class="side-box"><h3>Request Your Free Consultation</h3><div class="sub">Houston &amp; Fort Bend County</div>{form_html('sf')}</div>
{review_box(seed)}
{result_box(seed // 7)}
</aside>'''

def footer():
    pa = ''.join(f'<li><a href="{h}">{esc(l)}</a></li>' for h, l in C.FOOT_PRACTICE)
    ar = ', '.join(AREAS)
    return f'''<footer class="foot">
 <div class="container foot-grid">
  <div><picture><source srcset="/assets/img/logo-emblem-172.webp" type="image/webp"><img src="/assets/img/logo-emblem-172.png" alt="{FIRM}" width="128" height="172" loading="lazy" style="height:84px;width:auto;margin-bottom:14px"></picture>
   <p>{FIRM} is part of the Houston criminal defense practice of Pink Law Enterprise and the Pink family, defending people accused of crimes in Harris County, Fort Bend County, and Texas federal courts. For personal injury, visit {INJURY_A}. For business matters, visit {BUSINESS_A}. {AFFIL_H}.</p>
  </div>
  <div><h3>Practice Areas</h3><ul>{pa}</ul></div>
  <div><h3>The Firm</h3><ul><li><a href="/about/">About {FIRM}</a></li><li><a href="/attorneys/">Our Attorneys</a></li><li><a href="/attorneys/walter-j-pink/">Pioneer Walter J. Pink</a></li><li><a href="/locations/">Locations We Serve</a></li><li><a href="/case-results/">Case Results</a></li><li><a href="/testimonials/">Client Reviews</a></li><li><a href="/frequently-asked-question-faq/">FAQ</a></li><li><a href="/ai-and-your-case/">AI &amp; Your Case: Our Promise</a></li><li><a href="/resources/ai-and-the-law/">AI and the Law</a></li><li><a href="/resources/">Resources</a></li><li><a href="/site-map/">Site Map</a></li><li><a href="/other-practices/">Other Practices</a></li><li>{INJURY_A}</li><li>{BUSINESS_A}</li><li><a href="https://walterjpink.com/" target="_blank" rel="noopener">WalterJPink.com</a></li></ul></div>
  <div><h3>Contact</h3>
   <address style="font-style:normal"><strong>{FIRM}</strong><br>{STREET}, {SUITE}<br>{CITY}, {REGION} {ZIP}</address>
   <p style="margin:8px 0">Call or text: <a href="tel:{TEL}">{PHONE}</a><br><a href="{SMS}">Text an attorney now</a><br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
   <button type="button" class="map-facade" data-src="{MAP_EMBED}" onclick="var f=document.createElement('iframe');f.className='map';f.src=this.dataset.src;f.title='Map to {FIRM}';f.referrerPolicy='no-referrer-when-downgrade';f.allowFullscreen=true;this.replaceWith(f);"><b>{STREET}, {SUITE}</b><span>{CITY}, {REGION} {ZIP}</span><span class="go">Show map</span></button>
  </div>
 </div>
 <div class="container foot-bottom">
  <span class="affil-line">{AFFIL_H}</span>
  Serving {ar}.<br>
  &copy; {datetime.date.today().year} {FIRM}. Attorney Advertising. Houston, Texas. General information only, not legal advice. Contacting us does not create an attorney-client relationship. Past results do not guarantee future outcomes.
  <br><a href="/disclaimer/">Disclaimer</a> &middot; <a href="/privacy-policy/">Privacy Policy</a> &middot; <a href="/terms-and-conditions/">Terms &amp; Conditions</a> &middot; <a href="/llms.txt">AI summary (llms.txt)</a> &middot; We accept cash, credit cards, debit cards, Zelle, and other online payment options.
 </div>
</footer>
<nav class="mbar" aria-label="Quick actions"><ul><li><a class="call" href="tel:{TEL}">Call</a></li><li><a class="text" href="{SMS}">Text</a></li><li><a href="/attorneys/">Attorneys</a></li><li><a href="/contact/">Contact</a></li></ul></nav>
<script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};window.si=window.si||function(){{(window.siq=window.siq||[]).push(arguments)}};</script>
<script src="/_vercel/insights/script.js" defer></script>
<script src="/_vercel/speed-insights/script.js" defer></script>
<script src="/assets/js/site.js" defer></script>'''

# ---------- structured data ----------
ORG_ID = SITE_URL + '/#organization'
WALTER_ID = SITE_URL + '/attorneys/walter-j-pink/#person'

def org_node():
    return {
        '@type': ['LegalService', 'LocalBusiness'], '@id': ORG_ID, 'name': FIRM, 'legalName': 'Pink Law Group PLLC',
        'alternateName': ['Pink Defense', 'Pink Defense Group', 'PinkDefense Houston', 'Pink Esquire'],
        'description': f'{FIRM} is a Houston, Texas law practice led by attorney Ishmael G. A. Pink handling criminal defense, DWI, white-collar and federal criminal cases in Harris County and Fort Bend County. {AFFIL}.',
        'url': SITE_URL + '/', 'logo': SITE_URL + '/assets/img/icon-512.png', 'image': SITE_URL + '/assets/img/og-image.png',
        'telephone': TEL, 'email': EMAIL, 'priceRange': 'Free consultation',
        'address': {'@type': 'PostalAddress', 'streetAddress': f'{STREET}, {SUITE}', 'addressLocality': CITY,
                    'addressRegion': REGION, 'postalCode': ZIP, 'addressCountry': 'US'},
        'geo': {'@type': 'GeoCoordinates', 'latitude': LAT, 'longitude': LNG},
        'hasMap': GBP_URL,
        'areaServed': [{'@type': 'City', 'name': 'Houston, TX'}, {'@type': 'AdministrativeArea', 'name': 'Harris County, TX'},
                       {'@type': 'AdministrativeArea', 'name': 'Fort Bend County, TX'}] +
                      [{'@type': 'City', 'name': f'{a}, TX'} for a in ['Sugar Land', 'Missouri City', 'Richmond', 'Rosenberg', 'Stafford', 'Katy', 'Fulshear', 'Needville']],
        'knowsAbout': ['Criminal defense', 'DWI defense', 'Drug crime defense', 'Family violence defense', 'White-collar crime', 'Healthcare fraud defense',
                       'Federal criminal defense', 'Expunction and nondisclosure', 'Sex crime defense', 'Weapons charges', 'Theft and fraud defense'],
        'founder': {'@type': 'Person', '@id': WALTER_ID, 'name': 'Walter Jerome Pink', 'alternateName': 'Walter J. Pink',
                    'jobTitle': 'Founder', 'deathDate': '2002', 'url': SITE_URL + '/attorneys/walter-j-pink/', 'sameAs': C.SAME_AS['walter'], **C.cred('walter')},
        'employee': [
            {'@type': 'Person', '@id': SITE_URL + '/attorneys/ishmael-pink/#person', 'name': 'Ishmael Gabriel Ali Pink', 'jobTitle': 'Principal',
             'url': SITE_URL + '/attorneys/ishmael-pink/', 'sameAs': C.SAME_AS['ishmael'], **C.cred('ishmael'), 'subjectOf': C.PRESS_ISHMAEL},
            {'@type': 'Person', '@id': SITE_URL + '/attorneys/augustin-t-pink/#person', 'name': 'Augustin Tyrone Pink', 'jobTitle': 'Managing Attorney',
             'url': SITE_URL + '/attorneys/augustin-t-pink/', 'sameAs': C.SAME_AS['augustin'], **C.cred('augustin')},
            {'@type': 'Person', '@id': SITE_URL + '/attorneys/clement-b-pink/#person', 'name': 'Clement Bernard Pink', 'alternateName': 'Clement B. Pink',
             'jobTitle': 'Special Counsel', 'url': SITE_URL + '/attorneys/clement-b-pink/', 'sameAs': C.SAME_AS['clement'], **C.cred('clement')},
            {'@id': SITE_URL + '/attorneys/ikenna-okoro/#person'}, {'@id': SITE_URL + '/attorneys/femi-aborisade/#person'}],
        'sameAs': [GBP_URL] + C.SAME_AS['pinklaw'] + [YT_CHANNEL],
        'slogan': AFFIL,
        'parentOrganization': {'@id': ENT_ID},
        'contactPoint': {'@type': 'ContactPoint', 'telephone': TEL, 'email': EMAIL, 'contactType': 'Free consultation (call or text)',
                         'areaServed': ['US-TX'], 'availableLanguage': ['English']},
    }

ENT_ID = SITE_URL + '/#enterprise'

def enterprise_node():
    """Primary entity: Pink Law Enterprise (DBA of Pink Law Group PLLC). walterjpink.com and its profiles point here."""
    return {
        '@type': ['Organization', 'LegalService'], '@id': ENT_ID, 'name': 'Pink Law Enterprise', 'legalName': 'Pink Law Group PLLC',
        'alternateName': ['Pink Law Group', 'Pink Law Group PLLC', 'Pink Law', 'Walter J. Pink & Associates, PC', 'Walter J. Pink & Associates', 'Walter J. Pink'],
        'url': SITE_URL + '/', 'mainEntityOfPage': SITE_URL + '/PinkLawEnterprise/',
        'logo': SITE_URL + '/assets/img/icon-512.png', 'foundingDate': '1972', 'founder': {'@id': WALTER_ID},
        'telephone': TEL, 'email': EMAIL,
        'address': {'@type': 'PostalAddress', 'streetAddress': f'{STREET}, {SUITE}', 'addressLocality': CITY,
                    'addressRegion': REGION, 'postalCode': ZIP, 'addressCountry': 'US'},
        'subOrganization': [{'@id': ORG_ID},
                            {'@type': 'LegalService', 'name': 'PinkInjury', 'url': INJURY_URL},
                            {'@type': 'LegalService', 'name': 'PinkBusiness', 'url': BUSINESS_URL}],
        'sameAs': [GBP_URL] + C.SAME_AS['pinklaw'] + [u for u in dict.fromkeys(C.SAME_AS['wjp'] + [YT_CHANNEL]) if 'llms-info' not in u],
        'subjectOf': C.PRESS,
    }

def page_schema(p, crumbs):
    g = [enterprise_node(), org_node(),
         {'@type': 'WebSite', '@id': SITE_URL + '/#website', 'url': SITE_URL + '/', 'name': FIRM,
          'alternateName': ['Pink Defense', 'Pink Defense Group', 'Pink Law', 'Pink Law Group', 'Pink Law Enterprise', 'Walter J. Pink & Associates', 'Pink Esquire'],
          'publisher': {'@id': ENT_ID}, 'inLanguage': 'en-US'},
         {'@type': p.get('schema_type', 'WebPage'), '@id': absu(p['path']) + '#webpage', 'url': absu(p['path']),
          'name': p['title_tag'], 'description': p['desc'], 'isPartOf': {'@id': SITE_URL + '/#website'},
          'about': {'@id': ORG_ID}, 'inLanguage': 'en-US', 'datePublished': p.get('_pub', SITE_LAUNCH), 'dateModified': p.get('_mod', TODAY),
          'spatialCoverage': [{'@type': 'Place', 'name': 'Houston, Texas'}, {'@type': 'Place', 'name': 'Fort Bend County, Texas'}],
          'keywords': ', '.join(KEYWORDS[:8] + [p['title']])}]
    if p.get('area'):
        g.append({'@type': 'Service', 'name': f"Criminal defense in {p['area']}, Texas", 'serviceType': 'Criminal defense',
                  'provider': {'@id': ORG_ID}, 'url': absu(p['path']),
                  'areaServed': {'@type': 'City', 'name': p['area'].replace('Galleria and Uptown', 'Houston') + ', TX'}})
    if p.get('schema_extra'):
        g[3].update(p['schema_extra'])
        g[3].update({'author': {'@id': ORG_ID}, 'publisher': {'@id': ORG_ID}, 'image': SITE_URL + p.get('og_image', '/assets/img/og-image.png'),
                     'mainEntityOfPage': g[3]['url']})
        if p.get('canonical'): g[3]['isBasedOn'] = p['canonical']
    if crumbs:
        g.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE_URL + h} for i, (h, n) in enumerate(crumbs)]})
    if p.get('kind') in ('criminal', 'pi', 'civil'):
        g.append({'@type': 'Service', 'name': f"{p['title']} | {CITY} & Fort Bend County", 'serviceType': p['title'],
                  'provider': {'@id': ORG_ID}, 'areaServed': ['Houston, TX', 'Harris County, TX', 'Fort Bend County, TX'],
                  'url': absu(p['path'])})
    if p.get('faq'):
        g.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q,
                  'acceptedAnswer': {'@type': 'Answer', 'text': re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', a)}} for q, a in p['faq']]})
    if p.get('person'):
        pr = dict(p['person']); pr['url'] = absu(p['path']); pr['@id'] = absu(p['path']) + '#person'
        rel = {'worksFor': {'@id': ORG_ID}} if not pr.get('deathDate') else {}
        g.append({'@type': 'Person'} | pr | rel | {'@type': 'Person', 'affiliation': [{'@type': 'Organization', 'name': 'Walter J. Pink & Associates, PC'}, {'@type': 'Organization', 'name': 'Pink Law Enterprise'}]})
        g[3]['mainEntity'] = {'@id': pr['@id']}
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False)

def head(p, crumbs):
    t = p['title_tag']; d = p['desc']; u = absu(p['path'])
    cu = p.get('canonical') or u
    kw = ', '.join(KEYWORDS + [p['title']])
    return f'''<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
{ANALYTICS}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(t)}</title>
<meta name="description" content="{esc(d)}">
<meta name="keywords" content="{esc(kw)}">
<meta name="author" content="{FIRM}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
<link rel="canonical" href="{cu}">
<meta name="geo.region" content="US-TX">
<meta name="geo.placename" content="Houston, Texas; Fort Bend County, Texas">
<meta name="geo.position" content="{LAT};{LNG}">
<meta name="ICBM" content="{LAT}, {LNG}">
<meta name="DC.title" content="{esc(t)}">
<meta name="DC.coverage" content="Houston, Harris County, Fort Bend County, Sugar Land, Missouri City, Richmond, Rosenberg, Katy, Texas, USA">
<meta name="business:contact_data:street_address" content="{STREET}, {SUITE}">
<meta name="business:contact_data:locality" content="{CITY}">
<meta name="business:contact_data:region" content="{REGION}">
<meta name="business:contact_data:postal_code" content="{ZIP}">
<meta name="business:contact_data:country_name" content="United States">
<meta name="business:contact_data:phone_number" content="{PHONE}">
<meta name="business:contact_data:email" content="{EMAIL}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{FIRM}">
<meta property="og:title" content="{esc(t)}">
<meta property="og:description" content="{esc(d)}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{SITE_URL}{p.get('og_image', '/assets/img/og-image.png')}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(t)}">
<meta name="twitter:description" content="{esc(d)}">
<meta name="theme-color" content="#1C0406">
<link rel="icon" href="/assets/img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">
<link rel="sitemap" type="application/xml" href="/sitemap.xml">
<link rel="preload" href="/assets/fonts/montserrat-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/source-sans-3-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" as="image" type="image/webp" href="/assets/img/houston-skyline-800.webp" media="(max-width:760px) and (max-resolution:1.99dppx)" fetchpriority="high">
<link rel="preload" as="image" type="image/webp" href="/assets/img/houston-skyline-1200.webp" media="(max-width:760px) and (min-resolution:2dppx)" fetchpriority="high">
<link rel="preload" as="image" type="image/webp" href="/assets/img/houston-skyline-2000.webp" media="(min-width:761px)" fetchpriority="high">
<link rel="stylesheet" href="/assets/css/site.css">
<script type="application/ld+json">{page_schema(p, crumbs)}</script>
</head>'''

# ---------- page assembly ----------
def crumbs_for(p):
    cr = [('/', 'Home')]
    parts = p['path'].split('/')
    for i in range(1, len(parts)):
        pp = '/'.join(parts[:i])
        if pp in BY_PATH: cr.append((url(pp), BY_PATH[pp]['title']))
    if p['path'] != 'index': cr.append((url(p['path']), p['title']))
    return cr

def children(path):
    pre = path + '/'
    return [q for q in PAGES if q['path'].startswith(pre) and q['path'].count('/') == path.count('/') + 1]

def siblings(p):
    if '/' not in p['path']: return []
    par = p['path'].rsplit('/', 1)[0]
    return [q for q in children(par) if q['path'] != p['path']]

# Statutory minimum jail terms for intoxication offenses (Penal Code 49.04, 49.05, 49.06, 49.09(a))
MIN_CONF = {
    'First DWI': '72 hours to 180 days in county jail',
    'BAC under 0.15': '72 hours to 180 days in county jail',
    'Open container, first DWI': '6 days to 180 days in county jail',
    'Second DWI': '30 days to 1 year in county jail',
    'DWI by a person under 21': '72 hours to 180 days in county jail',
    'First BWI': '72 hours to 180 days in county jail',
    'BWI with prior': '30 days to 1 year in county jail',
    'First FWI': '72 hours to 180 days in county jail',
}

def penalty_table(levels):
    rows = ''.join(f'<tr><td>{link_statutes(esc(note))}</td><td>{esc(C.LEVELS[k][0])}</td><td>{esc(MIN_CONF.get(note, C.LEVELS[k][1]))}</td><td>{esc(C.LEVELS[k][2])}</td></tr>' for note, k in levels)
    return f'''<h2 id="penalties">What Are the Possible Penalties Under Texas Law?</h2>
<div class="tbl-wrap"><table class="pen"><thead><tr><th>Situation</th><th>Offense level</th><th>Confinement range</th><th>Maximum fine</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="fine">General ranges under <a href="https://statutes.capitol.texas.gov/GetStatute.aspx?Code=PE&amp;Value=12" target="_blank" rel="noopener">Texas Penal Code &sect;&sect; 12.21 through 12.35</a>. Enhancements for prior convictions, deadly weapons, or protected locations can raise these ranges. Probation, deferred adjudication, or diversion may be available depending on the facts. For every offense level, drug weight tier and theft value in one place, see our <a href="/practice-areas/texas-criminal-penalty-chart/">Texas Criminal Penalty Chart</a>.</p>'''

def special_html(p):
    if p.get('html_fn'): return p['html_fn']()
    if p.get('team'):
        return ('<p>PinkDefense brings together three generations of Pink family trial lawyers, beginning with founder <a href="/attorneys/walter-j-pink/">Walter J. Pink</a> in 1972, and of counsel attorneys with backgrounds in government, energy and litigation.</p>'
                + C.team_html())
    if p.get('videos'):
        return ('<p>Our video library is in production. New videos on Texas criminal defense, DWI, and what to expect after an arrest will be posted here soon.</p>'
                '<p>Until then, these guides answer the questions we hear most:</p>'
                '<ul><li><a href="/texas-criminal-process/">The Texas Criminal Process</a></li><li><a href="/jail-release/">Getting Someone Out of Jail</a></li>'
                '<li><a href="/dwi-dui/dwi-process/">What Happens After a DWI Arrest</a></li><li><a href="/healthcare-fraud/">Healthcare Fraud Investigations</a></li>'
                '<li><a href="/expunctions-record-sealing/">Clearing Your Record</a></li><li><a href="/frequently-asked-question-faq/">Frequently Asked Questions</a></li></ul>'
                f'<p>Prefer to talk it through? Call or <a href="{SMS}">text an attorney</a> at <a href="tel:{TEL}">{PHONE}</a>.</p>')
    if p.get('contact'):
        return (f'<div class="grid g2" style="margin-top:20px"><div><h2 id="reach-us" style="margin-top:0">Reach Us</h2>'
                f'<p><strong>{FIRM}</strong><br>{STREET}, {SUITE}<br>{CITY}, {REGION} {ZIP}</p>'
                f'<p>Call or text: <a href="tel:{TEL}">{PHONE}</a><br><a href="{SMS}">Text an attorney now</a><br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>'
                f'<p>We serve clients throughout Houston, Harris County and Fort Bend County, including Sugar Land, Missouri City, Richmond, Rosenberg, Stafford, Katy and Fulshear.</p>'
                f'<p><a href="{MAP_LINK}" rel="noopener">Get directions</a></p>'
                f'<iframe src="{MAP_EMBED}" title="Map to {FIRM}" loading="lazy" style="border:0;width:100%;height:280px;border-radius:6px"></iframe></div>'
                f'<div class="card"><h2 style="margin-top:0;border:0">Request a Free Consultation</h2>{form_html("cf", dark=False)}</div></div>')
    if p.get('sitemap_page'):
        groups = {}
        for q in PAGES:
            if q['path'] in ('thank-you',): continue
            top = q['path'].split('/')[0]
            groups.setdefault(top, []).append(q)
        out = ''
        for top, qs in groups.items():
            lead = BY_PATH.get(top, qs[0])
            out += f'<h3><a href="{url(lead["path"])}">{esc(lead["title"])}</a></h3>'
            rest = [q for q in qs if q['path'] != top]
            if rest: out += '<ul class="related">' + ''.join(f'<li><a href="{url(q["path"])}">{esc(q["title"])}</a></li>' for q in rest) + '</ul>'
        return out
    return None

def build_body(p):
    sp = special_html(p)
    body, heads = md(p.get('body', ''))
    if sp is not None: body = body + sp
    extra = ''
    kind = p.get('kind')
    if p.get('levels'):
        extra += penalty_table(p['levels']); heads.append(('penalties', 'What Are the Possible Penalties Under Texas Law?'))
    cat = C.CATS.get(p.get('cat'))
    if kind == 'criminal' and not p.get('hub'):
        h = f"{p['title']}: How We Help in Houston &amp; Fort Bend County"
        sid = 'how-we-defend'
        extra += f'<h2 id="{sid}">{h}</h2>' + md(cat['defense'] if cat else C.DEFAULT_DEFENSE)[0]
        heads.append((sid, html.unescape(h)))
        extra += md(C.LOCAL_FED if p.get('cat') == 'federal-crimes' else C.LOCAL_CRIM)[0]
    if kind == 'pi' and not p.get('hub'):
        extra += '<h2 id="your-claim">Building Your Claim</h2>' + md(C.PI_COMMON)[0]; heads.append(('your-claim', 'Building Your Claim'))
    if p.get('hub'):
        ch = children(p['path'])
        if ch:
            cards = ''.join(f'<a class="card pa-card" href="{url(c["path"])}"><h3>{esc(c["title"])}</h3><p>{esc(c["desc"][:150])}</p><span class="more">Learn more &rarr;</span></a>' for c in ch)
            extra += f'<h2 id="topics">{esc(p.get("hub_label", p["title"] + " Topics"))}</h2><div class="grid g2">{cards}</div>'
            heads.append(('topics', p.get('hub_label', p['title'] + ' Topics')))
    if p.get('faq'):
        extra += '<h2 id="faq">Frequently Asked Questions</h2><div class="faq">' + ''.join(
            f'<details><summary>{esc(q)}</summary><div>{md(a)[0]}</div></details>' for q, a in p['faq']) + '</div>'
        heads.append(('faq', 'Frequently Asked Questions'))
    if kind in ('criminal', 'pi', 'civil', 'info') and p['path'] not in ('contact', 'thank-you') and not p.get('no_callout'):
        extra += f'''<div class="callout"><h3>Talk With a Houston Attorney Today</h3><p>Whether your case is in Harris County, Fort Bend County, or federal court, an early conversation can protect your options. Call or <a href="{SMS}">text an attorney</a> at <a href="tel:{TEL}">{PHONE}</a>, email <a href="mailto:{EMAIL}">{EMAIL}</a>, or use the consultation form on this page.</p></div>'''
    sib = siblings(p) if not (p.get('hub') or p.get('no_related')) else []
    if sib:
        extra += '<h2 id="related">Related Topics</h2><ul class="related">' + ''.join(f'<li><a href="{url(s["path"])}">{esc(s["title"])}</a></li>' for s in sib) + '</ul>'
    toc = ''
    if len(heads) >= 3 and not p.get('no_toc'):
        toc = '<nav class="toc" aria-label="On this page"><h2>Information Center</h2><ul>' + ''.join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in heads) + '</ul></nav>'
    # insert toc after first paragraph
    full = body + extra
    if toc:
        idx = full.find('</p>')
        full = full[:idx + 4] + toc + full[idx + 4:] if idx > -1 else toc + full
    if p.get('pre_html'): full = p['pre_html']() + full
    full = re.sub(r'(<h2 id="(?!faq|topics)[^"]+">)', r'<a class="back-top" href="#main">Back to top</a>\1', full)
    full = full.replace('<a class="back-top" href="#main">Back to top</a>', '', 1)
    return full

def render_interior(p):
    crumbs = crumbs_for(p)
    cr = '<nav class="crumbs" aria-label="Breadcrumb"><ol>' + ''.join(
        (f'<li><a href="{h}">{esc(n)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{esc(n)}</li>') for i, (h, n) in enumerate(crumbs)) + '</ol></nav>'
    main = p.get('html') or build_body(p)
    if p.get('kind') in ('criminal', 'pi', 'civil', 'info') and p['path'] not in ('contact', 'thank-you') and p.get('_mod'):
        def _fd(x):
            dd = datetime.date.fromisoformat(x); return f'{dd:%B} {dd.day}, {dd.year}'
        pub, mod = p.get('_pub', p['_mod']), p['_mod']
        stamp = (f'Published <time datetime="{pub}">{_fd(pub)}</time> &middot; ' if pub != mod else '') + f'Last updated <time datetime="{mod}">{_fd(mod)}</time>'
        main = f'<p class="updated">{stamp}</p>' + main
    side = '' if p.get('no_side') else sidebar(p['path'])
    layout = f'<div class="layout"><article class="content">{main}</article>{side}</div>' if side else f'<article class="content" style="padding-bottom:60px">{main}</article>'
    cta = '' if p['path'] in ('contact', 'thank-you') else f'<div class="cta-row"><a class="btn btn-ghost" href="/contact/">Request Your Free Consultation</a></div>'
    return f'''{head(p, crumbs)}
<body>
<div class="page-top">
{header(p['path'])}
<section class="hero hero-int"><div class="container"><h1>{esc(p.get('h1', p['title']))}</h1>{cta}</div></section>
</div>
<main id="main">
<div class="container">{cr}{layout}</div>
</main>
{footer()}
</body></html>'''

def render_home(p):
    crumbs = []
    stats = ''.join(f'<div class="stat"><b>{a}</b><span>{b}</span></div>' for a, b in C.STATS)
    quotes = ''.join(f'<blockquote class="quote"><p class="q">&ldquo;{esc(r[1])}&rdquo;</p><cite>{esc(r[0])}, Google review</cite></blockquote>' for r in C.REVIEWS[:8])
    res = ''.join(f'<div class="result-card"><p class="verdict">{esc(r[1])}</p><p><b>Matter:</b> {esc(r[0])}</p>{f"<p><b>Detail:</b> {esc(r[2])}</p>" if r[2] else ""}</div>' for r in C.RESULTS[:6])
    pas = ''.join(f'<a class="card pa-card" href="{h}"><h3>{esc(t)}</h3><p>{esc(d)}</p><span class="more">Learn more &rarr;</span></a>' for h, t, d in C.HOME_PRACTICE)
    team_all = C.team_html()
    import re as _re
    _i = _re.search(r'<div class="[^"]*team-oc[^"]*">', team_all).start()
    team, oc_team = team_all[:_i], team_all[_i:]
    city_pages = {'Sugar Land': 'sugar-land', 'Missouri City': 'missouri-city', 'Richmond': 'richmond', 'Rosenberg': 'rosenberg',
                  'Stafford': 'stafford', 'Katy': 'katy', 'Fulshear': 'fulshear', 'Pearland': 'pearland', 'Bellaire': 'bellaire',
                  'Pasadena': 'pasadena', 'Galleria / Uptown': 'galleria-uptown'}
    areas = ''.join(f'<li><a href="/locations/{city_pages[a]}-criminal-defense-lawyer/">{esc(a)}</a></li>' if a in city_pages
                    else f'<li>{esc(a)}</li>' for a in AREAS)
    areas += '<li><a href="/locations/">All locations</a></li>'
    faq = ''.join(f'<details><summary>{esc(q)}</summary><div>{md(a)[0]}</div></details>' for q, a in p['faq'])
    body_html = md(p['body'])[0]
    return f'''{head(p, crumbs)}
<body class="home">
<div class="home-top">
{header('')}
<section class="home-hero" aria-label="Introduction"><div class="container">
 <h1><span class="over">Texas Tough</span>Criminal Defense Attorneys</h1>
 <p class="lede">PinkDefense is the criminal defense division of Pink Law Enterprise, affiliated with Walter J. Pink &amp; Associates, PC. We defend people charged with DWI, drug possession, THC concentrates, assault, white-collar and federal crimes along with expunctions and nondisclosures in Houston, Harris County and Fort Bend County. Three generations of Trial Attorneys. Three generations of Pink. Aggressive, trial-ready representation fighting all across Texas and the United States with our Federal Lawyers. Headquartered in Houston, Texas, in the heart of Harris County and Fort Bend County.</p>
 <div class="cta"><a class="btn btn-grad" href="#contact">Schedule a Free Consultation</a><a class="btn btn-line" href="tel:{TEL}">Call {PHONE}</a><a class="btn btn-line" href="{SMS}">{SMS_ICON}Text an Attorney</a></div>
</div></section>
</div>
<main id="main">
<section class="stats" aria-label="Family firm by the numbers"><div class="container">{stats}</div></section>
<p class="stats-note">Figures reflect the combined history of Pink Law Enterprise affiliates and divisions, including Walter J. Pink &amp; Associates, PC.</p>

<section class="section"><div class="container">
 <div class="sec-title"><h2>Client Reviews</h2><p>Reviews from our affiliates and divisions</p></div>
 <div class="quotes">{quotes}<div class="qdots"></div></div>
 <p style="text-align:center;margin-top:26px"><a class="btn btn-outline" href="/testimonials/">Read More Client Reviews</a></p>
</div></section>

<section class="section section-dark"><div class="container">
 <div class="sec-title"><h2>Case Results</h2><p>{RESULTS_NOTE}</p></div>
 <div class="grid g3">{res}</div>
 <p style="text-align:center;margin-top:30px"><a class="btn btn-grad" href="/case-results/">Read More Case Results</a></p>
</div></section>

<section class="section"><div class="container">
 <div class="sec-title"><h2>Practice Areas</h2><p>State, federal and white-collar criminal defense for clients in Houston, Sugar Land, Missouri City, Richmond, Rosenberg, Katy, and across Harris and Fort Bend Counties.</p></div>
 <div class="grid g3">{pas}</div>
</div></section>

<section class="section section-cream" id="why"><div class="container">
 <div class="sec-title"><h2>Why {FIRM}</h2></div>
 <div class="content why" style="max-width:900px;margin:0 auto">{body_html}
 <p style="text-align:center;margin-top:30px"><a class="btn btn-grad" href="#contact">Schedule Your Confidential Case Evaluation</a></p></div>
</div></section>

<section class="section"><div class="container">
 <div class="sec-title"><h2>Our Attorneys</h2></div>
 {team}
</div></section>

<section class="section section-dark"><div class="container">
 <div class="sec-title"><h2>Serving Houston &amp; Fort Bend County</h2><p>From our office at {STREET} in Houston&rsquo;s Uptown/Galleria area, we handle cases in Harris County criminal and civil courts, the Fort Bend County Justice Center in Richmond, municipal courts across both counties, and the U.S. District Court for the Southern District of Texas.</p></div>
 <ul class="areas">{areas}</ul>
</div></section>

<section class="section section-oc"><div class="container">
 <div class="sec-title"><h2>Of Counsel</h2></div>
 {oc_team}
</div></section>

<section class="section"><div class="container" style="max-width:900px">
 <div class="sec-title"><h2>Frequently Asked Questions</h2></div>
 <div class="faq">{faq}</div>
</div></section>

<section class="section section-cream" id="contact"><div class="container" style="max-width:720px">
 <div class="sec-title"><h2>Request a Free Consultation</h2><p>Call or <a href="{SMS}">text an attorney</a> at <a href="tel:{TEL}">{PHONE}</a>, email <a href="mailto:{EMAIL}">{EMAIL}</a>, or send the form below.</p></div>
 <div class="card">{form_html('hf', dark=False)}</div>
</div></section>
</main>
{footer()}
</body></html>'''

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f: f.write(s)

def main():
    # Building into the repo root: never wipe it (it holds _build/ and .git). Otherwise start clean.
    in_repo = os.path.abspath(OUT) == os.path.abspath(os.path.join(HERE, '..'))
    if os.path.exists(OUT) and not in_repo: shutil.rmtree(OUT)
    shutil.copytree(os.path.join(HERE, 'static'), OUT, dirs_exist_ok=True)
    # repo-level files (GitHub workflow for IndexNow); not served by Vercel
    shutil.copytree(os.path.join(HERE, 'static_repo'), OUT, dirs_exist_ok=True)
    for p in PAGES:
        if p['path'] == 'index':
            p["title_tag"] = f"Texas Tough Criminal Defense Attorneys | {FIRM}"
        if not p.get('title_tag') or len(p['title_tag']) > 60:
            t = p['title']
            for cand in (f"{t} | Houston & Fort Bend Attorney | {FIRM}", f"{t} | Houston & Fort Bend | {FIRM}",
                         f"{t} | Houston Lawyer | {FIRM}", f"{t} | Houston | {FIRM}", f"{t} | {FIRM}", t):
                if len(cand) <= 60: break
            p['title_tag'] = cand
        # Meta descriptions: Google shows roughly 150-160 characters
        d = p['desc']
        if len(d) < 90 and p['path'] != 'thank-you' and 'Houston' not in d:
            d = d.rstrip('.') + '. Houston and Fort Bend County defense attorneys.'
        if len(d) < 110 and p['path'] != 'thank-you':
            for add in (' Free consultation: (832) 979-0882.', ' Call (832) 979-0882.'):
                if len(d + add) <= 160: d = d + add; break
        # Fill toward the 150-160 character window with accurate, page-neutral phrases.
        if p['path'] != 'thank-you':
            fill = [' Serving Houston and Fort Bend County.', ' Free consultation: (832) 979-0882.', ' Call or text (832) 979-0882.',
                    ' Free consultation.', ' Houston and Fort Bend County.', ' Call (832) 979-0882.',
                    ' Speak with an attorney today.', ' Talk to an attorney.', ' Call today.']
            for _ in range(3):
                if len(d) >= 150: break
                opts = [a for a in fill if len(d + a) <= 160 and not ('979-0882' in a and '979-0882' in d)
                        and not ('Fort Bend' in a and 'Fort Bend' in d) and not ('consultation' in a.lower() and 'consultation' in d.lower())
                        and a.strip() not in d and not ('attorney' in a and ('with an attorney' in d or 'to an attorney' in d))]
                if not opts: break
                hit = [a for a in opts if len(d + a) >= 150]
                d = d + (min(hit, key=len) if hit else max(opts, key=len))
        p['desc'] = d
    dates_fp = os.path.join(HERE, 'page-dates.json')
    dates = json.load(open(dates_fp)) if os.path.exists(dates_fp) else {}
    first_run = not dates
    for p in PAGES:
        # 'modified' only moves when the visible page content changes. Title-tag or meta-description
        # tweaks are not content updates and must not bump dates (bulk date bumps read as a spam signal).
        sig = hashlib.md5(json.dumps([p.get(k) for k in ('title', 'title_tag', 'desc', 'h1', 'body', 'faq')], default=str).encode()).hexdigest()
        csig = hashlib.md5(json.dumps([p.get(k) for k in ('title', 'h1', 'body', 'faq', 'levels')], default=str).encode()).hexdigest()
        rec = dates.get(p['path'])
        if not rec:
            rec = {'published': SITE_LAUNCH if first_run else TODAY, 'modified': TODAY, 'sig': sig, 'csig': csig}
        elif 'csig' not in rec:
            if rec['sig'] != sig: rec['modified'] = TODAY
            rec.update(sig=sig, csig=csig)
        elif rec['csig'] != csig:
            rec.update(modified=TODAY, sig=sig, csig=csig)
        else:
            rec['sig'] = sig
        dates[p['path']] = rec
        p['_pub'], p['_mod'] = rec['published'], rec['modified']
    with open(dates_fp, 'w') as f: json.dump(dates, f, indent=1, sort_keys=True)
    for p in PAGES:
        if p['path'] == 'index':
            write(os.path.join(OUT, 'index.html'), render_home(p))
        else:
            write(os.path.join(OUT, p['path'], 'index.html'), render_interior(p))
    # 404
    p404 = {'path': '404', 'title': 'Page Not Found', 'desc': 'The page you requested could not be found.', 'kind': 'page',
            'title_tag': f'Page Not Found | {FIRM}', 'no_side': True,
            'html': f'<p>Sorry, that page does not exist. Try the <a href="/site-map/">site map</a>, go <a href="/">home</a>, or call or text <a href="tel:{TEL}">{PHONE}</a>.</p>'}
    s = render_interior(p404).replace('<meta name="robots" content="index, follow', '<meta name="robots" content="noindex, follow')
    write(os.path.join(OUT, '404.html'), s)
    # sitemap
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for p in PAGES:
        if p['path'] == 'thank-you': continue
        pr = '1.0' if p['path'] == 'index' else ('0.8' if p.get('hub') or p['path'].startswith('attorneys') else '0.6')
        imgs = ''.join(f'<image:image><image:loc>{SITE_URL}{i}</image:loc></image:image>' for i in (p.get('sitemap_images') or getattr(C, 'SITEMAP_IMAGES', {}).get(p['path'], [])))
        sm.append(f'<url><loc>{absu(p["path"]) if p["path"]!="index" else SITE_URL+"/"}</loc><lastmod>{p.get('_mod', TODAY)}</lastmod><priority>{pr}</priority>{imgs}</url>')
    # Link-hub page is a static page copied from _build/static, so it is listed here by hand.
    sm.append(f'<url><loc>{SITE_URL}/PinkLawEnterprise/</loc><lastmod>{TODAY}</lastmod><priority>0.8</priority></url>')
    sm.append('</urlset>')
    write(os.path.join(OUT, 'sitemap.xml'), '\n'.join(sm))
    # robots
    bots = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'anthropic-ai',
            'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Googlebot', 'Bingbot', 'Applebot', 'Applebot-Extended',
            'DuckAssistBot', 'meta-externalagent', 'CCBot', 'Amazonbot', 'YouBot', 'cohere-ai', 'MistralAI-User']
    rb = ''.join(f'User-agent: {b}\nAllow: /\n\n' for b in bots) + f'User-agent: *\nAllow: /\nDisallow: /thank-you/\n\nSitemap: {SITE_URL}/sitemap.xml\n'
    write(os.path.join(OUT, 'robots.txt'), rb)
    # llms.txt + llms-full.txt
    import llms
    write(os.path.join(OUT, 'llms.txt'), llms.short(globals()))
    write(os.path.join(OUT, 'llms-full.txt'), llms.full(globals()))
    # Cache busting: every /assets/ URL gets ?v=<content hash>, so a new upload is picked up
    # immediately by every browser while unchanged files stay cached.
    ASSET_RX = re.compile(r'(/assets/[A-Za-z0-9_./-]+\.(?:css|js|png|jpe?g|webp|svg|ico|gif))(\?v=[0-9a-f]+)?')
    def ver(m):
        fp = os.path.join(OUT, m.group(1).lstrip('/'))
        if not os.path.exists(fp): return m.group(1)
        return m.group(1) + '?v=' + hashlib.md5(open(fp, 'rb').read()).hexdigest()[:10]
    for root, dirs, files in os.walk(OUT):
        dirs[:] = [d for d in dirs if d not in ('_build', '.git')]
        for fn in files:
            if fn.endswith(('.html', '.css')):
                fp = os.path.join(root, fn); t = open(fp, encoding='utf-8').read()
                t2 = ASSET_RX.sub(ver, t)
                if t2 != t: open(fp, 'w', encoding='utf-8').write(t2)
    # Speed: inline site.css into every page so the first paint needs no extra request.
    css_fp = os.path.join(OUT, 'assets', 'css', 'site.css')
    css_inline = open(css_fp, encoding='utf-8').read().strip()
    LINK_RX = re.compile(r'<link rel="stylesheet" href="/assets/css/site\.css(?:\?v=[0-9a-f]+)?">')
    for root, dirs, files in os.walk(OUT):
        dirs[:] = [d for d in dirs if d not in ('_build', '.git')]
        for fn in files:
            if fn.endswith('.html'):
                fp = os.path.join(root, fn); t = open(fp, encoding='utf-8').read()
                t2 = LINK_RX.sub(lambda m: '<style>' + css_inline + '</style>', t)
                if t2 != t: open(fp, 'w', encoding='utf-8').write(t2)
    # vercel.json
    vj = {'cleanUrls': True, 'trailingSlash': True,
          'redirects': [{'source': s, 'destination': d, 'permanent': True} for s, d in C.REDIRECTS],
          'headers': [{'source': '/assets/(.*)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=31536000, immutable'}]},
                      # The printable penalty chart PDF points search engines to its HTML page.
                      {'source': '/assets/docs/texas-criminal-penalty-chart-2026-12.pdf', 'headers': [{'key': 'Link', 'value': f'<{SITE_URL}/practice-areas/texas-criminal-penalty-chart/>; rel="canonical"'}]},
                      {'source': '/((?!assets/).*)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=0, must-revalidate'}]},
                      {'source': '/(.*)', 'headers': [{'key': 'X-Content-Type-Options', 'value': 'nosniff'},
                                                      {'key': 'Referrer-Policy', 'value': 'strict-origin-when-cross-origin'},
                                                      {'key': 'X-Frame-Options', 'value': 'SAMEORIGIN'}]}]}
    write(os.path.join(OUT, 'vercel.json'), json.dumps(vj, indent=2))
    print('pages:', len(PAGES), '->', OUT)

if __name__ == '__main__':
    main()
