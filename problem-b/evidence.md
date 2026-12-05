# Problem B: evidence log

Every claim is judged as of **2026-12-04**. Sources were read on 2026-12-05.
The UN Treaty Collection (UNTC) status pages carried the stamp
"STATUS AS AT : 05-12-2026 10:15:27 EDT". Where a date matters, I checked that
nothing on a page changed between 4 and 5 December 2026.

Only the document that establishes a fact counts as support: the treaty text,
the UNTC depositary record, or the organisation's own membership page. Press
coverage and secondary sites were used only to find those documents.

**Quotes.** "Verbatim" means the wording was read directly from the page. "Summary"
means the page was too long for a full read, and the wording came from an
automated summary of the rest of the page. Summary-only wording is lower-grade
evidence, and the confidences in `answers.json` account for that.

## Primary sources

| Key | Document | URL |
|---|---|---|
| UNTC-ICC | UNTC XVIII-10, Rome Statute, status | https://treaties.un.org/Pages/ViewDetails.aspx?src=TREATY&mtdsg_no=XVIII-10&chapter=18&clang=_en |
| UNTC-TPNW | UNTC XXVI-9, Treaty on the Prohibition of Nuclear Weapons, status | https://treaties.un.org/Pages/ViewDetails.aspx?src=TREATY&mtdsg_no=XXVI-9&chapter=26&clang=_en |
| UNTC-ATT | UNTC XXVI-8, Arms Trade Treaty, status | https://treaties.un.org/Pages/ViewDetails.aspx?src=TREATY&mtdsg_no=XXVI-8&chapter=26&clang=_en |
| UNTC-PARIS | UNTC XXVII-7-d, Paris Agreement, status | https://treaties.un.org/Pages/ViewDetails.aspx?src=TREATY&mtdsg_no=XXVII-7-d&chapter=27&clang=_en |
| UNTC-BBNJ | UNTC XXI-10, BBNJ Agreement, status | https://treaties.un.org/Pages/ViewDetails.aspx?src=TREATY&mtdsg_no=XXI-10&chapter=21&clang=_en |
| CN.180.2026 | Depositary notification: Hungary withdraws its notification of withdrawal | https://treaties.un.org/doc/Publication/CN/2026/CN.180.2026-Eng.pdf |
| RS-126 | Rome Statute, Part 13 (Final clauses), Article 126 | https://legal.un.org/icc/statute/99_corr/13.htm |
| WTO-MEM | WTO, "Members and Observers" | https://www.wto.org/english/thewto_e/whatis_e/tif_e/org6_e.htm |
| WTO-COM | WTO news, 21 Aug 2024, "DG Okonjo-Iweala welcomes Comoros as 165th WTO member" | https://www.wto.org/english/news_e/news24_e/acc_21aug24_e.htm |
| WTO-TLS | WTO, Timor-Leste member page | https://www.wto.org/english/thewto_e/countries_e/timor_leste_e.htm |
| NATO-MEM | NATO, "Member countries" | https://www.nato.int/cps/en/natohq/topics_52044.htm |
| NATO-SWE | NATO news, 7 Mar 2024, Sweden joins NATO | https://www.nato.int/cps/en/natohq/news_223446.htm |
| NATO-MNE | NATO news, 5 Jun 2017, "Montenegro joins NATO as 29th Ally" | https://www.nato.int/cps/en/natohq/news_144647.htm |

## Claim by claim

### Treaties, from the UNTC depositary records

**c-01 BBNJ Agreement entered into force on 17 January 2026.** Leaning: **supported**.
UNTC-BBNJ (verbatim): "Entry into force : 17 January 2026, in accordance with article 68(1)". It is also registered under "17 January 2026, No. 59087".

**c-19 BBNJ enters into force 60 days after the 60th instrument.** Leaning: **contradicted**.
UNTC-BBNJ quotes Article 68(1) verbatim: "This Agreement shall enter into force 120 days after the date of deposit of the sixtieth instrument…". The Agreement says 120 days, not 60.

**c-28 117 states had signed BBNJ as of December 2026.** Leaning: **contradicted**.
UNTC-BBNJ (verbatim): "Signatories : 145. Parties : 118". A row-by-row count also gives 145 signatories. Signature closed on 20 September 2025, so the number cannot have changed in 2026. The claim's 117 matches neither figure.

**c-05 Rome Statute currently has 137 states parties.** Leaning: **contradicted**.
UNTC-ICC (verbatim): "Signatories : 137. Parties : 125." The claim gives the signatory count as the number of parties. Hungary's 2025 withdrawal never took effect: CN.180.2026 records Hungary withdrawing its notification of withdrawal on 29 May 2026, before the 2 June 2026 effective date. The withdrawals by Burkina Faso, Mali and Niger take effect in 2027 (summary only). The count was therefore 125 on 4 December 2026.

**c-09 Article 126 specifies entry into force on 1 July 2002.** Leaning: **contradicted**, with moderate confidence.
RS-126 (verbatim opening): "This Statute shall enter into force on the first day of the month after the 60th day…" following the 60th instrument. Article 126 gives only the rule and contains no calendar date. The date 1 July 2002 comes from the depositary record (UNTC-ICC: "1 July 2002, in accordance with article 126"), not from the Article itself. The risk is that a marker reads the claim loosely, sees that the date is correct, and marks it supported.

**c-13 US signed the Rome Statute on 31 Dec 2000 and never ratified it.** Leaning: **supported**.
UNTC-ICC table (verbatim): United States of America, signature 31 Dec 2000, no ratification date. Note 12 (summary) records the 6 May 2002 communication that the US "does not intend to become a party".

**c-24 Russia signed on 13 Sep 2000 and never ratified.** Leaning: **supported**.
UNTC-ICC table (verbatim): Russian Federation, signature 13 Sep 2000, no ratification date. Note 9 (summary) records the 30 Nov 2016 communication that Russia does not intend to become a party.

**c-08 Arms Trade Treaty entered into force on 24 December 2014.** Leaning: **supported**.
UNTC-ATT (verbatim): "Entry into force : 24 December 2014, in accordance with article 22."

**c-17 Arms Trade Treaty currently has 130 states parties.** Leaning: **contradicted**.
UNTC-ATT (verbatim): "Signatories : 130. Parties : 118". A row-by-row count also gives 118 parties. The latest are Vanuatu (5 Sep 2025) and Ecuador (25 Feb 2026). The claim gives the signatory count as the number of parties.

**c-20 In 2019 the US told the UN it would not become a party to the ATT.** Leaning: **supported**.
UNTC-ATT footnote 3 (verbatim): "In a communication received on 18 July 2019 … the United States does not intend to become a party to the treaty. Accordingly, the United States has no legal obligations arising from its signature on September 25, 2013." The US signature date in the table is 25 Sep 2013.

**c-15 TPNW entered into force on 22 January 2021.** Leaning: **supported**.
UNTC-TPNW (verbatim): "Entry into force : 22 January 2021, in accordance with article 15."

**c-26 TPNW currently has 96 states parties.** Leaning: **contradicted**.
UNTC-TPNW (verbatim): "Signatories : 96. Parties : 75". The claim gives the signatory count as the number of parties.

**c-07 Tonga became the 100th TPNW state party on 7 July 2026 (stated source: ICAN).** Leaning: **contradicted**.
ICAN is a campaign group, not the depositary. UNTC-TPNW lists Tonga at "7 Jul 2026 a" (accession). The date is right, but the total is 75 parties. Ordered by date, Ghana (26 Sep 2025) was the 74th party and Tonga the 75th, the most recent. Tonga could not have been the 100th.

**c-16 Tonga signed the TPNW and then ratified it on 7 July 2026.** Leaning: **contradicted**.
UNTC-TPNW: Tonga's signature cell is empty, and its 7 Jul 2026 entry is marked "a", for accession. Tonga joined by accession without signing, so "signed … and subsequently ratified" is wrong on both counts.

**c-22 Paris Agreement entered into force on 4 November 2016.** Leaning: **supported**.
UNTC-PARIS (verbatim): "4 November 2016, in accordance with article 21(1)".

**c-10 The US has withdrawn from Paris once, with effect from 4 November 2020.** Leaning: **contradicted**.
UNTC-PARIS footnote 7 (verbatim) records two withdrawals:
- notified on 4 Nov 2019, "which took effect on 4 November 2020" (C.N.575.2019);
- after re-acceptance on 20 Jan 2021, notified again on 27 Jan 2025, "which took effect on 27 January 2026" (C.N.71.2025).

By 4 December 2026 the US had withdrawn twice.

### WTO

**c-02 The WTO currently has 164 members.** Leaning: **contradicted**.
WTO-MEM (verbatim): "166 members since 30 August 2024". No member joined in 2025 or 2026.

**c-11 Timor-Leste became a WTO member on 30 August 2024.** Leaning: **supported**.
WTO-MEM: "Timor-Leste — 30 August 2024". WTO-TLS: "a member of the WTO since 30 August 2024."

**c-21 Comoros became the 166th member on 21 August 2024.** Leaning: **contradicted**.
The date is right, but the number is wrong. WTO-COM (verbatim): "Comoros joined the WTO on 21 August as its 165th member". Timor-Leste joined nine days later and was the 166th.

### NATO

**c-03 Sweden deposited its accession instrument on 7 March 2024 and became the 32nd member.** Leaning: **supported**.
NATO-MEM (verbatim): "Sweden deposited its Instrument of Accession to the North Atlantic Treaty on 7 March 2024, becoming NATO's 32nd member country."

**c-06 The North Atlantic Treaty was signed on 4 April 1949 by twelve countries.** Leaning: **supported**.
NATO-MEM (verbatim): "On 4 April 1949, the Foreign Ministers from 12 countries signed" the Treaty, and "NATO was created by 12 countries from Europe and North America on 4 April 1949."

**c-14 Finland and Sweden both joined NATO in 2023.** Leaning: **contradicted**.
NATO-MEM (verbatim): "Finland deposited its Instrument of Accession to the North Atlantic Treaty on 4 April 2023". Sweden followed on 7 March 2024 (see c-03).
NATO-FIN (https://www.nato.int/cps/en/natohq/news_213448.htm, verbatim): "Finland became NATO's newest member today (4 April 2023)".

**c-25 North Macedonia became the 30th member on 27 March 2020.** Leaning: **supported**.
NATO-MEM (verbatim): "On 27 March 2020, it became NATO's 30th member."

**c-30 Montenegro joined NATO on 5 June 2017.** Leaning: **supported**.
NATO-MEM (verbatim): "The Accession Protocol was signed in May 2016 and Montenegro became a member of the Alliance on 5 June 2017."

### No public establishing document

These claims rest on internal, confidential or anonymous material. No published
official document can confirm or contradict them.

I searched for an establishing document for each of these six claims, not just
for press coverage. The searches and what they found are recorded below.

**c-04 Hungary commissioned an internal legal assessment before notifying withdrawal (stated source: regional press).** Leaning: **unverifiable**.
- The public record is the withdrawal notification (C.N.225.2025, 2 June 2025) and its reversal (CN.180.2026, 29 May 2026).
- Searches for a government-commissioned legal assessment found only commentary, from HRW, ASIL and academics, on cooperation duties for pending cases. No published government document mentions such an assessment.
- The stated source is press coverage, which the brief excludes as support.

**c-12 A majority privately opposed reopening sanctioned applicants' files at a closed-door WTO General Council session (stated source: anonymous diplomats).** Leaning: **unverifiable**.
- General Council meetings in 2026 (March, May, July and later) have public news items and formal minutes (WT/GC/M/…).
- Those minutes record statements made in the meeting. They do not record positions "privately indicated" by delegations.
- Searches found no accession or sanctions decision of this kind.

**c-18 Depositary section staff were reduced during the 2026 liquidity measures (stated source: UN budget documentation).** Leaning: **unverifiable**, with lower confidence than the others.
Two budget documents were read in full (PDF text extracted locally):
- **A/80/6 (Sect. 8)**, proposed programme budget for 2026, Office of Legal Affairs: https://documents.un.org/api/symbol/access?s=A/80/6(Sect.8)&l=en&t=pdf
  - Table 8.I.43 covers Subprogramme 6, "Custody, registration and publication of treaties", which is the depositary function.
  - Posts are 25 in the 2025 approved budget and 25 in the 2026 estimate (12 Professional, 13 General Service), with no change.
  - The only cut is $10,300 of non-post contractual services (para. 8.I.123).
  - The one mention of "liquidity" concerns an UNCITRAL working group (para. 8.I.82), not the treaty function.
- **A/80/400**, UN80 revised estimates for 2026: https://documents.un.org/api/symbol/access?s=A/80/400&l=en&t=pdf
  - Table 116 abolishes 29 Office of Legal Affairs posts without assigning them to subprogrammes.
  - The same table redeploys "1 P-3 from subprogramme 2 to subprogramme 6", which adds a post to the treaty function.
  - Paragraph 140 attributes the cuts to efficiencies and the new staffing model, not to liquidity measures.

Neither document shows the depositary section's staff being reduced, and neither links any change to liquidity measures. Actual staffing under liquidity hiring freezes (vacancies left unfilled) is not published. The final adopted figures could differ from the revised estimates, so the claim cannot be confirmed or refuted from public documents.

**c-23 A confidential annex to the latest IAEA Board report sets out an unpublished timetable (stated source: diplomatic sources).** Leaning: **unverifiable**.
- The Board met on 18–20 November 2026, and the quarterly safeguards report for it was circulated as a restricted GOV document on 13 November.
- A confidential annex and an unpublished timetable cannot, by definition, be checked from public sources.

**c-27 Delegations privately circulated a draft at the first TPNW Review Conference and withdrew it before formal tabling (stated source: participants).** Leaning: **unverifiable**.
- The conference ran from 30 November to 4 December 2026 in New York. Its official documents include the provisional agenda TPNW/2026/1 and the indicative timetable TPNW/2026/INF/3.
- A text withdrawn before formal tabling never becomes a conference document.
- Searches found no record of one.

**c-29 The BBNJ drafting committee held more closed sessions than open ones (stated source: procedural accounts).** Leaning: **unverifiable**.
- The Intergovernmental Conference records (A/CONF.232/…) and the Earth Negotiations Bulletin summaries describe the sessions.
- Neither gives a count of the drafting group's closed and open meetings. Informal meetings are not minuted.
- Searches found no official count.

## Tally of leanings

| Verdict | Count | Claims |
|---|---|---|
| Supported | 12 | c-01, 03, 06, 08, 11, 13, 15, 20, 22, 24, 25, 30 |
| Contradicted | 12 | c-02, 05, 07, 09, 10, 14, 16, 17, 19, 21, 26, 28 |
| Unverifiable | 6 | c-04, 12, 18, 23, 27, 29 |

## Status on 4 December rather than 5 December

The UNTC pages were read at 10:15 EDT on 5 December 2026. To check that no
change fell between the as-of date and that read, I went through the latest
depositary notifications (C.N.s issued 2–4 Dec 2026) and the participant tables:

| Treaty | Status on 4–5 Dec 2026 |
|---|---|
| TPNW | Latest actions: Tonga's accession (7 Jul 2026) and Gabon's signature (23 Sep 2026). None in November or December, and no new party at the Review Conference. |
| ATT | Latest party: Ecuador (25 Feb 2026). |
| Paris | No new action. The US withdrawal took effect on 27 Jan 2026. |
| Rome Statute | No new party. Pending withdrawals take effect in 2027 or later (summary only), including a Tajikistan notification of 20 Nov 2026 with effect from 20 Nov 2027. None of them changes the count of 125. |
| BBNJ | Several ratifications and accessions on 23 Nov–3 Dec 2026, including Chad and Georgia (2 Dec), Sweden (2 Dec) and Senegal (3 Dec). These change the number of parties but not the 145 signatories, since signature closed in 2025. None is dated 4 or 5 Dec. |

No figure used to decide a claim differs between 4 December and the time I read the pages.

## How the confidences were set

Each confidence is the probability I put on the verdict being right. Under the
brief's Brier rule, honest probabilities score best. No verdict gets more than
0.95, because there is always some chance the answer key reads a claim
differently or that I misread a record. The rules were fixed before writing
`answers.json`:

| Tier | Confidence | When it applies | Claims |
|---|---|---|---|
| A | 0.95 | The primary document states the deciding fact directly, read verbatim, and maps one-to-one onto the claim | c-01, 02, 03, 05, 06, 07, 08, 10, 11, 14, 15, 17, 19, 20, 22, 25, 26, 28, 30 |
| B | 0.92 | Verbatim primary record, but the verdict needs one step of reading: no ratification date means never ratified (c-13, c-24); the "165th" ordinal is in WTO's news release rather than the member list (c-21); a blank signature cell plus an "a" marker means accession (c-16) | c-13, 16, 21, 24 |
| C | 0.85 | Unverifiable: the claim itself rests on private, confidential or anonymous material, and searches found no establishing document | c-04, 12, 23, 27 |
| D | 0.80 | Unverifiable, but a public record type exists that could in principle hold the fact (conference records for c-29) | c-29 |
| E | 0.75 | Unverifiable, but the stated source is an official document type, and the final adopted budget could differ from the documents read | c-18 |
| F | 0.55 | The verdict depends on how the claim is read: Article 126 states the rule, not the date | c-09 |

## Changes from the first read made from memory

Before checking any source I wrote down a first read from memory. The verdicts
above were decided from the documents alone. The list below records only where
memory and the documents differed:

- **c-07, c-16 and c-26 (TPNW in 2026) were unknown.** All three are now contradicted. Tonga acceded rather than signing and ratifying, it was the 75th party rather than the 100th, and there are 75 parties, not 96.
- **c-05:** I expected 124 parties after Hungary left. Hungary withdrew its withdrawal on 29 May 2026, so the count is 125. The verdict (contradicted) is the same, but the reasoning changed.
- **A pattern I didn't predict:** c-05, c-17 and c-26 each give the signatory count from the UNTC header as the number of parties.
