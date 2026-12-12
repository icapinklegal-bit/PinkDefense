from mk import P
D = 'drug-charges'

PG2_FIXED = [('Less than 1 gram', 'SJF'), ('1 to less than 4 grams', 'F3'), ('4 to less than 400 grams', 'F2'), ('400 grams or more', 'F1_400')]

THC = P(f'{D}/thc-vape-and-concentrate-charges', 'THC Vape & Concentrate Charges', 'THC vape, wax, edible and delta-8 charges under 2026 Texas law. Why one cartridge is a felony, what changed this year, and how Houston cases get dismissed.', cat=D,
  h1='THC Vape & Concentrate Charges: 2026 Texas Law', body="""
In Texas, a single THC vape cartridge can be a felony. Marijuana flower is a misdemeanor in small amounts, but THC oil, wax, shatter, dabs, and most edibles are treated as concentrates, and concentrates are charged under Penalty Group 2 of the Texas Controlled Substances Act. Possession of less than one gram is a state jail felony.

2026 changed the rules again. Products that were sold openly in Houston smoke shops and gas stations a few months ago, including delta-8 vapes and gummies, can now lead to an arrest. Most of the people we hear from are working adults, students, and parents who believed they were buying a legal hemp product. If that is you, the case is defensible, and the outcome usually depends on what happens before formal charges are filed.

## What Changed in Texas THC Law in 2025 and 2026
- **September 1, 2025: the vape sales ban.** Senate Bill 2024 made it a crime to sell or market vapes containing cannabinoids, including hemp-derived THC. Possession was never legalized.
- **September 2025: age limit order.** The Governor's Executive Order GA-56 directed state agencies to bar hemp product sales to anyone under 21.
- **March 31, 2026: new state hemp rules.** Texas Department of State Health Services rules took effect requiring hemp products to be tested for total THC, which counts THCA, rather than delta-9 THC alone.
- **July 31, 2026: delta-8 becomes a controlled substance.** After the Texas Supreme Court upheld the agency's authority on May 1, 2026, the state reinstated its 2021 definitions. Delta-8, delta-10, THCP, and other THC compounds other than delta-9 are now Schedule I controlled substances in Texas, except for trace amounts naturally present in hemp.
- **November 12, 2026: federal hemp change, part one.** Under federal law, products containing cannabinoids that the hemp plant cannot naturally produce, such as converted delta-8, no longer qualify as hemp.
- **December 11, 2026: federal hemp change, part two.** Federal law now measures hemp by total THC and caps finished hemp products at 0.4 milligrams of total THC per container.

The result is confusing for everyone, including some officers and lab analysts. Confusion creates defense issues, and we use them.

## Why One Cartridge Can Be a Felony
Texas law excludes extracted resin from the definition of marijuana and places tetrahydrocannabinols, other than marijuana, in Penalty Group 2 (Health and Safety Code § 481.103). Possession is punished under Health and Safety Code § 481.116.

Two rules make these cases more serious than people expect:
- **Weight includes everything.** The State weighs the full contents of a cartridge or the entire edible, including oils, flavorings, and other fillers, not just the THC.
- **Small amounts climb fast.** A few cartridges or a bag of gummies can pass one gram and become a third-degree felony, and larger quantities can reach a second-degree felony or allegations of intent to deliver.

## Who Is Getting Charged in Houston and Fort Bend County
The typical case starts with a traffic stop on I-10, I-45, US-59, the Beltway, or the Grand Parkway, where an officer reports an odor or sees a vape pen in a cup holder. Others start at concerts, college campuses, apartment complexes, and airports. Common clients include:
- Professionals and nurses with licenses to protect.
- College students and high school seniors, often with parents on the call.
- Adults who bought delta-8 or "hemp" vapes at a store before the July 31 change.
- Passengers in a car where a vape was found in a shared space.

## How We Defend THC Vape and Concentrate Cases
**Is it even illegal?** Products that meet the Texas definition of hemp are not controlled substances. The State has to prove, through valid laboratory testing, that the product was not legal hemp and which THC compound it contained. Many labs can identify THC but struggle to measure concentration or separate delta-8 from delta-9. Testing delays and lab backlogs are common in Harris County.

**The stop and the search.** Legal hemp and marijuana smell the same, which weakens odor as a reason to search. We challenge the traffic stop, the length of the detention, consent, and the search of containers and phones under the Fourth Amendment and Article I, Section 9 of the Texas Constitution.

**Knowledge and possession.** The State must prove you knew the substance was there and knew what it was. Shared vehicles, borrowed bags, and products labeled as legal hemp all matter.

**Timing.** For delta-8 products, the date of possession matters. Conduct before July 31, 2026 was treated differently under Texas law.

**Valid prescriptions.** Patients in the Texas Compassionate Use Program may lawfully possess low-THC products dispensed to them. A medical card from another state is not a defense in Texas.

## Outcomes That Protect Your Record
Most first-time THC concentrate cases do not have to end in a felony conviction. Depending on the county, the amount, and your history, realistic goals include:
1. **No charges filed** or a dismissal after lab results come back.
2. **Pretrial intervention or diversion**, which ends in dismissal and usually allows [expunction](/expunctions-record-sealing/).
3. **A reduction** to a misdemeanor, or a state jail felony punished as a Class A misdemeanor under Penal Code § 12.44.
4. **Deferred adjudication**, which can later qualify for an [order of nondisclosure](/expunctions-record-sealing/order-of-nondisclosure/).

Early representation matters because diversion slots and charging decisions are often made in the first weeks. See also [Possession of Marijuana](/marijuana-defense/possession-of-marijuana/), [Possession of Adderall](/drug-charges/possession-of-adderall/), and [State Jail Felony Drug Charges](/drug-charges/possession-of-a-controlled-substance/#under-a-gram-state-jail-felony-drug-charges).
""", levels=PG2_FIXED,
  faq=[
  ('Is a THC vape a felony in Texas?', 'Usually, yes. A vape cartridge containing THC oil that is not legal hemp is a Penalty Group 2 concentrate. Less than one gram is a state jail felony, and the State counts the weight of the entire liquid.'),
  ('Is delta-8 legal in Texas now?', 'No. Since July 31, 2026, manufactured delta-8, delta-10, THCP, and similar THC compounds are Schedule I controlled substances in Texas. Only trace amounts naturally present in hemp are allowed.'),
  ('I bought it at a smoke shop. Is that a defense?', 'Not by itself, but it can be important. The State must prove you knew what the product was, and a store label saying it was legal hemp is evidence on that issue. It also matters whether the purchase was before or after the July 31, 2026 change.'),
  ('Will Harris County dismiss a THC vape case like a marijuana case?', 'Not automatically. Harris County diverts many small marijuana flower cases before charges are filed, but THC concentrates are felonies and are handled in district court. Diversion may still be available, and it is worth pursuing early.'),
  ('Can a THC vape charge be expunged?', 'Yes, if the case is dismissed, no-billed, or completed through pretrial diversion. If you receive deferred adjudication, you may later qualify for an order of nondisclosure instead.'),
  ('What about THCA flower?', 'THCA flower is the subject of ongoing disputes after the 2026 state rules and the December 2026 federal changes that count THCA toward total THC. Whether possession of a particular product is a crime depends on testing and the facts, so talk to an attorney before assuming either way.'),
])
