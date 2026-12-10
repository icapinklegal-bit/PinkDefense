"""BAC calculator widget and infographic figure. Registered into data_common.FIGS so page bodies can use
{{fig:bac-calc}}, {{fig:bac-infographic}} and {{fig:bac-infographic-link}}. Math lives in /assets/js/bac-calculator.js
(mirror and checks: _build/bac_model.py)."""
import data_common as C

CALC_URL = '/dwi-dui/bac-calculator/'
IMG = '/assets/img/bac-infographic'
IMG_W, IMG_H = 1200, 2000
IMG_ALT = ('Infographic titled Why No BAC Chart Fits Everyone. Four panels: a range chart of how much body water alcohol spreads into '
           'for men and women at each BMI class, from Maskell 2023; the same four beers producing different estimated BAC ranges for '
           'three example people; average peak BAC after the same dose of alcohol as vodka and tonic 0.077, wine 0.062 and beer 0.050, '
           'from Mitchell 2014; and an elimination range of 0.010 to 0.025 per hour, from the OSAC forensic guideline.')

STYLE = '''<style>
.bac{background:#fff;border:1px solid var(--line);border-top:4px solid var(--ruby);border-radius:var(--radius);padding:22px;margin:18px 0 26px;box-shadow:0 6px 18px rgba(52,26,30,.06)}
.bac fieldset{border:0;margin:0 0 14px;padding:0}
.bac legend,.bac label{font:600 .9rem var(--hfont);color:var(--wine);display:block;margin-bottom:4px}
.bac input,.bac select{width:100%;font:1rem var(--bfont);padding:10px;border:1px solid var(--line);border-radius:4px;background:#fff;box-sizing:border-box}
.bac .bac-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:14px}
.bac .bac-sex{display:flex;gap:18px;flex-wrap:wrap}
.bac .bac-sex label{display:flex;align-items:center;gap:6px;font-weight:500;color:var(--text)}
.bac .bac-sex input{width:auto}
.bac .bac-row{display:grid;grid-template-columns:2fr 1fr 1fr 1fr auto;gap:10px;align-items:end;margin-bottom:10px}
.bac .bac-del{border:1px solid var(--line);background:#fff;border-radius:4px;width:40px;height:42px;font-size:1.3rem;cursor:pointer;color:var(--muted)}
.bac .bac-add{background:none;border:0;color:var(--ruby);font:700 .9rem var(--hfont);cursor:pointer;padding:4px 0;margin-bottom:14px}
.bac .hint{font-size:.85rem;color:var(--muted);margin:0 0 16px}
.bac .bac-go{width:100%}
.bac-out{margin-top:20px;border-top:1px solid var(--line);padding-top:18px}
.bac-label{font:600 .85rem var(--hfont);text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin:0}
.bac-range{font:800 2.1rem var(--hfont);color:var(--ruby);margin:2px 0 12px}
.bac-bar{position:relative;height:22px;background:linear-gradient(90deg,#EFE6E6,#F6CDD0);border-radius:11px;margin:0 0 30px}
.bac-band{position:absolute;top:0;bottom:0;background:var(--grad-btn);border-radius:11px}
.bac-mark{position:absolute;top:-4px;bottom:-4px;border-left:2px dashed var(--ink)}
.bac-mark i{position:absolute;top:28px;left:-14px;font:700 .8rem var(--hfont);font-style:normal;color:var(--ink)}
.bac-verdict{font-weight:600}
.bac-math{margin:12px 0;font-size:.95rem}
.bac-math summary{cursor:pointer;font-weight:700;color:var(--wine)}
.bac-cta{background:var(--cream);border-left:4px solid var(--ruby);padding:16px;border-radius:4px;margin-top:16px}
.bac-cta .btn{margin:6px 8px 0 0}
.bac-err{color:var(--ruby);font-weight:700}
.bac-note{font-size:.88rem;color:var(--muted);margin:12px 0 0}
.bac-disc{background:#FFF6F6;border:2px solid var(--ruby);border-radius:6px;padding:12px 14px;margin:4px 0 16px;font-size:.92rem;line-height:1.45;color:var(--text)}
.bac-disc strong{color:var(--ruby)}
.bac-fig{margin:24px 0}
.bac-fig a.fig-img{max-width:760px}
.bac-promo{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:22px;align-items:center;background:var(--cream);border:1px solid var(--line);border-radius:var(--radius);padding:20px;margin:24px 0}
.bac-promo h3{margin-top:0}
.bac-promo .btn,.bac-cta .btn{text-decoration:none}
@media (max-width:760px){.bac .bac-grid{grid-template-columns:1fr 1fr}.bac .bac-row{grid-template-columns:1fr 1fr}.bac .bac-type{grid-column:1/-1}.bac-promo{grid-template-columns:1fr}.bac-range{font-size:1.7rem}}
</style>'''

CALC = STYLE + '''<section class="bac" id="bac-calc" aria-label="BAC range estimator">
<form novalidate>
 <fieldset><legend>Sex used in the formulas</legend><div class="bac-sex">
  <label><input type="radio" name="bac-sex" value="m"> Male</label>
  <label><input type="radio" name="bac-sex" value="f"> Female</label></div></fieldset>
 <div class="bac-grid">
  <div><label for="bac-age">Age</label><input id="bac-age" type="number" min="18" max="100" value="30" inputmode="numeric"></div>
  <div><label for="bac-ft">Height (ft)</label><input id="bac-ft" type="number" min="4" max="7" value="5" inputmode="numeric"></div>
  <div><label for="bac-in">Height (in)</label><input id="bac-in" type="number" min="0" max="11" value="9" inputmode="numeric"></div>
  <div><label for="bac-lb">Weight (lb)</label><input id="bac-lb" type="number" min="90" max="450" value="180" inputmode="numeric"></div>
 </div>
 <p class="hint">Age changes the result for men only. The most accurate published equation for women uses height and weight (BMI) but not age.</p>
 <fieldset><legend>What did you drink?</legend><div class="bac-rows"></div>
 <button type="button" class="bac-add">+ Add another drink type</button></fieldset>
 <div class="bac-grid"><div style="grid-column:span 2"><label for="bac-hrs">Hours since your first drink</label><input id="bac-hrs" type="number" min="0" max="24" step="0.25" value="2" inputmode="decimal"></div></div>
 <div class="bac-disc" role="note"><strong>IMPORTANT DISCLAIMER: ESTIMATE ONLY.</strong> This BAC calculator provides rough mathematical estimates for general educational and entertainment purposes only. It is not legal, medical, or scientific advice and cannot determine whether it is safe or legal for you to drive. Never rely on this tool to decide whether to operate a motor vehicle or watercraft. Pink Law Enterprise does not condone operating any vehicle impaired.</div>
 <button type="submit" class="btn btn-grad bac-go">Estimate my BAC range</button>
</form>
<div class="bac-out" aria-live="polite" hidden></div>
</section>
<noscript><p><strong>The BAC estimator needs JavaScript.</strong> The method and all of the formulas are explained below.</p></noscript>
<script src="/assets/js/bac-calculator.js" defer></script>'''


def _picture(eager=False):
    load = '' if eager else ' loading="lazy"'
    return (f'<picture><source type="image/webp" srcset="{IMG}-800.webp 800w, {IMG}-1200.webp 1200w" sizes="(max-width:760px) 100vw, 760px">'
            f'<img src="{IMG}-1200.jpg" width="{IMG_W}" height="{IMG_H}" alt="{C.esc(IMG_ALT)}"{load} decoding="async"></picture>')


FIG = (f'<figure class="fig bac-fig"><a class="fig-img" href="{CALC_URL}">{_picture()}</a>'
       f'<figcaption>Original PinkDefense infographic built from the OSAC forensic guideline (NIST), Maskell et al. 2019 and 2023, and Mitchell et al. 2014. '
       f'<a href="{CALC_URL}">Estimate your own BAC range</a></figcaption></figure>')

PROMO = (STYLE + f'<div class="bac-promo"><a class="fig-img" href="{CALC_URL}" aria-label="Open the BAC calculator">{_picture()}</a>'
         f'<div><h3>Why No BAC Chart Fits Everyone</h3>'
         f'<p>The same four beers can put two people in very different places. Body water, sex, height, weight, age and how fast your liver clears alcohol all move the number, and forensic guidelines say a single BAC value is not supported. That is why we built an estimator that shows a range instead of a guess.</p>'
         f'<p><a class="btn btn-grad" href="{CALC_URL}">Try the BAC Calculator</a></p>'
         f'<p class="fine">Built from the OSAC forensic toxicology guideline (NIST) and peer-reviewed research. Educational estimate only.</p></div></div>')

C.FIGS['bac-calc'] = CALC
C.FIGS['bac-infographic'] = FIG
C.FIGS['bac-infographic-link'] = PROMO
