# HANDOFF: end-sem exam notes (current state, 1 Nov 2026)

Repo root = the `end sem` folder. All paths below are relative to it. Branch `fixes-nov1` holds the latest work (`main` is the older "first commit").

## What exists

Five subjects, each with 8 end-semester papers (70 marks): Nov/Dec 2022, May/Jun 2023, Nov/Dec 2023, May/Jun 2024, Nov/Dec 2024, May/Jun 2025, Nov/Dec 2025, May/Jun 2026. In-sem (30-mark) papers are not used. All 20 unit PDFs (Units 3 to 6) are built.

| Folder | Subject | Sub-questions | Pages per unit (3 / 4 / 5 / 6) |
|---|---|---|---|
| `Deep Learning/` | Deep Learning | 136 | 30 / 33 / 31 / 26 |
| `Information & Storage Retrieval/` | ISR | 153 | 29 / 31 / 28 / 22 |
| `Mobile Computing - Ele III/` | Mobile Computing | 128 | 27 / 34 / 38 / 27 |
| `Software Project Management/` | SPM | 142 | 32 / 32 / 32 / 30 |
| `Wireless Communication - Ele IV/` | Wireless | 128 | 19 / 28 / 27 / 18 |

Each subject folder contains: the 8 paper PDFs (never edit them), `questions.json` (the data every build reads), `questions_master.md` (generated), four `<Subject>_UnitN_Exam_Notes.pdf`, and `src/` with `unitN.html` (source of truth for each unit) and, for some units, `suppN.html` (the "syllabus supplement", inserted by `build_pdf.py` before the FAQ). Files named `*.before_m26`, `*.before_dedupe` and `questions.before_m26.json` are editing backups. `Mobile Computing - Ele III/src/_archive/` holds old authoring fragments that nothing reads.

Other files: `build_pdf.py`, `template.css` (builder and style; copies in `pipeline/` are kept in sync), `Syllabus_BE-IT-2019.pdf` / `.txt` (SPPU 2019 syllabus), `pipeline/` (spec `PIPELINE.md`, helper scripts, examples, the text of the memory aids and written answers in `content_2026-11-01/`), review reports (`Review_Summary_All_Subjects.md`, `Deep_Learning_and_ISR_May_Jun_2026_update.md`, and `<Subject>/..._review.md` for Mobile Computing, SPM and Wireless).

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

No page may be less than 55% filled except the last page of a unit and the page just before the FAQ. The tail sections (supplement, keywords, revision sheet, write-ready answers) therefore flow without forced page breaks (see the end of `template.css`); the revision sheet may continue onto a second page in some units. Do not add `section-break` or page breaks to short blocks.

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
- Editing backups (`*.before_m26`, `*.before_dedupe`) are still tracked in git; they can be deleted.
