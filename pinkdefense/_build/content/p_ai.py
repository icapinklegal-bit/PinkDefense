"""AI policy page (/ai-and-your-case/) and article (/resources/ai-and-the-law/).
Shared across PinkDefense, PinkInjury and PinkBusiness. Only SITE changes between copies.
Every case fact and quote below was checked against the linked sources on 2026-12-01.
House style: no em dashes or double hyphens anywhere."""
from mk import P

SITE = 'defense'

PHONE = '(832) 979-0882'
EMAIL = 'Ishmael@PinkEsquire.com'
ARTICLE = '/resources/ai-and-the-law/'
POLICY = '/ai-and-your-case/'
CANON_ARTICLE = 'https://www.pinkdefensegroup.com/resources/ai-and-the-law/'

CFG = {
    'defense': dict(firm='PinkDefense', word='case', stakes='your freedom, your record and your future',
                    fee='For most criminal cases we quote a flat fee up front, after a free consultation. That fee pays for attorney work on your defense.'),
    'injury': dict(firm='PinkInjury', word='claim', stakes="your recovery, your medical bills and your family's future",
                   fee='Our personal injury cases are handled on a contingency fee: you owe nothing unless we win. When we are paid, it is for attorney work on your claim.'),
    'business': dict(firm='PinkBusiness', word='matter', stakes='your company, your contracts and everything you have built',
                     fee='Whatever fee arrangement we agree on for your matter, it pays for attorney work.'),
}[SITE]
FIRM, WORD, STAKES, FEE = CFG['firm'], CFG['word'], CFG['stakes'], CFG['fee']

# ---------- sources (all verified) ----------
OP705 = 'https://www.legalethicstexas.com/resources/opinions/opinion-705/'
R101 = 'https://www.txcourts.gov/media/1453540/texas-disciplinary-rules-of-professional-conduct.pdf'
R105 = 'https://www.txcourts.gov/media/1453540/texas-disciplinary-rules-of-professional-conduct.pdf'
R503 = 'https://www.txcourts.gov/media/1453540/texas-disciplinary-rules-of-professional-conduct.pdf'
TDRPC = 'https://www.txcourts.gov/media/1453540/texas-disciplinary-rules-of-professional-conduct.pdf'
SBOT_AI = 'https://www.texasbar.com/Content/NavigationMenu/ForLawyers/State_Bar_of_Texas_AI_Toolkit/default.htm'

CASES = [
    # (anchor id, name, [(label, url), ...]) -- official government copies first, then reputable legal and news sources
    ('mccormick-v-texakoma-financial-inc', 'McCormick v. Texakoma Financial, Inc.', [
        ('Court opinion (FindLaw)', 'https://caselaw.findlaw.com/court/us-dis-crt-e-d-tex-she-div/131718.html'),
        ('Docket (Justia)', 'https://dockets.justia.com/docket/texas/txedce/4:2025cv00773/239283'),
        ('Docket (PacerMonitor)', 'https://www.pacermonitor.com/public/case/59093462/McCormick_v_Texakoma_Financial_Inc')]),
    ('fletcher-v-experian-information-solutions-inc', 'Fletcher v. Experian Information Solutions, Inc.', [
        ('Opinion (GovInfo)', 'https://www.govinfo.gov/app/details/USCOURTS-ca5-25-20086/USCOURTS-ca5-25-20086-0'),
        ('Opinion (Justia)', 'https://law.justia.com/cases/federal/appellate-courts/ca5/25-20086/25-20086-2026-02-18.html'),
        ('The Texas Lawbook', 'https://texaslawbook.net/fifth-circuit-sanctions-opinion-gives-practical-advice-for-ai-use/')]),
    ('gauthier-v-goodyear-tire-rubber-co', 'Gauthier v. Goodyear Tire & Rubber Co.', [
        ('Court record (GovInfo)', 'https://www.govinfo.gov/app/details/USCOURTS-txed-1_23-cv-00281'),
        ('Reuters', 'https://www.reuters.com/legal/government/texas-lawyer-fined-ai-use-latest-sanction-over-fake-citations-2024-11-26/'),
        ('Dave ADR', 'https://daveadr.com/blog/oh-no-ai-strikes-again-but-is-that-three-strikes-against-using-it')]),
    ('united-states-v-khalwinder-singh-bhengura', 'United States v. Khalwinder Singh Bhengura', [
        ('Bloomberg Law', 'https://news.bloomberglaw.com/litigation/judge-blasts-lawyers-for-ai-use-in-noncitizen-voting-case-motion'),
        ('Business Insider', 'https://www.businessinsider.com/judge-rips-lawyers-using-chatgpt-ai-slop-voting-case-2026-11'),
        ('AI Hallucination Cases database', 'https://www.damiencharlotin.com/hallucinations/2941-united-states-v-khalwinder-singh-bhengura/')]),
    ('garcia-perez-v-blanche', 'Garcia Perez v. Blanche', [
        ('Court order (GovInfo)', 'https://www.govinfo.gov/app/details/USCOURTS-txwd-1_26-cv-00786/USCOURTS-txwd-1_26-cv-00786-0'),
        ('Legal AI Governance tracker', 'https://legalaigovernance.com/tracker/cases/garcia-perez-v-blanche/')]),
]

def case_link(i):
    a, n, _ = CASES[i]
    return f'[{n}]({ARTICLE}#{a})'

def src(i):
    return ' | '.join(f'[{l}]({u})' for l, u in CASES[i][2])

# ---------- the Human Element (highlighted block at the top of the policy page) ----------
def human_html():
    return f'''<section class="human-promise" aria-labelledby="human-element" style="background:var(--grad-d);color:#fff;border-radius:var(--radius);padding:30px 28px;margin:0 0 30px;border-left:8px solid var(--gold-lt);box-shadow:0 10px 26px rgba(0,0,0,.18)">
<p style="text-transform:uppercase;letter-spacing:.12em;font-size:.8rem;margin:0 0 6px;color:var(--gold-lt);font-weight:700">The Human Element</p>
<h2 id="human-element" style="color:#fff;border:0;margin:0 0 14px;font-size:1.7rem;line-height:1.25">We Will Always Be a Family Firm First</h2>
<p style="font-size:1.2rem;font-weight:700;margin:0 0 16px;color:#fff">When you need to speak with an attorney about your {WORD}, an attorney will answer.</p>
<p style="margin:0 0 12px">Not a chatbot. Not a script. A Pink family attorney who knows your file, knows your name, and takes your call.</p>
<p style="margin:0 0 12px">Walter J. Pink opened his practice in Houston in 1972 because people in trouble deserved a lawyer who would stand next to them like family. His sons, Augustin and Clement, carried that promise into the courtroom for decades, and the third generation carries it today. Three generations of one family have built their name on a simple idea: when your {WORD} lands on our desk, you are not a file number. You are one of ours.</p>
<p style="margin:0 0 12px">We know what is at stake: {STAKES}. We know the sleepless nights, the questions that will not wait until Monday, and the fear of not knowing what happens next. We treat your {WORD} the way we would treat it if it belonged to our own brother, sister, mother or child. We worry about it. We fight for it. We answer when you call.</p>
<p style="margin:0">Technology helps us run a faster, leaner office. It will never replace the relationship between you and your lawyer. That relationship belongs to people, and it always will.</p>
</section>'''

# ---------- AI FAQ ----------
AI_FAQ = [
    ('Will AI produce my final legal documents?',
     f'No. All legal work at our firm is performed or supervised by a licensed attorney. No final legal document is ever created solely by AI, and AI never sends, files or uploads a legal document on your behalf. Every motion, brief, letter, contract, demand and court filing that leaves our office has been read, verified and approved by an attorney who stands behind it. Before anything is filed, an attorney reads every case, statute and quotation it relies on to confirm that it exists and says what we say it says. Courts in Texas have sanctioned lawyers who skipped that step, including in {case_link(0)} and {case_link(1)}. Our name goes on the document, so a person checks the document.'),
    ('How does our firm use AI?',
     'For administrative tasks and case support. AI helps our office with the work that surrounds a legal matter: scheduling and calendaring, organizing intake information, sorting and indexing large sets of documents, keeping deadlines and reminders on track, and searching records so your attorney can find what matters faster. In case support, it can help organize discovery, build timelines, and flag documents for an attorney to review. What AI does not do is practice law. It does not give legal advice, choose strategy, negotiate, decide what to file, or speak for you. Those jobs belong to your attorney. The point of the technology is simple: less time on paperwork means more attorney time on your ' + WORD + '.'),
    ('When I call, will I talk to a real person or a bot?',
     f'A real person. When you need to speak with an attorney about your {WORD}, an attorney will answer. We are a family firm first, and that does not change because better tools exist. You can call or text an attorney at [{PHONE}](tel:+18329790882).'),
    ('Does AI make decisions about my ' + WORD + '?',
     'Never. Strategy, advice, negotiations, settlement or plea decisions, and what to tell a judge or jury are decided by your attorney, together with you. AI has no license, no judgment and no duty to you. Your attorney has all three.'),
    ('Will I be billed for AI?',
     f'No. Every dollar you spend with us pays for attorney work on your {WORD}. We do not bill clients for AI, and we never charge for time a machine saved. {FEE} Texas ethics guidance agrees: [Opinion 705]({OP705}) of the State Bar of Texas Professional Ethics Committee says a lawyer billing by the hour may not charge for time "saved" by using generative AI.'),
    ('Is my confidential information safe?',
     f'Protecting your information is a duty, not a feature. [Rule 1.05 of the Texas Disciplinary Rules of Professional Conduct]({R105}) forbids a lawyer from knowingly revealing a client\'s confidential information, and [Opinion 705]({OP705}) applies that rule to AI: before a lawyer uses a tool with client information, the lawyer should be reasonably satisfied the tool will not reveal it to others. We hold ourselves to that standard with every tool our office uses.'),
    ('How do you make sure AI mistakes never reach the court?',
     f'By never letting AI have the last word. An attorney reviews and verifies all AI-assisted work, reads every authority cited, and personally approves anything that is filed or sent. The cases in our article [AI and the Law]({ARTICLE}) show what happens when lawyers skip that step: fake cases, made-up quotations, fines, public reprimands and a judge\'s trust lost on the client\'s watch.'),
    ('Is it ethical for Texas lawyers to use AI?',
     f'Yes, when it is done responsibly. [Opinion 705]({OP705}) says lawyers may use generative AI but must understand how it works, protect client confidences, verify everything it produces, supervise it the way they would supervise a nonlawyer assistant, and bill fairly. Those duties come from [Rule 1.01]({R101}) (competent and diligent representation), [Rule 1.05]({R105}) (confidentiality) and [Rule 5.03]({R503}) (responsibilities regarding nonlawyer assistants). The State Bar also keeps an [AI toolkit for Texas lawyers]({SBOT_AI}).'),
    ('Who is responsible if something goes wrong?',
     'Your attorney. A lawyer cannot blame software, a clerk or a paralegal for a filing the lawyer signed. Courts have rejected that excuse, and so do we. Responsibility for your ' + WORD + ' sits with a person who has your name on the file and our family name on the door.'),
    ('Can I ask how AI was used on my ' + WORD + '?',
     'Yes. Ask your attorney at any time. We will tell you plainly what tools our office used and what your attorney did personally. You should never have to wonder who is working on your ' + WORD + '.'),
    ('Should I use ChatGPT or other AI tools to research my own ' + WORD + '?',
     'Be careful. Public AI tools can sound confident and still be wrong, and they have invented court cases that fooled experienced lawyers. Typing the facts of your situation into a public chatbot may also share information you would want kept private, and those conversations may not be protected by the attorney-client privilege. Bring your questions to us instead. A conversation with your lawyer is the safest place to ask them.'),
    ('Why does a family firm use AI at all?',
     f'So your attorney can spend more of their time on you. Routine paperwork used to eat hours that should go to preparing your {WORD}, returning your calls and getting ready for court. Using technology for that busywork gives those hours back to you. We will use the tools that make us better lawyers and refuse the shortcuts that would make us worse ones.'),
]

POLICY_BODY = f"""
At {FIRM}, part of Pink Law Enterprise and affiliated with Walter J. Pink & Associates, we believe you deserve straight answers about artificial intelligence and your {WORD}. Below is our promise, how our office uses AI, and what it will never do. For the court cases behind this policy, read our article [AI and the Law: What Texas Clients Need to Know]({ARTICLE}).

## Our AI Policy in Plain English
- **An attorney answers.** When you need to speak with an attorney about your {WORD}, an attorney will answer.
- **An attorney performs or supervises all legal work.** No final legal document is created solely by AI, and AI never sends, files or uploads a legal document on your behalf.
- **AI handles administration and case support.** Scheduling, organizing, sorting and searching, so attorney time goes to your {WORD}.
- **Every dollar you spend pays for attorney work.** We do not bill you for AI or for time a machine saved.
- **Your confidences stay protected.** We follow [Rule 1.05]({R105}) and [Opinion 705]({OP705}) with every tool we use.
- **Every citation is checked by a person.** An attorney reads every authority before anything is filed.
"""

# ---------- the article ----------
ARTICLE_BODY = f"""
Artificial intelligence has moved into law offices faster than any technology in memory. Used well, it can save time on paperwork. Used carelessly, it can put fake cases and invented quotations in front of a federal judge with your name on the caption. If you are hiring a lawyer in Texas today, two questions matter: **who is actually doing the legal work on your {WORD}, and what are you paying for?**

## Who Is Paying for the Machine?
AI can finish in minutes a task that once took a lawyer hours. That raises a fair question for every client: if a machine did the work, what exactly is on your bill? The State Bar of Texas Professional Ethics Committee answered part of it in [Opinion 705]({OP705}), published by the Texas Center for Legal Ethics in February 2025. The opinion says a lawyer billing by the hour may not charge for time that was "saved" by using a generative AI program. Not every client knows to ask how AI shows up on an invoice, and not every firm volunteers it.

Our answer is simple. **Every dollar you spend with us pays for attorney work.** We do not bill clients for AI, and we never charge for time a machine saved. Read the details in [AI and Your {WORD.title()}: Our Promise]({POLICY}).

## When AI Writes the Brief: Recent Cases From Texas Courts
The cases below come from Texas federal courts. In each one, a court found citations, quotations or legal arguments in a lawyer's filing that did not hold up. These rulings are public records, and the links let you read the sources yourself.

### McCormick v. Texakoma Financial, Inc.
**U.S. District Court, Eastern District of Texas (Sherman), June 11, 2026.** A response to a summary judgment motion cited a case that does not exist, attributed invented quotations to a real case, and cited real cases for points they do not support. The attorney told the court it appeared a law clerk had used AI to help draft it, and blamed staff for filing the wrong version. Judge Amos L. Mazzant rejected that explanation, calling it "a contrived attempt to shift the blame to others." The sanctions included a public reprimand, a $5,000 penalty, a review of every filing the attorney had signed since January 1, 2026, two hours of continuing legal education on ethical AI use or candor to the court, and a signed verification on future filings in that court for one year. The filing itself was struck.

Sources: {src(0)}

### Fletcher v. Experian Information Solutions, Inc.
**U.S. Court of Appeals for the Fifth Circuit, opinion published February 18, 2026.** In an appeal from a consumer credit case, the court's show-cause order identified 16 fabricated quotations and 5 other serious misrepresentations of law or fact in a reply brief, 21 material errors in all. The attorney first blamed publicly available versions of the cases, then admitted using generative AI to help organize and structure the argument. Chief Judge Jennifer Walker Elrod, writing for the panel, acknowledged that AI can be helpful "if done properly and carefully," but found the attorney had not been candid with the court, and imposed a $2,500 sanction. The court noted that more candor would likely have meant a lighter penalty.

Sources: {src(1)}

### Gauthier v. Goodyear Tire & Rubber Co.
**U.S. District Court, Eastern District of Texas (Beaumont), November 25, 2024.** In a wrongful termination lawsuit, the plaintiff's response to a summary judgment motion cited two cases that do not exist and included quotations that could not be found in the cases cited. The attorney said he used a generative AI tool and did not verify the results. Judge Marcia A. Crone pointed out that the court's local rules already warn lawyers that AI tools can produce factual and legal inaccuracies, and found that even after Goodyear flagged the problem, the attorney took no action to verify his research. He was ordered to pay a $2,000 penalty, complete a continuing legal education course on generative AI, and give his own client a copy of the order.

Sources: {src(2)}

### United States v. Khalwinder Singh Bhengura
**U.S. District Court, Northern District of Texas, November 2026.** This one is a criminal case. After a jury convicted the defendant, his defense team asked the court to release him from custody while he awaited sentencing. Judge Mark T. Pittman denied the request and wrote that the arguments were "so clearly generated by artificial intelligence." According to Business Insider, he described the filings as "blatant AI slop." The court found that the motions misused precedent, including cases about pretrial detention offered to support release after a conviction, and put counsel on notice that sanctions were on the table. The defense lawyers disputed the judge's characterization, according to Business Insider. For anyone facing criminal charges, the lesson is hard to miss: when your liberty is on the line, the arguments made for you have to be real.

Sources: {src(3)}

### Garcia Perez v. Blanche
**U.S. District Court, Western District of Texas (Austin), August 18, 2026.** In a habeas petition challenging immigration detention, the petitioner's reply cited cases in support of its argument. Judge Robert Pitman found that most of them "do not exist," including one supposedly written by his own court, and that none could be found on Westlaw or on the dockets of the courts that supposedly issued them. The court did not decide whether AI was used, but it "strongly cautioned" counsel that future inaccurate citations "hallucinated" by generative AI tools could lead to sanctions. The court still considered the petitioner's argument, explaining that it would not punish the petitioner for his counsel's mistakes. Not every client gets that grace.

Sources: {src(4)}

## What the Texas Rules Require
Texas lawyers do not need new rules to know what is expected of them. [Opinion 705]({OP705}) explains how the existing [Texas Disciplinary Rules of Professional Conduct]({TDRPC}) apply to generative AI. It warns that lawyers "cannot blindly rely upon or use answers given by generative AI tools," and compares relying on AI to relying on "inexperienced or overconfident nonlawyer assistants." The State Bar of Texas collects its current guidance for lawyers in its [Artificial Intelligence Toolkit]({SBOT_AI}).

**[Rule 1.01, Competent and Diligent Representation]({R101}).** Rule 1.01(b) provides that a lawyer shall not "neglect a legal matter entrusted to the lawyer" or "frequently fail to carry out completely the obligations that the lawyer owes to a client or clients." Comment 8 asks lawyers to stay current on the law and its practice, "including the benefits and risks associated with relevant technology." Filing a brief nobody checked is not competent representation.

**[Rule 1.05, Confidentiality of Information]({R105}).** Rule 1.05(b) provides that a lawyer "shall not knowingly" "reveal confidential information of a client or a former client" except as the rule allows. Opinion 705 applies this to AI: before using a tool with client information, the lawyer should be reasonably satisfied that it will not reveal that information to others.

**[Rule 5.03, Responsibilities Regarding Nonlawyer Assistants]({R503}).** Rule 5.03(a) requires that "a lawyer having direct supervisory authority over the nonlawyer shall make reasonable efforts to ensure" that the assistant's conduct is compatible with the lawyer's own professional obligations. Opinion 705 points to this rule when it compares AI to an inexperienced assistant. Whether the help comes from a clerk, a paralegal or a computer program, the lawyer who signs the filing answers for it, which is why the "my clerk did it" defense failed in {case_link(0)}.

## The Cases That Get Caught
Every case above was caught by a judge or by opposing counsel who took the time to check. That is the point worth sitting with. These are the filings that were caught. When a lawyer leans on AI for the legal work itself, the errors do not always announce themselves, and the client is the one who lives with the result. A brief with a fake case is not just embarrassing for a lawyer. It can cost a client a motion, credibility with the judge, and the outcome they hired a lawyer to fight for. Texas has clear rules on AI. When a firm breaks them, it breaks the trust of the client who relied on it.

## How Pink Law Enterprise Uses AI
We use technology for administrative tasks and case support, so our attorneys spend their time where it counts. We do not let it practice law. All legal work is performed or supervised by an attorney. No final legal document is created solely by AI, and AI never sends, files or uploads a legal document for a client. When you need to speak with an attorney about your {WORD}, an attorney will answer. Read the full policy and our answers to common questions on [AI and Your {WORD.title()}: Our Promise]({POLICY}).

## Questions to Ask Any Lawyer About AI
Whoever you hire, you have the right to ask:
- Does your office use AI, and for what?
- Will an attorney personally read and approve every document filed in my {WORD}?
- Does an attorney check every case and quotation before it is filed?
- Will I be billed for AI, or for time the software saved?
- Will my confidential information go into any AI tool, and how is it protected?
- When I call with a question, who will answer?

A good lawyer will answer every one of these without hesitation. We are glad to. Call or text an attorney at [{PHONE}](tel:+18329790882).

## Sources
- Texas Center for Legal Ethics, [Professional Ethics Committee Opinion 705]({OP705}) (February 2025)
- [Texas Disciplinary Rules of Professional Conduct, Rule 1.01]({R101})
- [Texas Disciplinary Rules of Professional Conduct, Rule 1.05]({R105})
- [Texas Disciplinary Rules of Professional Conduct, Rule 5.03]({R503})
- State Bar of Texas, [Artificial Intelligence Toolkit]({SBOT_AI})

This article is general information about Texas law and recent court decisions, not legal advice. It summarizes public court records and news reports as of December 1, 2026. Cases can be appealed, modified or reconsidered.
"""

def _cite(i):
    a, n, links = CASES[i]
    return {'@type': 'CreativeWork', '@id': CANON_ARTICLE + '#' + a, 'name': n, 'url': CANON_ARTICLE + '#' + a,
            'sameAs': [u for _, u in links]}

ARTICLE_SCHEMA = {
    'headline': 'AI and the Law: What Texas Clients Need to Know',
    'articleSection': 'AI and legal ethics',
    'about': [{'@type': 'Thing', 'name': 'Artificial intelligence in legal practice'},
              {'@type': 'Thing', 'name': 'Texas Disciplinary Rules of Professional Conduct'}],
    'mentions': [_cite(i) for i in range(len(CASES))],
    'citation': [
        {'@type': 'CreativeWork', 'name': 'Texas Professional Ethics Committee Opinion 705 (Feb. 2025)', 'url': OP705},
        {'@type': 'Legislation', 'name': 'Texas Disciplinary Rules of Professional Conduct, Rule 1.01: Competent and Diligent Representation', 'url': R101},
        {'@type': 'Legislation', 'name': 'Texas Disciplinary Rules of Professional Conduct, Rule 1.05: Confidentiality of Information', 'url': R105},
        {'@type': 'Legislation', 'name': 'Texas Disciplinary Rules of Professional Conduct, Rule 5.03: Responsibilities Regarding Nonlawyer Assistants', 'url': R503},
    ] + [{'@type': 'CreativeWork', 'name': n, 'url': links[0][1]} for _, n, links in CASES],
}

PAGES = [
    P('ai-and-your-case', f'AI and Your {WORD.title()}: Our Promise',
      f'How {FIRM} uses AI: administrative tasks and case support only. An attorney performs or supervises all legal work, and when you call, an attorney answers.',
      body=POLICY_BODY, faq=AI_FAQ, kind='info', h1='AI at Our Firm: The Human Element Comes First',
      pre_html=human_html, cat='ai'),
    P('resources/ai-and-the-law', 'AI and the Law: What Texas Clients Need to Know',
      'Texas courts are sanctioning lawyers for AI-fabricated cases and quotes. What Opinion 705 and the Texas rules require, and how our attorneys use AI.',
      body=ARTICLE_BODY, kind='info', schema_type='Article', cat='resources',
      schema_extra=ARTICLE_SCHEMA, canonical=(CANON_ARTICLE if SITE != 'defense' else None)),
]

# ---------- hook into existing pages: main FAQ page and the Resources page ----------
import p_core as _core
for _p in _core.PAGES:
    if _p['path'] == 'frequently-asked-question-faq':
        _p['faq'] = list(_p.get('faq') or []) + [
            ('Does your firm use AI?',
             f'Yes, for administrative tasks and case support only. All legal work is performed or supervised by an attorney, no final legal document is created solely by AI, and when you need to speak with an attorney about your {WORD}, an attorney will answer. See [AI and Your {WORD.title()}: Our Promise]({POLICY}).'),
            ('Will I be billed for AI?',
             f'No. Every dollar you spend with us pays for attorney work. Learn why this matters in [AI and the Law: What Texas Clients Need to Know]({ARTICLE}).'),
        ]
    if _p['path'] == 'resources' and not _p.get('hub'):
        _p['body'] = _p['body'].rstrip() + f'\n- [AI and the Law: What Texas Clients Need to Know]({ARTICLE})\n- [AI and Your {WORD.title()}: Our Promise]({POLICY})\n'

# ---------- article hero image ----------
def article_figure():
    return ('<figure style="margin:0 0 24px"><picture>'
            '<source type="image/webp" srcset="/assets/img/ai-and-the-law-800.webp 800w, /assets/img/ai-and-the-law-1600.webp 1600w" sizes="(max-width:760px) 100vw, 760px">'
            '<img src="/assets/img/ai-and-the-law-1600.jpg" width="1600" height="900" alt="A robotic hand and a human hand reaching toward the letters AI" '
            'style="width:100%;height:auto;border-radius:var(--radius)" fetchpriority="high"></picture>'
            '<figcaption class="fine" style="margin-top:6px">AI can support the work. A person has to own it. Photo: Igor Omilaev on Unsplash.</figcaption></figure>')
for _p in PAGES:
    if _p['path'] == 'resources/ai-and-the-law':
        _p['pre_html'] = article_figure
        _p['og_image'] = '/assets/img/ai-and-the-law-og.jpg'
