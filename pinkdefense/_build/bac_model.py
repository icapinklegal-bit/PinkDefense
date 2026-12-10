"""Reference implementation of the PinkDefense BAC range estimator (mirrors bac-calculator.js).
Sources: OSAC 2020-S-0003; Maskell et al. 2019 (Forensic Sci Int 294:124-131); Maskell 2023 (J Forensic Sci);
Searle 2015 (Med Sci Law 55:58-64)."""
LB_KG = 0.454      # OSAC 4.6
OZ_ML = 29.6       # OSAC 4.6
IN_CM = 2.54       # OSAC 4.6
RHO = 0.789        # OSAC 4.7 density of ethanol g/mL
FW_MALE = 0.825    # Maskell 2023 water content of blood, males
BAND = {'m': 0.13, 'f': 0.15}   # Maskell 2019 95% range, L/kg
BETA = (0.010, 0.025)           # OSAC 4.1.3.1 g/dL/hr


def grams(drinks):
    return sum(n * oz * OZ_ML * abv / 100 * RHO for n, oz, abv in drinks)


def vd(sex, age, height_in, weight_lb):
    w = weight_lb * LB_KG
    h = height_in * IN_CM
    if sex == 'm':
        tbw = 2.447 - 0.09516 * age + 0.1074 * h + 0.3362 * w   # Watson (validated by Maskell 2019)
        return tbw / (w * FW_MALE)
    bmi = w / (h / 100) ** 2
    return 0.9367 - 0.01240 * bmi                                # Forrest, as simplified by Searle 2015


def estimate(sex, age, height_in, weight_lb, drinks, hours):
    w = weight_lb * LB_KG
    g = grams(drinks)
    v = vd(sex, age, height_in, weight_lb)
    vlo, vhi = v - BAND[sex], v + BAND[sex]
    peak_hi = g / (vlo * w * 10)
    peak_lo = g / (vhi * w * 10)
    hi = max(0.0, peak_hi - BETA[0] * hours)
    lo = max(0.0, peak_lo - BETA[1] * hours)
    return dict(grams=g, vd=v, vd_lo=vlo, vd_hi=vhi, peak_lo=peak_lo, peak_hi=peak_hi, lo=lo, hi=hi)


if __name__ == '__main__':
    # OSAC A.1.2 check: 2 pints of 4.3% beer = 32 g; at Vd 0.40-0.80 and 104 kg -> 0.077 / 0.038
    g = grams([(2, 16, 4.3)])
    w = 230 * LB_KG
    print('OSAC A.1.2 grams', round(g, 1), 'AC', round(g / (0.40 * w * 10), 3), round(g / (0.80 * w * 10), 3))
    # OSAC A.3 shot of tequila = 14 g
    print('shot grams', round(grams([(1, 1.5, 40)]), 1), 'beer 12oz 5%', round(grams([(1, 12, 5)]), 1), 'wine 5oz 12%', round(grams([(1, 5, 12)]), 1))
    for args in [('m', 35, 70, 180, [(4, 12, 5)], 0), ('m', 35, 70, 180, [(4, 12, 5)], 2),
                 ('f', 35, 64, 140, [(4, 12, 5)], 0), ('f', 35, 64, 220, [(4, 12, 5)], 0),
                 ('m', 60, 70, 180, [(4, 12, 5)], 0), ('m', 25, 70, 180, [(4, 12, 5)], 0)]:
        r = estimate(*args)
        print(args[:4], args[5], {k: round(x, 3) for k, x in r.items()})
