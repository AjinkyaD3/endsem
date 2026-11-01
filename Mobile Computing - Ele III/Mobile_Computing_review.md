# Mobile Computing (414444): review

Papers: 8 (Nov/Dec 2022 - May/Jun 2026), all present. 128 sub-questions; 32 per unit; all in the notes with correct marks. See `Review_Summary_All_Subjects.md` for the cross-subject summary.

## What checks out
- Coverage and marks: 128 of 128, 0 mismatches, none in two units.
- Syllabus Units III-VI: every listed topic has a section. Terms with few hits were checked by hand: "goals/assumptions" of Mobile IP are covered as "requirements" (Topic 4.1); "file systems and consistency" is in supplement S5.1; ODMRP, AODV, MANET vs VANET security are in supplements.
- Numericals: 46 of 46 checked by hand arithmetic; 44 correct, 1 wrong (5G path loss), 1 out of date (UPI fee).
- Claims checked: AMPS channel numbers, CS-4 rate, LTE resource-block figures, Mathis TCP formula, Mobile IP advertisement sizes, GSM figures; GeeksforGeeks agrees on I-TCP / snooping TCP / M-TCP, Mobile IP registration and tunnelling, DSDV / DSR / AODV / ZRP.

## Errors to fix (all fixed in the notes)
| Where | Notes said | Correct | Type |
|---|---|---|---|
| Unit 3, 5G numerical (b) | Free-space loss at 100 m: 23.3 dB at 3.5 GHz, 41.4 dB at 28 GHz | **83.3 dB and 101.4 dB** (20 log10(4*pi*d/lambda)); the 18.1 dB difference was right | Factual error (exam risk if copied) |
| Unit 6, mobile payment numerical | "UPI payments have had zero merchant fee at the time of writing" | Zero fee up to Rs 2,000 and for person-to-person; NPCI announced (circular of 15 Sep 2026) 0.4% on specified person-to-merchant payments above Rs 2,000, capped at Rs 300 from Rs 75,000, flat Rs 5 for some sectors; due 15 Oct 2026 but reported postponed to after Diwali (new date not confirmed; circular text not seen) | Out of date; reworded |
| Unit 3, W-CDMA numerical | "G_p = 314.8 (spreading factor 256 ...) = 25.0 dB" | 25.0 dB belongs to 314.8; SF 256 would be 24.1 dB. Wording is confusing | Minor (not changed) |

## Syllabus topics without a dedicated section
None in Units III-VI. Supplements already exist for Unit IV (AODV, ODMRP, MANET vs VANET, IPv6), Unit V (mobile file systems, HTTP/HTML, mobile databases, WMLScript, WTA) and Unit VI (BlackBerry, Windows Phone). Unit III has no supplement because all its topics were asked.

## Improvements
- Model answers are outlines with mark splits, not text to copy; add written answers for the most repeated questions (Mobile IP 8x, TCP congestion control, GSM architecture, AODV/DSR).
- No mnemonics; suggestions: Mobile IP steps "Discover, Register, Tunnel"; TCP loss reactions "Timeout = back to 1, 3 dup-ACKs = half".
- Windows Phone and BlackBerry are labelled discontinued; add the dates (Windows 10 Mobile 10 Dec 2019, BlackBerry 10 4 Jan 2022).
- Hand-drawn versions of the five largest diagrams (GSM architecture, Mobile IP, DSR, TCP cwnd, WAP stack).

## Not verified
Textbook wording (Yi-Bin Lin, Schiller); the UPI roll-out after 15 Oct 2026; 5G/6G figures beyond overview level.

## May/Jun 2023: topics inferred (added 1 Nov 2026)
The May/Jun 2023 paper prints marking breakdowns, not topic names. I looked at the page images again.
- **Named in print (11 sub-questions), filings confirmed, none changed:** Q1 b (2G standards, 3.2), Q2 b (3G services, 3.3), Q3 a (DSDV, DSR, 4.4), Q4 a (hidden/exposed terminal, mobility, resource constraint, 4.9), Q4 b (tunnelling, encapsulation, reverse tunnelling, 4.2), Q5 b (Indirect TCP, Snooping TCP, 5.5), Q6 b (slow start, fast retransmit, fast recovery, 5.1), Q7 a (mobile OS, 6.1), Q7 b (iOS and Android SDK, 6.2), Q8 a (mobile payment, 6.6), Q8 b (Palm, Symbian, iOS, Android, 6.3).
- **No topic name in print (5 sub-questions), filed by inference:** Q1 a (3.6 LTE architecture), Q2 a (3.5 5G), Q3 b (4.3 agent advertisement and discovery; DHCP 4.5 is the other candidate), Q5 a (5.4 WML and its features), Q6 a (5.2 WAP model and architecture). The printed parts are only "Diagram / Explanation" (and "Features" for Q5 a, "Architecture Diagram" for Q6 a).
- **Made visible:** `questions.json` flags these five as `inferred`; each affected topic's "Asked N times" line now ends "(includes 1 inferred)" in the PYQ box and in the exam box; Unit 3, 4 and 5 covers carry the line "May/Jun 2023 prints no topic names for 5 sub-questions (n in this unit); their topics are inferred".
