"""Texas Criminal Penalty Chart (added 2026-12-12).

A child of the general criminal defense page (/practice-areas/). Every offense level from Class C to capital,
the Health and Safety Code Chapter 481 drug tiers, and the Penal Code § 31.03 theft ladder, with links to the
matching practice pages and to the official statutes. Grades were checked against the statute text in effect on
2026-12-12, including the 89th Legislature's 2025 regular session and second called session.

The printable version is /assets/docs/texas-criminal-penalty-chart-2026-12.pdf (3 sheets). When the chart is
revised, save the PDF under a new dated file name: /assets/ files are cached for a year.
Registers {{fig:chart-*}} figures used in the page body.
"""
import html
import re

from mk import P
import data_common as C

PATH = 'practice-areas/texas-criminal-penalty-chart'
URL = f'/{PATH}/'
PDF = '/assets/docs/texas-criminal-penalty-chart-2026-12.pdf'
PDF_NAME = 'Texas Criminal Penalty Chart (PDF, 3 pages)'

esc = html.escape
CODES = {'PE': 'Penal Code', 'HS': 'Health &amp; Safety Code', 'TN': 'Transportation Code'}


def law(sec, code='PE'):
    """Statute cite linked to the official Texas statutes site. sec may carry subsections, e.g. '49.04(e)'."""
    base = re.match(r'\d+[A-Z]?\.\d+[A-Z]?', sec).group(0)
    pre = '' if code == 'PE' else ('HSC ' if code == 'HS' else 'Transp. Code ')
    return (f'<a href="https://statutes.capitol.texas.gov/GetStatute.aspx?Code={code}&amp;Value={base}" '
            f'target="_blank" rel="noopener">{pre}&sect;&nbsp;{esc(sec)}</a>')


def cites(spec):
    """'22.01(a)(2); HS:481.125(a)' -> linked cites."""
    out = []
    for part in spec.split(';'):
        part = part.strip()
        code, sec = (part.split(':', 1) if ':' in part else ('PE', part))
        out.append(law(sec, code))
    return ', '.join(out)


def row(name, link, spec, note):
    nm = f'<a href="/{link}/">{esc(name)}</a>' if link else esc(name)
    return f'<tr><td>{nm}</td><td class="cite">{cites(spec)}</td><td>{esc(note)}</td></tr>'


def table(rows, heads=('Offense', 'Statute', 'When it applies')):
    th = ''.join(f'<th>{h}</th>' for h in heads)
    return (f'<div class="tbl-wrap"><table class="pen chart"><thead><tr>{th}</tr></thead><tbody>'
            + ''.join(row(*r) for r in rows) + '</tbody></table></div>')


# ---------------------------------------------------------------- punishment ranges
LEVEL_ROWS = [
    ('Class C misdemeanor', 'misdemeanors/class-c-misdemeanor', 'Fine only, no jail', '$500', '12.23'),
    ('Class B misdemeanor', 'misdemeanors/class-b-misdemeanor', 'Up to 180 days in county jail', '$2,000', '12.22'),
    ('Class A misdemeanor', 'misdemeanors/class-a-misdemeanor', 'Up to 1 year in county jail', '$4,000', '12.21'),
    ('State jail felony', 'felonies/state-jail-felony', '180 days to 2 years in a state jail', '$10,000', '12.35'),
    ('Third degree felony', 'felonies/third-degree-felony', '2 to 10 years in prison', '$10,000', '12.34'),
    ('Second degree felony', 'felonies/second-degree-felony', '2 to 20 years in prison', '$10,000', '12.33'),
    ('First degree felony', 'felonies/first-degree-felony', '5 to 99 years or life in prison', '$10,000', '12.32'),
    ('Capital felony', 'felonies', 'Life without parole, or death if the State seeks it', 'None', '12.31'),
]
C.FIGS['chart-levels'] = (
    '<div class="tbl-wrap"><table class="pen chart"><thead><tr><th>Offense level</th><th>Punishment range</th>'
    '<th>Maximum fine</th><th>Statute</th></tr></thead><tbody>'
    + ''.join(f'<tr><td><a href="/{l}/">{esc(n)}</a></td><td>{esc(r)}</td><td>{esc(f)}</td><td class="cite">{law(s)}</td></tr>'
              for n, l, r, f, s in LEVEL_ROWS)
    + '</tbody></table></div>')

# ---------------------------------------------------------------- offenses by level
CLASS_C = [
    ('Assault by threat or offensive contact', 'violent-crimes/assault-by-contact', '22.01(a)(2), (3)', 'A threat of injury or an offensive touching, with no injury'),
    ('Criminal mischief', 'theft-property-crimes/criminal-mischief', '28.03', 'Damage under $100'),
    ('Disorderly conduct', 'violent-crimes/disorderly-conduct-deadly-conduct', '42.01', 'Most forms; Class B if a firearm is displayed or fired'),
    ('Gambling', None, '47.02', 'Betting on a game or contest'),
    ('Leaving a child in a vehicle', None, '22.10', 'Child under 7, left more than 5 minutes without someone 14 or older'),
    ('Possession of drug paraphernalia', 'drug-charges/possession-of-drug-paraphernalia', 'HS:481.125(a)', 'Use or possession'),
    ('Public intoxication', 'alcohol-offenses/public-intoxication', '49.02', 'Base offense'),
    ('Theft', 'theft-property-crimes', '31.03(e)(1)', 'Under $100 with no prior theft conviction'),
]
CLASS_B = [
    ('Criminal mischief', 'theft-property-crimes/criminal-mischief', '28.03', '$100 to under $750'),
    ('Criminal trespass', 'theft-property-crimes/criminal-trespass', '30.05', 'Base offense'),
    ('DWI, first offense', 'dwi-dui/first-dwi', '49.04', 'BAC under 0.15; at least 72 hours in jail, or 6 days with an open container'),
    ('Boating or flying while intoxicated, first offense', 'dwi-dui/bwi', '49.05; 49.06', 'Base offense'),
    ('Drone over a correctional or detention facility', None, '38.115', 'Base offense'),
    ('Striking an unattended vehicle', 'serious-traffic-offenses/accidents-involving-vehicles', 'TN:550.024', 'Damage of $200 or more'),
    ('Failure to identify', 'arrests/failure-to-identify', '38.02(b)', 'Giving a false name, address or birth date after an arrest or detention'),
    ('False report to a peace officer', None, '37.08', 'Base offense'),
    ('Harassment', 'violent-crimes/cyberstalking', '42.07', 'First offense'),
    ('Illegal entry from a foreign nation', None, '51.02', 'First offense'),
    ('Indecent exposure', 'sex-crimes/indecent-exposure', '21.08', 'First offense'),
    ('Interference with public duties', 'arrests/interference-with-public-duties', '38.15', 'Base offense'),
    ('Obstruction of a highway or passageway', 'dwi-dui/obstruction-of-a-highway', '42.03', 'Base offense'),
    ('Possession of marijuana', 'marijuana-defense/possession-of-marijuana', 'HS:481.121', '2 ounces or less'),
    ('Prostitution', 'sex-crimes/prostitution', '43.02(c)', 'Selling, with no prior conviction'),
    ('Riot', None, '42.02', 'Base offense'),
    ('Silent or abusive 9-1-1 calls', None, '42.061', 'First offense'),
    ('Terroristic threat', 'violent-crimes/terroristic-threats', '22.07(c)', 'Threat that places a person in fear of imminent serious bodily injury'),
    ('Theft', 'theft-property-crimes', '31.03(e)(2)', '$100 to under $750; under $100 with a prior theft conviction; or a driver\'s license or ID card'),
]
CLASS_A = [
    ('Assault causing bodily injury', 'violent-crimes/assault-causing-bodily-injury', '22.01(a)(1)', 'First offense'),
    ('Assault family violence', 'domestic-family-violence/assault-family-violence', '22.01(a)(1)', 'First offense with no strangulation allegation'),
    ('Burglary of a vehicle', 'theft-property-crimes/burglary', '30.04', 'No prior conviction'),
    ('Criminal mischief', 'theft-property-crimes/criminal-mischief', '28.03', '$750 to under $2,500'),
    ('Criminal trespass', 'theft-property-crimes/criminal-trespass', '30.05(d)(3)', 'In a home or shelter, on a critical infrastructure facility, or carrying a deadly weapon'),
    ('Cruelty to non-livestock animals', None, '42.092', 'Neglect, abandonment, cruel confinement or bodily injury'),
    ('DWI, second offense', 'dwi-dui/second-dwi', '49.09(a)', 'One prior intoxication conviction; at least 30 days in jail'),
    ('DWI with a BAC of 0.15 or more', 'dwi-dui/dwi-with-0-15-bac', '49.04(d)', 'First offense'),
    ('Evading arrest on foot', 'arrests/evading-arrest-or-detention', '38.04', 'No prior evading conviction'),
    ('Failure to identify as a fugitive', 'arrests/failure-to-identify', '38.02(d)(2)', 'False information given while a fugitive'),
    ('False alarm or report', 'student-defense/false-alarm-or-report', '42.06', 'Base offense'),
    ('False report to induce an emergency response ("swatting")', None, '42.0601', 'Base offense'),
    ('Harassment', 'violent-crimes/cyberstalking', '42.07(c)', 'Prior conviction; online harassment of a minor meant to cause suicide or serious injury; or a utility worker or court employee victim'),
    ('Illegal reentry', None, '51.03', 'Base offense'),
    ('Indecent assault', 'sex-crimes/indecent-assault', '22.012', 'Base offense'),
    ('Indecent exposure', 'sex-crimes/indecent-exposure', '21.08', 'One prior conviction'),
    ('Obstruction of a highway', 'serious-traffic-offenses/racing', '42.03(d)', 'Reckless driving exhibition, such as a street takeover'),
    ('Perjury', 'texas-criminal-process/perjury', '37.02', 'Base offense'),
    ('Prostitution', 'sex-crimes/prostitution', '43.02(c)(1)', 'One or two prior convictions'),
    ('Public lewdness', 'sex-crimes/public-lewdness', '21.07', 'Base offense'),
    ('Resisting arrest, search or transport', 'arrests/resisting-arrest', '38.03', 'No deadly weapon'),
    ('Terroristic threat', 'violent-crimes/terroristic-threats', '22.07(c), (d)', 'Against a family member or public servant, or meant to interrupt use of a building or public place'),
    ('Theft', 'theft-property-crimes', '31.03(e)(3)', '$750 to under $2,500'),
    ('Unlawful carrying of a weapon', 'weapon-firearm-charges/unlawfully-carrying-a-weapon', '46.02(b)', 'Base offense, such as carrying while intoxicated; see the felony rows for people barred from having a firearm'),
    ('Unlawful restraint', 'violent-crimes/unlawful-restraint', '20.02(c)', 'Base offense'),
    ('Violation of a protective order or bond condition', 'domestic-family-violence/violation-of-protective-order', '25.07(g)', 'No more than one prior conviction'),
    ('Voyeurism', None, '21.17(b)', 'Base offense since September 1, 2025'),
]
SJF = [
    ('Criminally negligent homicide', None, '19.05', 'Base offense'),
    ('Unlawful restraint', 'violent-crimes/unlawful-restraint', '20.02(c)(1)', 'Child under 17'),
    ('Indecent exposure', 'sex-crimes/indecent-exposure', '21.08', 'Two or more prior convictions'),
    ('Invasive visual recording', 'sex-crimes/invasive-visual-recording', '21.15', 'Base offense'),
    ('Voyeurism', None, '21.17(c)', 'Prior conviction, victim under 18, or on a college campus'),
    ('Indecent assault', 'sex-crimes/indecent-assault', '22.012(b)(1)', 'Prior conviction, or a health care provider during treatment'),
    ('Injury to a child, elderly or disabled person', 'domestic-family-violence/child-abuse-and-injury-to-a-child', '22.04(f), (g)', 'Bodily injury caused recklessly, or injury caused with criminal negligence'),
    ('Abandoning or endangering a child, elderly or disabled person', 'domestic-family-violence/abandoning-or-endangering-a-child', '22.041', 'Base offense'),
    ('Terroristic threat', 'violent-crimes/terroristic-threats', '22.07(c-1), (d)', 'Against a peace officer or judge, or causing a loss of $1,500 or more'),
    ('Interference with child custody or the rights of a guardian', None, '25.03; 25.10', 'Base offense'),
    ('Violation of a protective order', 'domestic-family-violence/violation-of-protective-order', '25.07(g)(1)', 'Post-conviction Chapter 7B order, or any covered order violated while possessing a deadly weapon'),
    ('Interference with an emergency request for assistance', 'domestic-family-violence/interference-with-emergency-call', '42.062', 'Prior conviction'),
    ('Criminal mischief or graffiti', 'theft-property-crimes/criminal-mischief', '28.03; 28.08', '$2,500 to under $30,000, or $750 to under $30,000 at a school, place of worship or monument'),
    ('Arson', None, '28.02(e), (f)', 'Reckless arson, such as a fire started while making drugs'),
    ('Burglary of a building', 'theft-property-crimes/burglary', '30.02(c)(1)', 'Not a home'),
    ('Burglary of a vehicle', 'theft-property-crimes/burglary', '30.04(d)(2)', 'Two or more prior convictions'),
    ('Theft', 'theft-property-crimes', '31.03(e)(4)', '$2,500 to under $30,000; any firearm; from a person; or under $2,500 with two prior theft convictions'),
    ('Value-graded fraud, computer crimes and money laundering', 'theft-property-crimes/fraud-forgery', '32.45; 33.02; 34.02', '$2,500 to under $30,000'),
    ('Forgery', 'theft-property-crimes/fraud-forgery/forgery-of-a-financial-instrument', '32.21', 'Base offense, or $750 to under $2,500 when used to get property'),
    ('Credit or debit card abuse', 'theft-property-crimes/credit-debit-card-abuse', '32.31', 'Any amount'),
    ('Fraudulent use of identifying information', None, '32.51', 'Fewer than 5 items'),
    ('Unauthorized use of a vehicle', 'theft-property-crimes/auto-theft', '31.07', 'Base offense'),
    ('Unauthorized possession of a catalytic converter', None, '31.21', 'Base offense'),
    ('Evading arrest or detention', 'arrests/evading-arrest-or-detention', '38.04(b)(1)', 'Prior evading conviction'),
    ('Tampering with an electronic monitoring device', None, '38.112', 'Base offense; third degree in super-intensive supervision'),
    ('Drone over a correctional or detention facility', None, '38.115', 'Used to deliver contraband'),
    ('False alarm or report', 'student-defense/false-alarm-or-report', '42.06', 'Involving a school, college or public service'),
    ('False report to induce an emergency response ("swatting")', None, '42.0601', 'Two or more prior convictions'),
    ('Abuse of a corpse', None, '42.08', 'Disturbing, concealing or trafficking a corpse'),
    ('Dog fighting', None, '42.10', 'Causing or taking part in a fight, or keeping a dog for fighting'),
    ('Bestiality', None, '21.09', 'Base offense'),
    ('Cruelty to livestock animals', None, '42.09', 'Torture, poisoning, fighting, live lures or horse tripping'),
    ('Animal fighting or live lures', None, '42.092', 'Non-dog animal fights, or a live animal used as a lure'),
    ('Obstructing a highway', None, '42.03(c-1), (e)', 'Blocking an emergency vehicle or hospital access, or a driving exhibition with injury, a prior or intoxication'),
    ('Prostitution', 'sex-crimes/prostitution', '43.02(c)(2)', 'Three or more prior convictions'),
    ('Solicitation of prostitution (buying)', 'sex-crimes/prostitution', '43.021', 'Base offense'),
    ('Illegal entry from a foreign nation', None, '51.02', 'Prior conviction'),
    ('DWI or BWI with a child passenger', 'dwi-dui/dwi-with-child-passenger', '49.045; 49.061', 'Passenger under 15'),
    ('DWI in a school crossing zone', 'dwi-dui/dwi-penalties', '49.04(e)', 'While the reduced school speed limit applies; since September 1, 2025'),
]
F3 = [
    ('Kidnapping', 'violent-crimes/kidnapping', '20.03', 'Base offense'),
    ('Unlawful restraint', 'violent-crimes/unlawful-restraint', '20.02(c)(2)', 'Risk of serious bodily injury, a public servant victim, or by a person in custody'),
    ('Smuggling of persons', None, '20.05(b)', 'Base offense; 10 year minimum, or 5 years with cooperation or a close family relationship'),
    ('Indecency with a child by exposure', 'sex-crimes/indecency-with-a-child', '21.11(d)', 'Base offense'),
    ('Indecent exposure or public lewdness', 'sex-crimes/indecent-exposure', '21.08; 21.07', 'By a civilly committed sexually violent predator'),
    ('Voyeurism', None, '21.17(d)', 'Victim under 18 and a qualifying prior conviction'),
    ('Assault on a public servant', 'violent-crimes/public-servant', '22.01(b)', 'Includes security officers and emergency services personnel'),
    ('Assault family violence by strangulation, or with a prior', 'domestic-family-violence/assault-by-strangulation', '22.01(b)', 'Impeding breath or circulation, or a prior family violence conviction'),
    ('Deadly conduct with a firearm', 'weapon-firearm-charges/deadly-conduct-with-a-firearm', '22.05(b)', 'Firing at people, a home, a building or a vehicle'),
    ('Terroristic threat', 'violent-crimes/terroristic-threats', '22.07(e)', 'Disrupting a public service, placing the public in fear, or trying to influence government'),
    ('Injury to a child, elderly or disabled person', 'domestic-family-violence/child-abuse-and-injury-to-a-child', '22.04(f)', 'Bodily injury caused intentionally or knowingly'),
    ('Bigamy', None, '25.01(e)', 'Base offense'),
    ('Continuous violence against the family', 'domestic-family-violence/continuous-family-violence', '25.11', 'Two or more family violence assaults within 12 months'),
    ('Violation of a protective order', 'domestic-family-violence/violation-of-protective-order', '25.07(g)(2); 25.072', 'Two or more prior convictions, by assault or stalking, or repeated violations'),
    ('Criminal mischief or graffiti', 'theft-property-crimes/criminal-mischief', '28.03; 28.08', '$30,000 to under $150,000'),
    ('Burglary of a pharmacy or drug storage building', 'theft-property-crimes/burglary', '30.02(c-1)', 'Intent to steal a controlled substance'),
    ('Burglary of a drug distributor\'s vehicle', 'theft-property-crimes/burglary', '30.04(d)(3)', 'Intent to steal a controlled substance'),
    ('Theft and value-graded fraud', 'theft-property-crimes', '31.03(e)(5)', '$30,000 to under $150,000'),
    ('Forgery', 'theft-property-crimes/fraud-forgery/forgery-of-a-financial-instrument', '32.21(d)', 'Checks, deeds, wills, credit cards and contracts, or $2,500 to under $30,000'),
    ('Credit or debit card abuse', 'theft-property-crimes/credit-debit-card-abuse', '32.31', 'Elderly victim'),
    ('Fraudulent use of identifying information', None, '32.51', '5 to 9 items'),
    ('Unauthorized possession of a catalytic converter', None, '31.21(e)', 'Prior conviction, a firearm, or a conspiracy to steal'),
    ('Impersonating a public servant', None, '37.11', 'Base offense'),
    ('Aggravated perjury', 'texas-criminal-process/perjury', '37.03', 'Base offense'),
    ('Tampering with evidence', 'theft-property-crimes/fraud-forgery/tampering-with-evidence', '37.09', 'Base offense'),
    ('Tampering with a witness', None, '36.05', 'Base offense, or the level of the most serious charge in the case'),
    ('Escape', None, '38.06(c)', 'Charged with or convicted of a felony, or escape from a secure facility'),
    ('Evading arrest in a vehicle', 'arrests/evading-arrest-or-detention', '38.04(b)(2)', 'Or someone is seriously injured in the pursuit'),
    ('Resisting arrest with a deadly weapon', 'arrests/resisting-arrest', '38.03(d)', 'Base offense'),
    ('Bail jumping in a felony case', 'texas-criminal-process/failure-to-appear', '38.10(f)', 'Underlying charge is a felony'),
    ('Prohibited items in a correctional facility', None, '38.11(g)', 'Such as a cell phone or drugs'),
    ('Harassment by a person in a correctional facility', None, '22.11', 'Base offense'),
    ('Failure to stop or report an offense against a child', None, '38.17', 'Since September 1, 2025'),
    ('Stalking', 'violent-crimes/stalking', '42.072(b)', 'First offense; second degree with a prior'),
    ('Cruelty to non-livestock animals', None, '42.092', 'Torture or killing'),
    ('Child grooming', None, '15.032', 'First offense'),
    ('Possession of child pornography', 'sex-crimes/child-pornography', '43.26', 'Fewer than 10 depictions and no prior conviction'),
    ('Promotion of prostitution', 'sex-crimes/prostitution', '43.03', 'Base offense'),
    ('Online promotion of prostitution', None, '43.031', 'Base offense'),
    ('Unlawful possession of a firearm by a felon', 'weapon-firearm-charges/possession-of-a-weapon-by-a-felon', '46.04(a)', 'Base offense'),
    ('Unlawful carrying of a handgun by a prohibited person', 'weapon-firearm-charges/unlawfully-carrying-a-weapon', '46.02(e)(2)', 'Barred by a family violence conviction or protective order'),
    ('Firearm on premises with 51 percent alcohol sales', 'weapon-firearm-charges/firearm-possession-at-a-bar-or-alcohol-establishment', '46.03(a)(7)', 'Base offense'),
    ('DWI, third or more', 'dwi-dui/third-or-subsequent-dwi', '49.09(b)', 'Two prior intoxication convictions'),
    ('Intoxication assault', 'dwi-dui/intoxication-assault', '49.07', 'Base offense'),
]
F2 = [
    ('Manslaughter', 'violent-crimes/manslaughter', '19.04', 'Base offense'),
    ('Murder under sudden passion', 'violent-crimes/murder', '19.02(d)', 'Found at punishment'),
    ('Aggravated kidnapping', 'violent-crimes/kidnapping', '20.04(d)', 'Victim voluntarily released in a safe place'),
    ('Unlawful restraint', 'violent-crimes/unlawful-restraint', '20.02(c)(3)', 'Peace officer or judge victim'),
    ('Smuggling of persons', None, '20.05(b)(1)', 'Child, for profit, with a firearm, risk of serious injury or death, or fleeing police; 10 year minimum'),
    ('Continuous smuggling of persons', None, '20.06(e)', 'Base offense; 10 year minimum'),
    ('Trafficking of persons', None, '20A.02(b)', 'Base offense'),
    ('Indecency with a child by contact', 'sex-crimes/indecency-with-a-child', '21.11(d)', 'Base offense'),
    ('Improper relationship between educator and student', 'sex-crimes/improper-relationship-between-educator-and-student', '21.12(b)', 'Base offense'),
    ('Aggravated assault', 'violent-crimes/assault-with-serious-bodily-injury', '22.02(b)', 'Base offense'),
    ('Assault on a peace officer or judge', 'violent-crimes/public-servant', '22.01(b-2)', 'Bodily injury'),
    ('Assault family violence by strangulation with a prior', 'domestic-family-violence/assault-by-strangulation', '22.01(b-3)', 'Impeding breath plus a prior family violence conviction'),
    ('Sexual assault', 'sex-crimes/sexual-assault', '22.011(f)', 'Base offense, including a child under 17'),
    ('Indecent assault of an elderly or disabled person', 'sex-crimes/indecent-assault', '22.012(b)', 'Since September 1, 2025'),
    ('Injury to a child, elderly or disabled person', 'domestic-family-violence/child-abuse-and-injury-to-a-child', '22.04(e)', 'Serious bodily injury caused recklessly'),
    ('Abandoning a child, elderly or disabled person', 'domestic-family-violence/abandoning-or-endangering-a-child', '22.041(e)', 'Circumstances that place the person in imminent danger'),
    ('Bigamy', None, '25.01(e)(1)', 'Spouse is 17'),
    ('Prohibited sexual conduct', None, '25.02(c)', 'With an ancestor or descendant'),
    ('Repeated violation of a court order', 'domestic-family-violence/violation-of-protective-order', '25.072', 'A violation committed with a deadly weapon; since September 1, 2025'),
    ('Arson', None, '28.02(d)', 'Base offense'),
    ('Robbery', 'violent-crimes/robbery', '29.02', 'Base offense'),
    ('Criminal mischief', 'theft-property-crimes/criminal-mischief', '28.03', '$150,000 to under $300,000, or $1,000 or more of damage to a home during a criminal trespass'),
    ('Burglary of a habitation', 'theft-property-crimes/burglary', '30.02(c)(2)', 'Intent to commit theft or assault'),
    ('Theft and value-graded fraud', 'theft-property-crimes', '31.03(e)(6)', '$150,000 to under $300,000, or an ATM or its contents'),
    ('Forgery', 'theft-property-crimes/fraud-forgery/forgery-of-a-financial-instrument', '32.21(e)', 'Money, securities or government records, or $30,000 to under $150,000'),
    ('Fraudulent use of identifying information', None, '32.51', '10 to 49 items'),
    ('Real property theft or real property fraud', None, '31.23; 32.60', 'Under $300,000; since December 4, 2025'),
    ('Bribery', None, '36.02', 'Base offense'),
    ('Obstruction or retaliation', None, '36.06(c)', 'Juror victim, or posting a public servant\'s personal information'),
    ('Tampering with evidence involving a corpse', 'theft-property-crimes/fraud-forgery/tampering-with-evidence', '37.09(c)', 'Base offense'),
    ('Tampering with a witness in a family violence case', None, '36.05(e-2)', 'Prior family violence conviction'),
    ('Escape', None, '38.06(d)', 'Causing bodily injury'),
    ('Evading arrest causing death', 'arrests/evading-arrest-or-detention', '38.04(b)(3)', 'Base offense'),
    ('Sexual performance by a child', None, '43.25(c)', 'Base offense'),
    ('Possession of child pornography', 'sex-crimes/child-pornography', '43.26', 'One prior conviction, or 10 to 49 depictions'),
    ('Online solicitation of a minor', 'sex-crimes/online-solicitation-of-a-minor', '33.021(c)', 'Soliciting a meeting'),
    ('Promotion of prostitution', 'sex-crimes/prostitution', '43.03(b)(1)', 'Prior conviction'),
    ('Online promotion of prostitution', None, '43.031', 'Prior conviction, or a minor involved'),
    ('Aggravated online promotion of prostitution', None, '43.041', 'Base offense'),
    ('Unlawful carrying of a handgun by a felon', 'weapon-firearm-charges/possession-of-a-weapon-by-a-felon', '46.02(a-7), (e)(1)', 'Outside the person\'s home or vehicle; 5 year minimum'),
    ('Stalking', 'violent-crimes/stalking', '42.072(b)', 'Prior conviction'),
    ('Intoxication manslaughter', 'dwi-dui/dui-manslaughter', '49.08', 'Base offense'),
    ('Intoxication assault', 'dwi-dui/intoxication-assault', '49.09(b-1)(1), (b-4)', 'Serious injury to a firefighter or EMS worker, or a brain injury causing a persistent vegetative state'),
    ('Racketeering', None, '72.02; 72.03; 72.04', 'Base offense'),
    ('Illegal reentry', None, '51.03', 'Removed after a felony conviction'),
]
F1 = [
    ('Capital murder', 'violent-crimes/murder', '19.03', 'Capital felony: peace officer or firefighter victim, murder during certain felonies, murder for hire, multiple victims, child under 15, judge, or by a prison inmate'),
    ('Murder', 'violent-crimes/murder', '19.02(c)', 'Includes delivering fentanyl (Penalty Group 1-B) that causes a death, § 19.02(b)(4)'),
    ('Aggravated kidnapping', 'violent-crimes/kidnapping', '20.04(c)', 'No voluntary safe release'),
    ('Smuggling of persons', None, '20.05(b)(2)', 'Serious bodily injury, death or sexual assault; 10 year minimum'),
    ('Continuous smuggling of persons', None, '20.06(f), (g)', 'Child or risk of serious injury: 10 year minimum; serious injury, death or sexual assault: 25 year minimum'),
    ('Trafficking of persons', None, '20A.02(b)', 'Child trafficking, serious bodily injury or death, a deadly weapon, or impeding breathing'),
    ('Continuous trafficking of persons', None, '20A.03', '25 year minimum'),
    ('Continuous sexual abuse of a young child or disabled person', 'sex-crimes/sexual-assault-of-a-child', '21.02', '25 year minimum'),
    ('Continuous sexual abuse', None, '21.03', 'Since September 1, 2025'),
    ('Aggravated sexual assault', 'sex-crimes/sexual-assault-of-a-child', '22.021', '25 year minimum if the victim is under 10, or under 14 with an aggravating factor'),
    ('Sexual assault', 'sex-crimes/sexual-assault', '22.011(f)', 'A victim the actor could not legally marry, or in a bigamous relationship'),
    ('Aggravated assault', 'violent-crimes/assault-with-serious-bodily-injury', '22.02(b)', 'Family violence with a deadly weapon causing serious injury, a public servant or witness victim, a drive-by shooting causing serious injury, or a mass shooting'),
    ('Injury to a child, elderly or disabled person', 'domestic-family-violence/child-abuse-and-injury-to-a-child', '22.04(e)', 'Serious bodily injury caused intentionally or knowingly'),
    ('Bigamy', None, '25.01(e)(2)', 'Spouse is 16 or younger'),
    ('Arson', None, '28.02(d)', 'Injury or death, or a home, place of worship or place of assembly'),
    ('Damaging a critical infrastructure facility', None, '28.09(c)', '$100,000 or more, or by firearm, drone, cyberattack or explosive'),
    ('Aggravated robbery', 'violent-crimes/robbery', '29.03', 'Base offense'),
    ('Burglary of a habitation', 'theft-property-crimes/burglary', '30.02(d)', 'Intent to commit a felony other than theft'),
    ('Theft and value-graded fraud', 'theft-property-crimes', '31.03(e)(7)', '$300,000 or more; forgery of $150,000 or more; 50 or more identifying items'),
    ('Real property theft or real property fraud', None, '31.23; 32.60', '$300,000 or more; since December 4, 2025'),
    ('Tampering with a voting machine', None, '33.05(d)', 'Direct recording electronic voting machine'),
    ('Escape', None, '38.06(e)', 'Causing serious bodily injury or using a deadly weapon'),
    ('Intoxication assault', 'dwi-dui/intoxication-assault', '49.09(b-1)(2)', 'Serious bodily injury to a peace officer or judge'),
    ('Intoxication manslaughter *', 'dwi-dui/dui-manslaughter', '49.09(b-2)', 'Death of a peace officer, judge, firefighter or EMS worker, two or more deaths, or a prior DWI-type conviction'),
    ('Sexual performance by a child', None, '43.25(c)', 'Child under 14'),
    ('Possession of child pornography', 'sex-crimes/child-pornography', '43.26', 'Two or more priors, 50 or more depictions, or depictions of the sexual assault of a child'),
    ('Promotion of child pornography *', 'sex-crimes/promotion-of-child-pornography', '43.26(g)', 'Base offense under one of two 2025 versions'),
    ('Promotion of prostitution involving a minor', 'sex-crimes/prostitution', '43.03(b)(2)', 'Base offense'),
    ('Aggravated promotion of prostitution', 'sex-crimes/prostitution', '43.04', 'Base offense'),
    ('Compelling prostitution', 'sex-crimes/prostitution', '43.05', 'Base offense'),
    ('Continuous promotion of prostitution', None, '43.032', 'Since September 1, 2025'),
    ('Aggravated online promotion of prostitution', None, '43.041', 'Prior conviction, or two or more minors'),
    ('Terrorism', None, '76.02', 'Underlying offense is second degree; 15 year minimum when it is first degree'),
]
TWO_VERSIONS = ('<p class="fine">* Two different bills amended each of these provisions effective September 1, 2025. '
                f'For {law("43.26")}(g), one version makes promotion of child pornography a first degree felony and the other '
                f'a second degree felony. For {law("49.09")}(b-2), one version adds two or more deaths and the other adds a prior '
                'DWI-type conviction. Check the controlling text for your case.</p>')

C.FIGS['chart-c'] = table(CLASS_C)
C.FIGS['chart-b'] = table(CLASS_B) + (
    f'<p class="fine">Reckless driving under {law("545.401", "TN")} is a misdemeanor without a class: up to 30 days in county '
    'jail, a fine of up to $200, or both. See <a href="/serious-traffic-offenses/reckless-driving/">Reckless Driving</a>.</p>')
C.FIGS['chart-a'] = table(CLASS_A)
C.FIGS['chart-sjf'] = table(SJF)
C.FIGS['chart-f3'] = table(F3)
C.FIGS['chart-f2'] = table(F2)
C.FIGS['chart-f1'] = table(F1) + TWO_VERSIONS

# ---------------------------------------------------------------- drugs
def tiers(*lines):
    return '<br>'.join(lines)


DRUGS = [
    ('Penalty Group 1', 'drug-charges/possession-of-a-controlled-substance', '481.102',
     'Cocaine, heroin, methamphetamine, oxycodone, hydrocodone',
     tiers('Under 1 g: state jail felony', '1 g to under 4 g: third degree', '4 g to under 200 g: second degree',
           '200 g to under 400 g: first degree', '400 g or more: 10 to 99 years or life, fine up to $100,000'),
     tiers('Under 1 g: state jail felony', '1 g to under 4 g: second degree', '4 g to under 200 g: first degree',
           '200 g to under 400 g: 10 to 99 years or life, fine up to $100,000', '400 g or more: 15 to 99 years or life, fine up to $250,000')),
    ('Penalty Group 1-B', 'drug-charges/possession-of-fentanyl', '481.1022',
     'Fentanyl, carfentanil and related substances',
     tiers('Same tiers as Penalty Group 1'),
     tiers('Under 1 g: third degree', '1 g to under 4 g: second degree', '4 g to under 200 g: 10 to 99 years or life, fine up to $20,000',
           '200 g to under 400 g: 15 to 99 years or life, fine up to $200,000', '400 g or more: 20 to 99 years or life, fine up to $500,000',
           f'Delivery that causes a death: murder, {law("19.02")}(b)(4)')),
    ('Penalty Group 1-A', 'drug-charges/texas-penalty-groups', '481.1021',
     'LSD, measured in abuse units',
     tiers('Under 20 units: state jail felony', '20 to under 80: third degree', '80 to under 4,000: second degree',
           '4,000 to under 8,000: first degree', '8,000 or more: 15 to 99 years or life, fine up to $250,000'),
     tiers('Under 20 units: state jail felony', '20 to under 80: second degree', '80 to under 4,000: first degree',
           '4,000 or more: 15 to 99 years or life, fine up to $250,000')),
    ('Penalty Group 2', 'drug-charges/thc-vape-and-concentrate-charges', '481.103',
     'THC concentrates, vapes and edibles (including delta-8, delta-10 and THCP products since July 31, 2026; trace amounts that occur naturally in hemp are exempt), MDMA, psilocybin, amphetamine (Adderall)',
     tiers('Under 1 g: state jail felony', '1 g to under 4 g: third degree', '4 g to under 400 g: second degree',
           '400 g or more: 5 to 99 years or life, fine up to $50,000'),
     tiers('Under 1 g: state jail felony', '1 g to under 4 g: second degree', '4 g to under 400 g: first degree',
           '400 g or more: 10 to 99 years or life, fine up to $100,000')),
    ('Penalty Group 2-A', 'drug-charges/possession-of-synthetic-marijuana', '481.1031',
     'Synthetic cannabinoids (K2, spice)',
     tiers('2 oz or less: Class B', 'Over 2 oz to 4 oz: Class A', 'Over 4 oz to 5 lbs: state jail felony',
           'Over 5 lbs to 50 lbs: third degree', 'Over 50 lbs to 2,000 lbs: second degree', 'Over 2,000 lbs: 5 to 99 years or life'),
     tiers('Same tiers as Penalty Group 2')),
    ('Penalty Group 3', 'drug-charges/possession-of-xanax', '481.104',
     'Xanax and other benzodiazepines, anabolic steroids',
     tiers('Under 28 g: Class A', '28 g to under 200 g: third degree', '200 g to under 400 g: second degree',
           '400 g or more: 5 to 99 years or life, fine up to $50,000'),
     tiers('Under 28 g: state jail felony', '28 g to under 200 g: second degree', '200 g to under 400 g: first degree',
           '400 g or more: 10 to 99 years or life, fine up to $100,000')),
    ('Penalty Group 4', 'drug-charges/texas-penalty-groups', '481.105',
     'Low-dose codeine compounds, such as some cough syrups',
     tiers('Under 28 g: Class B', 'Higher tiers: same as Penalty Group 3'),
     tiers('Same tiers as Penalty Group 3')),
    ('Marijuana', 'marijuana-defense/possession-of-marijuana', '481.121',
     'Plant material only; concentrates fall in Penalty Group 2',
     tiers('2 oz or less: Class B', 'Over 2 oz to 4 oz: Class A', 'Over 4 oz to 5 lbs: state jail felony',
           'Over 5 lbs to 50 lbs: third degree', 'Over 50 lbs to 2,000 lbs: second degree', 'Over 2,000 lbs: 5 to 99 years or life'),
     tiers('1/4 oz or less: Class B (no pay) or Class A (for pay)', 'Over 1/4 oz to 5 lbs: state jail felony',
           'Over 5 lbs to 50 lbs: second degree', 'Over 50 lbs to 2,000 lbs: first degree', 'Over 2,000 lbs: 10 to 99 years or life')),
]
C.FIGS['chart-drugs'] = (
    '<div class="tbl-wrap"><table class="pen chart"><thead><tr><th>Penalty group</th><th>Possession</th>'
    '<th>Manufacture or delivery</th></tr></thead><tbody>'
    + ''.join(f'<tr><td><a href="/{l}/">{esc(n)}</a> <span class="cite">({law(s, "HS")})</span><br><span class="fine">{esc(sub)}</span></td>'
              f'<td>{poss}</td><td>{mfd}</td></tr>' for n, l, s, sub, poss, mfd in DRUGS)
    + '</tbody></table></div>'
    f'<p class="fine">Weights include adulterants and dilutants. Possession tiers are in {law("481.115", "HS")} through '
    f'{law("481.121", "HS")}, and delivery tiers in {law("481.112", "HS")} through {law("481.120", "HS")}. A drug-free zone '
    f'under {law("481.134", "HS")} can raise the level or the minimum sentence.</p>')

# ---------------------------------------------------------------- theft
THEFT = [
    ('Class C misdemeanor', 'Under $100', 'No prior theft conviction'),
    ('Class B misdemeanor', '$100 to under $750', 'Under $100 with a prior theft conviction; a driver\'s license, commercial license or state ID card'),
    ('Class A misdemeanor', '$750 to under $2,500', 'No special-property rules at this level'),
    ('State jail felony', '$2,500 to under $30,000', 'At any value: from a person, from a corpse or grave, a firearm, or an election ballot or carrier envelope. Under $2,500 with two prior theft convictions. Under $20,000 of aluminum, bronze, copper or brass. Under $30,000 for a catalytic converter, fewer than 10 sheep, swine or goats, or disaster-area theft by a disaster volunteer (since December 4, 2025)'),
    ('Third degree felony', '$30,000 to under $150,000', 'Under $150,000 for cattle, horses, exotic livestock, or 10 or more sheep, swine or goats. Under $150,000 for a controlled substance stolen from a pharmacy, clinic, warehouse or drug distributor\'s vehicle'),
    ('Second degree felony', '$150,000 to under $300,000', 'Under $300,000 for an ATM or its contents'),
    ('First degree felony', '$300,000 or more', 'Top level'),
]
C.FIGS['chart-theft'] = (
    '<div class="tbl-wrap"><table class="pen chart"><thead><tr><th>Level</th><th>Value</th><th>Special property rules</th></tr></thead><tbody>'
    + ''.join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>' for a, b, c in THEFT)
    + '</tbody></table></div>')

C.FIGS['chart-download'] = (
    f'<p class="chart-dl"><a class="btn btn-grad" href="{PDF}" download>Download the printable chart (PDF)</a></p>')

# ---------------------------------------------------------------- page text
BODY = f"""
Texas sorts every crime into one of eight punishment levels: Class C, Class B and Class A misdemeanors; state jail felonies; third degree, second degree and first degree felonies; and capital felonies. This chart lists the punishment range for each level and the common offenses at each one, the weight tiers for drug charges under Chapter 481 of the Health and Safety Code, and the dollar tiers for theft under Penal Code § 31.03. It reflects Texas law in effect on December 12, 2026, including the changes made by the Legislature in 2025.

{{{{fig:chart-download}}}}

This chart is general information, not legal advice. The level of a charge can change with prior convictions, the facts alleged, and amendments to the law. If you or someone you love has been charged, call or text an attorney at (832) 979-0882.

## What Are the Punishment Ranges for Each Offense Level in Texas?
Texas punishment ranges are set in Chapter 12 of the Penal Code. A misdemeanor is served in county jail. A state jail felony is served in a state jail facility, and third, second and first degree felonies are served in prison.

{{{{fig:chart-levels}}}}

## Which Offenses Are Class C Misdemeanors in Texas?
A Class C misdemeanor is punishable by a fine of up to $500 and no jail. These cases are heard in justice and municipal courts, and many can be dismissed through deferred disposition.

{{{{fig:chart-c}}}}

## Which Offenses Are Class B Misdemeanors in Texas?
A Class B misdemeanor is punishable by up to 180 days in county jail and a fine of up to $2,000. A first DWI is the most common Class B charge in Harris County and Fort Bend County.

{{{{fig:chart-b}}}}

## Which Offenses Are Class A Misdemeanors in Texas?
A Class A misdemeanor is punishable by up to one year in county jail and a fine of up to $4,000. It is the most serious misdemeanor level, and it includes most first family violence assault charges.

{{{{fig:chart-a}}}}

## Which Offenses Are State Jail Felonies in Texas?
A state jail felony is punishable by 180 days to two years in a state jail facility and a fine of up to $10,000. Under Penal Code § 12.44, a judge can sometimes punish a state jail felony as a Class A misdemeanor.

{{{{fig:chart-sjf}}}}

## Which Offenses Are Third Degree Felonies in Texas?
A third degree felony is punishable by 2 to 10 years in prison and a fine of up to $10,000. A third DWI and assault family violence by strangulation are among the most common third degree charges.

{{{{fig:chart-f3}}}}

## Which Offenses Are Second Degree Felonies in Texas?
A second degree felony is punishable by 2 to 20 years in prison and a fine of up to $10,000. Some second degree offenses, such as smuggling of persons and a felon carrying a handgun, also carry a mandatory minimum term.

{{{{fig:chart-f2}}}}

## Which Offenses Are First Degree and Capital Felonies in Texas?
A first degree felony is punishable by 5 to 99 years or life in prison and a fine of up to $10,000. Several first degree offenses carry a higher minimum, such as 25 years for continuous sexual abuse of a young child. Capital murder is punishable by life without parole or death.

{{{{fig:chart-f1}}}}

## What Are the Texas Drug Penalties by Penalty Group and Weight?
Texas drug penalties depend on the penalty group, the weight including any cutting agents, and whether the charge is possession or manufacture and delivery. The [Texas Drug Penalty Groups](/drug-charges/texas-penalty-groups/) page explains which drugs fall in each group.

{{{{fig:chart-drugs}}}}

## How Is Theft Punished in Texas by Dollar Amount?
Texas grades theft by the value of the property under Penal Code § 31.03, but some property raises the level no matter what it is worth. A theft also moves up one level when the owner is elderly or a nonprofit, when the person was a public servant or government contractor who got the property through that role, or when the person used a device to defeat a store's theft detectors. Under Penal Code § 12.50, a theft in a declared disaster or evacuated area can also be raised one level.

{{{{fig:chart-theft}}}}

## What Changed in Texas Criminal Law in 2025 and 2026?
- **September 1, 2025:** Voyeurism became a Class A misdemeanor, with felony levels for repeat offenses, child victims and college campuses (Penal Code § 21.17).
- **September 1, 2025:** Indecent assault of an elderly or disabled person became a second degree felony (Penal Code § 22.012).
- **September 1, 2025:** The 25 year minimum for aggravated sexual assault now applies when the victim is under 10, raised from under 6 (Penal Code § 22.021).
- **September 1, 2025:** Child pornography possession is graded by the number of depictions, and continuous promotion of prostitution became a new first degree felony (Penal Code §§ 43.26 and 43.032).
- **September 1, 2025:** Failure to stop or report a sexual or assaultive offense against a child became a third degree felony (Penal Code § 38.17).
- **September 1, 2025:** DWI in a school crossing zone became a state jail felony, and intoxication manslaughter became a first degree felony in more situations (Penal Code §§ 49.04 and 49.09).
- **September 1, 2025:** Violating a protective order while possessing a deadly weapon became a state jail felony (Penal Code § 25.07).
- **December 4, 2025:** New offenses for real property theft and real property fraud, graded up to a first degree felony, and a state jail felony for theft by a disaster volunteer (Penal Code §§ 31.23, 32.60 and 31.03).
- **July 31, 2026:** Delta-8, delta-10, delta-6 and THCP became controlled substances in Texas, so possession of those products is charged under Penalty Group 2. See [THC Vape & Concentrate Charges](/drug-charges/thc-vape-and-concentrate-charges/).

## Can a Texas Charge Be Raised or Lowered From These Levels?
Yes. The level in this chart is the starting point, and several rules can move it:
- Prior felony convictions can raise the punishment range for a felony under Penal Code § 12.42.
- Prior convictions can raise the range for some misdemeanors under Penal Code § 12.43.
- A judge can punish a state jail felony as a Class A misdemeanor under Penal Code § 12.44.
- A drug offense in a drug-free zone near a school or playground can be raised under Health and Safety Code § 481.134.
- An offense committed because of bias or prejudice can be raised one level under Penal Code § 12.47.
- Public lewdness, indecent exposure and invasive visual recording on a college campus can be raised one level under Penal Code § 12.502.

Pretrial intervention, deferred adjudication and plea negotiations can also change how a case ends. Read about [deferred adjudication](/texas-criminal-process/deferred-adjudication/), [first-time offender options](/first-time-offenders/) and [clearing your record](/expunctions-record-sealing/).
"""

FAQ = [
    ('What is the difference between a state jail felony and a third degree felony in Texas?',
     'A state jail felony is punishable by 180 days to two years in a state jail facility. A third degree felony is punishable by 2 to 10 years in prison. Both carry a fine of up to $10,000, and both are felony convictions.'),
    ('Can a state jail felony be reduced to a misdemeanor in Texas?',
     'Sometimes. Under Penal Code § 12.44, a judge can punish a state jail felony as a Class A misdemeanor, and a prosecutor can agree to that outcome as part of a plea. Whether it is available depends on the offense, your record and the court.'),
    ('Is this Texas penalty chart up to date?',
     'It reflects Texas law in effect on December 12, 2026, including the 2025 regular session and second special session changes. The Texas Legislature meets again in January 2027, and we will update the chart when the law changes.'),
    ('Can I download or print this chart?',
     f'Yes. The [printable chart]({PDF}) is a free three page PDF with the misdemeanor and state jail felony list, the felony list, and the drug and theft tables.'),
    ('Is a delta-8 vape a felony in Texas?',
     'It can be. Since July 31, 2026, delta-8 THC is a controlled substance in Texas, and possession is charged under Penalty Group 2. Possession of under one gram is a state jail felony. Trace amounts that occur naturally in hemp are exempt. See [THC Vape & Concentrate Charges](/drug-charges/thc-vape-and-concentrate-charges/).'),
]


def _leg(name, code, value):
    return {'@type': 'Legislation', 'name': name, 'legislationJurisdiction': 'US-TX',
            'url': f'https://statutes.capitol.texas.gov/GetStatute.aspx?Code={code}&Value={value}'}


SCHEMA = {
    'headline': 'Texas Criminal Penalty Chart (2026)', 'articleSection': 'Criminal Defense',
    'about': [{'@type': 'Thing', 'name': 'Texas criminal penalties'}, {'@type': 'Thing', 'name': 'Texas drug penalty groups'},
              {'@type': 'Thing', 'name': 'Texas theft value ladder'}],
    'citation': [_leg('Texas Penal Code Chapter 12 (Punishments)', 'PE', '12'),
                 _leg('Texas Health and Safety Code Chapter 481 (Texas Controlled Substances Act)', 'HS', '481'),
                 _leg('Texas Penal Code § 31.03 (Theft)', 'PE', '31.03')],
    'associatedMedia': {'@type': 'MediaObject', 'name': PDF_NAME, 'encodingFormat': 'application/pdf',
                        'contentUrl': 'https://www.pinkdefensegroup.com' + PDF},
}

PAGES = [
    P(PATH, 'Texas Criminal Penalty Chart',
      'Texas criminal penalty chart for 2026: punishment ranges for every offense level from Class C to capital, drug penalty group weight tiers, and theft value tiers.',
      BODY, faq=FAQ, cat='practice-areas', kind='info', schema_type='Article',
      h1='Texas Criminal Penalty Chart (2026)', title_tag='Texas Criminal Penalty Chart 2026 | PinkDefense',
      schema_extra=SCHEMA),
]
