# HANDOFF: end-sem exam notes (current state, 29 Nov 2026)

Repo root = the `end sem` folder. All paths below are relative to it. `main` holds the latest work (pushed to GitHub).

## What exists

Two subjects, each with 8 end-semester papers (70 marks): Nov/Dec 2022, May/Jun 2023, Nov/Dec 2023, May/Jun 2024, Nov/Dec 2024, May/Jun 2025, Nov/Dec 2025, May/Jun 2026. In-sem (30-mark) papers are not used. All 8 unit PDFs (Units 3 to 6) are built.

| Folder | Subject | Sub-questions | Pages per unit (3 / 4 / 5 / 6) |
|---|---|---|---|
| `Mobile Computing - Ele III/` | Mobile Computing | 128 | 32 / 39 / 46 / 34 |
| `Wireless Communication - Ele IV/` | Wireless | 128 | 22 / 34 / 32 / 21 |

Removed subjects: Deep Learning, Information & Storage Retrieval and Software Project Management were deleted on 29 Nov 2026 (commit `d2539a9`). They are still in git history; restore one with `git checkout e6272f9 -- "Deep Learning"` (same for `"Information & Storage Retrieval"` and `"Software Project Management"`). Restoring the DL surprise pack material needs commit `2216a39` instead of `e6272f9`. Notes about them in `Review_Summary_All_Subjects.md`, `Deep_Learning_and_ISR_May_Jun_2026_update.md` and the helper scripts are kept for that case.

Each subject folder contains: the 8 paper PDFs (never edit them), `questions.json` (the data every build reads), `questions_master.md` (generated), four `<Subject>_UnitN_Exam_Notes.pdf`, a `<Subject>_review.md` report, and `src/` with `unitN.html` (source of truth for each unit) and, for some units, `suppN.html` (the "syllabus supplement", inserted by `build_pdf.py` before the FAQ). A few `*.html.before_m26` editing backups are still tracked; they can be deleted. `Mobile Computing - Ele III/src/_archive/` holds old authoring fragments that nothing reads.

Other files: `build_pdf.py`, `template.css` (builder and style; `pipeline/template.css` is kept equal to the root copy; `pipeline/build_pdf.py` is an older, different copy), `Syllabus_BE-IT-2019.pdf` / `.txt` (SPPU 2019 syllabus), `pipeline/` (spec `PIPELINE.md`, helper scripts, examples, the text of the memory aids and written answers in `content_2026-11-01/`), `Mobile Computing - Ele III/IMPROVEMENT_PLAN.md` (the Nov 2026 rewrite, below).

## What each unit PDF contains

Cover and contents (one page), syllabus-order index, topics sorted by how often they were asked (PYQ box, definition, explanation, figure, table, numerical, exam tips, model answer, keywords), syllabus supplement (topics in the syllabus never asked), FAQ listing every PYQ, chapter summary, last-minute keywords with likely questions and tips, quick revision sheet, then memory aids, 30-second sketches and two written answers for the two most-asked topics. The Mobile Computing May/Jun 2023 paper prints no topic names for 5 sub-questions; these are flagged `inferred` and shown as "(includes 1 inferred)".

## Mobile Computing rewrite (28-29 Nov 2026, four passes)

Done after an outside review; details and every correction are in `Mobile Computing - Ele III/IMPROVEMENT_PLAN.md`.
- Technical fixes: 5G 1 ms / 20 Gb/s are targets and peak theoretical values; Snooping TCP fails only with encrypted TCP headers (IPsec), not HTTPS; M-TCP sets rwnd = 0 (cwnd unchanged); mobile OS uses little or no disk swap (compressed RAM), not "no swap".
- Every PYQ topic's model-answer box is now a complete written answer (bold lead-ins, numbered steps with reasons, example, pros and cons, "Suggested split" line) instead of a mark-split outline, and its definition box is rewritten in short sentences. Only 3.7 and 5.12 (asked once) still have outlines. The former write-ready answers (3.1, 3.5, 4.1, 4.2, 5.5, 5.6, 6.1, 6.2) were moved into their topic boxes; the "Write-ready answers" heading at the end of each unit now holds a one-line pointer. 5.7 has its own comparison answer with a "which to use when" table.
- Unit 4 uses one running Mobile IP example (MN 192.0.2.10, HA 192.0.2.1, COA 198.51.100.1, CN 203.0.113.20).
- `supp5.html`: S5.1 (file systems, Coda), S5.3 (mobile databases) and S5.4 (WMLScript and WTA) gained "Model answer (syllabus topic, not yet asked)" boxes.
- Legacy platforms (Palm OS, Symbian, BlackBerry, Windows Phone, WAP) are labelled legacy.
- Final pass (second outside review): fixes for FR1 range, NOMA / full-duplex as emerging, 5G count double-counting, GRE overhead, MTU with DF bit, Snooping TCP wording, Mathis estimate, mobile-transaction ACID; small subpoints added only where missing (hard vs soft handover, SC-FDMA uplink reason, 5G core roles, deregistration and registration expiry, stale DSR caches, flow vs congestion vs error control, why 3 duplicate ACKs, I-TCP proxy crash, persist timer, WTP class examples, SACK example, strong vs weak mobility, constraint and threat tables in Unit 6, authentication vs authorisation). The duplicate "If asked: answer plan" boxes of S5.1, S5.3, S5.4 were removed (their model answers carry the split).
- Written by Sonnet helpers (one per unit, source only), reviewed and corrected, then built and checked: 32/32 questions found in every unit; revision sheets one page.

## Wireless Communication rewrite (29 Nov 2026)

Same approach as Mobile Computing, in one pass (Sonnet helper per unit plus one for `supp4.html`, then review, build, verify).
- Every topic asked 2 or more times now has a complete written answer in its model-answer box (4.8, 4.9 and 6.6, asked once, keep outlines). The former write-ready answers (3.1, 3.3, 4.1, 4.4, 5.1, 5.2, 6.1, 6.3) were moved into their boxes; the "Write-ready answers" heading holds a pointer.
- Never-asked syllabus topics got "Model answer (syllabus topic, not yet asked)" boxes: 5.9 molecular communication, 5.10 distributed ledger, 5.11 WEP and WPA2 (their boxes keep the Nov/Dec 2023 "Fits" line), and S4.1 to S4.4 in `supp4.html` (their duplicate "If asked: answer plan" boxes were removed).
- Definitions simplified for all those topics.
- Accuracy: 6G technologies (quantum, STAR-RIS, HMIMOS), molecular communication and IDMA labelled research; WAP, WEP, AMPS labelled legacy; 5G 20 Gb/s / 1 ms called IMT-2020 targets (also in the Unit 6 summary and revision sheet); "unbreakable" quantum keys, "secure" Li-Fi / NFC and similar absolutes softened; MIMO capacity marked ideal; GSM roaming exposes Kc over SS7; PQC with FIPS 203 / 204 / 205 (Aug 2024); 1024-QAM is Release 17; Unit 6 revision-sheet figure labels 6.4 / 6.5 corrected.
- Layout: three pre-FAQ pages spilled to a few lines; fixed by trimming table rows and "Suggested split" lines of the last answer in WC3 (IDMA), WC4 (S4.4 RTSP) and WC5 (5.11). Result 22 / 34 / 32 / 21 = 109 pages (was 96); 32/32 questions found per unit; revision sheets one page.

## How to rebuild

Needs Python 3, PyMuPDF (`pip install pymupdf`), Google Chrome (path in `build_pdf.py`) and poppler `pdftotext` for checks.

```
python build_pdf.py master "<subject folder>"
python build_pdf.py unit   "<subject folder>" <3|4|5|6>
python build_pdf.py verify "<subject folder>" <N> <png_dir>   # every question must be found; renders pages
python -I pipeline/helpers/fill.py <png_dir>                  # fill ratio per page
```

Workflow when something changes: edit `questions.json` and/or `src/unitN.html` (never the PDFs), rebuild only the touched units, run `verify`, then run the coverage check (`pipeline/helpers/cover.py`: parses the papers and compares them with `questions.json` and the FAQ of each PDF). Expected: MC 128, WC 128 sub-questions; 0 missing, 0 mark mismatches, no question listed in two units.

Helper scripts in `pipeline/helpers/`: `reorder.py` (re-order topics after counts change and renumber figures), `patch_counts.py` (update counts and "Fits" lines when a paper is added), `insert_wr.py` and `insert_index.py` (rewrite the memory-aids section and the syllabus index from `pipeline/content_2026-11-01/` and the tables inside the script), `cover.py`, `fill.py`, `figs.py`, `sheet.py`, `tailorder.py`, `finalize_rev.py`. Some of them have the scratch folder as an argument and were written for the working session, and some still list the removed subjects; read the header of each before use.

## Layout rules in force

- Every unit has a one-page revision sheet: it starts on its own page and has a page break after it (`.revision` in `template.css`), and it is tuned per unit with an inline `font-size` on `<section class="revision" id="revision">` so that it fills 60% to 77% of the page. Do not remove that inline size without re-measuring.
- No page may be less than 55% filled except the last page of a unit and the page just before the FAQ (Mobile Computing Unit 6 page 29 is that page, 27% filled). The other tail sections (supplement, keywords, write-ready answers) flow without forced page breaks, and the order of the tail sections (summary S, keywords K, write-ready W, revision R) is chosen per unit so that the page before the revision sheet is not left short: WC6 = S R K W, all other units S K R W. The cover rows follow the real order automatically (`SECTION_ORDER` in `build_pdf.py`).
- Measuring: render each page at 30 dpi in gray, count a pixel as ink if its gray value is below 200, take the last ink row above 93% of the page height, fill = that row / page height.
- If you change a unit's text and the tail sections move, re-run the measurement. `pipeline/helpers/tailorder.py "<subject folder>" <unit> <order>` re-arranges the tail sections (for example SKRW) and rebuilds the unit, and `pipeline/helpers/finalize_rev.py` re-tunes the revision sheet font per unit (both use the order table above and assume the repository path set at the top of `tailorder.py`).

## Review reports and open items

Verified: coverage and marks for all 8 PDFs; worked numericals in Mobile Computing and Wireless; claims against RFC 3550, RFC 5944, NPCI reports, AMPS, SigFox, LoRaWAN and NFC (mostly search snippets).

Known open items:
- UPI merchant fee (Mobile Computing, Unit 6): announced by NPCI for 15 Oct 2026, reported postponed until after Diwali; the new date and the circular text were not confirmed.
- Textbook wording (Yi-Bin Lin, Singal, Garg) was not checked; 6G material is overview level.
- Time advice: about 1.45 minutes per mark in both subjects.
- `pipeline/helpers/patch_counts.py` needs the data from before a new paper was added (`questions.before_m26.json`). When a new paper is added, copy `questions.json` to `questions.before_m26.json` first.
