from mk import P
import gallery  # local photo rows {{fig:loc-*}} and the photo gallery page (2026-12-11)

# City pages. Writing rules for this file: plain, conversational sentences; no dashes or hyphens in
# visible text (write "first time", "Interstate 10", "U.S. 59"); every local fact must be accurate.

def L(slug, city, desc, body, faq, county):
    return P(f'locations/{slug}', f'{city} Criminal Defense Lawyer', desc, body, faq=faq, kind='info',
             cat='locations', area=city, county=county, h1=f'{city} Criminal Defense Lawyer',
             title_tag=('Galleria and Uptown Houston Criminal Defense Lawyer | PinkDefense' if city.startswith('Galleria')
                        else f'{city}, TX Criminal Defense Lawyer | PinkDefense'))

HUB = """
Most of our clients don't live downtown. They live in Sugar Land, Katy, Pearland, Pasadena and the dozens of neighborhoods in between, and that's usually where the arrest happened too. Where you were arrested decides which police agency wrote the report, which jail you were taken to, and which courthouse your case lands in. Those details shape everything that comes after.

Our office is at 1717 St. James Place in the Galleria area, which puts us within easy reach of the Harris County courthouses downtown and the Fort Bend County Justice Center in Richmond. Pick your city below to see how cases there usually work and what you should do first.

{{fig:loc-hub}}

If your city isn't listed, call us anyway. We handle cases across Harris County, Fort Bend County, and the surrounding counties, and in federal court in the Southern District of Texas.
"""

PAGES = [
P('locations', 'Locations We Serve', 'Criminal defense lawyers for Sugar Land, Katy, Pearland, Pasadena, Richmond and every corner of Harris and Fort Bend County. Free consultation.',
  HUB, kind='info', hub=True, hub_label='Choose Your City', title_tag='Houston and Fort Bend Locations We Serve | PinkDefense', h1='Criminal Defense Across Houston and Fort Bend County'),

L('sugar-land-criminal-defense-lawyer', 'Sugar Land',
  'Charged with a crime in Sugar Land? Our Houston defense lawyers handle DWI, theft and assault cases in Fort Bend County courts. Free consultation.',
"""
Sugar Land is a safe, well policed city, and that cuts both ways. Officers here have time to pull people over for small things, and a stop for a rolling stop or an expired tag on U.S. 59 can turn into a DWI or drug arrest in a matter of minutes. Shoplifting cases out of the big retail centers are common too, and they get treated more seriously than most people expect.

{{fig:loc-sugar-land}}

## Where Your Case Will Go
Most Sugar Land arrests are filed in Fort Bend County. Misdemeanors go to the County Courts at Law and felonies go to the district courts, and both sit inside the Fort Bend County Justice Center in Richmond. Traffic tickets and some Class C offenses stay in the Sugar Land Municipal Court instead.

If you were arrested, you were most likely booked into the Fort Bend County Jail in Richmond. Our [jail release guide](/jail-release/) walks through how bond works there.

## Cases We See From Sugar Land
- [DWI arrests](/dwi-dui/), including stops on U.S. 59 and Highway 6
- [Theft and shoplifting](/theft-property-crimes/) from retail stores
- [Family violence](/domestic-family-violence/) calls, which often come with an emergency protective order
- [Drug possession](/drug-charges/), especially vape pens and THC products
- Charges against students and young adults, covered on our [student defense](/student-defense/) page

## What to Do First
Don't talk about the case with the officer, the store's loss prevention staff, or anyone over a jail phone. Those calls are recorded. If it's a DWI, you have just 15 days from the arrest to request a hearing to save your license, so call us quickly.
""",
[('Do I have to go to Richmond for my Sugar Land case?', 'Usually, yes. Fort Bend County misdemeanor and felony cases are heard at the Justice Center in Richmond. In many cases your lawyer can handle routine settings without you having to be there.'),
 ('Can a first time shoplifting charge be kept off my record?', 'Often it can. Depending on the facts, Fort Bend County may allow pretrial diversion or a dismissal that can later be expunged. We look at that option early, because it affects how we negotiate.')],
 'Fort Bend'),

L('missouri-city-criminal-defense-lawyer', 'Missouri City',
  'Missouri City criminal defense lawyers for DWI, drug and assault cases in Fort Bend and Harris County courts. Call for a free consultation.',
"""
Missouri City sits right on the county line. Most of the city is in Fort Bend County, but a piece of it reaches into Harris County, and that one detail decides which courthouse your case goes to. We check it before anything else, because the prosecutors, the judges and the diversion programs are different in each county.

## Which Court Handles Your Case
An arrest on the Fort Bend side goes to the Fort Bend County Justice Center in Richmond. An arrest on the Harris County side goes to the criminal courts downtown at 1201 Franklin Street. Traffic matters and Class C offenses usually stay in the Missouri City Municipal Court.

## Common Charges
We regularly defend Missouri City residents facing:
- [DWI](/dwi-dui/) after stops on Highway 6, the Fort Bend Parkway or Texas Parkway
- [Assault and family violence](/domestic-family-violence/) charges
- [Possession of marijuana and THC products](/marijuana-defense/)
- [Weapons charges](/weapon-firearm-charges/), often after a traffic stop

## Why the First Week Matters
Evidence disappears fast. Dashcam and body camera video, 911 recordings, and store surveillance footage can be overwritten if no one asks for them. When we take a case, we send preservation requests right away so the evidence that helps you is still there when we need it.
""",
[('How do I know if my case is in Fort Bend or Harris County?', 'The county where the arrest happened usually decides it. Your bond paperwork or jail release documents will name the county. If you are not sure, send us a photo of what you were given and we will tell you.'),
 ('Will I lose my job over a Missouri City arrest?', 'Not necessarily. An arrest is not a conviction. Many of our clients keep working while we fight the case, and outcomes like dismissal or deferred adjudication can protect your record.')],
 'Fort Bend'),

L('richmond-criminal-defense-lawyer', 'Richmond',
  'Richmond, Texas criminal defense lawyers who handle cases every week at the Fort Bend County Justice Center. Free consultation for DWI and felony charges.',
"""
Richmond is the county seat of Fort Bend County, which means almost every serious case in the county ends up here. The Fort Bend County Justice Center and the county jail are both in Richmond, so even if you live in Katy or Missouri City, your court dates will probably bring you to town.

## What Happens After an Arrest
After an arrest anywhere in Fort Bend County, people are usually booked into the county jail in Richmond and see a magistrate, who sets bond and any conditions. In family violence cases, that often includes an order to stay away from the home. Our [Texas criminal process guide](/texas-criminal-process/) explains each stage, from booking to trial.

## Knowing the Courthouse Matters
Every courthouse has its own habits. Some judges are strict about bond conditions. Some prosecutors offer pretrial diversion for first time offenses and others rarely do. Knowing how a specific court tends to handle a specific charge helps us decide when to negotiate and when to push the case toward trial.

## Charges We Defend in Richmond
- [Felony cases](/felonies/) of every degree
- [DWI and intoxication offenses](/dwi-dui/)
- [Drug charges](/drug-charges/), including possession with intent to deliver
- [Probation violations](/probation-violations/)
- [Assault and violent crimes](/violent-crimes/)
""",
[('Where is the Fort Bend County Justice Center?', 'It is in Richmond, and it houses the county and district courts that hear criminal cases. Check your bond paperwork for your court number and setting date.'),
 ('Can you get my bond lowered?', 'Sometimes. If bond was set higher than the facts justify, we can ask the court to reduce it or to change conditions that make it hard for you to work or care for your family.')],
 'Fort Bend'),

L('rosenberg-criminal-defense-lawyer', 'Rosenberg',
  'Rosenberg criminal defense lawyers for DWI, drug, theft and family violence charges in Fort Bend County. Free consultation with a Houston trial lawyer.',
"""
Rosenberg has grown fast, and enforcement has grown with it. Between Rosenberg police, Fort Bend County deputies and state troopers on U.S. 59, there are a lot of officers on the roads, and a simple traffic stop is still the most common way a criminal case starts here.

## How Rosenberg Cases Move
Misdemeanors and felonies from Rosenberg are filed in Fort Bend County and heard at the Justice Center in neighboring Richmond. Class C tickets stay in the Rosenberg Municipal Court. If you have both a ticket and a criminal charge from the same stop, we look at them together so a plea in one court doesn't hurt you in the other.

## Charges We Handle Often
- [DWI](/dwi-dui/), including DWI with a child passenger
- [Drug possession and distribution](/drug-charges/)
- [Theft](/theft-property-crimes/) and burglary
- [Family violence](/domestic-family-violence/)
- [Driving while license invalid](/serious-traffic-offenses/) and other serious traffic offenses

## A Charge Is Not a Conviction
The police report is one side of the story, written by the people who made the arrest. We test it against the video, the lab results and the witnesses. Weak cases get dismissed more often than people think, but usually only when someone is pushing for it.
""",
[('Should I just pay the fine and plead guilty?', 'Not before you talk to a lawyer. A plea that seems small today can carry license consequences, immigration problems, or a permanent record that shows up on background checks.'),
 ('Do you charge by the hour?', 'For most criminal cases we charge a flat fee, so you know the cost up front. The consultation is free.')],
 'Fort Bend'),

L('stafford-criminal-defense-lawyer', 'Stafford',
  'Stafford criminal defense lawyers for DWI, theft and drug cases in Fort Bend and Harris County. Close to our Houston office. Free consultation.',
"""
Stafford is small, but it sits where U.S. 59 and the Beltway cross, so a lot of people pass through it every day. Many of the arrests we see out of Stafford involve people who don't live there at all. They were driving through, stopped for gas, or shopping on the way home.

## Which County Your Case Is In
Most of Stafford is in Fort Bend County, with a small part in Harris County. Fort Bend cases are heard in Richmond, and Harris County cases go to the criminal courthouse downtown. Class C offenses and traffic tickets usually stay in the Stafford Municipal Court.

If you live outside the area and can't easily make it to court, read our page for [out of county offenders](/out-of-county-offenders/). In many cases we can appear for you at routine settings.

## Cases We Defend
- [DWI](/dwi-dui/) after late night stops on the freeway
- [Theft and fraud](/theft-property-crimes/)
- [Drug charges](/drug-charges/) that come out of vehicle searches
- [Evading arrest](/serious-traffic-offenses/) and other serious traffic charges

## Searches Are Where Many Cases Turn
A lot of drug and weapons cases start with a car search. If the officer didn't have a valid reason to stop you, or searched without your consent or probable cause, the evidence may be thrown out under the Fourth Amendment. That is one of the first things we look at.
""",
[('I was just passing through Stafford. Do I have to come back for court?', 'Not always. For many misdemeanor settings, your lawyer can appear without you. Felony cases usually require you to be there for certain hearings, and we will tell you which ones.'),
 ('Should I have let the officer search my car?', 'You have the right to say no to a search. If you agreed, that can complicate things, but it does not end the case. We look closely at how consent was asked for and whether it was truly voluntary.')],
 'Fort Bend'),

L('katy-criminal-defense-lawyer', 'Katy',
  'Katy criminal defense lawyers for cases in Harris and Fort Bend County. DWI, drug, assault and juvenile charges. Free consultation with a trial lawyer.',
"""
Katy covers parts of three counties: Harris, Fort Bend and Waller. That surprises a lot of people, and it matters, because the county where you were arrested decides which prosecutors handle your case and which programs you might qualify for. A DWI on Interstate 10 near the Grand Parkway can land in a different county than one a few miles south.

## Who Made the Arrest
Katy arrests come from the Katy Police Department, the Harris County Sheriff's Office, Fort Bend County deputies, constables and state troopers, depending on where you were. Each agency writes reports and handles evidence a little differently. Knowing which one you're dealing with tells us where to look for the video and the paperwork.

## Charges We See From Katy
- [DWI](/dwi-dui/), very often on Interstate 10 and the Grand Parkway
- [Drug possession](/drug-charges/), including THC vape cartridges
- [Assault and family violence](/domestic-family-violence/)
- [Juvenile and student cases](/student-defense/) involving Katy ISD students
- [Expunctions](/expunctions-record-sealing/) for old arrests that are still showing up on background checks

## For Parents
If your son or daughter was arrested, the stakes include college admissions and scholarships, not just the case itself. We move quickly to keep the charge from following them, and we talk with parents in plain terms about what happens next.
""",
[('My Katy arrest was in Waller County. Can you help?', 'Yes. Our main practice is Harris and Fort Bend County, but we handle cases in surrounding counties too. Call us and we will tell you how that court usually handles your type of charge.'),
 ('Can a college student get a charge dismissed?', 'Often there are paths to a dismissal, such as pretrial diversion or a reduced charge that can later be cleared. The right path depends on the county and the facts, so it helps to start early.')],
 'Harris and Fort Bend'),

L('fulshear-criminal-defense-lawyer', 'Fulshear',
  'Fulshear criminal defense lawyers for DWI, drug and family violence cases heard in Fort Bend County. Free consultation with a Houston trial attorney.',
"""
Fulshear has gone from a small town to one of the fastest growing places in Texas in just a few years. More people means more traffic on FM 1093 and the Westpark Tollway, and more police on the road. For a lot of families out here, an arrest is the first time they've ever dealt with the criminal justice system.

## Where Fulshear Cases Are Heard
Fulshear is in Fort Bend County, so misdemeanors and felonies go to the Justice Center in Richmond. People arrested in Fulshear are usually booked into the Fort Bend County Jail. Fine only offenses may stay in the Fulshear Municipal Court.

## What We Help With
- [DWI](/dwi-dui/), including first time arrests
- [Family violence](/domestic-family-violence/) and the protective orders that often come with it
- [Drug charges](/drug-charges/)
- [Juvenile and student cases](/student-defense/)
- [Clearing an old arrest](/expunctions-record-sealing/) from your record

## If This Is Your First Arrest
The first few days are confusing, and that's normal. Here's what matters most: don't discuss the facts with anyone but your lawyer, write down everything you remember while it's fresh, and keep every piece of paper you were given at the jail. If it's a DWI, the 15 day deadline to protect your license started the day you were arrested.
""",
[('Will a first time DWI in Fulshear mean jail?', 'Not usually. Many first time DWI cases end without jail, especially when there are no aggravating facts. Every case is different, and we work toward the outcome that protects your record and your license.'),
 ('How fast should I hire a lawyer?', 'As soon as you can. Deadlines like the license hearing request run quickly, and early action gives us time to preserve video and other evidence.')],
 'Fort Bend'),

L('pearland-criminal-defense-lawyer', 'Pearland',
  'Pearland criminal defense lawyers for cases in Brazoria, Harris and Fort Bend County. DWI, theft, drug and assault defense. Free consultation.',
"""
Pearland spreads across three counties. Most of the city is in Brazoria County, while parts reach into Harris and Fort Bend. That means a Pearland arrest can end up at the Brazoria County courthouse in Angleton, the criminal courts in downtown Houston, or the Justice Center in Richmond. The first thing we do is confirm which one.

{{fig:loc-pearland}}

## Why the County Matters So Much
Each county has its own district attorney with its own policies on plea offers, diversion programs and which cases go to trial. A charge that might get diverted in one county could be prosecuted hard in the next. We plan around the court you're actually in, not a general idea of how Texas cases go.

## Charges We Defend
- [DWI](/dwi-dui/), often after stops on Highway 288 or Broadway
- [Theft](/theft-property-crimes/) from the retail centers along Highway 288
- [Drug possession](/drug-charges/)
- [Assault and family violence](/domestic-family-violence/)
- [Federal charges](/federal-crimes/) that grow out of local investigations

## Getting Someone Out of Jail
If a family member was just arrested in Pearland, the first goal is getting them home. Our [jail release page](/jail-release/) explains how bonds work and what to bring.
""",
[('Do you handle Brazoria County cases?', 'Yes. We handle Pearland cases whether they are filed in Brazoria, Harris or Fort Bend County.'),
 ('What if I was arrested on a warrant from another county?', 'Then you may have to deal with two places at once: where you were picked up and where the warrant came from. We coordinate both so you are not stuck in jail waiting on a transfer longer than necessary.')],
 'Brazoria, Harris and Fort Bend'),

L('bellaire-criminal-defense-lawyer', 'Bellaire',
  'Bellaire criminal defense lawyers minutes from our Galleria office. DWI, theft and assault defense in Harris County courts. Free consultation.',
"""
Bellaire is a small city completely surrounded by Houston, and it has its own police department that patrols it closely. Speeding and equipment stops along Bellaire Boulevard and Loop 610 lead to more DWI and possession arrests than you might expect for a city this size.

## Where Your Case Goes
Bellaire is in Harris County. Criminal cases are filed with the Harris County District Attorney and heard at the courthouse at 1201 Franklin Street downtown. Class C offenses and traffic tickets stay in the Bellaire Municipal Court.

Our office at 1717 St. James Place is just a few minutes away, which makes it easy to meet in person before your court date.

## Charges We Defend
- [DWI](/dwi-dui/) and [public intoxication](/alcohol-offenses/)
- [Theft](/theft-property-crimes/)
- [Assault](/violent-crimes/) and [family violence](/domestic-family-violence/)
- [White collar and fraud allegations](/white-collar-crimes/) against professionals

## Protecting Your Career
Many of our Bellaire clients are doctors, engineers, teachers and business owners. A charge can carry consequences with a licensing board or an employer that matter as much as the case itself. We keep those in mind from the first conversation and look for outcomes that protect your license and your record.
""",
[('Will a Bellaire arrest show up on a background check?', 'An arrest can show up even if the case is dismissed. Depending on how it ends, you may be able to clear it through an expunction or seal it with an order of nondisclosure.'),
 ('Do I need to tell my licensing board?', 'It depends on your profession and the stage of the case. Talk to us before reporting anything, so what you submit is accurate and does not hurt your defense.')],
 'Harris'),

L('pasadena-criminal-defense-lawyer', 'Pasadena',
  'Pasadena, Texas criminal defense lawyers for DWI, drug, assault and theft cases in Harris County. Free consultation with an experienced trial lawyer.',
"""
Pasadena is one of the largest cities in Harris County, with a big industrial workforce and busy roads like Highway 225 and Beltway 8. A lot of our Pasadena clients work shifts at the plants and the port, and an arrest puts their job at risk right away. We understand that, and we move fast.

## How Pasadena Cases Are Handled
Pasadena is in Harris County, so misdemeanors and felonies are filed with the Harris County District Attorney and heard downtown at 1201 Franklin Street. Fine only offenses stay in the Pasadena Municipal Court.

## Charges We See Most
- [DWI](/dwi-dui/), including commercial drivers whose CDL is on the line
- [Drug possession and distribution](/drug-charges/)
- [Assault](/violent-crimes/) and [family violence](/domestic-family-violence/)
- [Weapons charges](/weapon-firearm-charges/)
- [Theft](/theft-property-crimes/)

## If Your Job Requires a Clean Record
Plant jobs, port access and commercial driving often depend on background checks and security clearances. We look for resolutions that keep a conviction off your record when we can, and we explain how each option could affect your work before you decide anything.
""",
[('Can a DWI cost me my CDL?', 'It can. A DWI conviction or a license suspension after refusing or failing a test can disqualify a commercial driver, even when the arrest happened in a personal vehicle. That makes the license hearing especially important.'),
 ('Can you handle my case if I work nights?', 'Yes. We can meet by phone or video at times that work around your shifts, and we handle many court settings without you having to be there.')],
 'Harris'),

L('galleria-uptown-criminal-defense-lawyer', 'Galleria and Uptown',
  'Criminal defense lawyers in the Galleria and Uptown area of Houston. Our office is at 1717 St. James Place. DWI, theft and white collar defense.',
"""
This is our neighborhood. Our office is at 1717 St. James Place, Suite 690, a short walk from the Galleria, and many of our clients live or work within a few miles of us. If you were arrested nearby, you can usually sit down with us the same week.

{{fig:loc-uptown}}

## Common Cases in the Area
The Galleria area has some of the busiest nightlife and retail in Houston, and the cases follow that. We regularly defend people charged with:
- [DWI](/dwi-dui/) after a night out on Westheimer, San Felipe or Post Oak
- [Theft and shoplifting](/theft-property-crimes/) at the Galleria and nearby stores
- [Public intoxication](/alcohol-offenses/) and disorderly conduct
- [Assault](/violent-crimes/) after a disagreement at a bar or club
- [White collar and fraud allegations](/white-collar-crimes/) against professionals who work in the Uptown office towers, including [healthcare fraud](/healthcare-fraud/)

## Where Your Case Goes
The Galleria and Uptown are in Houston and Harris County. Criminal cases are heard downtown at 1201 Franklin Street, and people arrested by Houston police are usually taken to the joint processing center downtown.

## Meet the Attorneys
[Augustin T. Pink](/attorneys/augustin-t-pink/) has tried cases in Texas and federal courts since 1992. [Ishmael G. A. Pink](/attorneys/ishmael-pink/) focuses on criminal and white collar defense. Together they bring three generations of Pink family courtroom experience to cases right here in Houston.
""",
[('Can I meet with a lawyer in person?', 'Yes. Our office is in the Galleria area, and we can also meet by phone or video if that is easier.'),
 ('I was arrested for DWI after leaving a restaurant. What should I do first?', 'Write down what you ate and drank and when, keep any receipts, and call us. You have only 15 days from the arrest to request a hearing to protect your driver license.')],
 'Harris'),
]
PAGES += gallery.PAGES
