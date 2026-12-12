from mk import P
import bac  # registers {{fig:bac-calc}} and infographic figures
D = 'dwi-dui'
def S(slug, title, desc, body, levels=None, faq=None, **kw):
    return P(f'{D}/{slug}', title, desc, body, levels, faq, cat=D, **kw)

PAGES = [
P(D, 'DWI / DUI Defense', 'Houston and Fort Bend County DWI defense lawyer. First and repeat DWI, felony DWI, intoxication assault, ALR hearings and license protection. Call (832) 979-0882.', hub=True, cat=D,
  h1='Houston & Fort Bend County DWI Lawyer', hub_label='DWI Topics', body="""
A driving while intoxicated arrest starts two cases at once: a criminal case in Harris County or Fort Bend County court, and an administrative license suspension through the Texas Department of Public Safety. You generally have **15 days** from the arrest to request an Administrative License Revocation (ALR) hearing, so the clock starts immediately.

Texas Penal Code § 49.04 makes it a crime to operate a motor vehicle in a public place while intoxicated. Texas Penal Code § 49.01(2) defines intoxicated two ways: not having the normal use of your mental or physical faculties because of alcohol, drugs, or a combination, or having an alcohol concentration of 0.08 or more. The State can try to prove either theory, which means a DWI can be charged even when a test result is below 0.08 or when no test was taken.

## How a Houston DWI Case Unfolds
Arrests on I-610, I-10, I-69/US-59, Beltway 8, the Grand Parkway and SH-6 are made by HPD, the Harris County Sheriff's Office, county constables, Fort Bend County deputies, Sugar Land and Missouri City police, and DPS troopers. Most cases involve a breath test on an Intoxilyzer 9000 or a blood draw under a search warrant, especially during "no refusal" enforcement periods. The [DWI process page](/dwi-dui/dwi-process/) walks through each stage, from arrest and bond to trial.

## What Does 0.08 Mean in Texas?
Texas Penal Code § 49.01(1) defines alcohol concentration as grams of alcohol per 210 liters of breath, per 100 milliliters of blood, or per 67 milliliters of urine. A result of 0.08 or more is enough on its own to prove intoxication. Several other numbers also matter in Texas DWI cases:
- **0.15 or more:** Under Texas Penal Code § 49.04(d), a first DWI becomes a Class A misdemeanor when an analysis of breath, blood or urine showed 0.15 or more at the time the analysis was performed. See [DWI with a 0.15 BAC or higher](/dwi-dui/dwi-with-0-15-bac/).
- **0.04 for commercial drivers:** The limit while operating a commercial motor vehicle is 0.04. See [commercial driver DWI](/dwi-dui/commercial-dwi/).
- **Any detectable amount under 21:** Texas has zero tolerance for drivers under 21. See [underage DWI](/dwi-dui/underage-dwi/).
- **Below 0.08:** You can still be charged on the loss-of-normal-use theory. See [under-the-limit DWI](/dwi-dui/under-the-limit-dwi/).

## The Evidence We Challenge in a DWI Case
A DWI conviction depends on evidence the State has to prove, and each piece has known weak points:
- **The stop:** Police need reasonable suspicion to pull you over. If the stop was unlawful, the evidence that follows can be suppressed.
- **Field sobriety tests:** The tests must be given and scored the standardized way. Road conditions, footwear, injuries and nerves all affect them. See [field sobriety tests](/dwi-dui/field-sobriety-test/).
- **Breath tests:** The Intoxilyzer 9000 needs two samples that agree within 0.02 and a 15-minute observation period first. Mouth alcohol, acid reflux and maintenance problems can skew results. See [breath tests](/dwi-dui/breathalyzers/).
- **Blood tests:** Warrants, collection, preservatives, storage, lab batch data and chain of custody each create room for error. See [DWI blood tests](/dwi-dui/dwi-blood-tests/).
- **Timing:** A test taken an hour or more after driving does not show what your BAC was while driving. The [national forensic toxicology guideline](https://www.nist.gov/system/files/documents/2022/05/02/OSAC%202020-S-0003_Guidelines%20for%20Performing%20Alcohol%20Calculations%20in%20Forensic%20Tox_REGISTRY%20VERSION.pdf) says a back-calculation can only produce a range, and that alcohol can take up to 2 hours after the last drink to fully absorb, so your level may have been rising, not falling.
- **Video:** Dash camera and body camera footage often contradicts the written report.

## Protecting Your Driver's License
Your license can be suspended for 90 days for a failed test or 180 days for a refusal unless you request an [ALR hearing](/dwi-dui/administrative-license-revocation-hearing/) within 15 days of the arrest. That hearing is also an early chance to question the arresting officer under oath. If a suspension is upheld, an [occupational driver license](/dwi-dui/occupational-drivers-license/) may let you keep driving to work, school and essential errands.

## What a DWI Can Cost Beyond the Courtroom
A conviction can bring a state traffic fine of $3,000 under [Transportation Code § 709.001](https://statutes.capitol.texas.gov/GetStatute.aspx?Code=TN&Value=709.001), or $6,000 if the alcohol concentration was 0.15 or more. Many cases also involve an [ignition interlock](/dwi-dui/ignition-interlock-devices/), higher insurance, and consequences for [professional licenses](/dwi-dui/professional-licenses/). Read more in [the cost of a DWI](/dwi-dui/cost-of-a-dwi/). A first DWI that ends in conviction or deferred adjudication may later qualify for [sealing through nondisclosure](/dwi-dui/expunging-dwi-records/).

## Our DWI Defense
We review the legal basis for the stop, the officer's field sobriety testing, the breath-test operator's certification and the instrument's records, and the blood-draw warrant and lab analysis. Our goal is a dismissal, an acquittal, or a reduction that protects your license, job and record. See [DWI reduction and dismissal](/dwi-dui/dwi-reduction-and-dismissal/) and [DWI probation, deferred adjudication and diversion](/dwi-dui/dwi-probation/) for the outcomes we fight for.

## Estimate Your BAC Range
Online BAC charts give one number for everyone. The science does not support that. Our free [BAC calculator](/dwi-dui/bac-calculator/) uses the method in the [national forensic toxicology guideline](https://www.nist.gov/system/files/documents/2022/05/02/OSAC%202020-S-0003_Guidelines%20for%20Performing%20Alcohol%20Calculations%20in%20Forensic%20Tox_REGISTRY%20VERSION.pdf) and peer-reviewed body water research to estimate a range based on your sex, age, height, weight, drinks and time.
{{fig:bac-infographic-link}}
""", levels=[('First DWI', 'B'), ('First DWI with BAC 0.15 or more', 'A'), ('Second DWI', 'A'), ('DWI in a school crossing zone (since Sept. 1, 2025)', 'SJF'), ('Third or more DWI', 'F3')], kind='criminal', schema_extra={'citation': bac.HUB_CITATIONS},
  faq=[
  ('How long do I have to save my license after a DWI arrest in Texas?', 'You generally have 15 days from the arrest to request an ALR hearing. If you miss it, the suspension starts automatically: 90 days for a failed test or 180 days for a refusal.'),
  ('Can I get a DWI in Texas if my BAC was under 0.08?', 'Yes. Texas Penal Code § 49.01(2) also defines intoxication as losing the normal use of your mental or physical faculties, so prosecutors can pursue a DWI with a result below 0.08 or with no test at all.'),
  ('What happens if my BAC was 0.15 or higher?', 'Under Texas Penal Code § 49.04(d), a first DWI becomes a Class A misdemeanor when an analysis showed 0.15 or more at the time the analysis was performed. Because the enhancement depends on the number, the reliability of the breath or blood test is critical.'),
  ('Can a BAC calculator tell me what my BAC was when I was driving?', 'No calculator can give an exact number. Forensic guidelines say alcohol calculations should be reported as a range. Our [BAC calculator](/dwi-dui/bac-calculator/) shows that range so you can see how much uncertainty is involved.'),
  ('Is jail mandatory for a first DWI in Texas?', 'The law sets a 72-hour minimum if jail is imposed, but many first-time clients receive probation, deferred adjudication, or a reduction instead.'),
  ]),

S('bac-calculator', 'BAC Calculator', 'Free Texas BAC calculator. Estimate your blood alcohol range from sex, age, height, weight, drinks and time, using the national forensic toxicology method.', """
This free BAC calculator estimates a **range** for your blood alcohol concentration (BAC) from your sex, age, height, weight, what you drank, and how long ago you started. It follows the method in the [national forensic toxicology guideline for alcohol calculations](https://www.nist.gov/system/files/documents/2022/05/02/OSAC%202020-S-0003_Guidelines%20for%20Performing%20Alcohol%20Calculations%20in%20Forensic%20Tox_REGISTRY%20VERSION.pdf), which says the science does not support reporting a single BAC value. In Texas, an alcohol concentration of 0.08 or more is legally intoxicated under Texas Penal Code § 49.01(2).

## Estimate Your BAC Range
{{fig:bac-calc}}

## How This BAC Calculator Works
The calculator follows four steps. Every number comes from a published forensic or peer-reviewed source, listed at the end of this page.
1. **Grams of alcohol:** Each drink's ounces are multiplied by its alcohol percentage and by the density of alcohol (0.789 g/mL). A standard drink, such as 12 ounces of 5% beer, 5 ounces of 12% wine, or 1.5 ounces of 80-proof liquor, holds about 14 grams.
2. **Body water factor (Vd):** Alcohol dissolves into the water in your body, so the same drinks produce a higher BAC in a person with less body water. For men, the calculator uses the Watson equation (age, height and weight). For women, it uses the Forrest equation (body mass index), in the simplified form published by [Searle in 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4361698/). A [2019 study by Maskell and colleagues](https://doi.org/10.1016/j.forsciint.2018.10.033) in Forensic Science International compared these equations against measured values and found them the most accurate for men and women respectively.
3. **Peak concentration:** Grams of alcohol are divided by the body water factor and body weight. This is the Widmark formula used by forensic toxicologists.
4. **Elimination:** The liver removes alcohol at roughly 0.010 to 0.025 g/dL per hour for most people, regardless of age, sex, or drinking experience, according to the forensic guideline. The calculator subtracts that amount for the time since your first drink.

The high end of your range pairs the smallest likely body water factor with the slowest elimination. The low end pairs the largest with the fastest.

## Why a BAC Calculator Should Show a Range
The [forensic toxicology guideline for alcohol calculations](https://www.nist.gov/system/files/documents/2022/05/02/OSAC%202020-S-0003_Guidelines%20for%20Performing%20Alcohol%20Calculations%20in%20Forensic%20Tox_REGISTRY%20VERSION.pdf), published through the Organization of Scientific Area Committees (OSAC) for Forensic Science at the National Institute of Standards and Technology (NIST), says that using one fixed body water factor is inappropriate because people vary so much. [Maskell's 2023 study](https://doi.org/10.1111/1556-4029.15317) in the Journal of Forensic Sciences found that the middle 95% of men fall between 0.58 and 0.83 L/kg and the middle 95% of women fall between 0.43 and 0.73 L/kg.

Elimination varies just as much. Over three hours, one person may clear 0.03 while another clears 0.075. A BAC chart that prints one number for each weight hides that uncertainty. In a DWI case, that uncertainty can be the difference between a result above or below 0.08.

## What Factors Affect Your BAC?
Two people who drink the same thing can end up with very different blood alcohol levels. BAC depends on how much alcohol reaches your bloodstream, how fast it gets there, how much body water it spreads into, and how fast your body removes it. The [forensic toxicology guideline for alcohol calculations](https://www.nist.gov/system/files/documents/2022/05/02/OSAC%202020-S-0003_Guidelines%20for%20Performing%20Alcohol%20Calculations%20in%20Forensic%20Tox_REGISTRY%20VERSION.pdf) and the peer-reviewed studies listed below identify these factors.

### How Much Alcohol You Drank
BAC starts with grams of alcohol, not the number of glasses. A standard drink holds about 14 grams: 12 ounces of 5% beer, 5 ounces of 12% wine, or 1.5 ounces of 80-proof liquor. A 16-ounce pint, a heavy pour of wine, a strong craft beer, or a mixed drink with two shots holds more. The forensic guideline says that when the type of drink is known, it can be appropriate to calculate from that drink, which is why the calculator lets you change the ounces and the alcohol percentage. The calculator's drink menu uses the alcohol content listed by each brand, such as 4.2% for Michelob Ultra and Bud Light, 5% for Budweiser, Heineken and White Claw, and 40% (80 proof) for Tito's, Jack Daniel's and Patrón. For cocktails, it counts the liquor in the official recipes of the [International Bartenders Association](https://iba-world.com/): a Margarita has 50 mL of tequila and 20 mL of triple sec, an Espresso Martini has 50 mL of vodka and 30 mL of Kahlúa, and an Old Fashioned has 45 mL of whiskey. A margarita made with those amounts carries about 1.6 standard drinks, and bars often pour more.

### Biological Sex
Alcohol dissolves in body water, not in fat or bone. Women on average have less body water per kilogram of body weight than men, so the same dose produces a higher BAC. In [Maskell's 2023 study](https://doi.org/10.1111/1556-4029.15317) in the Journal of Forensic Sciences, the median body water factor was 0.71 L/kg for men and 0.58 L/kg for women, with a large overlap between the two groups.

### Height, Weight and Body Composition
Weight alone does not predict BAC. What matters is how much of that weight is water. The [forensic guideline](https://www.nist.gov/system/files/documents/2022/05/02/OSAC%202020-S-0003_Guidelines%20for%20Performing%20Alcohol%20Calculations%20in%20Forensic%20Tox_REGISTRY%20VERSION.pdf) notes that the body water factor is typically lower for obese individuals, and [Maskell's 2023 data](https://doi.org/10.1111/1556-4029.15317) show it falling steadily as body mass index (BMI) rises. In the calculator's estimates, a 5 ft 4 in woman weighing 140 pounds and one weighing 220 pounds have overlapping peak estimates after the same four beers, even though one weighs 80 pounds more. This is why the calculator asks for height as well as weight.

### Age
The [forensic guideline](https://www.nist.gov/system/files/documents/2022/05/02/OSAC%202020-S-0003_Guidelines%20for%20Performing%20Alcohol%20Calculations%20in%20Forensic%20Tox_REGISTRY%20VERSION.pdf) lists age as a factor because the body water factor is typically lower for older adults. In the Watson equation, which [Maskell's 2019 study](https://doi.org/10.1016/j.forsciint.2018.10.033) found most accurate for men, body water declines with age. The equation found most accurate for women (Forrest) uses BMI and does not include age, so age changes the calculator's result for men only.

### Food in Your Stomach
Drinking on an empty stomach lets alcohol reach the small intestine, where most of it is absorbed, sooner. The [forensic guideline](https://www.nist.gov/system/files/documents/2022/05/02/OSAC%202020-S-0003_Guidelines%20for%20Performing%20Alcohol%20Calculations%20in%20Forensic%20Tox_REGISTRY%20VERSION.pdf) lists the presence of food as a key factor in absorption. The [2014 study by Mitchell and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC4112772/) notes that earlier research found alcohol is absorbed more rapidly when fasting than after a meal, that solid meals slow absorption more than liquid ones, and that food may also increase how fast alcohol is eliminated. With food, the peak usually comes later and can be lower.

### Type and Strength of the Drink
The same dose of alcohol can peak differently depending on what it is mixed in. In [Mitchell's 2014 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4112772/), 15 healthy men drank the same dose of alcohol on an empty stomach in three sessions. The average peak was 0.077 after vodka and tonic, 0.062 after wine, and 0.050 after beer. The peak came after about 36 minutes for vodka and tonic, compared with about 54 minutes for wine and 62 minutes for beer. The authors concluded that more concentrated drinks were absorbed faster, and they estimated that about 10% less alcohol reached the bloodstream from beer than from spirits.

### How Fast You Drank
Because the body absorbs alcohol faster than it can eliminate it, the speed of drinking is a primary driver of peak BAC, according to [Mitchell's study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4112772/). Several drinks taken quickly pile up in the bloodstream before the liver can catch up. The same drinks spread over several hours produce a lower peak, because elimination is working the whole time.

### Time Since Your Last Drink
BAC can keep rising after you stop drinking. The [forensic guideline](https://www.nist.gov/system/files/documents/2022/05/02/OSAC%202020-S-0003_Guidelines%20for%20Performing%20Alcohol%20Calculations%20in%20Forensic%20Tox_REGISTRY%20VERSION.pdf) says studies support that complete absorption can take up to 2 hours after the last drink, and that reaching the peak is not the same as finishing absorption. This matters in a DWI case: a person stopped soon after leaving a bar may have had a lower BAC while driving than at the breath or blood test an hour later.

### How Fast Your Body Removes Alcohol
The liver removes most alcohol at a fairly steady rate. The [forensic guideline](https://www.nist.gov/system/files/documents/2022/05/02/OSAC%202020-S-0003_Guidelines%20for%20Performing%20Alcohol%20Calculations%20in%20Forensic%20Tox_REGISTRY%20VERSION.pdf) states that 0.010 to 0.025 g/dL per hour covers most people regardless of age, sex, ethnicity and drinking experience. That spread is wide: over three hours, one person may clear 0.03 while another clears 0.075. In a [2021 study of Romanian drivers by Hostiuc and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC8539202/), men eliminated alcohol faster on average than women. Below about 0.020, the guideline notes, elimination may no longer be steady.

### Medications and Health Conditions
The [forensic guideline](https://www.nist.gov/system/files/documents/2022/05/02/OSAC%202020-S-0003_Guidelines%20for%20Performing%20Alcohol%20Calculations%20in%20Forensic%20Tox_REGISTRY%20VERSION.pdf) lists other drugs consumed and the condition of the gastrointestinal tract among the factors that change how fast alcohol is absorbed. Anyone with a medical condition or taking medication should ask a doctor or pharmacist how it interacts with alcohol.

### Factors That Change the Test, Not Your BAC
Some things raise a breath test result without raising the alcohol in your blood. Mouth alcohol, mouthwash, some foods, and alcohol-based hand sanitizer can all affect a breath reading, as covered in the next section. That is why the reliability of the test itself is part of every DWI defense.

{{fig:bac-infographic}}

## Why Your Breath or Blood Result May Not Match
A breath or blood test measures alcohol at the moment of the test, not while you were driving. Texas Penal Code § 49.04(d) ties the 0.15 enhancement to the result "at the time the analysis was performed," which is often an hour or more after the stop.
- **Back-calculation has limits:** The [forensic guideline](https://www.nist.gov/system/files/documents/2022/05/02/OSAC%202020-S-0003_Guidelines%20for%20Performing%20Alcohol%20Calculations%20in%20Forensic%20Tox_REGISTRY%20VERSION.pdf) says retrograde extrapolation must be reported as a range, should not be done below 0.020, and must account for alcohol that may not have been absorbed yet. If you were still absorbing when you were stopped, your BAC while driving may have been lower than the later test. See [DWI with a 0.15 BAC or higher](/dwi-dui/dwi-with-0-15-bac/).
- **Breath tests can be contaminated:** A [2021 study in Forensic Science International](https://pmc.ncbi.nlm.nih.gov/articles/PMC8539202/) of more than 5,000 tested drivers found a significant rise during the COVID-19 pandemic in slightly elevated breath readings paired with negative blood tests. The authors concluded the most likely cause was alcohol-based hand sanitizer. The same study cites research on mouthwash and some foods raising breath readings. See [breath tests in DWI cases](/dwi-dui/breathalyzers/).
- **Blood tests have their own weak points:** Collection, preservatives, storage, and lab batch data all matter. See [DWI blood tests](/dwi-dui/dwi-blood-tests/).

## What This BAC Calculator Cannot Tell You
- **Whether you are safe to drive.** An estimate is not a measure of impairment. Never use it to decide whether to drive.
- **Whether you will be charged.** Texas can prosecute DWI based on loss of normal use even below 0.08. See [under-the-limit DWI](/dwi-dui/under-the-limit-dwi/).
- **Special limits.** Drivers under 21 face zero tolerance, and commercial drivers face a 0.04 limit in a commercial vehicle. See [underage DWI](/dwi-dui/underage-dwi/) and [commercial driver DWI](/dwi-dui/commercial-dwi/).
- **Your case.** A real case needs the real evidence: test records, timing, video and medical history. Our [DWI defense team](/dwi-dui/) reviews all of it.

## Sources
- [OSAC 2020-S-0003, Guidelines for Performing Alcohol Calculations in Forensic Toxicology](https://www.nist.gov/system/files/documents/2022/05/02/OSAC%202020-S-0003_Guidelines%20for%20Performing%20Alcohol%20Calculations%20in%20Forensic%20Tox_REGISTRY%20VERSION.pdf), Forensic Toxicology Subcommittee, Organization of Scientific Area Committees for Forensic Science (NIST), 2022.
- [Maskell, Jones, Savage and Scott-Ham, Evidence based survey of the distribution volume of ethanol](https://doi.org/10.1016/j.forsciint.2018.10.033), Forensic Science International 294 (2019): 124-131.
- [Maskell, Population ranges for the volume of distribution (Vd) of alcohol for use in forensic alcohol calculations](https://doi.org/10.1111/1556-4029.15317), Journal of Forensic Sciences (2023).
- [Searle, Alcohol calculations and their uncertainty](https://pmc.ncbi.nlm.nih.gov/articles/PMC4361698/), Medicine, Science and the Law 55(1) (2015): 58-64.
- [Mitchell, Teigen and Ramchandani, Absorption and Peak Blood Alcohol Concentration After Drinking Beer, Wine, or Spirits](https://pmc.ncbi.nlm.nih.gov/articles/PMC4112772/), Alcoholism: Clinical and Experimental Research 38(5) (2014): 1200-1204.
- [Hostiuc et al., Driving under the influence of alcohol during the COVID-19 pandemic](https://pmc.ncbi.nlm.nih.gov/articles/PMC8539202/), Forensic Science International 329 (2021): 111076.
- [International Bartenders Association, IBA Official Cocktails](https://iba-world.com/iba-cocktails/) (Margarita, Mimosa, Espresso Martini and Old Fashioned recipes used in the drink menu).
- Texas Penal Code § 49.01 and Texas Penal Code § 49.04.
""", faq=[
  ('How accurate is a BAC calculator?', 'A BAC calculator can only estimate. Body water and alcohol elimination differ from person to person, so forensic guidelines say alcohol calculations should be reported as a range. This calculator shows the range the published research supports for someone with your sex, age, height and weight.'),
  ('Can I be under 0.08 and still be charged with DWI in Texas?', 'Yes. Texas Penal Code § 49.01(2) also defines intoxication as not having the normal use of your mental or physical faculties, so a DWI can be charged below 0.08. See [under-the-limit DWI](/dwi-dui/under-the-limit-dwi/).'),
  ('How fast does BAC go down?', 'Most people eliminate alcohol at about 0.010 to 0.025 g/dL per hour, according to the OSAC forensic toxicology guideline. Below about 0.020, the guideline notes the rate may no longer be steady.'),
  ('Does the type of drink change my BAC?', 'It can change how high and how fast your BAC peaks. In a 2014 study, the same dose of alcohol on an empty stomach produced an average peak of 0.077 as vodka and tonic, 0.062 as wine, and 0.050 as beer.'),
  ('Can a BAC calculator be used as evidence in my DWI case?', 'No. Courts rely on breath and blood test results and on calculations by qualified experts. A calculator can show you why a single number is uncertain, and a defense attorney can bring in a toxicologist to apply the same science to the facts of your case.'),
  ], kind='info', title_tag='Texas BAC Calculator: Estimate Your BAC Range | PinkDefense', schema_extra={'citation': bac.CITATIONS},
  h1='Texas BAC Calculator: Estimate Your Blood Alcohol Range'),

S('first-dwi', 'First DWI', 'What a first DWI means in Houston and Fort Bend County: penalties, license suspension, deferred adjudication and how to fight the charge.', """
A first DWI in Texas is usually a Class B misdemeanor. Even so, it carries a mandatory minimum of 72 hours in jail if jail is imposed (six days if an open container was in the vehicle), a fine of up to $2,000, a possible license suspension, and a state traffic fine of $3,000 after conviction ($6,000 if the alcohol concentration was 0.15 or more, under [Transportation Code § 709.001](https://statutes.capitol.texas.gov/GetStatute.aspx?Code=TN&Value=709.001)).

## Options for First-Time Offenders
Many first-time clients avoid jail entirely. Depending on the facts and the court, outcomes can include dismissal, reduction to a non-DWI offense such as obstructing a highway, community supervision, or deferred adjudication. Since 2019, [Code of Criminal Procedure art. 42A.102](https://statutes.capitol.texas.gov/GetStatute.aspx?Code=CR&Value=42A.102) allows deferred adjudication for a first DWI, but not if the alcohol concentration was 0.15 or more, the driver held a commercial license or permit, a child passenger was in the vehicle, a prior intoxication offense makes the charge enhanceable, or the charge is intoxication assault or intoxication manslaughter. A first DWI conviction or deferred adjudication may later qualify for an order of nondisclosure.

## Do Not Miss the ALR Deadline
Your license can be suspended for 90 days for a failed test or 180 days for a refusal unless you request an ALR hearing within 15 days of arrest. That hearing also gives us an early chance to question the arresting officer under oath.
""", levels=[('BAC under 0.15', 'B'), ('BAC 0.15 or more', 'A')]),

S('second-dwi', 'Second DWI', 'Second DWI charges in Houston and Fort Bend County: Class A penalties, mandatory jail, ignition interlock and defense strategies.', """
A second DWI is a Class A misdemeanor under Penal Code § 49.09(a), punishable by 30 days to one year in county jail and a fine of up to $4,000. Judges must require an ignition interlock device as a condition of bond, and a conviction triggers a longer license suspension and a higher state traffic fine.

The State has to prove the prior conviction with proper records, and it must still prove the new DWI beyond a reasonable doubt. We examine both. A second arrest is also not automatically a "second DWI" if the earlier case ended in dismissal or acquittal.

Probation is possible for a second offense, often with conditions such as an interlock, alcohol monitoring, counseling and community service. When the evidence is weak, we push for dismissal or a reduction that avoids the repeat-offender penalties.
""", levels=[('Second DWI', 'A')]),

S('felony-dwi', 'Felony DWI & Third DWI', 'Felony DWI in Houston and Fort Bend County: third DWI, child passenger, intoxication assault and manslaughter. Prison ranges, probation and defenses.', """
A DWI becomes a felony in Texas when the driver has two or more prior DWI convictions, when a passenger younger than 15 is in the vehicle, when the crash causes serious bodily injury, or when someone dies. A third DWI is the most common felony DWI and is a third-degree felony under Penal Code § 49.09(b), punishable by two to ten years in prison and a fine of up to $10,000.

## What Makes a DWI a Felony in Texas?
- **Two or more prior DWI convictions:** a third DWI is a third-degree felony.
- **A passenger younger than 15:** a state jail felony under Penal Code § 49.045. See [DWI with a child passenger](/dwi-dui/dwi-with-child-passenger/).
- **Serious bodily injury to another person:** intoxication assault, a third-degree felony. See [intoxication assault](/dwi-dui/intoxication-assault/).
- **A death:** intoxication manslaughter, a second-degree felony. See [intoxication manslaughter](/dwi-dui/dui-manslaughter/).

## Third DWI Charges
A third DWI, or any DWI with two prior DWI convictions, is a third-degree felony, and a conviction is a permanent felony record. The State must prove both prior convictions with certified judgments and fingerprints or other identity evidence. Defects in those records are a common and powerful defense. We also test the new arrest itself: the stop, the field sobriety tests, and the chemical testing.

Probation is available in many felony DWI cases, frequently with an ignition interlock, continuous alcohol monitoring, treatment, and a period of jail time as a condition. [Specialty DWI courts](/dwi-dui/dwi-probation/#dwi-specialty-courts) may also be an option for eligible clients.

## How Felony DWI Cases Move Through Court
Felony DWI cases are indicted by a grand jury and heard in district court. Before indictment, we can sometimes present information to prosecutors or the grand jury that changes the charging decision. After indictment, we examine accident reconstruction, blood evidence, and causation, which are often the weakest links in the State's case.
""", levels=[('Third DWI (two prior DWI convictions)', 'F3'), ('DWI with child passenger under 15', 'SJF'), ('DWI in a school crossing zone (since Sept. 1, 2025)', 'SJF'), ('Intoxication assault', 'F3'), ('Intoxication manslaughter', 'F2')], h1='Houston Felony DWI & Third DWI Lawyer'),

S('dwi-with-0-15-bac', 'DWI With a 0.15 BAC or Higher', 'High-BAC DWI in Texas: Class A charges for 0.15 BAC or more, ignition interlock requirements, and challenging blood and breath results.', """
Since 2015, a first DWI with an alcohol concentration of 0.15 or more at the time of testing has been a Class A misdemeanor, carrying up to one year in jail and a $4,000 fine. If probation is granted, the court must require an ignition interlock. Deferred adjudication is not available when the result is 0.15 or higher.

Because the enhancement depends entirely on the number, the reliability of that number matters. We examine whether the breath instrument was properly maintained and operated, whether the two breath samples agreed, and, for blood, whether the sample was correctly collected, preserved, stored and analyzed. Retrograde extrapolation, or estimating BAC at the time of driving, is often scientifically unsupported.
""", levels=[('BAC 0.15 or more', 'A')]),

S('dwi-with-child-passenger', 'DWI With a Child Passenger', 'DWI with a child passenger under 15 is a state jail felony in Texas. Learn the penalties, CPS concerns, and defenses.', """
Driving while intoxicated with a passenger younger than 15 is a state jail felony under Penal Code § 49.045, even on a first arrest. It carries 180 days to two years in a state jail facility, a fine of up to $10,000, and a license suspension. Officers in these cases can seek a mandatory blood draw.

These arrests often bring a report to the Department of Family and Protective Services. Coordinating the criminal defense with any CPS investigation protects both your freedom and your family. We challenge the intoxication evidence, the child's age documentation, and the legality of the stop and any blood draw.
""", levels=[('DWI with child under 15', 'SJF')]),

S('intoxication-assault', 'Intoxication Assault', 'Intoxication assault charges in Houston and Fort Bend County: third-degree felony penalties, causation defenses and accident reconstruction.', """
Intoxication assault under Penal Code § 49.07 is causing serious bodily injury to another person by accident or mistake while intoxicated in a vehicle, boat, or aircraft, or while operating an amusement ride. It is a third-degree felony. Under Penal Code § 49.09, it becomes a second-degree felony when the injured person is an on-duty firefighter or emergency medical worker, or when the injury is a traumatic brain injury that leaves the person in a persistent vegetative state. It is a first-degree felony when the injured person is an on-duty peace officer or judge.

"Serious bodily injury" is a legal term meaning a substantial risk of death, serious permanent disfigurement, or protracted loss or impairment of a bodily function. Many injuries do not meet that definition. The State must also prove the intoxication caused the injury. We hire accident reconstruction experts, obtain vehicle data, and review medical records closely.
""", levels=[('Intoxication assault', 'F3'), ('On-duty firefighter or EMS victim, or brain injury causing a persistent vegetative state', 'F2'), ('On-duty peace officer or judge victim', 'F1')]),

S('dui-manslaughter', 'Intoxication Manslaughter', 'Intoxication manslaughter defense in Houston and Fort Bend County: second-degree felony penalties, causation and blood evidence.', """
When a death results from a crash involving an intoxicated driver, the charge is intoxication manslaughter under Penal Code § 49.08, a second-degree felony punishable by two to twenty years in prison. It becomes a first-degree felony under Penal Code § 49.09 if the person who died was an on-duty peace officer, judge, firefighter, or emergency medical worker. Two 2025 amendments, effective September 1, 2025, also make it a first-degree felony when the crash kills two or more people or when the driver has a prior DWI-type conviction. The two amendments were passed as separate versions of the same subsection, so the exact wording that applies should be checked for each case.

These cases are emotional and heavily investigated. The strongest defenses often involve causation: whether another driver's conduct, road conditions, or the deceased person's actions actually caused the collision. We retain reconstruction and toxicology experts early. Pink Law Enterprise attorneys have obtained a four-year sentence in an intoxication manslaughter case where the State sought fifteen.
""", levels=[('Intoxication manslaughter', 'F2'), ('On-duty peace officer, judge, firefighter or EMS victim', 'F1'), ('Two or more deaths, or a prior DWI-type conviction (2025 amendments)', 'F1')]),

S('administrative-license-revocation-hearing', 'ALR Hearings', 'How to save your driver license after a Houston DWI arrest: the 15-day ALR deadline, suspension lengths and hearing strategy.', """
After a DWI arrest where you refused or failed a breath or blood test, DPS will suspend your license unless you request an Administrative License Revocation hearing within **15 days** of receiving notice. The hearing is held before an administrative law judge with the State Office of Administrative Hearings.

## Suspension Lengths
- Failed test, no prior alcohol contacts: 90 days.
- Refused test, no prior alcohol contacts: 180 days.
- With prior alcohol-related contacts in the past ten years: up to one year for a failure and two years for a refusal.

## Why the Hearing Matters
At the hearing, DPS must prove reasonable suspicion for the stop, probable cause for the arrest, and either a refusal or a result of 0.08 or more. We can subpoena the arresting officer and question them under oath, which often produces valuable testimony for the criminal case. If the suspension is upheld, an occupational license may let you keep driving.
"""),

S('breathalyzers', 'Breath Tests in DWI Cases', 'How Texas DWI breath tests work, Intoxilyzer 9000 reliability, and challenging breath results in Harris and Fort Bend Counties.', """
Texas uses the Intoxilyzer 9000 for evidentiary breath testing. The test requires two samples that agree within 0.02, and a certified operator must observe the subject for at least 15 minutes beforehand to make sure nothing could contaminate the result, such as burping, vomiting, or placing something in the mouth.

Portable roadside devices are a different tool and their numbers are generally not admissible to prove a specific concentration. Breath testing assumes an average relationship between breath and blood alcohol that does not fit everyone. Conditions such as acid reflux, dental work, and residual mouth alcohol can skew results.

We obtain the instrument's maintenance, inspection and calibration records, the operator's certification, and the full test record to identify problems.
"""),

S('dwi-blood-tests', 'DWI Blood Tests', 'Challenging blood test evidence in Houston DWI cases: warrants, collection, lab analysis and chain of custody.', """
Blood tests are often treated as the gold standard, but every step creates room for error. Since the U.S. Supreme Court's decision in Missouri v. McNeely, police generally need a warrant or valid consent to draw blood. In Harris and Fort Bend Counties, warrants are often obtained quickly from on-call judges.

## Where Blood Evidence Breaks Down
- The warrant affidavit may rely on boilerplate or inaccurate observations.
- The person drawing blood must be qualified and use proper technique.
- Tubes must contain the correct preservative and anticoagulant and be stored properly.
- Lab analysis by gas chromatography requires calibration, controls, and clean batch data.
- Chain of custody must be documented from the draw to the lab.

We request the full lab file, not just the summary report, and work with independent toxicologists when needed. You may also be entitled to have the sample retested.
"""),

S('field-sobriety-test', 'Field Sobriety Tests', 'Standardized field sobriety tests in Texas DWI cases: HGN, walk-and-turn and one-leg stand, and why officers get them wrong.', """
Officers are trained to administer three standardized field sobriety tests developed by the National Highway Traffic Safety Administration: horizontal gaze nystagmus (HGN), the walk-and-turn, and the one-leg stand. Those tests are only considered reliable when given exactly as trained, on a suitable surface, to a person without conditions that affect balance.

Common problems include uneven or sloped roadside surfaces, flashing emergency lights during HGN, poor footwear, injuries, weight, age, nervousness, and instructions given incorrectly or too quickly. Body-camera and dash-camera footage often shows a different picture than the officer's report. You are not legally required to perform field sobriety tests in Texas.
"""),

S('dwi-test-refusal-and-implied-consent', 'Test Refusal & Implied Consent', 'Texas implied consent law: what happens if you refuse a breath or blood test after a DWI arrest in Houston or Fort Bend County.', """
Under Transportation Code § 724.011, anyone arrested for DWI is considered to have consented to a breath or blood test. You can still refuse, but a refusal leads to a 180-day license suspension for a first offense, can be used as evidence at trial, and often results in police seeking a blood search warrant anyway.

Officers must read the statutory warning (form DIC-24) before requesting a specimen. A refusal obtained without proper warnings, or a "consent" obtained through misleading statements, may be challenged. In certain cases, such as crashes involving serious injury or a child passenger, the law directs officers to obtain a specimen, though constitutional warrant requirements still apply.
"""),

S('dwi-penalties', 'DWI Penalties in Texas', 'Texas DWI penalties: jail ranges, fines, license suspensions, state traffic fines and ignition interlock requirements.', """
DWI penalties in Texas depend on prior convictions, the alcohol concentration, and whether anyone was injured or a child was in the vehicle. Beyond jail and fines, a conviction can bring:

- **State traffic fine:** $3,000 for a first conviction within 36 months, $4,500 for subsequent convictions, or $6,000 if the concentration was 0.15 or more ([Transportation Code § 709.001](https://statutes.capitol.texas.gov/GetStatute.aspx?Code=TN&Value=709.001)).
- **License suspension:** 90 days to one year for a first conviction, longer for repeat offenses (often avoidable with an occupational license or interlock).
- **Ignition interlock:** required in many repeat and high-BAC cases.
- **Classes and community service:** DWI education, a victim impact panel, and community service hours.
- **Insurance:** SR-22 filing and higher premiums.
""", levels=[('First DWI', 'B'), ('Open container, first DWI', 'B'), ('BAC 0.15 or more', 'A'), ('Second DWI', 'A'), ('Child passenger under 15', 'SJF'), ('In a school crossing zone (since Sept. 1, 2025)', 'SJF'), ('Third DWI / Intoxication assault', 'F3'), ('Intoxication manslaughter', 'F2')]),

S('cost-of-a-dwi', 'The Cost of a DWI', 'What a DWI really costs in Houston: bond, fines, state traffic fines, interlock, insurance and legal fees.', """
The financial impact of a DWI reaches far beyond the court fine. Typical costs include bond, towing and impound fees, fines and court costs, the state traffic fine of $3,000 to $6,000 after conviction, ignition interlock installation and monthly monitoring, DWI education classes, higher insurance premiums with an SR-22 filing, and time away from work for court settings.

A conviction can also affect employment, professional licenses, and travel. That is why a strong defense often costs less in the long run than a quick plea. We quote a flat fee for most DWI cases after a free consultation, so you know your legal cost from the start.
"""),

S('dwi-process', 'The Houston DWI Process', 'The DWI process in Harris and Fort Bend County, step by step: the arrest, testing, booking and bond, the 15-day ALR deadline, court settings and trial.', """
A Houston-area DWI case runs on two tracks at once: the criminal case in court and the license case with the Texas Department of Public Safety. It moves through eight stages, from the stop to a dismissal, a negotiated outcome, or a trial. A misdemeanor DWI typically takes several months to resolve.

## The 8 Stages of a Texas DWI Case
1. **Stop and investigation:** The officer observes driving, makes contact, and may request field sobriety tests.
2. **Arrest and testing:** You are asked for a breath or blood specimen, or a warrant is sought.
3. **Booking and magistration:** A magistrate sets bond and conditions, which may include an interlock or alcohol monitoring.
4. **ALR deadline:** You have 15 days to request an [ALR hearing](/dwi-dui/administrative-license-revocation-hearing/).
5. **First court setting:** The case is filed in a county court at law (misdemeanor) or district court (felony).
6. **Discovery and investigation:** We obtain video, reports, and test records under Article 39.14.
7. **Motions:** Suppression motions can eliminate evidence obtained unlawfully.
8. **Resolution or trial:** Dismissal, reduction, a negotiated outcome, or a jury or bench trial.

## Who Makes DWI Arrests in Houston and Fort Bend County?
In Houston, DWI stops are made by the Houston Police Department, including officers assigned to traffic and DWI enforcement, as well as Harris County Sheriff's deputies, constable precincts, METRO police, and DPS troopers. In Fort Bend County, they are made by the Fort Bend County Sheriff's Office, constables, Sugar Land, Missouri City, Stafford, Rosenberg and Richmond police, and DPS.

Both counties run "no refusal" enforcement, where on-call judges sign blood search warrants when a driver declines a breath test. That means blood evidence is common, and the warrant affidavit itself becomes a target for challenge. Agencies differ in equipment, video retention, and testing practices, so we request records specific to the arresting department.

## Booking and Bond After a DWI Arrest
After arrest, people are typically booked through the Harris County Joint Processing Center downtown or the Fort Bend County Jail in Richmond before seeing a magistrate and being released on bond. Bond conditions can include reporting, no alcohol, and an interlock. See [ignition interlock and alcohol monitoring](/dwi-dui/ignition-interlock-devices/).

## How a Misdemeanor DWI Moves Through Court
Misdemeanor DWIs in Harris County are heard in the county criminal courts at law at the Criminal Justice Center downtown. In Fort Bend County, they are heard in the county courts at law at the Justice Center in Richmond. Cases typically take several months, with multiple settings while discovery is exchanged and lab results are completed.

We often handle routine settings without the client needing to miss work, though you must appear when the court requires. Throughout the case we evaluate suppression motions, diversion eligibility, and whether a trial gives you the best result. Felony DWIs follow a different path through a grand jury and district court. See [felony DWI](/dwi-dui/felony-dwi/).
""", h1='The DWI Process in Houston & Fort Bend County'),

S('dwi-reduction-and-dismissal', 'DWI Reduction & Dismissal', 'How DWI charges get reduced or dismissed in Houston and Fort Bend County, including reductions to obstructing a highway and reckless driving.', """
DWI cases are dismissed or reduced when the evidence does not hold up. A reduction to a non-DWI offense, such as obstructing a highway or reckless driving, avoids the DWI label, the state traffic fine, and use of the case to enhance a future DWI.

## Why DWI Charges Get Dismissed
Common reasons include:
- An unlawful stop.
- An arrest without probable cause.
- Field sobriety tests that were improperly given.
- Breath-test procedure failures.
- Blood-draw or lab problems.
- Video that contradicts the report.

## What a DWI Reduction Looks Like
Reductions may include obstructing a highway, [reckless driving](/serious-traffic-offenses/reckless-driving/), or other non-DWI offenses that avoid the state traffic fine, the DWI label, and enhancement for future cases. Each prosecutor's office has its own policies, so knowing the local practices in Harris and Fort Bend Counties matters.

## Obstruction of a Highway as a Reduced Charge
Obstructing a highway or other passageway under Penal Code § 42.03 is a Class B misdemeanor that is sometimes negotiated in place of a DWI. Although the offense level matches a first DWI, it avoids the DWI label, the state traffic fine, automatic license consequences, and use as a DWI enhancement in the future.

Whether this reduction is realistic depends on the evidence and the prosecutor's policies. A strong defense investigation is what creates the leverage to obtain it. When a dismissal or reduction is not available, [probation, deferred adjudication or diversion](/dwi-dui/dwi-probation/) can still keep you out of jail.
""", levels=[('Obstructing a highway (common DWI reduction)', 'B')]),

S('dwi-probation', 'DWI Probation, Deferred & Diversion', 'Alternatives to jail for a Texas DWI: pretrial diversion, deferred adjudication, probation and specialty DWI courts in Harris and Fort Bend County.', """
Many people charged with a DWI in Harris or Fort Bend County never serve jail time. Texas offers four main paths that keep you in the community: pretrial diversion, deferred adjudication, probation (community supervision), and specialty DWI courts. Which ones are open to you depends on your record, your alcohol concentration, whether there was an accident, and the policies of the county where the case is filed.

## How the Four Options Compare
- **Pretrial diversion:** an agreement with the prosecutor. If you complete it, the case is dismissed and may be eligible for expunction.
- **Deferred adjudication:** supervision ordered by the judge. If you complete it, there is no conviction, and the case may later be sealed by nondisclosure.
- **Probation:** a conviction, with the sentence served in the community instead of jail.
- **Specialty DWI court:** an intensive treatment program, most often used for repeat DWIs.

## DWI Pretrial Diversion
Pretrial diversion, sometimes called pretrial intervention, is an agreement with the prosecutor that pauses the case while you complete conditions such as classes, community service, and monitoring. If you complete the program, the case is dismissed and may be eligible for [expunction](/dwi-dui/expunging-dwi-records/).

Eligibility and availability for DWI cases vary by county and change with prosecutor policy. Generally, first-time arrests without an accident, a high BAC, or aggravating factors are the strongest candidates. We look at whether you qualify and push for admission when you do.

## DWI Deferred Adjudication
Since September 1, 2019, [Code of Criminal Procedure art. 42A.102](https://statutes.capitol.texas.gov/GetStatute.aspx?Code=CR&Value=42A.102) allows judges to grant deferred adjudication in many DWI cases. With deferred, there is no conviction if you complete the terms, and the case is dismissed.

Deferred is not available if the alcohol concentration was 0.15 or more, the driver held a commercial license or permit, a child passenger was in the vehicle, a prior intoxication offense makes the charge enhanceable, or the charge is intoxication assault or intoxication manslaughter. The court must require an ignition interlock as a condition. A deferred DWI still counts as a prior if you are arrested again, and it may qualify for an [order of nondisclosure](/dwi-dui/expunging-dwi-records/) after a waiting period.

## DWI Probation (Community Supervision)
Community supervision lets you serve a sentence in the community instead of jail. For a misdemeanor DWI, probation may last up to two years. Common conditions include reporting to a probation officer, fees, a DWI education program, a victim impact panel, community service, alcohol evaluation and treatment, and in many cases an [ignition interlock](/dwi-dui/ignition-interlock-devices/).

Violations can lead to a motion to revoke and jail time. If you are struggling with conditions, contact us early. Courts are often willing to modify terms when a lawyer explains the situation before a violation is filed. See [probation violations](/probation-violations/).

## DWI Specialty Courts
Harris and Fort Bend Counties operate specialty treatment courts designed for people whose cases are connected to substance use. These programs combine intensive supervision, treatment, frequent testing, and regular appearances before a judge.

For eligible clients, especially those facing a repeat DWI, a specialty court can offer a path that avoids long jail or prison sentences and addresses the underlying issue. Programs are demanding, so we discuss whether one fits your circumstances before you apply.

## Which Option Is Right for Your Case?
The best outcome is often one that avoids supervision altogether, such as a [dismissal or reduction](/dwi-dui/dwi-reduction-and-dismissal/). When the evidence makes supervision the realistic result, we compare what each option costs you in time, conditions, and future record before you decide.
""", faq=[
  ('Can you get deferred adjudication for a DWI in Texas?', 'Yes, in many cases since September 1, 2019. It is not available when the alcohol concentration was 0.15 or more, the driver held a commercial license or permit, a child passenger was in the vehicle, a prior intoxication offense makes the charge enhanceable, or the charge is intoxication assault or intoxication manslaughter.'),
  ('Does DWI pretrial diversion lead to a dismissal?', 'Yes. If you complete the program, the case is dismissed and may be eligible for expunction. Availability for DWI cases varies by county and prosecutor policy.'),
  ('How long is DWI probation in Texas?', 'For a misdemeanor DWI, probation may last up to two years, with conditions such as reporting, classes, community service, and often an ignition interlock.'),
  ('Is deferred adjudication the same as probation?', 'No. Probation follows a conviction. Deferred adjudication defers a finding of guilt, so there is no conviction if you complete the terms, although a deferred DWI still counts as a prior if you are arrested again.'),
  ], h1='DWI Probation, Deferred Adjudication & Diversion in Houston'),

S('occupational-drivers-license', 'Occupational Driver License', 'How to get an occupational driver license in Texas after a DWI suspension in Houston or Fort Bend County.', """
An occupational driver license (sometimes called an essential need license) lets you drive during a suspension for work, school, and household duties. It is obtained by filing a petition in court and then submitting the order to DPS with proof of SR-22 insurance.

Orders typically limit driving to certain hours and purposes and may require an ignition interlock. When an interlock is ordered, many time-of-day restrictions do not apply, and in many cases the usual waiting period can be avoided. We prepare and file petitions as part of our DWI representation.
"""),

S('ignition-interlock-devices', 'Ignition Interlock & Alcohol Monitoring', 'Ignition interlocks, SCRAM ankle monitors and portable alcohol monitors as Texas DWI bond and probation conditions, and how to respond to a disputed reading.', """
Texas courts often order alcohol monitoring after a DWI arrest. The two main tools are an ignition interlock, a breath-testing device installed in your vehicle, and continuous alcohol monitoring through a SCRAM ankle device or a portable breath device. Either can be a condition of bond, probation, or deferred adjudication.

## What Is an Ignition Interlock Device?
An ignition interlock is a breath-testing device installed in your vehicle that prevents it from starting if it detects alcohol, and that requires periodic retests while driving.

## When Is an Ignition Interlock Required in Texas?
Texas law requires an interlock as a bond condition for repeat DWI and intoxication assault or manslaughter charges, as a condition of [DWI deferred adjudication](/dwi-dui/dwi-probation/#dwi-deferred-adjudication), and for probation in high-BAC cases. Judges may order one in other cases too.

## SCRAM Ankle Monitors and Portable Alcohol Monitors
Courts may order continuous alcohol monitoring through a transdermal ankle device, or a portable breath device that requires tests at scheduled times. These conditions are common in repeat DWI cases and when a high BAC is alleged.

## Violations, False Alerts, and Reducing Monitoring
Interlock violations, including missed retests or readings from mouthwash or food, are reported to the court. We help clients understand the reporting rules and respond quickly when a reading is disputed.

Monitoring can be costly and invasive. After a period of compliance, we can ask the court to remove or reduce monitoring conditions. When a reading is alleged, we review the raw data, because environmental alcohol and device errors can produce false alerts.
""", h1='Ignition Interlock & Alcohol Monitoring After a Texas DWI'),

S('dwi-faq', 'DWI FAQ & Glossary', 'Answers to common Texas DWI questions and a glossary of DWI terms: BAC, ALR, DIC-24, SFSTs, HGN, interlock, occupational license and nondisclosure.', """
Here are answers to questions DWI clients in Houston, Sugar Land, Richmond and Katy ask most often, followed by a glossary of the terms you will see in police reports, court papers, and DPS notices.

## Texas DWI Terms
- **BAC:** Blood or breath alcohol concentration. The per se limit is 0.08.
- **ALR:** Administrative License Revocation, the DPS license suspension process. See [ALR hearings](/dwi-dui/administrative-license-revocation-hearing/).
- **DIC-24:** The statutory warning read before requesting a breath or blood specimen. See [test refusal and implied consent](/dwi-dui/dwi-test-refusal-and-implied-consent/).
- **SFSTs:** Standardized field sobriety tests: HGN, walk-and-turn and one-leg stand. See [field sobriety tests](/dwi-dui/field-sobriety-test/).
- **HGN:** Horizontal gaze nystagmus, an involuntary jerking of the eyes.
- **Loss of normal use:** The non-numeric definition of intoxication. See [under-the-limit DWI](/dwi-dui/under-the-limit-dwi/).
- **Interlock:** A breath device that prevents a vehicle from starting after alcohol consumption. See [ignition interlock and alcohol monitoring](/dwi-dui/ignition-interlock-devices/).
- **Occupational license:** A restricted license to drive during a suspension. See [occupational driver license](/dwi-dui/occupational-drivers-license/).
- **Deferred adjudication:** Supervision without a conviction if completed. See [DWI probation, deferred adjudication and diversion](/dwi-dui/dwi-probation/).
- **Nondisclosure:** An order sealing certain records from public view. See [expunging or sealing a DWI](/dwi-dui/expunging-dwi-records/).
- **Retrograde extrapolation:** Estimating BAC at the time of driving from a later test.
""", faq=[
  ('Will I lose my license after a DWI arrest?', 'Possibly, unless you request an ALR hearing within 15 days. Even if a suspension is upheld, you may qualify for an occupational license.'),
  ('Can I get a DWI if I was under 0.08?', 'Yes. Texas also defines intoxication as losing the normal use of your mental or physical faculties, so a DWI can be charged below 0.08.'),
  ('Should I have refused the breath test?', 'A refusal carries a longer license suspension and can be used as evidence, but it may also limit the State\'s scientific evidence. Every case is different; what matters now is reviewing what actually happened.'),
  ('Is jail mandatory for a first DWI?', 'The law sets a 72-hour minimum if jail is imposed, but many first-time clients receive probation, deferred adjudication, or a reduction instead.'),
  ('Can a DWI be expunged?', 'Only if the case is dismissed, no-billed or results in acquittal. A first DWI that ends in conviction or deferred may qualify for nondisclosure instead.'),
], h1='Texas DWI FAQ & Glossary'),

S('dwi-and-unlawful-possession-of-a-weapon', 'DWI and Carrying a Weapon', 'DWI arrests involving a handgun in Texas: unlawful carrying charges and License to Carry consequences.', """
Texas permits most adults 21 and older to carry a handgun without a license, but carrying a handgun in a vehicle while committing another offense, such as DWI, can result in a separate Class A charge for unlawfully carrying a weapon. License to Carry holders who carry while intoxicated face their own Class A offense and possible suspension or revocation of the license.

When a weapon is involved, prosecutors often treat the DWI more seriously. Defeating or reducing the DWI can also defeat the weapons charge, so we defend the two together.
""", levels=[('Unlawful carrying while committing DWI', 'A')]),

S('drug-related-dwi', 'Drug DWI: Marijuana & Prescriptions', 'Drug DWI charges in Houston and Fort Bend County: marijuana and THC, prescription medication, Drug Recognition Expert evaluations and blood tests.', """
A DWI does not require alcohol. Texas law covers intoxication by any controlled substance, drug, dangerous drug, or combination. Unlike alcohol, there is no per se legal limit for most drugs, so the State must prove you lost the normal use of your faculties.

## How Drug DWI Cases Are Built
Drug-DWI cases often rely on a Drug Recognition Expert evaluation and a blood test. Blood results can show a substance was present without showing impairment at the time of driving. We challenge the DRE protocol, the lab's methods, and the link between the substance and the driving.

## Marijuana and THC DWI
THC can remain in blood long after any impairment has worn off, especially in regular users. Because Texas has no per se THC limit for driving, the State must prove marijuana actually caused a loss of normal use. Field sobriety tests designed for alcohol are not validated for marijuana impairment.

Hemp-derived products, which are legal in Texas when they meet the THC limits, add another layer: lab reports may not distinguish legal from illegal sources. We examine the officer's observations, any DRE evaluation, and the toxicology carefully.

## Prescription Drug DWI
Having a valid prescription is not a defense to DWI by itself, but it often explains behavior officers misread as impairment. Many medications, including sleep aids, anxiety medications, and pain relievers, are taken safely at therapeutic doses.

We gather the prescription history, physician input, and pharmacology expertise to show whether the level detected was consistent with normal use and whether it plausibly caused impairment. Medical conditions such as diabetes, neurological issues, and fatigue can also mimic intoxication.
""", h1='Drug DWI Lawyer: Marijuana & Prescription Drug DWI'),

S('under-the-limit-dwi', 'Under-the-Limit DWI', 'Can you be charged with DWI under 0.08 in Texas? How loss-of-normal-use cases are defended.', """
Yes. When a breath or blood result comes back below 0.08, prosecutors may still proceed on the theory that you lost the normal use of your mental or physical faculties. These cases rely almost entirely on the officer's observations and video.

That makes them very defensible. A low test result is strong evidence in your favor, and video often shows clear speech and steady movement that contradict the report. We use the officer's own training standards to expose subjective conclusions.
"""),

S('auto-brewery-syndrome-in-texas-dwi-cases', 'Auto-Brewery Syndrome', 'Auto-brewery syndrome as a defense in Texas DWI cases: what it is and how it is proven.', """
Auto-brewery syndrome is a rare medical condition in which yeast in the digestive tract ferments carbohydrates into alcohol, raising a person's alcohol level without drinking. It has been documented in medical literature and raised in DWI cases.

The defense requires credible medical evidence, usually testing and diagnosis by a physician, along with toxicology that fits the explanation. We evaluate whether the facts support it and work with medical experts when they do. Other conditions, including GERD and diabetes, can also affect breath testing.
"""),

S('dwi-with-property-damage', 'DWI With an Accident or Property Damage', 'DWI arrests after a crash in Houston: property damage, restitution and enhanced investigation.', """
A crash does not change the basic DWI offense level when no one is seriously hurt, but it changes how the case is investigated and negotiated. Officers often arrive after the fact, so they did not see the driving, and injuries from the collision can mimic signs of intoxication. Airbag deployment, shock, and head injuries affect field sobriety testing.

Prosecutors may seek restitution for damage and may be less willing to offer diversion. We review crash reports, scene photos, vehicle data, and timing to test whether the State can prove you were intoxicated when you were driving.
"""),

S('commercial-dwi', 'Commercial Driver DWI', 'DWI charges for CDL holders in Texas: 0.04 limits, disqualification and protecting your livelihood.', """
Commercial drivers face stricter rules. The alcohol limit while operating a commercial motor vehicle is 0.04. A DWI conviction or a test refusal, even in a personal vehicle, can disqualify a CDL holder for one year (three years if transporting hazardous materials), and a second offense can lead to lifetime disqualification.

CDL holders are also not eligible for DWI deferred adjudication and cannot obtain an occupational license to drive a commercial vehicle. Because the stakes are a career, we fight both the ALR suspension and the criminal case aggressively.
"""),

S('bwi', 'Boating While Intoxicated', 'Boating while intoxicated charges on Lake Houston, Galveston Bay and other Texas waters.', """
Boating while intoxicated under Penal Code § 49.06 applies to operating a watercraft while intoxicated. It is a Class B misdemeanor for a first offense and is enhanced like DWI with prior convictions. Texas Parks and Wildlife game wardens and local marine units patrol Lake Houston, Lake Conroe, Clear Lake, and Galveston Bay.

Sun, wind, wave motion, and fatigue all affect balance and appearance on the water, which makes standard field sobriety tests unreliable. Officers sometimes use seated tests that are not standardized. We challenge the stop, the testing, and whether the person was actually operating the vessel.
""", levels=[('First BWI', 'B'), ('BWI with prior', 'A')]),

S('flying-while-intoxicated', 'Flying While Intoxicated', 'Flying while intoxicated charges in Texas and FAA consequences for pilots.', """
Operating an aircraft while intoxicated is an offense under Penal Code § 49.05, a Class B misdemeanor for a first offense. Federal rules separately prohibit acting as a crew member within eight hours of drinking or with a concentration of 0.04 or more.

Pilots also face FAA reporting obligations and certificate actions, so the criminal and regulatory issues must be handled together. See [DWI and pilot certificates](/dwi-dui/professional-licenses/#dwi-and-pilot-certificates).
""", levels=[('First FWI', 'B')]),

S('underage-dwi', 'Underage DWI', 'DUI and DWI charges for drivers under 21 in Texas: zero tolerance, license suspension and record protection.', """
Texas has a zero-tolerance policy for drivers under 21. A minor who operates a vehicle with any detectable amount of alcohol can be charged with Driving Under the Influence by a Minor (DUI) under [Alcoholic Beverage Code § 106.041](https://statutes.capitol.texas.gov/GetStatute.aspx?Code=AL&Value=106.041), a Class C offense that still carries a license suspension, alcohol education, and community service.

If the State believes the minor was intoxicated, it may instead file a DWI, which carries adult penalties. A first DUI by a minor may be expunged if certain conditions are met. Early defense protects school, scholarships and future employment.
""", levels=[('DUI by a minor (first)', 'C'), ('DWI by a person under 21', 'B')]),

S('student-dwi', 'Student DWI', 'DWI defense for college students at UH, TSU, Rice, HCC and other Houston-area schools.', """
A DWI arrest can affect enrollment, scholarships, campus housing, study-abroad plans, and professional school applications. Students at the University of Houston, Texas Southern University, Rice University, Houston Community College, and other schools may also face campus discipline.

We work toward outcomes that keep a conviction off the record, such as dismissal, diversion, or a reduction, and we advise on how to answer application questions about arrests honestly and accurately.
"""),

S('defending-women', 'Defending Women Charged With DWI', 'DWI defense considerations for women in Houston and Fort Bend County.', """
Women charged with DWI face the same law, but some practical factors deserve attention. Footwear such as heels or sandals can affect walk-and-turn and one-leg-stand performance, and many officers do not offer an alternative. Medications, hormonal changes and medical conditions can influence how alcohol is absorbed and how breath tests read.

Many of our clients are also balancing careers and caregiving. We focus on resolutions that protect licenses, employment, and family responsibilities, and we handle routine settings to reduce time away from home.
"""),

S('expunging-dwi-records', 'Expunging or Sealing a DWI Record', 'Can a Texas DWI be expunged or sealed? Expunction after dismissal or diversion, and nondisclosure for a first DWI conviction or deferred adjudication.', """
Whether a Texas DWI can be cleared depends on how the case ended. A DWI arrest that was dismissed, no-billed, ended in acquittal, or was resolved through pretrial diversion may be expunged. A DWI that ended in conviction or deferred adjudication cannot be expunged, but a first DWI may qualify to be sealed with an order of nondisclosure.

## When a DWI Arrest Can Be Expunged
An expunction erases the arrest record and allows you to deny it in most situations. A DWI arrest can be expunged if the case was dismissed (subject to certain conditions and waiting periods), no-billed by a grand jury, or ended in acquittal, or after completing a [pretrial diversion program](/dwi-dui/dwi-probation/#dwi-pretrial-diversion).

## Sealing a DWI With an Order of Nondisclosure
Texas allows certain first-time DWI offenders to seal their records with an order of nondisclosure. Generally, the offense must have been a first DWI with a concentration below 0.15, without an accident involving another person, and the person must have completed their sentence and the required waiting period. The waiting period is shorter if an ignition interlock was used for at least six months.

A nondisclosure order prevents most private employers and landlords from seeing the record through public databases, although law enforcement and certain licensing agencies can still access it. For every waiting period and requirement, see [Order of Nondisclosure](/expunctions-record-sealing/order-of-nondisclosure/) and [Expunctions & Record Sealing](/expunctions-record-sealing/).
""", h1='Expunging or Sealing a DWI Record in Texas'),

S('professional-licenses', 'DWI & Professional Licenses', 'How a DWI affects Texas nurses, physicians, teachers, pilots and military members: board reporting, FAA deadlines and protecting your career.', """
For licensed professionals, the consequences of a DWI can be more serious than the court sentence. Many licensing boards require self-reporting, review arrests as well as convictions, and evaluate substance-use concerns. We coordinate the criminal defense with licensing strategy so that the outcome of the case, and how it is described to your board, protects your career. Commercial drivers face their own rules; see [commercial driver DWI](/dwi-dui/commercial-dwi/).

## DWI and Texas Nursing Licenses
The Texas Board of Nursing considers criminal history in licensing and renewal and asks nurses about arrests and convictions. Alcohol-related offenses can lead to board inquiries, peer assistance referrals, or conditions on a license.

Answering board questions accurately is critical; incomplete answers can create more trouble than the underlying case. We pursue outcomes, such as dismissal or diversion, that minimize what must be reported.

## DWI and Medical Licenses
Physicians licensed by the Texas Medical Board may face questions about alcohol-related arrests at renewal and in hospital credentialing. A pattern of alcohol offenses can prompt evaluation or monitoring through physician health programs.

We work to resolve the criminal case in a way that limits professional fallout and advise on accurate disclosures to the board and employers.

## DWI and Teaching Certificates
Texas educators are subject to criminal history review by the State Board for Educator Certification and their districts. Districts in Houston ISD, Fort Bend ISD, Katy ISD and elsewhere may receive notice of arrests through fingerprint-based monitoring.

An alcohol offense on its own does not always threaten certification, but how the case is resolved and reported matters. We focus on outcomes that keep your record and career intact.

## DWI and Pilot Certificates
Pilots must report alcohol-related motor vehicle actions, including DWI convictions and administrative license suspensions, to the FAA's Security and Investigations Division within 60 days. Medical certificate applications also ask about these events.

Failing to report can itself lead to certificate action. We help pilots meet reporting deadlines while defending the criminal case and the ALR suspension. See also [flying while intoxicated](/dwi-dui/flying-while-intoxicated/).

## Military Members Charged With DWI
Service members arrested off base are prosecuted in civilian court, but a DWI may also be reported to the command and affect security clearances, promotions, and base driving privileges. Veterans may be eligible for veterans treatment court programs in Harris or Fort Bend County.

We coordinate with clients on command reporting and pursue resolutions that limit both civilian and military consequences.
""", h1='DWI Defense for Licensed Professionals'),
]
