from mk import P
def mk(cat):
    def S(slug, title, desc, body, levels=None, faq=None, **kw):
        return P(f'{cat}/{slug}', title, desc, body, levels, faq, cat=cat, **kw)
    return S
AP = mk('appeals')

TRAP = 'https://www.txcourts.gov/rules-forms/rules-standards/'

PAGES = [
P('appeals', 'Criminal Appeals', 'Houston criminal appeals lawyer: motions for new trial, direct appeals to the First and Fourteenth Courts of Appeals, and post-conviction writs.', hub=True,
  h1='Houston Criminal Appeals Lawyer', hub_label='Appeals Topics', body=f"""
A conviction is not always the end of a case. Texas law gives a person convicted in Harris County or Fort Bend County the right to ask a higher court to review what happened at trial, and in some situations to challenge the conviction even after the appeal is over.

Appeals move on strict deadlines. In most cases the notice of appeal is due **30 days** after the sentence is imposed in open court, or 90 days if a timely motion for new trial was filed, under the [Texas Rules of Appellate Procedure]({TRAP}). Missing that window can forfeit the right to appeal, so the time to call is the day of the verdict, not weeks later.

## Where Houston appeals are heard
Felony and misdemeanor appeals from Harris County and Fort Bend County go to the **First Court of Appeals** or the **Fourteenth Court of Appeals**, which both sit in Houston. After the court of appeals rules, either side can ask the **Texas Court of Criminal Appeals** in Austin to review the case through a petition for discretionary review. Federal convictions from the Southern District of Texas are appealed to the U.S. Court of Appeals for the Fifth Circuit.

## What an appeal can and cannot do
An appeal is not a new trial. The appellate court does not hear witnesses or new evidence. It reviews the written record of the trial for legal error, such as:

- Evidence that should have been suppressed
- Improper jury selection or jury charge errors
- Insufficient evidence to support the verdict
- Prosecutorial misconduct or improper argument
- Sentencing errors and illegal sentences
- Ineffective assistance of trial counsel that shows on the record

When the court finds harmful error, it can reverse the conviction, order a new trial, order an acquittal, or send the case back for a new punishment hearing.

## Appeals after a plea bargain
When a person pleads guilty under a plea agreement and the judge follows it, the right to appeal is limited. Generally the appeal can only raise issues decided in a written pretrial motion, such as a motion to suppress, or issues the trial judge gives permission to appeal. That is one reason we litigate suppression issues before any plea is entered.
""", faq=[
    ('How long do I have to file a criminal appeal in Texas?', 'Generally 30 days from the date the sentence is imposed or suspended in open court. If a timely motion for new trial is filed, the deadline extends to 90 days. A short extension may be available if requested quickly.'),
    ('Can I appeal if I pleaded guilty?', 'Sometimes. After a plea bargain the appeal is usually limited to issues raised in a written pretrial motion and ruled on by the court, or issues the trial court gives permission to appeal.'),
    ('Can I stay out of jail while my appeal is pending?', 'In many cases a person can seek an appeal bond. Eligibility depends on the offense and the length of the sentence, and some serious offenses do not qualify.'),
    ('Can new evidence be presented on appeal?', 'No. A direct appeal is limited to the trial record. New evidence is usually raised through a motion for new trial or a post-conviction writ of habeas corpus.'),
]),
AP('motion-for-new-trial', 'Motion for New Trial', 'Motions for new trial in Harris and Fort Bend County criminal cases: deadlines, grounds and hearings.', """
A motion for new trial asks the trial judge to set aside the verdict and start over. It is often the only chance to put new facts into the record before an appeal, such as juror misconduct, newly discovered evidence, or a lawyer's failure to investigate.

The motion must be filed within **30 days** after the sentence is imposed or suspended in open court. If the judge does not rule within 75 days, the motion is overruled by operation of law. A timely motion also extends the deadline to file a notice of appeal to 90 days.

Common grounds include:
- Newly discovered evidence that was not available at trial
- Jury misconduct or a juror who concealed bias
- A verdict contrary to the law and the evidence
- Ineffective assistance of counsel
- The State's failure to disclose favorable evidence
"""),
AP('direct-appeal', 'Direct Appeal', 'Direct appeals of Texas criminal convictions to the First and Fourteenth Courts of Appeals in Houston.', """
A direct appeal is the first review of a conviction by a higher court. The process usually runs in this order:

1. **Notice of appeal:** Filed in the trial court within the deadline.
2. **The record:** The court reporter prepares the transcript and the clerk prepares the court papers.
3. **Briefing:** We file a brief explaining the errors and why they require reversal. The State files a response.
4. **Argument and decision:** The court of appeals may hear oral argument, then issues a written opinion.
5. **Further review:** Either side may file a petition for discretionary review with the Texas Court of Criminal Appeals.

A strong appellate brief depends on knowing what the record shows and what it does not. We read the full record ourselves, identify every preserved error, and focus the brief on the issues most likely to win.
"""),
AP('writ-of-habeas-corpus', 'Post-Conviction Writs of Habeas Corpus', 'Texas post-conviction writs of habeas corpus under Article 11.07 and Article 11.072.', """
A writ of habeas corpus challenges a conviction based on facts outside the trial record. It is the main path for claims such as ineffective assistance of counsel, a guilty plea that was not knowing and voluntary, false testimony, or evidence the State withheld.

The type of writ depends on the case:
- **Felony convictions with a final sentence:** Article 11.07. The writ is filed in the convicting court and decided by the Texas Court of Criminal Appeals.
- **Community supervision or deferred adjudication:** Article 11.072, decided by the trial court.
- **Misdemeanor convictions:** Article 11.09.
- **Federal review of a state conviction:** [28 U.S.C. § 2254](https://www.govinfo.gov/link/uscode/28/2254?link-type=html), which generally must be filed within one year after the state conviction becomes final.

Habeas cases are built on investigation. We gather affidavits, records, and expert opinions that the trial jury never saw, and we file a writ only when the facts support it.
"""),
]
