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
NATO-MEM (summary): Sweden "deposited its Instrument of Accession to the North Atlantic Treaty on 7 March 2024", "becoming NATO's 32nd member country". NATO-SWE (summary): "Sweden became NATO's newest member on Thursday (7 March 2024)… NATO now counts 32 countries".

**c-06 The North Atlantic Treaty was signed on 4 April 1949 by twelve countries.** Leaning: **supported**.
NATO-MEM (summary): "On 4 April 1949, the Foreign Ministers from 12 countries signed" the Treaty. The page lists the twelve founding members.

**c-14 Finland and Sweden both joined NATO in 2023.** Leaning: **contradicted**.
NATO-MEM gives Finland 4 April 2023 and Sweden 7 March 2024 (see c-03).

**c-25 North Macedonia became the 30th member on 27 March 2020.** Leaning: **supported**.
NATO-MEM (summary): "On 27 March 2020, it became NATO's 30th member."

**c-30 Montenegro joined NATO on 5 June 2017.** Leaning: **supported**.
NATO-MNE (summary): "Montenegro became NATO's newest member on Monday (5 June 2017)". NATO-MEM (summary): "Montenegro became a member of the Alliance on 5 June 2017."

### No public establishing document

These claims rest on internal, confidential or anonymous material. No published
official document can confirm or contradict them.

**c-04 Hungary commissioned an internal legal assessment before notifying withdrawal (stated source: regional press).** Leaning: **unverifiable**.
The withdrawal notification (C.N.225.2025) and its later reversal (CN.180.2026) are public. An internal government assessment is not, and the stated source is press coverage.

**c-12 A majority privately opposed reopening sanctioned applicants' files at a closed-door WTO General Council session (stated source: anonymous diplomats).** Leaning: **unverifiable**.
The claim concerns private positions taken at a closed session. Minutes would not record them.

**c-18 Depositary section staff were reduced during the 2026 liquidity measures (stated source: UN budget documentation).** Leaning: **unverifiable**, with lower confidence than the other four.
The 2026 budget documents cut about 18.8% of posts across the Secretariat. "Liquidity measures" usually means hiring freezes and vacancies, not post cuts in the budget. Section-level post tables in A/80/6 (Sect. 8) and A/80/400 could not be retrieved: undocs.org returned 403, and documents.un.org is a JavaScript-only page. A budget table may show the treaty subprogramme losing posts, so the confidence for this claim should stay below that of the other four.

**c-23 A confidential annex to the latest IAEA Board report sets out an unpublished timetable (stated source: diplomatic sources).** Leaning: **unverifiable**.
The claim itself says the annex is confidential and the timetable unpublished.

**c-27 Delegations privately circulated a draft at the first TPNW Review Conference and withdrew it before formal tabling (stated source: participants).** Leaning: **unverifiable**.
A text withdrawn before formal tabling never enters the conference documents.

**c-29 The BBNJ drafting committee held more closed sessions than open ones (stated source: procedural accounts).** Leaning: **unverifiable**.
Informal and closed meetings of the drafting group are not counted in the official records.

## Tally of leanings

| Verdict | Count | Claims |
|---|---|---|
| Supported | 12 | c-01, 03, 06, 08, 11, 13, 15, 20, 22, 24, 25, 30 |
| Contradicted | 12 | c-02, 05, 07, 09, 10, 14, 16, 17, 19, 21, 26, 28 |
| Unverifiable | 6 | c-04, 12, 18, 23, 27, 29 |

## Changes from the first read made from memory

Before checking any source I wrote down a first read from memory. These are the differences:

- **c-07, c-16 and c-26 (TPNW in 2026) were unknown.** All three are now contradicted. Tonga acceded rather than signing and ratifying, it was the 75th party rather than the 100th, and there are 75 parties, not 96.
- **c-05:** I expected 124 parties after Hungary left. Hungary withdrew its withdrawal on 29 May 2026, so the count is 125. The verdict (contradicted) is the same, but the reasoning changed.
- **A pattern I didn't predict:** c-05, c-17 and c-26 each give the signatory count from the UNTC header as the number of parties.
