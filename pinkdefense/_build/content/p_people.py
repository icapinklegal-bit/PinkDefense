from mk import P
import data_common as C

SITE = None  # person schema urls filled relative

def bio_html(a_index, body_html, tagline=''):
    name, role, page, local, remote, ini, blurb = C.ATTYS[a_index]
    tg = f'<p class="tagline">{tagline}</p>' if tagline else ''
    return (f'<div class="bio-head" style="margin-top:24px">{C.photo(local, remote, ini, eager=True)}'
            f'<div><h2 style="margin-top:0;border:0">{name}</h2><div class="atty" style="text-align:left"><span class="role">{role}</span></div>{tg}'
            f'<p class="bio-cta"><a class="btn btn-grad" href="tel:+18329790882">Call (832) 979-0882</a> <a class="btn btn-text" href="sms:+18329790882?&amp;body=Hi%2C%20I%20would%20like%20to%20speak%20with%20an%20attorney%20about%20a%20case.">Text an Attorney</a></p></div></div>')

ISHMAEL = """
Ishmael Gabriel Ali Pink is the Managing Partner of PinkDefense and the third generation of Pink trial lawyers in Houston. He is the son of [Augustin T. Pink](/attorneys/augustin-t-pink/), the firm's Lead Criminal Defense & Trial Strategist, and the grandson of Walter J. Pink, who founded the family practice in 1972. He is a two-time graduate of the University of Texas, where he earned both his undergraduate degree and his Juris Doctor. He grew up around Houston courtrooms and practices the way his grandfather taught the family: prepare hard and be ready to try the case.

## A Father and Son Defense Team
Augustin Pink brings 34 years of command in Texas and federal courtrooms. Ishmael brings the newest generation's speed, technology, and business fluency. They work cases side by side, so clients get both: the instincts of a veteran who has earned the respect of judges, prosecutors, and peers, and the drive of a younger trial lawyer who treats every file as if it is headed to a jury.

Like his father, Ishmael refuses to practice in a narrow lane. Most defense attorneys see only the criminal case. Ishmael's work spans criminal defense, white-collar investigations, complex commercial litigation, and personal injury, which gives him a wider view of how a charge threatens a client's career, business, and finances.

His approach mirrors his father's: aggressive, calculated, and built around the same three objectives:

- **Case Dismissals:** Attacking probable cause, illegal searches and seizures, and weak evidence before charges gain momentum.
- **Jury Acquittals:** Walking into trial prepared to cross-examine, expose inconsistencies, and fight for a "Not Guilty" verdict.
- **Sentence Reductions & Second Chances:** Negotiating hard for reduced penalties and alternatives that keep clients out of prison.

## Complex Litigation & Trial Advocacy
Mr. Pink's practice is built on high-stakes courtroom and commercial experience. He has gone head to head with large defense firms such as Jackson Walker and with major rideshare corporations, while advising startups and privately held companies on SaaS agreements, B2B disputes, and securities matters.

The work ranges from commercial fights to serious criminal and white-collar charges to injury claims against insurance companies. The method stays the same. He learns the file better than the other side and prepares it for trial from day one, because that is what gets results at the negotiating table.

## Direct, Strategic Counsel
When your freedom, your business, or your income is on the line, you deserve to know where you stand. Ishmael tells clients what the evidence shows, what the realistic outcomes are, and what he plans to do about it. Then he does it.

## Practice Focus
- Business litigation and transactional counsel at [PinkBusinessGroup.com](https://www.pinkbusinessgroup.com/)
- [White-collar and fraud defense](/white-collar-crimes/), including [healthcare fraud](/healthcare-fraud/)
- [Criminal defense](/practice-areas/), including [DWI](/dwi-dui/)
- Personal injury at [PinkInjuryGroup.com](https://www.pinkinjurygroup.com/)

## Education
- The University of Texas, undergraduate degree
- The University of Texas, Juris Doctor

## Outside the Courtroom
Hobbies are boxing, composing music, reading nonfiction, and traveling.

When your freedom is on the line, you get two generations of Pink trial lawyers in your corner. Contact Ishmael today at (832) 979-0882 or Ishmael@PinkEsquire.com to schedule a consultation.
"""

AUGUSTIN = """
## Over Three Decades of Command in Texas & Federal Courtrooms
Licensed in 1992, Augustin Tyrone Pink brings 34 years of courtroom experience to every case he touches and advises on. As Partner and Lead Criminal Defense Strategist at Walter J. Pink & Associates, P.C., Mr. Pink carries forward the 50+ year legacy established in 1972 by his father, firm founder Walter J. Pink, while practicing alongside his brother, Clement B. Pink, and his son, [Ishmael G.A. Pink](/attorneys/ishmael-pink/).

Over three decades in the toughest courtrooms, Mr. Pink has built a reputation for commanding respect from judges, prosecutors, and peers alike. Mr. Pink has fought serious state felonies, high-exposure federal indictments, and complex civil and personal injury litigation.

Most defense attorneys operate within a narrow local scope; however, Mr. Pink's legal acumen was forged in Texas courtrooms, Federal courtrooms across America, and abroad. Having navigated legal systems across Africa and South America, he brings a rare international perspective to complex litigation and high-stakes federal defense.

Admitted to practice in the U.S. District Courts for both the Southern and Eastern Districts of Texas, Augustin Pink's approach is aggressive, calculated, and built around three primary objectives:

- **Case Dismissals:** Dismantling the prosecution's case early by challenging probable cause, illegal searches and seizures, and weak evidence before charges gain momentum.
- **Jury Acquittals:** Stepping into high-pressure trials prepared to cross-examine, expose inconsistencies, and secure "Not Guilty" verdicts.
- **Sentence Reductions & Second Chances:** Leveraging decades of courtroom credibility to negotiate decisive reductions in penalties and keep clients out of prison, even in severe felony and repeat-offense matters.

## Practice Focus
- [Criminal defense](/practice-areas/) in state and federal court
- [Federal crimes](/federal-crimes/) and [white-collar defense](/white-collar-crimes/)
- [Violent crimes](/violent-crimes/) and [family violence](/domestic-family-violence/)
- [DWI and intoxication offenses](/dwi-dui/)

Augustin T. Pink works from 1717 St. James Place, Suite 690, Houston, TX 77056. Contact the office today at (832) 979-0882 or Ishmael@PinkEsquire.com to schedule a consultation with Mr. Pink.
"""

OKORO = """
Ikenna Okoro has an Of Counsel relationship with PinkLaw Enterprises. We are honored to have this relationship with Mr. Okoro, as he is an attorney of profound intelligence and integrity. Mr. Okoro is the founder of Okoro Law PLLC in Austin, Texas, a practice focused on Texas legislative law and policy, and has spent his career in and around the Texas Capitol as an attorney, government relations professional, and lobbyist. Mr. Okoro is also well-versed and highly astute in personal injury law.

## Background
- Served for more than three years as an Assistant Parliamentarian for the Texas House of Representatives.
- Previously practiced in the Austin office of Balch & Bingham as part of its Public Policy & Government Relations practice.
- Regulatory practice focused on electricity and natural gas issues, and a government relations practice representing corporate, non-profit, and trade association clients.

## How He Helps Clients
Mr. Okoro helps clients understand how Texas legislation affects them, monitor bills through the legislative process, advocate for policy changes, and communicate with Texas leadership. For PinkDefense clients, that perspective is valuable when a business or regulatory problem has a legislative or agency dimension.

## Education
- The University of Texas School of Law, J.D. (2019)
- University of Miami, B.S. (2013)

## Recognition and Memberships
- Best Lawyers: Ones to Watch in America, Energy Law and Government Relations Practice (since 2024)
- Thurgood Marshall Legal Society Alumni of the Year Award, University of Texas School of Law (2022)
- Austin Under 40 finalist (2025)
- Member, Austin Bar Association and Austin Black Lawyers Association

Please visit [OkoroLaw.com](https://www.okorolaw.com/) to learn more about Attorney Okoro and his specific practice.
"""

FEMI = """
Femi Aborisade has an Of Counsel relationship with PinkLaw Enterprises. It is our privilege to have this relationship with Mr. Aborisade; he is an attorney of high legal acumen and strong, sturdy character, as his firm, Mesquite Law Group, embodies. Mesquite Law Group is located in Houston, Texas, with a practice focused on Personal Injury and criminal defense. Mr. Aborisade is also well-versed in the areas of transactional law, real estate law, and general corporate law.

## Background
Mr. Aborisade's experience includes representing developers, utilities, and project financiers in renewable energy development projects and transactions, with a particular focus on real estate and project finance. That background in complex, document-heavy transactions gives him a practical edge in evaluating commercial and injury claims.

During law school, he interned for the Honorable Vanessa D. Gilmore of the United States District Court for the Southern District of Texas.

## Community
Mr. Aborisade is active in organizations serving Houston's legal and business community, including the Houston Young Lawyers Association and the Houston Young Lawyers Foundation.

Please visit [MesquiteLawGroup.com](https://www.mesquitelawgroup.com/) to learn more about Attorney Aborisade and his specific practice.
"""

def person(name, page, job, extra=None):
    d = {'name': name, 'jobTitle': job, 'url': page, 'address': {'@type': 'PostalAddress', 'addressLocality': 'Houston', 'addressRegion': 'TX'}}
    if extra: d.update(extra)
    return d

PAGES = [
P('attorneys/ishmael-pink', 'Ishmael G. A. Pink', 'Ishmael Pink: Houston business, white-collar defense and personal injury attorney carrying forward the Walter J. Pink legacy. Call (832) 979-0882.',
  ISHMAEL, kind='info', cat='attorneys', h1='Ishmael Pink: Houston Business, White-Collar Defense & Personal Injury Attorney', schema_type='ProfilePage',
  pre_html=lambda: bio_html(0, ''),
  person=person('Ishmael Gabriel Ali Pink', '/attorneys/ishmael-pink/', 'Managing Partner', {'image': 'https://www.pinkdefensegroup.com/assets/img/team/ishmael-pink.jpg', 'sameAs': C.SAME_AS['ishmael'], 'alternateName': ['Ishmael G. A. Pink', 'Ishmael Pink', 'Gabriel Pink'],
      'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'The University of Texas at Austin'}, {'@type': 'CollegeOrUniversity', 'name': 'The University of Texas School of Law'}],
      'telephone': '+18329790882', 'email': 'Ishmael@PinkEsquire.com',
      'knowsAbout': ['Business litigation', 'SaaS agreements', 'Securities', 'White-collar defense', 'Criminal defense', 'Personal injury'],
      'relatedTo': [{'@type': 'Person', 'name': 'Walter Jerome Pink'}, {'@type': 'Person', 'name': 'Augustin T. Pink'}, {'@type': 'Person', 'name': 'Clement B. Pink'}]})),
P('attorneys/augustin-t-pink', 'Augustin T. Pink', 'Augustin T. Pink: Partner and Lead Criminal Defense & Trial Strategist. Licensed in 1992 with 34 years in Texas and federal courtrooms. Call (832) 979-0882.',
  AUGUSTIN, kind='info', cat='attorneys', h1='Augustin T. Pink: Lead Criminal Defense & Trial Strategist', schema_type='ProfilePage',
  pre_html=lambda: bio_html(1, ''),
  person=person('Augustin T. Pink', '/attorneys/augustin-t-pink/', 'Partner', {'alternateName': ['Augustin Tyrone Pink', 'Augustin Pink'], 'image': 'https://www.pinkdefensegroup.com/assets/img/team/augustin-t-pink.jpg', 'sameAs': C.SAME_AS['augustin'],
      'knowsAbout': ['Criminal defense', 'Federal criminal defense', 'Trial strategy', 'Violent crimes', 'DWI', 'Civil litigation', 'Personal injury'],
      'relatedTo': [{'@type': 'Person', 'name': 'Walter Jerome Pink'}, {'@type': 'Person', 'name': 'Ishmael Gabriel Ali Pink'}, {'@type': 'Person', 'name': 'Clement B. Pink'}]})),
P('attorneys/ikenna-okoro', 'Ikenna Okoro', 'Ikenna Okoro, Of Counsel with PinkLaw Enterprises: founder of Okoro Law PLLC in Austin, Texas legislative law and policy attorney, and personal injury counsel.',
  OKORO, kind='info', cat='attorneys', h1='Ikenna Okoro: Of Counsel', schema_type='ProfilePage',
  pre_html=lambda: bio_html(3, ''),
  person=person('Ikenna Okoro', '/attorneys/ikenna-okoro/', 'Of Counsel', {'image': 'https://www.pinkdefensegroup.com/assets/img/team/ikenna-okoro.jpg', 'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'The University of Texas School of Law'}, {'@type': 'CollegeOrUniversity', 'name': 'University of Miami'}],
      'sameAs': ['https://www.okorolaw.com/'], 'knowsAbout': ['Texas legislative law', 'Government relations', 'Energy regulation', 'Personal injury']})),
P('attorneys/femi-aborisade', 'Femi Aborisade', 'Femi Aborisade, Of Counsel with PinkLaw Enterprises: Mesquite Law Group attorney in Houston handling personal injury and criminal defense.',
  FEMI, kind='info', cat='attorneys', h1='Femi Aborisade: Of Counsel', schema_type='ProfilePage',
  pre_html=lambda: bio_html(4, '', 'When you need the smoke, start with Mesquite.'),
  person=person('Femi Aborisade', '/attorneys/femi-aborisade/', 'Of Counsel', {'image': 'https://www.pinkdefensegroup.com/assets/img/team/femi-aborisade.jpg', 'sameAs': ['https://www.mesquitelawgroup.com/'],
      'knowsAbout': ['Personal injury', 'Criminal defense', 'Transactional law', 'Real estate', 'General corporate law']})),
]
