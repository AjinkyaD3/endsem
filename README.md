# End-sem exam notes (SPPU B.E. IT 2019 pattern, Semester VII)

Study notes built from previous-year end-semester papers (70 marks, 8 papers per subject, Nov/Dec 2022 to May/Jun 2026). One PDF per unit for Units 3 to 6 of two subjects.

## Layout

| Folder | Subject | Questions |
|---|---|---|
| `Mobile Computing - Ele III/` | Mobile Computing (414444 A) | 128 |
| `Wireless Communication - Ele IV/` | Wireless Communication (414445 D) | 128 |

Each subject folder holds the 8 paper PDFs, `questions.json` (every sub-question with unit, topic and marks), `questions_master.md`, the four `*_UnitN_Exam_Notes.pdf` files, a review report and `src/` (HTML source: `unitN.html`, optional `suppN.html`).
Other files: `build_pdf.py` and `template.css` (builder), `Syllabus_BE-IT-2019.pdf/.txt`, `pipeline/` (spec, helper scripts, examples), `HANDOFF.md` (current state) and `Review_Summary_All_Subjects.md`.

Deep Learning, Information & Storage Retrieval and Software Project Management were removed on 29 Nov 2026; they remain in git history (see `HANDOFF.md` to restore them).

## Build

Needs Python 3, PyMuPDF (`pip install pymupdf`) and Google Chrome (path set in `build_pdf.py`).

```
python build_pdf.py master "<subject folder>"            # questions_master.md
python build_pdf.py unit   "<subject folder>" 3          # one unit PDF (3, 4, 5 or 6)
python build_pdf.py verify "<subject folder>" 3 out_png  # check every question is in the PDF, render pages
```

The question papers are the university's; this repository only holds study notes made from them.
