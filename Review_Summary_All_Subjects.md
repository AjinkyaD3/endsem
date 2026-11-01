# Review summary: all five subjects (checked 1 Nov 2026)

Scope: Deep Learning, ISR, Mobile Computing, Software Project Management (SPM), Wireless Communication. Only the 70-mark end-sem papers were used. In-sem (30-mark) files (`August_2025`, `Sep/Oct` files in the Drive folder) were left out. Original PDFs were not edited. Backups of the old notes are in the session scratch folder.

## 1. The missing paper
- The Drive folder `BE / 2019 Pattern` and `Endsem_pyq.zip` both hold **8 end-sem papers per subject** (Nov/Dec 2022, 2023, 2024, 2025 and May/Jun 2023, 2024, 2025, **2026**).
- Our folders had 7 papers each, except Mobile Computing (8). **May/Jun 2026 was missing for Deep Learning (`[6627]-165`), ISR (`[6627]-163`), SPM (`[6627]-164`) and Wireless (`[6627]-173`).** All four were added and the notes rebuilt.
- Zip check: 40 papers, all 70 marks. Every paper in the zip matches a paper in our folders by paper code after the update. The Mobile Computing "(1)" paper has no printed code and matches our May/Jun 2023 file (text similarity 1.0).

## 2. Coverage after the update (script check, all five subjects)
| Subject | Sub-questions | Per unit (U3 / U4 / U5 / U6) | Missing / extra / mark mismatches |
|---|---|---|---|
| Deep Learning | 136 | 32 / 36 / 36 / 32 | 0 / 0 / 0 |
| ISR | 153 | 45 / 32 / 44 / 32 | 0 / 0 / 0 |
| Mobile Computing | 128 | 32 / 32 / 32 / 32 | 0 / 0 / 0 |
| SPM | 142 | 32 / 32 / 32 / 46 | 0 / 0 / 0 |
| Wireless | 128 | 32 / 32 / 32 / 32 | 0 / 0 / 0 |

No question is listed in two units. Unit totals printed in the notes match.

## 3. What was added or changed in the notes
- **May/Jun 2026 questions** added to the question lists, PYQ boxes, FAQ, "asked N times" counts, priority tags, model-answer "Fits:" lines, revision cards and likely-question tables. Topics were re-ordered by the new repeat counts and figure numbers renumbered in order of appearance.
- **New SPM topics** (the paper asked things with no topic): 4.11 Cost monitoring and four steps of cost management; 5.11 Stress, health and safety, ethics; 5.12 Organizational structures; 6.14 TFS vs Azure DevOps. SPM already had "syllabus-only" sections on the same subjects (cost monitoring, stress, ethics, structures, extensibility); they were merged into the new topics and the duplicates removed.
- **SPM 3.1** now covers "approaches used in identifying activities" (activity-based, product-based, hybrid). **SPM 6.12** now covers extensibility.
- **Count slips fixed in Wireless**: TDMA "(5x)" should be 4x, 5G "(4x)" should be 3x (both were wrong before the new paper).
- **Numerical errors fixed**: see the per-subject files.

## 4. What was checked
| Check | Result |
|---|---|
| Papers, marks, FAQ, unit totals | All match (table above) |
| Priority tags and "asked N times" vs the notes' own thresholds (5+ Very High, 3-4 High, 2 Medium, 1 One-time) | Tags are generated from the data, so consistent; 70 of 112 topic headings were re-matched in the PDF text for Wireless, MC and SPM before the update, no mismatch; hand-written counts in the text were corrected where they drifted |
| Syllabus terms (Units III-VI) | See per-subject files; all covered, a few small gaps listed |
| Worked numericals | Mobile Computing 46, SPM 28, Wireless 26 checked by hand arithmetic (not each re-run in code). 3 boxes with errors (5G path loss in MC; the "10,000 times" optical-band claim in two Wireless boxes), all fixed, plus 1 out-of-date UPI fee. DL and ISR numericals were checked in the earlier review and not repeated |
| How new the May/Jun 2026 paper is | DL 19 of 20 questions repeat Nov/Dec 2024; ISR 20 of 20 repeat earlier years; Wireless 15 of 16; SPM only 9 of 18 (the other 9 needed new or extended content) |
| Diagrams | Every new or changed figure was rendered and looked at; two layout faults were found and fixed. An automated edge-clipping scan of 221 diagrams was too noisy (rotated labels) so it is not a full check of old figures; the 4 flagged ones were looked at and are fine |
| Claims against sources | See section 5 |

## 5. Source checks (what was and was not verified)
Verified against sources: AMPS 832 channels / 416 per operator / 21 control channels; SigFox 12-byte uplink, 140 messages per day, 8-byte downlink, 4 per day; LoRaWAN elements and classes A/B/C; NFC 13.56 MHz and 106/212/424 kbit/s; Hackman-Oldham motivating potential score formula; TFS renamed Azure DevOps Server in 2019 and VSTS renamed Azure DevOps Services in 2018; five Azure DevOps services; SCM tasks and MANET protocol descriptions (GeeksforGeeks); Windows 10 Mobile support ended 10 Dec 2019; BlackBerry 10 end of life 4 Jan 2022.

Found out of date and fixed: UPI "zero merchant fee at the time of writing" (NPCI announced a 0.4% fee on specified merchant payments above Rs 2,000, due 15 Oct 2026 but reported postponed to after Diwali; the new date and the circular text were not confirmed). Li-Fi notes gave only IEEE 802.15.7; IEEE 802.11bb (2023) added.

Not verified: textbook-specific content (Hughes and Cotterell chapters, Yi-Bin Lin, Singal, Walker Royce); most GeeksforGeeks pages were seen only as search snippets, not read in full; 6G material (overview level); the exact wording of "four steps of project cost management" used by the examiner (sources differ, both versions are in the notes); whether the Wireless May/Jun 2026 Q6 questions match the printed wording exactly beyond the OCR text (they match the PDF text layer).

## 6. Recurring weaknesses (all subjects)
1. **Model answers are mostly outlines** ("Definition (1) + Fig (2) + ..."), not text to copy. The new SPM topics have written answers; older topics do not. Top candidates for written answers: the 5-6 most repeated questions per subject.
2. **No mnemonics** anywhere (0 hits in the units checked).
3. **Hand-written counts drift** when a paper is added (found 2 wrong sub-counts in Wireless). The auto-generated parts are safe.
4. **Hard-coded "7 papers" text** existed in several places; fixed in this pass.
5. **Time advice** is consistent where present: about 1.45 minutes per mark (9 marks = 13 minutes, 6 marks = 9 minutes), which leaves roughly 45 minutes to review in a 2.5-hour paper.
6. **Time-sensitive facts** (product names, fees, discontinued platforms) need a re-check every year.

## 7. Next step (one)
Write-ready answers (about 250 words each) with a 30-second sketch of each figure for the 15 most repeated questions per subject, plus a small mnemonic box in every unit.

## 8. Second round (1 Nov 2026): what was added after the review
- **Tips and written answers:** every unit now has memory aids (mnemonics), 30-second sketch recipes and two finished answers (about 200 words each) for its two most-asked topics: 40 answers in total.
- **Organization:** every unit starts with a syllabus-order index; the cover lists the new section.
- **Syllabus gaps closed:** ISR (time series and colour images, indices / browsing / meta-searchers, basic XML concepts, evaluation of XML retrieval) and SPM (visual project management, four features of a status report).
- **Language:** all units were scanned for sentence length: average 13 to 17 words per sentence in every subject, so the wording is already plain. Mobile Computing is the densest (average 17). No rewrite was needed; the new answers use numbered points.
- **Still open:** written answers exist only for the top two topics per unit (the other topics have outlines with mark splits); a page-by-page re-inspection of the older diagrams; a full GeeksforGeeks read-through (only searched, not read in full); textbook wording.
