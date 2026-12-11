"""Courtroom device guides: 'Can I Record in Court?' and 'Can I Use My Phone in Court?' (added 2026-12-11).
Photos are the firm's own (Harris County Criminal Justice Center and the courtroom device sign).
Registers {{fig:courtroom-device-sign}}, {{fig:cjc-night}} and {{fig:cjc-day}}."""
from mk import P
import data_common as C

D = 'texas-criminal-process'
IMG = '/assets/img/'
RECORD = f'/{D}/can-i-record-in-court/'
PHONE = f'/{D}/can-i-use-my-phone-in-court/'

# ---------- sources (linked in the copy and listed in schema.org citation) ----------
HC_FELONY_RULES = 'https://www.txcourts.gov/media/1452807/219111.pdf'
HC_CCL_RULES = 'https://topics.txcourts.gov/LocalRulesPublic/PreviewAttachment/2739'
FB_CCL1_FAQ = 'https://www.fortbendcountytx.gov/node/1825'
FB_CCL1_RULES = 'https://www.fortbendcountytx.gov/government/departments/county-courts-at-law/county-court-at-law-1/courtroom-etiquette-rules'
FB_JP_RULES = 'https://fortbendcountytx.gov/government/departments/justice-of-the-peace/courtroom-standards'
FB_505_ZOOM = 'https://fortbendcountytx.gov/government/departments/district-courts/505th-district-court/zoom-hearing-procedures'
SDTX = 'https://www.txs.uscourts.gov/node/49'
CA4 = 'https://www.ca4.uscourts.gov/oral-argument/visiting-the-court/electronic-device-policy'
USC_HISTORY = 'https://www.uscourts.gov/court-records/access-court-proceedings/remote-public-access-proceedings/history-cameras-broadcasting-and-remote-public-access-courts'

def _law(code, abbr, sec):
    return {'@type': 'Legislation', 'name': f'Texas {code} Code § {sec}', 'legislationJurisdiction': 'US-TX',
            'url': f'https://statutes.capitol.texas.gov/GetStatute.aspx?Code={abbr}&Value={sec}'}

def _rule(name, u):
    return {'@type': 'CreativeWork', 'name': name, 'url': u}

HC_RULE12 = _rule('Local Rules of the District Courts Trying Criminal Cases in Harris County, Rule 12: Recording and Broadcasting Proceedings', HC_FELONY_RULES)
HC_CCL = _rule('Harris County Criminal Courts at Law, Rules of Court', HC_CCL_RULES)
FB_FAQ = _rule('Fort Bend County Court at Law No. 1: What is the proper courtroom etiquette?', FB_CCL1_FAQ)
FB_RULES = _rule('Fort Bend County Court at Law No. 1: Courtroom Etiquette & Rules', FB_CCL1_RULES)
FB_JP = _rule('Fort Bend County Justice of the Peace Courts: Courtroom Standards', FB_JP_RULES)
FB_ZOOM = _rule('Fort Bend County 505th District Court: Zoom Hearing Procedures', FB_505_ZOOM)
SDTX_POLICY = _rule('U.S. District Court, Southern District of Texas: Security and Electronic Device Policy', SDTX)
CA4_POLICY = _rule('U.S. Court of Appeals for the Fourth Circuit: Electronic Device Policy', CA4)
FRCRP53 = _rule('United States Courts: History of Cameras, Broadcasting, and Remote Public Access in Courts (Federal Rule of Criminal Procedure 53)', USC_HISTORY)

# ---------- photos ----------
SIGN_ALT = ('Black sign on a wooden courtroom door in Harris County. It says all phones and electronic devices must be completely '
            'powered off, not silent or on vibrate, before entering the courtroom and may not be used without permission from the '
            'Court or Court Bailiff; devices used without permission are subject to confiscation by the Court or Harris County '
            "Sheriff's Office; no texts, emails or social media posts from the courtroom without permission; and no audio, cameras "
            'or recording devices in the courtroom without permission from the Court or Court Bailiff.')
NIGHT_ALT = ('Entrance of the Harris County Criminal Justice Center at 1201 Franklin Street in downtown Houston at night, '
             'with the building name and county seal lit on a dark stone wall.')
DAY_ALT = ('The Harris County Criminal Justice Center tower in downtown Houston against a blue sky, '
           'with a glass stair tower on its right side and trees along the street.')

def _picture(base, sizes, jpg_w, w, h, alt, max_css='760px'):
    srcset = ', '.join(f'{IMG}{base}-{s}.webp {s}w' for s in sizes)
    return (f'<picture><source type="image/webp" srcset="{srcset}" sizes="(max-width:760px) 100vw, {max_css}">'
            f'<img src="{IMG}{base}-{jpg_w}.jpg" width="{w}" height="{h}" alt="{C.esc(alt)}" loading="lazy" decoding="async"></picture>')

C.FIGS['courtroom-device-sign'] = (
    '<figure class="fig">' + _picture('harris-county-courtroom-device-sign', (800, 1200), 1200, 1200, 881, SIGN_ALT)
    + '<figcaption>The device and recording sign posted outside many Harris County courtrooms. PinkDefense photo.</figcaption></figure>')
C.FIGS['cjc-night'] = (
    '<figure class="fig">' + _picture('harris-county-criminal-justice-center-night', (800, 1200), 1200, 1200, 801, NIGHT_ALT)
    + '<figcaption>The Harris County Criminal Justice Center at 1201 Franklin Street in downtown Houston. PinkDefense photo.</figcaption></figure>')
C.FIGS['cjc-day'] = (
    '<figure class="fig fig-right" style="max-width:320px">' + _picture('harris-county-criminal-justice-center', (600, 900), 900, 900, 1200, DAY_ALT, '320px')
    + '<figcaption>Harris County Criminal Justice Center, downtown Houston. PinkDefense photo.</figcaption></figure>')

# ---------- Can I Record in Court? ----------
RECORD_BODY = f"""
No, not without the judge's permission. Courts in Harris County and Fort Bend County do not allow anyone to record audio or video, take photos, or livestream a court proceeding unless the judge approves it first. The rule covers phones, smart watches, smart glasses and hidden recorders, and it applies to Zoom and video hearings the same way it applies in the courtroom. Recording without permission can cost you your device, your seat in the courtroom, or a contempt finding with a fine or jail time.

{{{{fig:cjc-night}}}}

## Who Decides Whether You Can Record in Court?
The judge does. Government Code § 21.001 gives every Texas court the powers it needs to exercise its jurisdiction and enforce its orders, and it requires courts to keep proceedings dignified and orderly. Controlling who records what is part of that power. Local rules and posted signs put the rule in writing, but the judge in the courtroom has the final word. When a bailiff tells you to put a device away, the bailiff is acting for the judge.

## What Do the Harris County Court Rules Say About Recording?
The [local rules for the Harris County district courts trying criminal cases]({HC_FELONY_RULES}) address recording directly. Rule 12 bars photographs, video recordings, audio recordings, livestreaming, tweeting and broadcasting of any felony court proceeding without the court's express permission. A person who wants to record has to file a request with the court clerk, the parties can respond, and the judge can allow, deny, limit or stop the coverage.

The [rules of court for the Harris County Criminal Courts at Law]({HC_CCL_RULES}), which hear misdemeanors, do not have a separate recording rule. Those judges control recording through their own courtroom rules and the signs posted outside their doors.

## What Does the Sign Outside Harris County Courtrooms Say?
Many Harris County courtrooms have the same sign posted outside the door. Its last line is the recording rule: no audio, cameras or recording devices are allowed in the courtroom without permission from the Court or the Court Bailiff. The same sign warns that devices used without permission can be confiscated by the court or the Harris County Sheriff's Office.

{{{{fig:courtroom-device-sign}}}}

## What Are Fort Bend County's Rules on Recording in Court?
Fort Bend County states the rule just as plainly. The [courtroom etiquette page for County Court at Law No. 1]({FB_CCL1_FAQ}) says no cameras, video or audio recording devices are allowed in the courtroom, and that breaking the courtroom rules can get you removed. The court's [courtroom rules]({FB_CCL1_RULES}) also prohibit pictures, videos and recordings unless the court approves them.

## Can I Record in the Courthouse Hallway or Lobby?
Check the local rules for that courthouse first. Many courthouses generally allow ordinary phone use outside the courtroom, such as calls, texts, email and social media, as long as it does not disrupt a court proceeding. Rules on recording in hallways and lobbies are less consistent, and some courts limit devices beyond the courtroom door. Fort Bend County's [justice of the peace courts]({FB_JP_RULES}), for example, do not allow phone calls in the secure areas of the court.

If a courthouse does allow recording in its hallways or lobby, never record into the courtroom from the hallway or lobby. A camera pointed through an open door or a window is still recording the courtroom, and the courtroom rules apply.

## Can I Record a Zoom or Video Court Hearing?
No. A hearing on Zoom is still a court proceeding, and the no-recording rule follows you home. The [Zoom hearing procedures for Fort Bend County's 505th District Court]({FB_505_ZOOM}), for example, state that no one other than the court reporter may record a proceeding without the court's permission. Screen recording, screenshots and filming your screen with a second phone are all ways of recording or photographing the hearing, and all of them need the judge's permission.

## Can I Record With an Apple Watch, Smart Glasses or a Hidden Device?
No. Do not try to record secretly with an Apple Watch, Meta glasses, a pen recorder or any other covert device. A hidden recording is still a recording, and getting caught making one is worse than asking and being told no, because it looks like a deliberate attempt to get around the judge. The Harris County courtroom sign covers all electronic devices, and its icon includes a smart watch. Some courts name smart glasses specifically. The [electronic device policy of the federal Fourth Circuit Court of Appeals]({CA4}), for example, does not allow visitors to have smart glasses without the court's express permission.

## Texas Is a One-Party Consent State. Doesn't That Mean I Can Record?
No. Penal Code § 16.02 is the Texas wiretap law. It provides a defense to an illegal interception charge when the person recording is part of the conversation or has the consent of someone who is. That law decides when recording a conversation is a crime. It does not give anyone a right to record inside a courtroom or during a court hearing. Courtroom recording is controlled by the judge and the court's rules, and a judge can punish a violation as contempt even when no crime was committed.

## What Happens If You Record in Court Without Permission?
Depending on the court and the judge, recording without permission can lead to:
- **Losing your device.** The posted Harris County sign says devices used without permission are subject to confiscation by the court or the Harris County Sheriff's Office.
- **Removal from the courtroom.** Fort Bend County's courtroom rules warn that breaking them can get you removed.
- **Contempt of court.** Under Government Code § 21.002, contempt of a court other than a justice or municipal court, such as a county or district court, is punishable by a fine of up to $500, up to six months in county jail, or both. In a justice or municipal court, the limit is a $100 fine, three days in jail, or both.
- **A delayed case.** Some judges respond to a device problem by sending the person home and resetting the case to another day, which means another trip to court with nothing resolved.

If you are the person charged, the damage can go beyond the penalty. A judge who has just watched you break a courtroom rule is the same judge who will rule on your bond conditions, your motions and, in many cases, your sentence.

## How Do You Get Permission to Record a Court Proceeding?
In the Harris County felony courts, Rule 12 requires a request filed with the court clerk, and the judge decides whether to allow it and on what terms. In other courts, the request goes to the judge, usually through the court staff. Most requests come from news media. If you are a defendant or a family member and you want a record of what happened, ask your attorney. When a court reporter is recording the hearing, that record is the official one, and your attorney can order a transcript.

## What Should You Do Instead of Recording?
- Let your attorney keep track of what happens and walk you through it afterward.
- If you want to take notes, ask your attorney first whether the judge allows it.
- Power off your phone and any smart watch or smart glasses before you walk into the courtroom.
- Before a Zoom hearing, close any recording or screen-capture apps.
- If something happens in court that you think should be documented, tell your attorney. The court's official record is the evidence that counts.

For the rules on using your phone at all, including calls, texts and silent mode, read [Can I Use My Phone in Court?]({PHONE})
"""

RECORD_FAQ = [
    ('Can I record my own court hearing if I am the defendant?',
     'No. Being a party to the case does not give you a right to record it. The permission requirement applies to everyone in the courtroom, including defendants, witnesses, family members and the public.'),
    ('Can I record a Zoom court hearing from home?',
     "No. A remote hearing is a court proceeding. Courts such as Fort Bend County's 505th District Court prohibit anyone other than the court reporter from recording without the court's permission, and that includes screen recordings and screenshots."),
    ('What is the punishment for recording in court in Texas?',
     'A judge can hold you in contempt. Under Government Code § 21.002, the punishment in a county or district court is a fine of up to $500, up to six months in county jail, or both. Your device can also be confiscated, and you can be removed from the courtroom.'),
    ('Can I take a picture of the courtroom or my court papers?',
     'Not inside the courtroom without permission. Photos are covered by the same rule as audio and video. If you need a copy of a document from your case, ask your attorney or the court clerk.'),
    ('Is it illegal to record a court hearing?',
     f"It can be. Many local court rules prohibit recording without the judge's permission, and some of those rules are written into law. In federal criminal cases, [Federal Rule of Criminal Procedure 53]({USC_HISTORY}) bars taking photographs in the courtroom during proceedings and broadcasting proceedings from the courtroom. In Texas courts, recording without permission is usually punished as contempt under Government Code § 21.002, which can mean a fine, jail time, or both."),
    ('Can you record in federal court?',
     f"No. [Federal Rule of Criminal Procedure 53]({USC_HISTORY}) has barred photographs and broadcasting in federal criminal courtrooms since the federal criminal rules were adopted in 1946. The federal court in Houston, the U.S. District Court for the Southern District of Texas, also does not allow phones or other devices to be used in a courtroom without the judge's approval."),
    ('Can the news media record in court?',
     "Only with the judge's permission. In the Harris County felony courts, Local Rule 12 requires a request filed with the court clerk, and the judge can allow, deny, limit or end the coverage."),
]

# ---------- Can I Use My Phone in Court? ----------
PHONE_BODY = f"""
Not without permission. Bringing a phone to the courthouse is normal, but inside a Harris County or Fort Bend County courtroom you cannot use it unless the judge or bailiff allows it. Signs posted outside many Harris County courtrooms require every phone and electronic device to be completely powered off, not on silent or vibrate, before you walk in. Calls, texts, email, social media, browsing, photos and recording are all off limits without permission, and the judge always has the final say.

## Can I Bring My Phone to Court?
{{{{fig:cjc-day}}}}
Generally, yes. The posted courtroom rules in Harris County and Fort Bend County are written for people who have a phone with them. What they control is how you use it once you are inside the courtroom. The federal court in Houston, the [U.S. District Court for the Southern District of Texas]({SDTX}), allows phones, laptops and other wireless devices in the courthouse.

Some courts are stricter. The [electronic device policy of the federal Fourth Circuit Court of Appeals]({CA4}) does not allow most visitors to bring electronic devices into the courthouse at all. If you are not sure about a particular courthouse, ask your attorney before your court date.

## Why Aren't Phones Allowed in Court?
Rules vary from court to court, but the reasons behind them are generally the same:
- **To prevent unauthorized recording.** A phone can photograph, record or livestream a proceeding in seconds.
- **To protect the safety and privacy of everyone in court.** That includes the parties, the witnesses and the jurors.
- **To avoid distractions.** A ringing phone or a lit screen pulls attention away from the testimony and the judge.
- **To keep people safe.** With social media, a photo taken in court and posted online can expose a witness, a juror or a party in the case to threats or harm. Courts want to stop that before it starts.

## Does My Phone Have to Be Off, or Is Silent Mode Enough?
It depends on the courtroom, so the safe answer is off.
- **Harris County:** The sign posted outside many courtrooms requires phones and electronic devices to be completely powered off, not silent or on vibrate, before you enter.
- **Fort Bend County:** [County Court at Law No. 1]({FB_CCL1_FAQ}) requires phones to be on silent or off in the courtroom, and the [justice of the peace courts]({FB_JP_RULES}) require devices to be on silent or off before you enter the secure areas of the court.
- **Federal court in Houston:** The Southern District of Texas does not allow phones or other wireless devices to be used in a courtroom without the judge's approval.

A phone on vibrate still buzzes, and a smart watch still lights up. Powering everything off before you walk in removes the risk.

{{{{fig:courtroom-device-sign}}}}

## Can I Text, Call or Check Social Media in the Courtroom?
No, not without permission. The Harris County courtroom sign says not to send or receive texts or emails, or post on social media, from the courtroom unless the court or the bailiff allows it. Fort Bend County's rules say no phone use is allowed in the courtroom without the judge's prior permission, and that if you need to make or take a call, you should step outside. Browsing the internet, playing games and watching videos fall under the same rule.

## Can I Use My Phone While I Wait for My Case to Be Called?
Not inside the courtroom. Waiting in the gallery is still being in the courtroom, and the Harris County sign says devices may not be used at any time without permission. If you need to make a call, step out into the hallway. Before you leave, tell your attorney where you will be. If your name is called and you are not there, the judge can treat it as a missed setting, which can lead to a forfeited bond, a warrant and a [failure to appear](/{D}/failure-to-appear/) problem you did not need.

## What About Smart Watches, Earbuds, Tablets and Laptops?
The rules cover all electronic devices, not just phones. The icon on the Harris County sign shows a cell phone, a tablet, a laptop and a smart watch. [Fort Bend County Court at Law No. 1's courtroom rules]({FB_CCL1_RULES}) cover phones, pagers, cameras, tablets, laptops and any other mobile device, and the county's justice courts do not allow listening to music through headphones in the secure areas or the courtroom. Turn off a smart watch along with your phone, and keep earbuds in your pocket.

Never use a smart watch, smart glasses or any other device to record secretly. Read [Can I Record in Court?]({RECORD}) for why that is one of the fastest ways to end up in contempt.

## Can My Attorney Use a Phone or Laptop in Court?
Often, yes. Fort Bend County Court at Law No. 1 allows attorneys to use their devices when courtroom business requires it. The Fourth Circuit's policy similarly lets lawyers use a device in silent mode during their own argument to pull up documents. If you see your attorney using a device at counsel table, that is not permission for you to use yours.

## What Happens If My Phone Goes Off or I Use It in Court?
Breaking the phone rules can lead to:
- **Confiscation.** The Harris County sign says devices used without permission are subject to confiscation by the court or the Harris County Sheriff's Office.
- **Removal from the courtroom.** Fort Bend County warns that breaking its courtroom rules can get you removed.
- **Contempt of court.** Under Government Code § 21.002, a county or district court can punish contempt with a fine of up to $500, up to six months in county jail, or both. Justice and municipal courts can impose up to a $100 fine, three days in jail, or both.
- **Coming back another day.** Some judges tell a person who breaks the device rules to come back on another day, without hearing the case.

Federal courts enforce their rules too. The Fourth Circuit's policy says violations may lead to removal from the courtroom or courthouse, a fine, or other sanctions.

## Before You Walk Into Court: A Phone Checklist
1. Power off your phone completely. Do not rely on silent or vibrate.
2. Turn off your smart watch, tablet and any other device, and put away your earbuds.
3. Write your court date, courtroom number and your attorney's phone number on paper.
4. Tell family members coming with you that the same rules apply to them in the gallery.
5. Do not take photos or record anything, including during a Zoom hearing.
6. If you need to make a call, tell your attorney, then step outside.
7. If the judge or bailiff gives you a different instruction, follow the judge.
"""

PHONE_FAQ = [
    ('Is silent mode good enough in a Harris County courtroom?',
     'Not where the posted sign applies. The sign outside many Harris County courtrooms requires phones and devices to be completely powered off, not silent or on vibrate. Fort Bend County allows silent or off, but powering off is the safest choice in any courtroom.'),
    ('Can I look at my phone to check my court date or my documents?',
     'Not inside the courtroom without permission. Check your court date, courtroom number and any documents before you walk in, or write them down on paper.'),
    ('Can my family use their phones while they watch my case?',
     'No. The courtroom device rules apply to everyone in the room, including family and friends in the gallery. A family member who breaks the rules can be removed, and it does not help your case.'),
    ('Will the bailiff take my phone if it rings in court?',
     "It can happen. The Harris County courtroom sign says devices used without permission are subject to confiscation by the court or the Harris County Sheriff's Office. What happens after that is up to the judge."),
    ('Can I use my phone to show evidence in court?',
     'It depends on the court, so check your local court rules. Talk with your attorney before the hearing about any texts, photos or videos on your phone, so they are presented the way the court requires.'),
    ('Can I use my phone to take notes in court?',
     'Check your local court rules. Where the Harris County courtroom sign is posted, devices may not be used at any time without permission from the court or the bailiff, so ask before you take notes on a phone.'),
    ('Can I join a Zoom court hearing from my phone?',
     f"Yes, with the court's permission. Treat the call like a courtroom: find a quiet place, follow the judge's instructions, and do not record, screenshot or screen record the hearing. Read [Can I Record in Court?]({RECORD}) for the rules on recording."),
    ('Can I bring my phone to traffic court or jury duty?',
     'Check the local rules for that court. Municipal courts, justice courts and jury rooms can set their own device rules, and they are not always the same as the rules in the criminal courtrooms.'),
    ('What can I not bring into a courthouse?',
     "Each courthouse sets its own list, so check the local rules or the court's website before you go. If you are not sure whether something is allowed, call your attorney before your court date."),
    ('Do the federal courts in Houston allow phones?',
     'The U.S. District Court for the Southern District of Texas allows phones and other wireless devices in the courthouse but does not allow them to be used in a courtroom without the judge\'s approval. Some federal courts are stricter and do not allow most visitors to bring devices into the building.'),
]

_ABOUT = [{'@type': 'Thing', 'name': 'Courtroom rules'}, {'@type': 'Place', 'name': 'Harris County Criminal Justice Center',
          'address': {'@type': 'PostalAddress', 'streetAddress': '1201 Franklin St', 'addressLocality': 'Houston', 'addressRegion': 'TX', 'addressCountry': 'US'}}]

RECORD_SCHEMA = {
    'headline': 'Can I Record in Court? Texas and Houston Rules', 'articleSection': 'The Texas Criminal Process',
    'about': [{'@type': 'Thing', 'name': 'Recording court proceedings'}] + _ABOUT,
    'citation': [HC_RULE12, HC_CCL, FB_FAQ, FB_RULES, FB_JP, FB_ZOOM, CA4_POLICY, FRCRP53, SDTX_POLICY,
                 _law('Government', 'GV', '21.001'), _law('Government', 'GV', '21.002'), _law('Penal', 'PE', '16.02')],
}
PHONE_SCHEMA = {
    'headline': 'Can I Use My Phone in Court? Houston and Fort Bend Rules', 'articleSection': 'The Texas Criminal Process',
    'about': [{'@type': 'Thing', 'name': 'Cell phones in court'}] + _ABOUT,
    'citation': [FB_FAQ, FB_RULES, FB_JP, SDTX_POLICY, CA4_POLICY, _law('Government', 'GV', '21.002')],
}

PAGES = [
    P(f'{D}/can-i-record-in-court', 'Can I Record in Court?',
      "No. You cannot record, photograph or livestream a court hearing in Houston or Fort Bend County without the judge's permission, and that includes Zoom hearings.",
      RECORD_BODY, faq=RECORD_FAQ, cat=D, kind='info', schema_type='Article',
      h1='Can I Record in Court? Texas and Houston Rules', title_tag='Can I Record in Court? Texas & Houston Rules | PinkDefense',
      schema_extra=RECORD_SCHEMA, og_image=IMG + 'can-i-record-in-court-og.jpg'),
    P(f'{D}/can-i-use-my-phone-in-court', 'Can I Use My Phone in Court?',
      "Not without permission. Harris County courtroom signs require phones fully powered off, and calls, texts and social media need the judge's or bailiff's OK.",
      PHONE_BODY, faq=PHONE_FAQ, cat=D, kind='info', schema_type='Article',
      h1='Can I Use My Phone in Court? Houston and Fort Bend Rules', title_tag='Can I Use My Phone in Court? Houston Rules | PinkDefense',
      schema_extra=PHONE_SCHEMA, og_image=IMG + 'can-i-use-my-phone-in-court-og.jpg'),
]

# ---------- main FAQ page: point the court-day question to the two guides ----------
import p_core as _core
for _p in _core.PAGES:
    if _p['path'] == 'frequently-asked-question-faq':
        _p['faq'] = list(_p.get('faq') or []) + [
            ('Can I use my phone or record in court?',
             f"Not without the judge's permission. Signs outside many Harris County courtrooms require phones to be completely powered off, not silent, and recording, photos and livestreaming are prohibited without permission, including on Zoom. Read [Can I Use My Phone in Court?]({PHONE}) and [Can I Record in Court?]({RECORD})."),
        ]
