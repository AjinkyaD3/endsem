# HANDOFF: end-sem exam notes (current state, 1 Nov 2026)

Repo root = the `end sem` folder. All paths below are relative to it. Branch `fixes-nov1` holds the latest work (`main` is the older "first commit").

## What exists

Five subjects, each with 8 end-semester papers (70 marks): Nov/Dec 2022, May/Jun 2023, Nov/Dec 2023, May/Jun 2024, Nov/Dec 2024, May/Jun 2025, Nov/Dec 2025, May/Jun 2026. In-sem (30-mark) papers are not used. All 20 unit PDFs (Units 3 to 6) are built.

| Folder | Subject | Sub-questions | Pages per unit (3 / 4 / 5 / 6) |
|---|---|---|---|
| `Deep Learning/` | Deep Learning | 136 | 33 / 37 / 35 / 33 |
| `Information & Storage Retrieval/` | ISR | 153 | 29 / 32 / 29 / 22 |
| `Mobile Computing - Ele III/` | Mobile Computing | 128 | 27 / 34 / 38 / 28 |
| `Software Project Management/` | SPM | 142 | 32 / 32 / 32 / 31 |
| `Wireless Communication - Ele IV/` | Wireless | 128 | 20 / 29 / 28 / 19 |

Each subject folder contains: the 8 paper PDFs (never edit them), `questions.json` (the data every build reads), `questions_master.md` (generated), four `<Subject>_UnitN_Exam_Notes.pdf`, and `src/` with `unitN.html` (source of truth for each unit) and, for some units, `suppN.html` (the "syllabus supplement", inserted by `build_pdf.py` before the FAQ). Files named `*.html.before_m26` are editing backups of the HTML sources (git-ignored; still tracked). `Mobile Computing - Ele III/src/_archive/` holds old authoring fragments that nothing reads.

Other files: `build_pdf.py`, `template.css` (builder and style; `pipeline/template.css` is kept equal to the root copy because the two were identical on `main` and differ now only because the root file was changed on this branch; `pipeline/build_pdf.py` is the older, different copy from `main`), `Syllabus_BE-IT-2019.pdf` / `.txt` (SPPU 2019 syllabus), `pipeline/` (spec `PIPELINE.md`, helper scripts, examples, the text of the memory aids and written answers in `content_2026-11-01/`), review reports (`Review_Summary_All_Subjects.md`, `Deep_Learning_and_ISR_May_Jun_2026_update.md`, and `<Subject>/..._review.md` for Mobile Computing, SPM and Wireless).

## What each unit PDF contains

Cover and contents (one page), syllabus-order index, topics sorted by how often they were asked (PYQ box, definition, explanation, figure, table, numerical, exam tips, model answer, keywords), syllabus supplement (topics in the syllabus never asked), FAQ listing every PYQ, chapter summary, last-minute keywords with likely questions and tips, quick revision sheet, then memory aids, 30-second sketches and two written answers for the two most-asked topics. The Mobile Computing May/Jun 2023 paper prints no topic names for 5 sub-questions; these are flagged `inferred` and shown as "(includes 1 inferred)".

## How to rebuild

Needs Python 3, PyMuPDF (`pip install pymupdf`), Google Chrome (path in `build_pdf.py`) and poppler `pdftotext` for checks.

```
python build_pdf.py master "<subject folder>"
python build_pdf.py unit   "<subject folder>" <3|4|5|6>
python build_pdf.py verify "<subject folder>" <N> <png_dir>   # every question must be found; renders pages
python -I pipeline/helpers/fill.py <png_dir>                  # fill ratio per page
```

Workflow when something changes: edit `questions.json` and/or `src/unitN.html` (never the PDFs), rebuild only the touched units, run `verify`, then run the coverage check (`pipeline/helpers/cover.py`: parses the papers and compares them with `questions.json` and the FAQ of each PDF). Expected: DL 136, ISR 153, MC 128, SPM 142, WC 128 sub-questions; 0 missing, 0 mark mismatches, no question listed in two units.

Helper scripts in `pipeline/helpers/`: `reorder.py` (re-order topics after counts change and renumber figures), `patch_counts.py` (update counts and "Fits" lines when a paper is added), `insert_wr.py` and `insert_index.py` (rewrite the memory-aids section and the syllabus index from `pipeline/content_2026-11-01/` and the tables inside the script), `cover.py`, `fill.py`, `figs.py`, `sheet.py`. Some of them have the scratch folder as an argument and were written for the working session; read the header of each before use.

## Layout rules in force

- Every unit has a one-page revision sheet: it starts on its own page and has a page break after it (`.revision` in `template.css`), and it is tuned per unit with an inline `font-size` on `<section class="revision" id="revision">` so that it fills 60% to 77% of the page. Do not remove that inline size without re-measuring.
- No page may be less than 55% filled except the last page of a unit and the page just before the FAQ. The other tail sections (supplement, keywords, write-ready answers) flow without forced page breaks, and the order of the tail sections (summary S, keywords K, write-ready W, revision R) is chosen per unit so that the page before the revision sheet is not left short: DL5 = S W K R, DL6 = S R K W, ISR3 = K S R W, ISR4 = S W R K, SPM4 and SPM5 = S K W R, SPM6 and WC6 = S R K W, all other units S K R W. The cover rows follow the real order automatically (`SECTION_ORDER` in `build_pdf.py`).
- Measuring: render each page at 30 dpi in gray, count a pixel as ink if its gray value is below 200, take the last ink row above 93% of the page height, fill = that row / page height. On the 20 PDFs only last pages and pages before the FAQ are under 55% (20 pages); the committed `main` PDFs had 43.
- If you change a unit's text and the tail sections move, re-run the measurement. `pipeline/helpers/tailorder.py "<subject folder>" <unit> <order>` re-arranges the tail sections (for example SKRW) and rebuilds the unit, and `pipeline/helpers/finalize_rev.py` re-tunes the revision sheet font per unit (both use the order table above and assume the repository path set at the top of `tailorder.py`).

## Review reports and open items

Verified in this round: coverage and marks for all 20 PDFs; 100 worked numericals in Mobile Computing, SPM and Wireless; claims against RFC 3550, NPCI reports, AMPS, SigFox, LoRaWAN, NFC, Azure DevOps and GeeksforGeeks (mostly search snippets).

Known open items:
- UPI merchant fee (Mobile Computing, Unit 6): announced by NPCI for 15 Oct 2026, reported postponed until after Diwali; the new date and the circular text were not confirmed.
- ISR E-measure: the notes give the formula plus safe wording; the direction used in the Baeza-Yates book (syllabus textbook 1) was not checked.
- Textbook wording (Hughes and Cotterell, Yi-Bin Lin, Singal, Garg) was not checked; 6G material is overview level.
- Written model answers exist for the two most-asked topics per unit (plus extra answers in Deep Learning and ISR); other topics have outlines with mark splits.
- Time advice: Deep Learning uses 1.7 minutes per mark, the other subjects about 1.45 minutes per mark (consistent inside each subject).
- `build_pdf.py verify` prints four "MISSING" lines (Deep Learning Unit 6 May/Jun 2026 Q8 b, ISR Unit 5 May/Jun 2023 Q6 b and Nov/Dec 2023 Q6 b, ISR Unit 6 May/Jun 2026 Q8 b). They are table-wrap artefacts: the text is in the PDF.
- Deep Learning notes contain no code (no past question asked for it).
- `pipeline/helpers/patch_counts.py` needs the data from before a new paper was added (`questions.before_m26.json`, deleted from git). When a new paper is added, copy `questions.json` to `questions.before_m26.json` first.
- The 24 `*.html.before_m26` backups are still tracked in git; they can be deleted.

## DL surprise pack (Nov 2026)

Branch `dl-surprise-pack`. Syllabus-only material for Deep Learning, marked "SYLLABUS ONLY / NOT YET ASKED"; no PYQ topic section, `questions.json` or paper was changed.

- New `Deep Learning/src/supp3.html` (S3.1 GRU vs LSTM with equations and Fig 3.9, S3.2 LSTM variants, S3.3 applications by RNN type), `supp4.html` (S4.1 convolutional AE, Fig 4.11; S4.2 stacked AE, Fig 4.12; S4.3 AE vs VAE vs GAN) and `supp6.html` (S6.1 object detection: tasks table, R-CNN family vs YOLO, IoU, NMS, Figs 6.8-6.9; S6.2 face recognition, Fig 6.10; S6.3 end-to-end ASR with CTC, Fig 6.11; drills S6.4 centrality (Fig 6.12), S6.5 user-based CF, S6.6 IoU (Fig 6.13)). `supp5.html` keeps S5.1-S5.4 and adds S5.5 ResNet vs DenseNet, S5.6 transfer learning in practice, S5.7 RBM and DBN (Fig 5.10), S5.8 CNN output-size drill.
- Each drill: formula, substitution, answer, interpretation, then 2 practice questions with answers. All numbers were recomputed in Python.
- In `unitN.html` only three places changed: one row in the syllabus-order index (also added to `pipeline/helpers/insert_index.py`, which now also carries the DL5 spill-over row), "Possible new question (syllabus only)" rows with Asked = "new" in the likely-questions table, and one full-width "Syllabus only" card at the end of the revision sheet (marked `<!--SURPRISE-->`). Index rows are kept to one line on purpose: with longer rows the PYQ pages re-flow and DL6 page 9 drops to 0.549.
- Checks: verify finds every PYQ (only the known DL6 May/Jun 2026 Q8 b table-wrap line); PYQ topic pages have the same fill as before; no page under 55% except allowed ones (DL3 p26, 18% filled, is the page before the FAQ); revision sheets 0.69 / 0.70 / 0.77 / 0.72 with fonts unchanged; tail order unchanged; `cover.py` DL: 136 of 136, 0 missing, 0 mark mismatches.
- Wider than the literal syllabus text (flagged in the notes): GAN (only as the VAE comparison), object detection and face recognition (extensions of "image classification").
