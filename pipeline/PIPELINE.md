# PYQ exam-notes pipeline (reuse for a new subject)

Goal: for one subject folder holding 7 previous-year papers (PDF), produce one study PDF per unit (Units 3, 4, 5, 6), self-contained enough to score full marks.

Start a new chat with: "Read `end sem/pipeline/PIPELINE.md` and run it for subject X (folder `...`)". Also read `HANDOFF.md` for the user's authoritative spec.

## 0. Inputs and rules (user's spec)
- Subject folder with `Nov_Dec_2022, May_Jun_2023, Nov_Dec_2023, May_Jun_2024, Nov_Dec_2024, May_Jun_2025, Nov_Dec_2025 .pdf`.
- Q-number to unit: Q1,Q2 = Unit 3; Q3,Q4 = Unit 4; Q5,Q6 = Unit 5; Q7,Q8 = Unit 6. Sub-parts follow the parent question.
- If a question's content belongs to another unit, or the pattern differs: put it in `needs_confirmation`, ASK the user once per subject (all items in one AskUserQuestion), then follow the answer. Users so far chose: keep in Q-number unit and cross-list with `also`.
- Questions verbatim, typos kept. Never skip a question. No Unicode sub/superscripts (use `<sub>/<sup>`). No half-empty pages. Verify technically. Work one unit at a time.
- Per topic order: PYQ box (auto) > Definition > Explanation/steps > Example > SVG "Fig X.Y" > comparison table > pros/cons/applications > formulas + ONE solved numerical > "Important for exam" box > model answer (marks-sized, 5/7/9M versions) > keyword chips.
- Per unit PDF: cover+contents, topics (highest repeat first), FAQ (auto), chapter summary, 1-page revision sheet, last-minute keywords, most-likely-questions table, exam tips.
- Final report per unit: pages, topics, questions, uncertainties.

## 1. Tooling in this folder
- `build_pdf.py`, `template.css` (copy to the `end sem` root; Chrome at `C:\Program Files\Google\Chrome\Application\chrome.exe`, PyMuPDF installed; Pillow is NOT installed; `pdftotext` available, `pdftoppm` not).
  - `python build_pdf.py master "<Subject folder>"` -> `questions_master.md`
  - `python build_pdf.py unit "<Subject folder>" <3|4|5|6>` -> `<prefix>_Unit<N>_Exam_Notes.pdf`
  - `python build_pdf.py verify "<Subject folder>" <N> [png_dir]` -> checks every question verbatim, warns on Unicode sub/superscripts, renders pages.
- `helpers/sheet.py <png_dir> <out.png> <cols>` contact sheet; `helpers/fill.py <png_dir>` fill ratio per page (flags half-empty, below about 0.5); `helpers/figs.py <pdf> <out_prefix>` crops every "Fig x.y" for visual checks. Copy to the session scratchpad. Run with `python -I`.
- `examples/` = real examples: `questions_example.json` (schema), `unit_html_example.html` (full unit body), `figs_generator_example.py` (Python SVG generators for network/curve figures).

## 2. Steps per subject
1. Render 7 papers to PNG (PyMuPDF, 80 dpi) and READ the images (text layer is scrambled by watermarks). Check pattern against the Q mapping.
2. Write `<Subject>/questions.json`: `subject, file_prefix, course, papers{N22,M23,N23,M24,N24,M25,N25}, units{3..6:{title,topics{"3.1":name}}}, questions[{paper,q:"Q1 a",marks,topic,text,also?,note?}], needs_confirmation[], notes[]`. Group topics from question text; combined questions go under the first topic asked with `also`. Generate it with a small Python script (one `a(...)` call per question).
3. Word-check: for each question, every word must appear in `pdftotext` of its paper (decode as latin-1). Fix transcription slips (they happen: e.g. read "characterstic" but paper says "characteristic").
4. `build_pdf.py master`. Ask the user about `needs_confirmation`; record the answer in `notes`, clear the list, rebuild master.
5. Per unit: compute every numerical by script first. Write `src/unitN.html` (body only). Structure:
   - first line: marker block `<svg width="0" height="0" ...><defs>` (ids ar, arb, arr, arg) copied from the example, then `<!--COVER-->` `<!--TOC-->`.
   - `<!--TOPIC x.y-->` per topic (auto heading, priority tag, PYQ box), in descending repeat count; `<hr class="topic-end">` after each.
   - then `<!--FAQ-->`, summary section `id="summary"`, `<section class="revision" id="revision">`, `<section class="section-break" id="keywords">` (ids required).
   - Classes: `.box .def/.example/.exam/.formula/.numerical`, `.answer` (`.ah`, `.ab`, `.lead`), `.chips/.chip`, `.pc .good/.bad/.use`, `.cols2/.cols3`, `ol.steps`, `figure.fig`, `pre.code`, `.rv-grid/.rv`, `.kw-list`.
   - Fig numbering follows order of appearance in the file, not topic number.
6. Build, then `verify` with a png dir; run `fill.py` (add a "one-line definitions" table or "common mistakes" block if a page is under about 0.5; the page before FAQ may stay partly empty); run `figs.py` and LOOK at every figure. Fix overlaps, rebuild.
7. After all four units: `master` again, update `HANDOFF.md`, final report.

## 3. Pitfalls learned
- SVG text overlapping lines or clipped at the viewBox edge: crop and inspect every figure; extend viewBox for arcs; put labels away from arrows. Text inside `<g stroke=...>` renders bold: add `<style>svg text{stroke:none}</style>` at the top of the unit file.
- No Unicode superscripts/subscripts anywhere (², ₂, ⁻); also in revision sheets and tables.
- A question "not found" in verify can be a table/column wrap artefact; check with `pdftotext | tr '\n' ' ' | grep`.
- Verify typos by word check against paper text, not by memory.
- Bash heredocs with many quotes can break; write long scripts with the Write tool to a file instead.
- Tell the user what is textbook-dependent or from memory (e.g., 6G topics, uncertain tools) in the final report. No syllabus file was supplied, so unit titles are inferred.
- GfG cross-check (optional, user asked once): many niche topics have no GfG page; keep standard textbook values where GfG pages disagree.

## 4. Time budget
About 10 to 15 minutes per unit PDF at full quality; about 1 hour for reading papers, JSON and confirmations.
