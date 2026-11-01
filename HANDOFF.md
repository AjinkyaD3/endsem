# HANDOFF: PYQ exam-notes project (resume in a new chat)

Working folder: `C:\Users\AJINKYA\OneDrive\Desktop\end sem`
Goal: for each of 4 subjects, build one study PDF per unit (Units 3, 4, 5, 6) from previous-year question papers. Notes must be self-contained, so the user can study only from them and score full marks.

## Status

| Subject folder | Units 3-6 | Notes |
|---|---|---|
| `Deep Learning` | **DONE** (26 / 32 / 26 / 24 pages) | All questions verified verbatim. |
| `Information & Storage Retrieval` | **ALL DONE**: Unit 3 (25 pp), Unit 4 (26 pp), Unit 5 (24 pp, 12 topics, 38 Qs), Unit 6 (18 pp, 7 topics, 28 Qs). All Qs verified verbatim. | `questions.json` and `questions_master.md` already exist for all four ISR units. |
| `Software Project Management` | `questions.json` (124 Qs) + `questions_master.md` DONE and verified; **ALL 4 UNIT PDFs DONE: U3 25 pp, U4 23 pp, U5 21 pp, U6 25 pp (verified; N23 Q7 b shows MISSING in verify only because of a PYQ-box column wrap, text is present)** | Topics defined in questions.json (U3: 10, U4: 10, U5: 10, U6: 13 topics). Confirmed: M23 Q4 a stays Unit 4 (topic 4.10), cross-listed to 5.6. |
| `Wireless Communication - Ele IV` | `questions.json` (112 Qs) + `questions_master.md` DONE and verified; **Units 3-6 PDFs TODO** | Topics defined in questions.json (U3: 6, U4: 9, U5: 11, U6: 6). Confirmed: N23 Q4 a stays Unit 4 (4.9), N23 Q7 b stays Unit 6 (6.6); both cross-listed to Unit 5. |

Each subject folder holds 7 papers: `Nov_Dec_2022, May_Jun_2023, Nov_Dec_2023, May_Jun_2024, Nov_Dec_2024, May_Jun_2025, Nov_Dec_2025 .pdf`.

The user was told the rest would take about 2 hours at full quality (about 10-15 min per unit). They were offered three options and **had not chosen yet**:
1. Keep full quality and finish all 10 remaining PDFs.
2. Faster version: shorter notes, fewer diagrams, a quick check of rendered pages.
3. Stop after ISR (units 5 and 6 only).

**User chose option 1 (full quality, all 10) on 2026-10-28.** ISR 5 and 6 are now done; continue with Software Project Management, then Wireless.

## The user's original spec (authoritative)

**Question number → unit mapping:**
- Q1 and Q2 → Unit 3
- Q3 and Q4 → Unit 4
- Q5 and Q6 → Unit 5
- Q7 and Q8 → Unit 6

Sub-parts belong to the parent question's unit. If a paper has a different pattern, or a question mixes two units, do **not** guess: list it under NEEDS CONFIRMATION in `questions_master.md` and ask the user before generating PDFs. The user answered "ask once per subject".

**Rules:**
- Questions are copied word for word, including the paper's typos.
- Never skip a question, including one-time ones.
- No Unicode sub/superscripts; use `<sub>`/`<sup>`.
- No half-empty pages.
- Technical content must be correct. Say so in the final report if unsure.
- Work one unit at a time and verify before moving on.

**Per topic, in this order:**
1. PYQ box (all verbatim questions, paper, marks, ★ for repeats, repeat count).
2. Definition box.
3. Explanation, with steps for processes.
4. Real-life example.
5. SVG diagram with caption "Fig X.Y".
6. Comparison table.
7. Advantages, disadvantages, applications.
8. Formulas and one solved numerical.
9. "Important for exam" box.
10. Model answer(s), sized to the marks asked (5M / 7M / 9M versions where marks differ across years).
11. Keyword chips.

**Per unit PDF:**
- Cover and contents on one page, topics sorted by repeat frequency with priority tags.
- Topics.
- FAQ listing every PYQ of the unit.
- Chapter summary.
- One-page revision sheet.
- Last-minute keywords, "most likely questions" table, and exam-writing tips.

**Final report per unit:** page count, topic count, question count, and anything uncertain.

## Tooling

All of this already exists in the folder.

- `template.css`: light A4 print theme. It contains the classes `.box .pyq/.def/.example/.exam/.formula/.numerical/.note`, `.answer`, `.chips/.chip`, `.pc .good/.bad/.use`, `.cols2/.cols3`, `ol.steps`, `figure.fig`, `pre.code`, `.rv` revision cards, `.kw-list`.
- `build_pdf.py` (needs Python with PyMuPDF; Chrome is at `C:\Program Files\Google\Chrome\Application\chrome.exe`). Run from the `end sem` folder:
  - `python build_pdf.py master "<Subject folder>"` writes `questions_master.md`.
  - `python build_pdf.py unit "<Subject folder>" <3|4|5|6>` writes `<prefix>_Unit<N>_Exam_Notes.pdf`. It builds twice so the contents page has real page numbers.
  - `python build_pdf.py verify "<Subject folder>" <N> [png_dir]` checks that every question of that unit is found verbatim (via `pdftotext`), warns about Unicode sub/superscripts, and optionally renders page PNGs.
- Per subject: `<Subject>/questions.json` (data) and `<Subject>/src/unit<N>.html` (body-only HTML).
- `questions.json` format:
  - `subject`, `file_prefix`, `course`, `papers` (codes N22, M23, N23, M24, N24, M25, N25).
  - `units` → `{ "3": { title, topics: {"3.1": name, ...} } }`.
  - `questions`: each item has `paper, q ("Q1 a"), marks, topic, text` and optionally `also: [topic ids]` and `note`.
  - `notes`: placement notes and typo list.
- `src/unitN.html` placeholders:
  - `<!--COVER-->` and `<!--TOC-->` at the top.
  - `<!--TOPIC x.y-->` for each topic. It auto-generates the heading, priority tag and PYQ box. Write topic bodies in priority order (highest repeat count first).
  - `<!--FAQ-->`, then sections with `id="summary"`, `id="revision"` (class `revision`) and `id="keywords"` (class `section-break`). These ids are required by the contents page.
  - Start each file with the shared `<svg width="0" ...><defs>` marker block (ids `ar, arb, arr, arg`). Copy it from an existing unit file, e.g. `Information & Storage Retrieval/src/unit4.html`.
- The best template to copy for structure is `Information & Storage Retrieval/src/unit4.html` (or any Deep Learning unit).

**Environment (Windows):**
- `pdftotext` is available.
- `pdftoppm` is NOT available; use PyMuPDF instead.
- Scratch helper scripts lived in the temp scratchpad and may be gone. Recreate them:
  - `render.py`: PDF → PNG with PyMuPDF.
  - `sheet.py`: contact sheet of all pages in one PNG, the fast way to spot half-empty pages.
  - `figcrop.py`: crop the region above a "Fig x.y" caption to check a diagram.
- Run Python that reads PDFs with `python -I`.

## Workflow that worked (per subject)

1. Render the 7 paper PDFs to PNG and **read the images** (the text layer is messy because of watermarks). Check for pattern differences before anything else.
2. Write `questions.json` verbatim. Mark `also` for combined questions. Keep the paper's typos.
3. Run `build_pdf.py master`. Report any NEEDS CONFIRMATION items to the user and wait for an answer.
4. Print topic order and repeat counts, and compute every worked numerical by script before writing it.
5. Write `src/unitN.html`, build, verify, make a contact sheet, crop and inspect every new diagram, fix, rebuild.
6. Repeat for each unit. At the end, regenerate the master file and give the final report.

## Pitfalls learned

- SVG text labels often overlap lines or run past boxes. Check every diagram by cropping it.
- Don't use emoji or Unicode superscript characters inside SVG (`²`, `⁻` etc.). Use `<tspan dy=... font-size=8>` instead.
- Keep revision-sheet and keyword pages reasonably full; add formula and number cards if a page is half empty.
- Mixed questions: file them under the unit given by the Q-number mapping, then cross-list them with `also`. Add a note in `questions.json`.

## Remaining work (concrete)

**ISR Unit 5 (Web Searching)**: topics in priority order, already defined in `questions.json`:
- 5.1 Web Scraping (7×)
- 5.2 Crawler-Indexer Architecture (5×)
- 5.3 Page Ranking (5×)
- 5.4 Requests Module and Beautiful Soup (5×)
- 5.5 Search Engine Mechanism (4×)
- 5.6 Web Crawler role, strategies, components (4×)
- 5.7 Searching the Web (2×)
- 5.8 Centralized vs Distributed search engine architecture (2×)
- 5.9 Crawling and Web Directories (2×)
- 5.10 Characterizing the Web (2×)
- 5.11 Challenges in Web Searching (2×)
- 5.12 Hyperlinks (1×)

Useful content:
- Python `requests` + `BeautifulSoup` code (use `<pre class="code">`).
- PageRank worked example: 3 nodes A→B,C; B→C; C→A with d = 0.85 converges to A 0.388, B 0.215, C 0.397.

**ISR Unit 6 (Recommenders and XML retrieval)**: topics in priority order:
- 6.1 Content-based recommendation (9×)
- 6.3 Collaborative vs content-based filtering (5×)
- 6.4 Text-centric vs data-centric XML retrieval (5×)
- 6.5 Vector Space Model for XML retrieval (4×)
- 6.2 Recommender + collaborative filtering (3×)
- 6.6 Challenges in XML retrieval (1×)
- 6.7 Semantic Web (1×)

**Software Project Management and Wireless Communication**: nothing done. Render the papers and read them first. These two subjects may have different patterns, so check against the Q-number mapping and flag anything odd.

## Uncertain points to mention in the final report

- ISR E-measure: the formula E = 1 − (1+b²)/(b²/r + 1/P) is used. Textbooks word the direction of b differently, and the notes say so.
- ISR MULTOS query syntax and the commercial DBMS vendor package details are from memory; the query syntax is marked "illustrative".
- DL Unit 6: ASR and GCN details are standard textbook level.
- No syllabus file or pre-sorted topic file was provided, so topics were grouped from the question text.


## Progress log (2026-10-28, second session)

- ISR Units 5 and 6 done and verified (24 and 18 pages).
- SPM and Wireless: papers read, `questions.json` + `questions_master.md` written and word-checked against the PDF text layer. The three mismatched questions were confirmed by the user (keep in Q-number unit, cross-list).
- SPM Unit 3 done (25 pp). Pattern used: write `src/_u3a.html`/`_u3b.html` with placeholders `@@FPB@@` etc., generate network/curve SVGs with `src/_figs3.py`, concatenate into `src/unit3.html`. Fig numbering follows order of appearance, not topic number.
- Helper scripts (recreate in scratchpad if gone): `sheet.py` (contact sheet via PyMuPDF; Pillow is NOT installed), `fill.py` (fill ratio per page, flags half-empty pages), `figs.py` (crops each "Fig x.y" caption region for visual checks).
- Where a topic list mentions a typical textbook framework (Hughes and Cotterell for SPM) the notes follow it; mention in the final report that no syllabus/textbook was supplied.


## FINAL STATUS (2026-10-28): ALL 16 UNIT PDFs DONE

- Deep Learning U3-6; ISR U3-6 (25/26/24/18 pp); SPM U3-6 (25/23/21/25 pp); Wireless U3-6 (17/22/25/17 pp). Every unit verified 100% verbatim except SPM U6 where verify flags N23 Q7 b only because of a PYQ-box column wrap (text present).
- `questions_master.md` regenerated for all four subjects.
- Uncertain points for the final report: SPM follows Hughes and Cotterell-style frameworks (risk identification framework, control types are textbook-dependent); Wireless RT Wi-Fi and SPEED, 6G items (STAR-RIS, HMIMOS, quantum for 6G) are overview level; NIST PQC FIPS numbers 203/204/205.


## Mobile Computing - Ele III (added 2026-10-31)

- New subject folder `Mobile Computing - Ele III` with **8 papers** (N22, M23, N23, M24, N24, M25, N25, **M26 = May/Jun 2026**). 128 Qs, 32 per unit. `questions.json` + `questions_master.md` done and word-checked; user confirmed: N23 Q5 b (new mobile IP protocol requirements) stays Unit 5 (5.12) cross-listed to 4.1; M23 prints only marks-breakdown lines without topic names (filed by slot/marks inference; Q3 b kept under 4.3 agent discovery).
- Source parts: `src/_head.html` + `_uNa/_uNb/_uNc.html` concatenated into `src/unitN.html` (`cat _head.html _u3a.html ... > unit3.html`).
- Unit 3 DONE (25 pp, 8 topics), Unit 4 DONE (27 pp, 9 topics), Unit 5 DONE (31 pp, 12 topics); all 32/32 verbatim.
- Unit 6 DONE (25 pp, 8 topics). **ALL 4 MOBILE COMPUTING UNIT PDFs DONE (2026-10-31)**: U3 25 pp, U4 27 pp, U5 31 pp, U6 25 pp; every unit 32/32 questions verbatim; `questions_master.md` regenerated.
- Uncertain / textbook-dependent points for the report: HarmonyOS details (kernel evolution, ArkTS); Mobile IP numbers follow RFC 5944/2003/2004/2784/3024; WTP class and M-TCP / Snooping / I-TCP descriptions follow Schiller-style textbook; 5G / 4G rates are ITU targets; illustrative numerical inputs (memory footprints, bank costs, IPC times) are labelled as assumed; unit titles and topic grouping inferred (no syllabus); M23 topic-less sub-parts filed by slot/marks inference (user confirmed).


## Syllabus supplements (added 2026-10-31)

Official syllabus saved as `Syllabus_BE-IT-2019.pdf/.txt`. Every syllabus item of Units III-VI was keyword-audited against the unit notes; gaps were added as a **"Syllabus supplement"** section (topics tagged "Syllabus only", placed before the FAQ, own contents row) via `src/suppN.html`, which `build_pdf.py` inserts before `<!--FAQ-->` automatically (`template.css` has `.prio.p5`, `.supp-intro`, `h3.supp`).

- Mobile Computing: U4 (AODV, ODMRP, IPv6/Mobile IPv6/DHCPv6, MANET vs VANET + VANET security; also the "requirements for Mobile IP" note in 4.1), U5 (mobile file systems, HTTP/HTML for wireless access, mobile databases, WMLScript + WTA), U6 (BlackBerry and Windows Phone SDKs). Pages now 25 / 33 / 35 / 26.
- Wireless: U4 (traditional WAP environment, Thread, RTCP, RTSP) -> 26 pp.
- ISR: U3 (starting points, document context), U4 (spatial access methods, trends), U5 (user interfaces, trends) -> 27 / 29 / 26 / 18 pp.
- SPM: U3 (risk assessment, planning and control, tools SpiraPlan / Risk Management Studio / GRC Cloud, Online Shopping case study), U4 (cost management 4 steps, partial completion reporting, TFS + Ansible + Git case study, contract management), U5 (instruction in best methods, stress/health/safety, ethics, decision making, team structures, coordination dependencies, communication genres/plans, team-building case study), U6 (Azure DevOps extensibility) -> 29 / 27 / 28 / 27 pp.
- Deep Learning: audit found no gaps (NLP is topic 6.3).
- Caveats: audit is keyword based (an item counted as covered if mentioned 3 or more times); tool descriptions for Risk Management Studio / GRC Cloud are typical-feature level; SPM U5 follows Hughes and Cotterell.

## Update 2026-11-01: 8th paper (May/Jun 2026) and review

- All five subjects now have 8 end-sem papers (May/Jun 2026 was missing for Deep Learning, ISR, SPM, Wireless; found in the Drive folder `BE / 2019 Pattern` and `Endsem_pyq.zip`). Counts: DL 136, ISR 153, Mobile Computing 128, SPM 142, Wireless 128 sub-questions. In-sem (30-mark) files in the Drive folder are NOT used.
- New SPM topics 4.11, 5.11, 5.12, 6.14 (the duplicate "syllabus only" supplements were merged into them; `supp6.html` was removed).
- Review reports: `Review_Summary_All_Subjects.md`, `<Subject>/..._review.md`, `Deep_Learning_and_ISR_May_Jun_2026_update.md`.
- New helpers in `pipeline/helpers/`: `reorder.py <subject dir>` (re-orders topic blocks by the build's ranking, strips the last separator, renumbers figures incl. supplements), `patch_counts.py <subject dir>` (needs `questions.before_m26.json` as the "old" data; updates asked counts, Fits lines, revision cards, likely-question rows), `cover.py` (coverage/marks cross-check; run `python -I cover.py <scratch dir> <end sem dir> [tags]`).
- Back-up copies left in each `src/`: `*.before_m26`, `*.before_dedupe`, and `questions.before_m26.json`. Delete when no longer needed.
- When a new paper is added: add questions to `questions.json`, run `patch_counts.py`, fix descriptive counts by hand (e.g. "(5x)" forms), run `reorder.py`, rebuild all four units, then `verify` and `fill.py`.

## Update 2026-11-01 (second round): tips, write-ready answers, syllabus index
- Every unit PDF (20) now ends with a section "Memory aids, 30-second sketches and write-ready answers" (2 finished answers for the two most-asked topics of the unit). The text lives in `pipeline/content_2026-11-01/{dl,isr,mc,spm,wc}.py`; `pipeline/helpers/insert_wr.py <scratch dir>` writes it into `src/unitN.html` between `<!--WR-START-->` and `<!--WR-END-->` (re-runnable). NOTE: for Mobile Computing the partial files `_u*.html` were NOT updated; edit `unitN.html` directly.
- Every unit starts with a "Syllabus-order index" table (`pipeline/helpers/insert_index.py`, markers `<!--IDX-START-->`/`<!--IDX-END-->`).
- New syllabus supplements: ISR S4.3 (time series, colour images), S5.3 (indices, browsing, meta-searchers), new `supp6.html` (S6.1 basic XML, S6.2 evaluation of XML retrieval); SPM S4.4 (visual project management), S4.5 (four features of a status report).
- Final check: 136 / 153 / 128 / 142 / 128 sub-questions (DL / ISR / MC / SPM / WC) all present with correct marks.
