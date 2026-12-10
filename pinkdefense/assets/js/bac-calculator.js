/* PinkDefense BAC range estimator.
   Method: Widmark relationship as set out in OSAC 2020-S-0003 (NIST OSAC Forensic Toxicology Subcommittee).
   Volume of distribution (Vd): men, Watson et al. total body water / (weight x 0.825 blood water, Maskell 2023);
   women, Forrest BMI equation (as simplified in Searle 2015). Both were the most accurate equations in Maskell et al. 2019,
   whose 95% ranges (+/-0.13 L/kg men, +/-0.15 L/kg women) set the band. Elimination 0.010 to 0.025 g/dL per hour (OSAC 4.1.3.1).
   Mirror implementation and tests: _build/bac_model.py */
(function () {
  'use strict';
  var root = document.getElementById('bac-calc');
  if (!root) return;

  var LB_KG = 0.454, OZ_ML = 29.6, IN_CM = 2.54, RHO = 0.789, FW_MALE = 0.825;
  var BAND = { m: 0.13, f: 0.15 }, BETA_LO = 0.010, BETA_HI = 0.025;
  /* Drink menu. ABVs are brand-listed values; cocktails count only the alcohol-bearing ingredients of a standard recipe
     (IBA official recipes; Ranch Water per Texas Monthly), so "oz" is liquor ounces for those rows.
     Drinks share a row only when their standard serving carries similar alcohol. */
  var PRESETS = {
    beer:     { g: 'Beer & seltzer', label: 'Beer: Budweiser, Heineken, Corona, Modelo (12 oz, 5%)', oz: 12, abv: 5 },
    light:    { g: 'Beer & seltzer', label: 'Light beer: Michelob Ultra, Bud Light, Coors Light, Miller Lite (12 oz, 4.2%)', oz: 12, abv: 4.2 },
    ipa:      { g: 'Beer & seltzer', label: 'IPA or craft beer (12 oz, 6.5%)', oz: 12, abv: 6.5 },
    pint:     { g: 'Beer & seltzer', label: 'Pint of draft beer (16 oz, 5%)', oz: 16, abv: 5 },
    lpint:    { g: 'Beer & seltzer', label: 'Pint of light beer: Michelob Ultra, Bud Light (16 oz, 4.2%)', oz: 16, abv: 4.2 },
    seltzer:  { g: 'Beer & seltzer', label: 'Hard seltzer: White Claw, Truly, High Noon (12 oz, 5%)', oz: 12, abv: 5 },
    red:      { g: 'Wine', label: 'Red wine: Josh Cellars, 19 Crimes, Chateau Ste. Michelle (5 oz, 13.5%)', oz: 5, abv: 13.5 },
    wine:     { g: 'Wine', label: 'White or rosé wine (5 oz, 12%)', oz: 5, abv: 12 },
    prosecco: { g: 'Wine', label: 'Prosecco or sparkling: La Marca, Josh Cellars (5 oz, 11%)', oz: 5, abv: 11 },
    mimosa:   { g: 'Wine', label: 'Mimosa (5 oz, half prosecco and half orange juice)', oz: 5, abv: 5.5 },
    shot:     { g: 'Liquor & cocktails', label: "Liquor shot: Tito's, Jack Daniel's, Patrón, Jameson (1.5 oz, 40%)", oz: 1.5, abv: 40 },
    single:   { g: 'Liquor & cocktails', label: 'Vodka Soda, Jack & Coke, or Old Fashioned (1.5 oz liquor, 40%)', oz: 1.5, abv: 40 },
    ranch:    { g: 'Liquor & cocktails', label: 'Ranch Water (2 oz tequila, 40%)', oz: 2, abv: 40 },
    marg:     { g: 'Liquor & cocktails', label: 'Margarita (2.4 oz tequila and triple sec, 40%)', oz: 2.4, abv: 40 },
    espresso: { g: 'Liquor & cocktails', label: 'Espresso Martini (2.7 oz vodka and Kahlúa, 32.5%)', oz: 2.7, abv: 32.5 },
    custom:   { g: 'Other', label: 'Custom drink (enter ounces and alcohol %)', oz: 12, abv: 5 }
  };

  var form = root.querySelector('form');
  var rows = root.querySelector('.bac-rows');
  var out = root.querySelector('.bac-out');
  var addBtn = root.querySelector('.bac-add');
  var n = 0;

  function num(el) { var v = parseFloat(el.value); return isFinite(v) ? v : NaN; }
  function f3(x) { return x.toFixed(3); }

  function addRow(type, count) {
    n += 1;
    var id = 'bac-d' + n, p = PRESETS[type];
    var opts = '', grp = '';
    Object.keys(PRESETS).forEach(function (k) {
      var q = PRESETS[k];
      if (q.g !== grp) { opts += (grp ? '</optgroup>' : '') + '<optgroup label="' + q.g + '">'; grp = q.g; }
      opts += '<option value="' + k + '"' + (k === type ? ' selected' : '') + '>' + q.label + '</option>';
    });
    opts += '</optgroup>';
    var row = document.createElement('div');
    row.className = 'bac-row';
    row.innerHTML =
      '<div class="bac-f bac-type"><label for="' + id + '-t">Drink</label><select id="' + id + '-t">' + opts + '</select></div>' +
      '<div class="bac-f"><label for="' + id + '-n">How many</label><input id="' + id + '-n" type="number" min="0" max="40" step="1" value="' + count + '" inputmode="numeric"></div>' +
      '<div class="bac-f"><label for="' + id + '-o">Ounces each</label><input id="' + id + '-o" type="number" min="0.5" max="64" step="0.5" value="' + p.oz + '" inputmode="decimal"></div>' +
      '<div class="bac-f"><label for="' + id + '-a">Alcohol %</label><input id="' + id + '-a" type="number" min="0.5" max="75" step="0.1" value="' + p.abv + '" inputmode="decimal"></div>' +
      '<button type="button" class="bac-del" aria-label="Remove this drink">&times;</button>';
    var sel = row.querySelector('select');
    sel.addEventListener('change', function () {
      var q = PRESETS[sel.value];
      if (sel.value !== 'custom') { row.querySelector('#' + id + '-o').value = q.oz; row.querySelector('#' + id + '-a').value = q.abv; }
    });
    row.querySelector('.bac-del').addEventListener('click', function () {
      if (rows.children.length > 1) row.remove();
    });
    rows.appendChild(row);
  }

  function drinksGrams() {
    var g = 0, ok = true;
    Array.prototype.forEach.call(rows.children, function (r) {
      var ins = r.querySelectorAll('input');
      var c = num(ins[0]), oz = num(ins[1]), abv = num(ins[2]);
      if (!(c >= 0) || !(oz > 0) || !(abv > 0) || abv > 100) { ok = false; return; }
      g += c * oz * OZ_ML * (abv / 100) * RHO;
    });
    return ok ? g : NaN;
  }

  function vdFor(sex, age, hCm, wKg) {
    if (sex === 'm') {
      var tbw = 2.447 - 0.09516 * age + 0.1074 * hCm + 0.3362 * wKg;
      return tbw / (wKg * FW_MALE);
    }
    var bmi = wKg / Math.pow(hCm / 100, 2);
    return 0.9367 - 0.01240 * bmi;
  }

  function fail(msg) {
    out.hidden = false;
    out.innerHTML = '<p class="bac-err" role="alert">' + msg + '</p>';
  }

  function calc(e) {
    e.preventDefault();
    var sexEl = form.querySelector('input[name="bac-sex"]:checked');
    var sex = sexEl ? sexEl.value : '';
    var age = num(form.querySelector('#bac-age'));
    var ft = num(form.querySelector('#bac-ft')), inch = num(form.querySelector('#bac-in'));
    var lb = num(form.querySelector('#bac-lb'));
    var hrs = num(form.querySelector('#bac-hrs'));
    if (!sex) return fail('Choose the sex used in the formulas.');
    if (!(age >= 18 && age <= 100)) return fail('Enter an age from 18 to 100.');
    if (!(ft >= 4 && ft <= 7) || !(inch >= 0 && inch < 12)) return fail('Enter a height between 4 ft and 7 ft 11 in.');
    if (!(lb >= 90 && lb <= 450)) return fail('Enter a weight from 90 to 450 pounds.');
    if (!(hrs >= 0 && hrs <= 24)) return fail('Enter the hours since the first drink (0 to 24).');
    var g = drinksGrams();
    if (!isFinite(g)) return fail('Check each drink: count, ounces and alcohol percentage must be filled in.');
    if (g <= 0) return fail('Add at least one drink.');

    var wKg = lb * LB_KG, hCm = (ft * 12 + inch) * IN_CM;
    var bmi = wKg / Math.pow(hCm / 100, 2);
    if (bmi < 16 || bmi > 45) {
      return fail('That height and weight give a BMI of ' + bmi.toFixed(1) + '. The published formulas this tool uses are not reliable outside a BMI of about 16 to 45, so we will not show a number. A defense toxicologist can work up a case-specific range; call or text <a href="tel:+18329790882">(832) 979-0882</a>.');
    }
    var vd = vdFor(sex, age, hCm, wKg);
    var vLo = vd - BAND[sex], vHi = vd + BAND[sex];
    var peakHi = g / (vLo * wKg * 10), peakLo = g / (vHi * wKg * 10);
    var hi = Math.max(0, peakHi - BETA_LO * hrs), lo = Math.max(0, peakLo - BETA_HI * hrs);
    render({ g: g, vd: vd, vLo: vLo, vHi: vHi, peakLo: peakLo, peakHi: peakHi, lo: lo, hi: hi, hrs: hrs, age: age, sex: sex, bmi: bmi });
  }

  function render(r) {
    var MAX = 0.30;
    var pct = function (x) { return Math.min(100, x / MAX * 100); };
    var rangeTxt = (r.hi < 0.020) ? 'below 0.020' : (r.lo < 0.020 ? 'below 0.020 to ' + f3(r.hi) : f3(r.lo) + ' to ' + f3(r.hi));
    var verdict;
    if (r.hi < 0.020) verdict = 'The whole estimated range is near zero. Below 0.020, alcohol is no longer eliminated at a steady rate, so forensic guidelines do not support calculations at these levels.';
    else if (r.hi < 0.08) verdict = 'The whole estimated range is below 0.08. Texas can still charge DWI on a claim that you lost the normal use of your mental or physical faculties, so a low number is not the end of the analysis.';
    else if (r.lo >= 0.08) verdict = 'The whole estimated range is at or above 0.08. Even so, an estimate is not evidence of what your BAC was while driving, and breath and blood results can be challenged.';
    else verdict = 'Your estimated range crosses 0.08. The science alone cannot say which side of the line you were on, which is exactly the kind of uncertainty a defense lawyer and toxicologist can use.';
    var high = r.hi >= 0.15 ? '<p>Part of this range is at or above <strong>0.15</strong>. Under Texas Penal Code &sect; 49.04(d), a test result of 0.15 or more at the time of analysis raises a DWI to a Class A misdemeanor. <a href="/dwi-dui/dwi-with-0-15-bac/">How 0.15 cases are defended</a>.</p>' : '';
    var minor = r.age < 21 ? '<p><strong>Under 21:</strong> Texas has zero tolerance. Any detectable amount of alcohol can support a DUI by a minor charge. <a href="/dwi-dui/underage-dwi/">Underage DWI and DUI</a>.</p>' : '';
    out.hidden = false;
    out.innerHTML =
      '<p class="bac-label">Estimated BAC range (g/dL)</p>' +
      '<p class="bac-range">' + rangeTxt + '</p>' +
      '<div class="bac-bar" role="img" aria-label="Estimated range ' + rangeTxt + ' on a scale from 0 to 0.30, with marks at 0.08 and 0.15">' +
        '<span class="bac-band" style="left:' + pct(r.lo) + '%;width:' + Math.max(1, pct(r.hi) - pct(r.lo)) + '%"></span>' +
        '<span class="bac-mark" style="left:' + pct(0.08) + '%"><i>0.08</i></span>' +
        '<span class="bac-mark" style="left:' + pct(0.15) + '%"><i>0.15</i></span>' +
      '</div>' +
      '<p class="bac-verdict">' + verdict + '</p>' + high + minor +
      '<p class="bac-note"><strong>Estimate only.</strong> This number cannot tell you whether it is safe or legal to drive. Never use it to decide whether to operate a motor vehicle or watercraft.</p>' +
      '<details class="bac-math"><summary>Show the math</summary><ul>' +
        '<li>Alcohol consumed: <strong>' + r.g.toFixed(1) + ' g</strong> (about ' + (r.g / 14).toFixed(1) + ' standard drinks of 14 g)</li>' +
        '<li>Body water factor (Vd): ' + r.vd.toFixed(2) + ' L/kg, range ' + r.vLo.toFixed(2) + ' to ' + r.vHi.toFixed(2) + ' (' + (r.sex === 'm' ? 'Watson equation, &plusmn;0.13' : 'Forrest BMI equation, BMI ' + r.bmi.toFixed(1) + ', &plusmn;0.15') + ')</li>' +
        '<li>Peak if all alcohol were absorbed at once and none eliminated: ' + f3(r.peakLo) + ' to ' + f3(r.peakHi) + '</li>' +
        '<li>Eliminated over ' + r.hrs + ' hour' + (r.hrs === 1 ? '' : 's') + ': ' + f3(BETA_LO * r.hrs) + ' to ' + f3(BETA_HI * r.hrs) + ' (0.010 to 0.025 per hour)</li>' +
      '</ul><p>The high end pairs the smallest body water factor with the slowest elimination; the low end pairs the largest with the fastest. The estimate assumes every drink is fully absorbed, which can take up to 2 hours after the last drink.</p></details>' +
      '<div class="bac-cta"><p><strong>Arrested for DWI in Houston or Fort Bend County?</strong> A breath or blood number is evidence the State has to prove, not a verdict. You have 15 days to request an ALR hearing.</p>' +
      '<a class="btn btn-grad" href="tel:+18329790882">Call (832) 979-0882</a> <a class="btn btn-outline" href="/contact/">Free consultation</a></div>';
    try {
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push({ event: 'bac_calculator_used', bac_band: r.hi < 0.08 ? 'below_08' : (r.lo >= 0.08 ? 'above_08' : 'crosses_08') });
    } catch (err) { /* analytics optional */ }
    if (out.scrollIntoView && window.matchMedia && window.matchMedia('(max-width:760px)').matches) out.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  form.addEventListener('submit', calc);
  addBtn.addEventListener('click', function () { addRow('beer', 1); });
  addRow('beer', 3);
})();
