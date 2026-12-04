from mk import P
import data_common as C

SITE = None  # person schema urls filled relative

def bio_html(page, body_html='', tagline='', cta=True):
    name, role, page, local, remote, ini, blurb = C.atty(page)
    tg = f'<p class="tagline">{tagline}</p>' if tagline else ''
    btns = ('<p class="bio-cta"><a class="btn btn-grad" href="tel:+18329790882">Call (832) 979-0882</a> <a class="btn btn-text" href="sms:+18329790882?&amp;body=Hi%2C%20I%20would%20like%20to%20speak%20with%20an%20attorney%20about%20a%20case.">Text an Attorney</a></p>') if cta else ''
    return (f'<div class="bio-head" style="margin-top:24px">{C.photo(local, remote, ini, eager=True)}'
            f'<div><h2 style="margin-top:0;border:0">{name}</h2><div class="atty" style="text-align:left"><span class="role">{role.replace(' [', ' <span class="role-note">[') + ('</span>' if ' [' in role else '')}</span></div>{tg}{btns}</div></div>')

ISHMAEL = """
Ishmael Gabriel Ali Pink is an attorney with PinkDefense and the third generation of Pink trial lawyers in Houston. He is the son of [Augustin T. Pink](/attorneys/augustin-t-pink/), the firm's Managing Attorney, and the grandson of [Walter J. Pink](/attorneys/walter-j-pink/), who founded the family practice in 1972. He is a two-time graduate of the University of Texas, where he earned both his undergraduate degree and his Juris Doctor. He grew up around Houston courtrooms and practices the way his grandfather taught the family: prepare hard and be ready to try the case.

## A Father and Son Defense Team
Augustin Pink brings 34 years of command in Texas and federal courtrooms. Ishmael brings the newest generation's speed, technology, and business fluency. They work cases side by side, so clients get both: the instincts of a veteran who has earned the respect of judges, prosecutors, and peers, and the drive of a younger trial lawyer who treats every file as if it is headed to a jury.

Ishmael also learned the business side of law from his uncle, [Clement B. Pink](/attorneys/clement-b-pink/). Clement has been a mentor since Ishmael's first days in the office, and the two work as a nephew and uncle team. Years at his side taught Ishmael how deals come together, how leverage is built, and how to stay steady at the table when a negotiation carries real stakes.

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
Licensed in 1992, Augustin Tyrone Pink brings 34 years of courtroom experience to every case he touches and advises on. As Managing Attorney and Lead Criminal Defense & Trial Strategist at Walter J. Pink & Associates, P.C., Mr. Pink carries forward the 50+ year legacy established in 1972 by his father, firm founder [Walter J. Pink](/attorneys/walter-j-pink/), while practicing alongside his brother, [Clement B. Pink](/attorneys/clement-b-pink/), and his son, [Ishmael G.A. Pink](/attorneys/ishmael-pink/).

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
Ikenna Okoro has an Of Counsel relationship with Pink Law Enterprise. We are honored to have this relationship with Mr. Okoro, as he is an attorney of profound intelligence and integrity. Mr. Okoro is the founder of Okoro Law PLLC in Austin, Texas, a practice focused on Texas legislative law and policy, and has spent his career in and around the Texas Capitol as an attorney, government relations professional, and lobbyist. Mr. Okoro is also well-versed and highly astute in personal injury law.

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
Femi Aborisade has an Of Counsel relationship with Pink Law Enterprise. It is our privilege to have this relationship with Mr. Aborisade; he is an attorney of high legal acumen and strong, sturdy character, as his firm, Mesquite Law Group, embodies. Mesquite Law Group is located in Houston, Texas, with a practice focused on Personal Injury and criminal defense. Mr. Aborisade is also well-versed in the areas of transactional law, real estate law, and general corporate law.

## Background
Mr. Aborisade's experience includes representing developers, utilities, and project financiers in renewable energy development projects and transactions, with a particular focus on real estate and project finance. That background in complex, document-heavy transactions gives him a practical edge in evaluating commercial and injury claims.

During law school, he interned for the Honorable Vanessa D. Gilmore of the United States District Court for the Southern District of Texas.

## Community
Mr. Aborisade is active in organizations serving Houston's legal and business community, including the Houston Young Lawyers Association and the Houston Young Lawyers Foundation.

Please visit [MesquiteLawGroup.com](https://www.mesquitelawgroup.com/) to learn more about Attorney Aborisade and his specific practice.
"""

WALTER = """
Walter Jerome Pink founded Walter J. Pink & Associates in Houston in 1972 and spent more than three decades defending people the system was quick to forget. He was a prizefighter, a history professor, a minister, a civil rights activist, and above all a trial lawyer. The practice he built is still run by his family: his sons, [Augustin T. Pink](/attorneys/augustin-t-pink/) and [Clement B. Pink](/attorneys/clement-b-pink/), and his grandson, [Ishmael G. A. Pink](/attorneys/ishmael-pink/).

Some in Houston's Black community called him "Moses." Opponents who watched him win cases that looked unwinnable called him "Houdini." His students called him "Doc."

## Roots in Houston's Third Ward
{{fig:wjp-portrait}}
Walter Pink was a native Houstonian, born to Clement B. Pink, an auto mechanic who went on to teach the trade at Texas Southern University, and Melbony Bateman Pink. He grew up with his brothers, Carl Leon Pink and Captain Clifton Pink, and his sister, Claudette Pink Goodwin, in the Cuney Homes public housing project in the Third Ward.

He learned early to fight. As a young man he boxed under the name "Kid Tabasco," and he later said he came from a place where you had to fight to survive. He kept the size and the toughness, and he added a speaking style polished in the pulpit. Together they gave him a commanding presence in any courtroom.

The Pink family's stand against racism went back long before him. Family members Thomas L. Pink and Robert Pink are part of the record of the federal fight against Fort Bend County's whites-only Jaybird Primary and of the history of the NAACP in Texas. Walter carried that fight into his own generation.

## Scholar and Teacher
After graduating from Jack Yates High School, he started college while recovering from a broken hand he suffered in a fight, and his attitude toward school changed overnight. He earned bachelor's and master's degrees in history and government at Texas Southern University, completed more than sixty hours of graduate study in education and secondary administration, and won a full scholarship to The Johns Hopkins University in Baltimore, where he earned an Advanced Study Certificate in Black and Southern History.

At Johns Hopkins, his wife, Betty, was turned away from the campus beauty shop because she was Black. When the incident became a campus controversy, a university official told him he could still become the school's first Black Ph.D. if he finished his thesis and let the matter go. He refused, came home to Houston, and chose a different path.

He taught history and government for about fifteen years, including at Southern University in Baton Rouge, where he was named the outstanding college professor in history for 1968 to 1969. In 1969, after state police beat and tear-gassed students on that campus, he told an angry class that violence was a battle they could not win and that the courtroom was where minorities had been gaining ground. A student asked whether he could live by his own advice. He answered that he would resign and start law school in September. He did.

## From the Movement to the Courtroom
{{fig:wjp-king}}
His fight against injustice began in the 1960s, when he took part in Dr. Martin Luther King Jr.'s nonviolent demonstrations and sit-ins. He never left that work behind. Throughout his career he was a keynote speaker at Black history events in several states, including a Martin Luther King Jr. birthday observance in Houma, Louisiana, where the program closed with the installation of officers for the Terrebonne Parish chapter of the NAACP.

He graduated from law school in May 1972, cum laude and second in his class. He made the Dean's List every semester and earned American Jurisprudence awards in criminal law, constitutional law, evidence, legal research and writing, agency and partnership, and property. He was licensed to practice in Texas that same year and opened the firm that became Walter J. Pink & Associates. For years he also kept teaching, as a professor of history and government and later of law, until his defense practice grew too demanding.

{{fig:wjp-who}}

## A Trial Lawyer for the People
{{fig:wjp-forceful}}
Over more than three decades, Walter Pink handled more than 20,000 criminal cases and tried more than 600 of them, most before juries. His trials ran from capital murder to traffic offenses, with most of his work devoted to major felonies, and he also handled personal injury and wrongful death cases. He tried cases in Texas, Louisiana, New Mexico, Alabama, Georgia, Florida, Mississippi, New York, Nebraska, Nevada, and Maryland, and he took cases to verdict in federal court. He never tried fewer than fifteen cases in a year.

His courtroom method was deliberate. He read every document the State produced during trial, unhurried by waiting judges, jurors, lawyers, or spectators, and he kept control of the room even when the government brought its full resources against his client. He became known for obtaining acquittals in cases that looked open and shut, and he kept stacks of computer printouts of his cases to prove his record.

In 1979 alone he won 20 not-guilty verdicts in criminal cases. That same year, working alongside attorneys Asberry Butler and Josh Curnell, he selected the jury, cross-examined the insurance company's witnesses, and argued a workers' compensation case for a Houston man whose back injuries had ended his career. The client said he wanted to shout when Pink argued to the jury for twenty minutes without slowing down.

{{fig:wjp-teamwork}}

{{fig:wjp-1981}}
Between January 10 and June 4, 1981, he tried 23 jury trials. Seven ended in not-guilty verdicts on charges including robbery, burglary, DWI, assault, auto theft, and weapons offenses. Another ended in a mistrial, and an attempted-murder charge ended in an instructed verdict. Even when juries convicted, the results were often far below what the State had offered before trial: a murder case where the State offered 20 years ended in 5 years for voluntary manslaughter, a case with a 30-year offer ended in 10 years' probation, and a robbery case with a 20-year offer ended in 10 years' probation.

## Defending the Poor Across Texas
Walter Pink made a special cause of defending Black clients, the poor, and anyone the world seemed to neglect. He traveled to the Rio Grande Valley again and again to defend poor people accused of crimes, and he did free work in criminal cases across Texas and in other states. A large share of his criminal cases were handled pro bono. He tried major felonies lasting more than four days for as little as $250, and he once tried a capital murder case for less than $5,000.

{{fig:wjp-perez}}

## No Compromise
He held one rule above all others. In his words: "I will not compromise the rights of any client for the State, the Court, politics, nor public pressure of any kind." He withdrew from cases where a client insisted on his innocence but wanted to plead guilty out of fear or because of time already spent in jail.

That stance cost him. He was jailed for contempt of court several times, and he said each time he was standing up for a client's rights. In [Ex parte Pink](https://law.justia.com/cases/texas/court-of-criminal-appeals/1988/69759-4.html), the Texas Court of Criminal Appeals, sitting en banc, set aside one such contempt judgment from a Harris County trial, holding that his conduct did not obstruct the administration of justice.

## In His Own Words
In his 1981 essay on the criminal justice system, written under the name Walter J. "Houdini" Pink, he argued that the system punished poverty, that all-white juries were no accident, and that respect for the law is the most important element in preventing crime. He closed with a prayer he lived by: "Lord, please keep me dissatisfied so that I may continue to fight to make this world a better place if I can."

{{fig:wjp-essay}}

## Faith
He believed his life had been divinely orchestrated. Called to the ministry after being well "seasoned" by the world, he was ordained at Christian Crusade Church M.B. in Houston under Dr. John A. Peck, and his later religious study was in Al-Islam and the Holy Qur'an. He said his first and foremost love was teaching, and that as a trial lawyer he had been equally successful.

## Legacy
Walter J. Pink died in 2005. His work earned formal recognition from the Texas Senate, and the firm he founded in 1972 became a multi-generational Houston institution. His son Augustin was licensed in 1992 and leads the firm's criminal defense as Managing Attorney. His son Clement was admitted in 1998 and serves as Special Counsel. His grandson Ishmael, the third generation of Pink trial lawyers, practices with [PinkDefense](/about/).

The family still practices the way he taught it: prepare harder than the other side, protect the client's rights without compromise, and be ready to try the case.

{{fig:wjp-photos}}

## Education and Honors
- Jack Yates High School, Houston
- Texas Southern University, B.A. and M.A., History and Government
- More than sixty graduate hours in Education and Secondary Administration
- The Johns Hopkins University, Advanced Study Certificate in Black and Southern History
- Juris Doctor, cum laude, May 1972, second in class; Dean's List every semester
- American Jurisprudence awards in criminal law, constitutional law, evidence, legal research and writing, agency and partnership, and property
- Outstanding College Professor in History, Southern University, 1968 to 1969
- Licensed to practice law in Texas, 1972
"""

CLEMENT = """
Clement B. Pink is Special Counsel at Walter J. Pink & Associates and a son of firm founder Walter J. Pink. A lead strategist for the firm, he focuses on civil litigation and personal injury, with an emphasis on complex corporate litigation, and he also practices sports and entertainment law.

Mr. Pink has secured more than $25 million in settlements for his clients and has taken on major corporations, including British Petroleum (BP) and Calpine. A former Division I college basketball player, he brings a competitor's preparation and discipline to every case.

## Education and Admission
- Texas Southern University, B.A. (1990)
- Thurgood Marshall School of Law at Texas Southern University, J.D. (1998)
- Admitted to the State Bar of Texas, 1998
"""

def person(name, page, job, extra=None):
    d = {'name': name, 'jobTitle': job, 'url': page, 'address': {'@type': 'PostalAddress', 'addressLocality': 'Houston', 'addressRegion': 'TX'}}
    if extra: d.update(extra)
    return d

PAGES = [
P('attorneys/walter-j-pink', 'Walter J. Pink', 'Walter J. Pink (d. 2005) founded Walter J. Pink & Associates in Houston in 1972: civil rights advocate, professor, and trial lawyer with 600+ trials.',
  WALTER, kind='info', cat='attorneys', h1='Walter J. Pink: Founder of the Pink Family of Law Firms', schema_type='ProfilePage',
  title_tag='Walter J. Pink, Founder (1972) | PinkDefense',
  pre_html=lambda: bio_html('/attorneys/walter-j-pink/', '', 'Founder of Walter J. Pink &amp; Associates. Civil rights advocate, educator, and trial lawyer.', cta=False),
  person=person('Walter Jerome Pink', '/attorneys/walter-j-pink/', 'Founder', {
      'alternateName': ['Walter J. Pink', 'Walter Pink', 'W. J. Pink', 'Walter J. "Houdini" Pink', 'Dr. Walter J. Pink'],
      'honorificSuffix': 'J.D.', 'deathDate': '2005', 'birthPlace': {'@type': 'Place', 'name': 'Houston, Texas'},
      'image': 'https://www.pinkdefensegroup.com/assets/img/walter-j-pink/portrait.jpg', 'sameAs': C.SAME_AS['walter'], **C.cred('walter'),
      'description': 'Houston civil rights advocate, history professor, minister, and criminal defense trial lawyer who founded Walter J. Pink & Associates in 1972.',
      'alumniOf': [{'@type': 'HighSchool', 'name': 'Jack Yates High School'}, {'@type': 'CollegeOrUniversity', 'name': 'Texas Southern University'}, {'@type': 'CollegeOrUniversity', 'name': 'The Johns Hopkins University'}],
      'award': ['Juris Doctor, cum laude (1972)', 'American Jurisprudence awards', 'Outstanding College Professor in History, Southern University (1968-69)', 'Recognition by the Texas Senate'],
      'hasOccupation': [{'@type': 'Occupation', 'name': 'Criminal defense attorney'}, {'@type': 'Occupation', 'name': 'Professor of history and government'}, {'@type': 'Occupation', 'name': 'Minister'}],
      'knowsAbout': ['Criminal defense', 'Jury trials', 'Civil rights', 'Capital murder defense', 'Personal injury', 'Wrongful death', 'Black and Southern history'],
      'parent': [{'@type': 'Person', 'name': 'Clement B. Pink (Sr.)'}, {'@type': 'Person', 'name': 'Melbony Bateman Pink'}],
      'children': [{'@id': 'https://www.pinkdefensegroup.com/attorneys/augustin-t-pink/#person'}, {'@id': 'https://www.pinkdefensegroup.com/attorneys/clement-b-pink/#person'}],
      'relatedTo': [{'@id': 'https://www.pinkdefensegroup.com/attorneys/ishmael-pink/#person'}],
      'subjectOf': [{'@type': 'NewsArticle', 'headline': 'Teamwork Leads Way to Victory', 'datePublished': '1979-09-15', 'publisher': {'@type': 'Organization', 'name': 'Houston Forward Times'}, 'url': 'https://www.pinkdefensegroup.com/assets/docs/walter-j-pink/teamwork-leads-way-to-victory-1979.pdf'},
                    {'@type': 'NewsArticle', 'headline': 'Pink: uncommon forceful lawyer', 'author': {'@type': 'Person', 'name': 'Allen Essex'}, 'url': 'https://www.pinkdefensegroup.com/assets/docs/walter-j-pink/uncommon-forceful-lawyer.pdf'},
                    {'@type': 'NewsArticle', 'headline': 'Houston attorney to speak at King rally', 'url': 'https://www.pinkdefensegroup.com/assets/docs/walter-j-pink/king-rally-speaker.pdf'},
                    {'@type': 'NewsArticle', 'headline': 'Perez jury continues deliberations', 'url': 'https://www.pinkdefensegroup.com/assets/docs/walter-j-pink/perez-jury-deliberations.pdf'},
                    {'@type': 'CreativeWork', 'name': 'Ex parte Pink, 746 S.W.2d 758 (Tex. Crim. App. 1988)', 'url': 'https://law.justia.com/cases/texas/court-of-criminal-appeals/1988/69759-4.html'}]})),
P('attorneys/clement-b-pink', 'Clement B. Pink', 'Clement B. Pink, Special Counsel at Walter J. Pink & Associates: civil litigation, personal injury and complex corporate litigation. Admitted 1998.',
  CLEMENT, kind='info', cat='attorneys', h1='Clement B. Pink: Special Counsel', schema_type='ProfilePage', no_related=True, no_callout=True,
  pre_html=lambda: bio_html('/attorneys/clement-b-pink/', cta=False),
  person=person('Clement Bernard Pink', '/attorneys/clement-b-pink/', 'Special Counsel', {'alternateName': ['Clement B. Pink', 'Clement Pink'], 'sameAs': C.SAME_AS['clement'], **C.cred('clement'),
      'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'Texas Southern University'}, {'@type': 'CollegeOrUniversity', 'name': 'Thurgood Marshall School of Law'}],
      'knowsAbout': ['Civil litigation', 'Personal injury', 'Complex corporate litigation', 'Sports and entertainment law'],
      'parent': {'@id': 'https://www.pinkdefensegroup.com/attorneys/walter-j-pink/#person'}})),
P('attorneys/ishmael-pink', 'Ishmael G. A. Pink', 'Ishmael Pink: Houston business, white-collar defense and personal injury attorney carrying forward the Walter J. Pink legacy. Call (832) 979-0882.',
  ISHMAEL, kind='info', cat='attorneys', h1='Ishmael Pink: Houston Business, White-Collar Defense & Personal Injury Attorney', schema_type='ProfilePage',
  pre_html=lambda: bio_html('/attorneys/ishmael-pink/'),
  person=person('Ishmael Gabriel Ali Pink', '/attorneys/ishmael-pink/', 'Principal', {'image': 'https://www.pinkdefensegroup.com/assets/img/team/ishmael-pink.jpg', 'sameAs': C.SAME_AS['ishmael'], **C.cred('ishmael'), 'alternateName': ['Ishmael G. A. Pink', 'Ishmael Pink', 'Gabriel Pink'],
      'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'The University of Texas at Austin'}, {'@type': 'CollegeOrUniversity', 'name': 'The University of Texas School of Law'}],
      'telephone': '+18329790882', 'email': 'Ishmael@PinkEsquire.com',
      'knowsAbout': ['Business litigation', 'SaaS agreements', 'Securities', 'White-collar defense', 'Criminal defense', 'Personal injury'],
      'subjectOf': C.PRESS_ISHMAEL,
      'relatedTo': [{'@id': 'https://www.pinkdefensegroup.com/attorneys/walter-j-pink/#person'}, {'@id': 'https://www.pinkdefensegroup.com/attorneys/augustin-t-pink/#person'}, {'@id': 'https://www.pinkdefensegroup.com/attorneys/clement-b-pink/#person'}]})),
P('attorneys/augustin-t-pink', 'Augustin T. Pink', 'Augustin T. Pink: Managing Attorney and Lead Criminal Defense & Trial Strategist. Licensed in 1992 with 34 years in Texas and federal courtrooms. Call (832) 979-0882.',
  AUGUSTIN, kind='info', cat='attorneys', h1='Augustin T. Pink: Lead Criminal Defense & Trial Strategist', schema_type='ProfilePage',
  pre_html=lambda: bio_html('/attorneys/augustin-t-pink/'),
  person=person('Augustin T. Pink', '/attorneys/augustin-t-pink/', 'Managing Attorney', {'alternateName': ['Augustin Tyrone Pink', 'Augustin Pink'], 'image': 'https://www.pinkdefensegroup.com/assets/img/team/augustin-t-pink.jpg', 'sameAs': C.SAME_AS['augustin'], **C.cred('augustin'),
      'knowsAbout': ['Criminal defense', 'Federal criminal defense', 'Trial strategy', 'Violent crimes', 'DWI', 'Civil litigation', 'Personal injury'],
      'parent': {'@id': 'https://www.pinkdefensegroup.com/attorneys/walter-j-pink/#person'}, 'relatedTo': [{'@id': 'https://www.pinkdefensegroup.com/attorneys/walter-j-pink/#person'}, {'@id': 'https://www.pinkdefensegroup.com/attorneys/ishmael-pink/#person'}, {'@id': 'https://www.pinkdefensegroup.com/attorneys/clement-b-pink/#person'}]})),
P('attorneys/ikenna-okoro', 'Ikenna Okoro', 'Ikenna Okoro, Of Counsel with Pink Law Enterprise: founder of Okoro Law PLLC in Austin, Texas legislative law and policy attorney, and personal injury counsel.',
  OKORO, kind='info', cat='attorneys', h1='Ikenna Okoro: Of Counsel', schema_type='ProfilePage',
  pre_html=lambda: bio_html('/attorneys/ikenna-okoro/'),
  person=person('Ikenna Okoro', '/attorneys/ikenna-okoro/', 'Of Counsel', {'image': 'https://www.pinkdefensegroup.com/assets/img/team/ikenna-okoro.jpg', 'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'The University of Texas School of Law'}, {'@type': 'CollegeOrUniversity', 'name': 'University of Miami'}],
      'sameAs': ['https://www.okorolaw.com/'], 'knowsAbout': ['Texas legislative law', 'Government relations', 'Energy regulation', 'Personal injury']})),
P('attorneys/femi-aborisade', 'Femi Aborisade', 'Femi Aborisade, Of Counsel with Pink Law Enterprise: Mesquite Law Group attorney in Houston handling personal injury and criminal defense.',
  FEMI, kind='info', cat='attorneys', h1='Femi Aborisade: Of Counsel', schema_type='ProfilePage',
  pre_html=lambda: bio_html('/attorneys/femi-aborisade/', '', 'When you need the smoke, start with Mesquite.'),
  person=person('Femi Aborisade', '/attorneys/femi-aborisade/', 'Of Counsel', {'image': 'https://www.pinkdefensegroup.com/assets/img/team/femi-aborisade.jpg', 'sameAs': ['https://www.mesquitelawgroup.com/'],
      'knowsAbout': ['Personal injury', 'Criminal defense', 'Transactional law', 'Real estate', 'General corporate law']})),
]
