# Mobile Computing notes: improvement plan (28 Nov 2026)

Branch: `mc-improvements` (from `dl-surprise-pack`). Nothing committed yet.

Based on an outside review of the four unit PDFs. Kept: simpler language, full written answers
instead of outlines, technical fixes, one running Mobile IP example. Dropped: the reviewer's 54
extra questions, topics outside the 2019 syllabus (Tahoe/Reno/NewReno, activity lifecycle,
SDK vs API vs IDE, NFC/QR/UPI comparison, slicing, SA vs NSA), two versions of every diagram,
mock papers. Goal: about 127 -> 145 pages, not 200.

## Phase 1: technical fixes (DONE 28 Nov)

- Unit 3: 5G "1 ms" and "20 Gb/s" now called targets / peak theoretical (definition, URLLC figure,
  4G-vs-5G table, generations table, advantages, example, chapter summary, revision sheet).
- Unit 5: Snooping TCP fails only if TCP headers are encrypted (IPsec); HTTPS/TLS is fine.
  M-TCP advertises receiver window (rwnd) = 0; cwnd is not changed.
- Unit 6: "no swap" -> "little or no disk swap (compressed RAM / zRAM)" (7 places);
  "one foreground app" -> "usually one main foreground app (split-screen possible)".
- Rebuilt U3, U5, U6: page counts unchanged (27 / 38 / 28), 32/32 questions found in each,
  revision sheets one page (fill 67% / 63% / 67%), no new short pages.

## Phase 2: full written answers for topics asked 3+ times (DONE 29 Nov)

Written by 4 Sonnet helpers (one per unit, source edits only), reviewed and corrected, then built
and checked. Corrections made in review: agent advertisements "at most" once per second; HarmonyOS
kernel (Linux + LiteOS in early phone versions); Windows Phone CE then NT kernel; Palm OS RAM
wording; UPI collect-request tip; 3G IMT-2000 rates are targets, not peaks; removed "10 to 500
times 3G"; fast-recovery definition; RTO example notes RFC 6298 1 s minimum; WAP 2.0 = XHTML MP over
HTTP/TCP. Result: pages 30 / 36 / 41 / 30 = 137 (was 127); 32/32 questions found in every unit;
revision sheets one page (67 / 65 / 63 / 67%); only pre-FAQ and last pages under 55%.

Original plan:

Already written (leave as is): 3.1, 3.5, 4.1, 4.2, 5.7 (I-TCP + Snooping, M-TCP), 6.1, 6.2.

To write (15), Units 4 and 5 first:

| Unit | Topic | Times asked |
|---|---|---|
| 4 | 4.3 Agent advertisement and discovery | 5 |
| 4 | 4.4 DSDV and DSR routing | 4 |
| 5 | 5.1 Slow start, fast retransmit, fast recovery | 4 |
| 5 | 5.2 WAP model and architecture | 4 |
| 5 | 5.3 WAP protocol stack (incl. WTP) | 3 |
| 5 | 5.8 Traditional TCP: mechanisms, pros and cons | 3 |
| 5 | 5.10 WAP web access vs traditional web; mobile WWW architecture | 3 |
| 3 | 3.4 4G: working, specifications, advantages | 6 |
| 3 | 3.3 3G wireless networks | 4 |
| 3 | 3.2 2G / 2.5G and standards | 3 |
| 3 | 3.6 LTE network architecture | 3 |
| 6 | 6.6 Mobile payment system: types and security | 5 |
| 6 | 6.3 Palm OS, Symbian, iOS, Android (short notes) | 4 |
| 6 | 6.5 Comparison of mobile OSs | 3 |
| 6 | 6.7 M-Commerce: framework, pros, cons, security | 3 |

How:
- Replace each topic's outline "model answer" IN PLACE with a complete answer you can write
  straight down, sized to the marks. No new sections.
- Rewrite that topic's definition in short sentences (2-3 sentences, abbreviations expanded).
- Unit 4: one running example for 4.1-4.3 (MN home 192.0.2.10, HA 192.0.2.1,
  FA/CoA 198.51.100.1, CN 203.0.113.20).
- Unit 6: label Palm OS, Symbian, BlackBerry, Windows Phone as legacy/historical.
- Per unit: build, verify (32/32), fill.py (no page < 55% except last and pre-FAQ),
  re-tune revision sheet with `pipeline/helpers/finalize_rev.py` if it moves, re-check tail order.

Time: about 2.5 h done in one session, or about 1-1.5 h with one helper per unit in parallel.

## Phase 3 (DONE 29 Nov)

Full answers for 11 topics asked twice (3.8, 4.5-4.9, 5.4, 5.9, 5.11, 6.4, 6.8; 5.5 and 5.6 already
had write-ready answers) and model-answer boxes for the never-asked syllabus topics S5.1 (file systems,
Coda), S5.3 (mobile databases), S5.4 (WMLScript and WTA). Review fixes: RTO back-off values vs
retransmission times; MIMO TDD wording and user count; binding warning goes from the old FA to the
HA; WMLScript answer points to the example above instead of repeating it (removed a 16% pre-FAQ page).
Result: pages 31 / 38 / 45 / 32 = 146; 32/32 questions found per unit; revision sheets one page
(67 / 65 / 63 / 67%). Unit 6 page 26 (before the FAQ) is 27% full: allowed by the layout rules.

Original Phase 3 plan:

- Full answers for the 13 topics asked twice (3.8, 4.5-4.9, 5.4-5.6, 5.9, 5.11, 6.4, 6.8).
- Full answers for syllabus topics never asked: mobile file systems and consistency,
  mobile databases, WMLScript, WTA. About 2 h.

## Open issue (not caused by this work)

The `Deep Learning/`, `Information & Storage Retrieval/` and `Software Project Management/`
folders are missing from disk (90 tracked files shown as deleted). They are still in git;
`git restore "Deep Learning" "Information & Storage Retrieval" "Software Project Management"`
brings them back. Ask the user before restoring.

## Phase 4: final refinement after a second outside review (DONE 29 Nov)

Technical fixes (FR1, NOMA / full-duplex, 5G count, GRE overhead, MTU / DF, Snooping wording, Mathis,
ACID); write-ready answers moved into topic boxes for 3.1, 3.5, 4.1, 4.2, 5.5, 5.6, 6.1, 6.2 with
simplified definitions; new 5.7 comparison answer; small subpoints added only where missing (see
HANDOFF). Review fixes on helper output: I-TCP long-disconnection cell. Layout: removed duplicate
answer-plan boxes in supp5 to stop a 10% pre-FAQ page. Result: 32 / 39 / 46 / 34 = 151 pages;
32/32 questions found per unit; revision sheets one page.
