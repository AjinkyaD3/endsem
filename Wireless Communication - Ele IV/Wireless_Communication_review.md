# Wireless Communication (414445 D): review

Papers: 8 after adding May/Jun 2026 (it was missing). 128 sub-questions, 32 per unit; all in the notes with correct marks. All 16 new questions fit existing topics. See `Review_Summary_All_Subjects.md` for the cross-subject summary.

## What checks out
- Coverage and marks: 128 of 128, 0 mismatches. Unit totals match the notes.
- Syllabus Units III-VI: every listed term has coverage, including Thread, RTCP, RTSP, Z-Wave, RT Wi-Fi, SPEED (Unit 4 supplement) and WEP / WPA2.
- Numericals: 26 of 26 recomputed by hand arithmetic; 23 fully correct, 2 share one conceptual inconsistency (the "10,000 times" claim), 1 needed rounding.
- Claims checked: SigFox limits, LoRaWAN elements and classes, NFC rates and 13.56 MHz, 5G NR 273 resource blocks at 100 MHz / 30 kHz, WEP 24-bit IV, BB84 and Grover figures. GeeksforGeeks agrees on TDMA / FDMA / CDMA, OFDM / OFDMA.

## Errors to fix (all fixed in the notes)
| Where | Notes said | Correct | Type |
|---|---|---|---|
| Unit 4 Li-Fi numerical and Unit 5 VLC numerical | Optical band (about 400 THz) is "about 10,000 times" the radio spectrum up to 300 GHz | 400 THz / 0.3 THz is **about 1,300 times**; "10,000 times" is a marketing figure that does not follow from the notes' own numbers | Factual / numerical |
| Unit 3 TDMA "Important for exam" | "principle" form asked (5x), "useful" form (2x) | 4x and 3x after counting the papers (4 + 2 = 6 before; with May/Jun 2026: 4 + 3 = 7) | Factual (count) |
| Unit 6 5G "Important for exam" | "How 5G network works" asked (4x) | 3x (N22, M23, N25); "5G NR" form is the rest (now 5x with May/Jun 2026) | Factual (count) |
| Unit 6 HMIMOS numerical | 54,000 elements | 54,600 (rounded) | Minor |
| Unit 4 supplement, RTCP numerical | Receiver report interval 2.1 s (800 bits / 379 b/s) | The computed 2.1 s is below the RFC 3550 section 6.2 minimum interval of 5 s, so the final interval is 5 s (reduced minimum 360 / session bandwidth in kb/s only for active multicast senders; first report after 2.5 s). Checked against RFC 3550 sections 6.2, 6.3.1 and A.7 | Factual (numerical) |
| Unit 4 Li-Fi | Only IEEE 802.15.7 given | Added IEEE 802.11bb (2023) | Out of date |

## Syllabus topics with no dedicated section
None.

## Improvements
- Model answers are outlines with mark splits; add written answers for TDMA, CDMA, OFDM/OFDMA, MIMO, 5G NR, STAR (all 7+ asked).
- 3.5 SDMA is now asked 4 times; 3.6 IDMA only 2 times.
- No mnemonics; suggestions: Multiple access "F-T-C-S: Frequency, Time, Code, Space"; LoRaWAN elements "End device, Gateway, Network server, Application server, Join server (E-G-N-A-J)".
- Fig 3.5 and 3.7 are dense: add a 30-second hand sketch (four boxes and arrows) next to each.
- The May/Jun 2026 paper repeats earlier questions: 15 of its 16 sub-questions are near-identical (text similarity 0.97 or more) to earlier ones; only Q4 a (WAP and the WAP programming model) is new in form.

## Not verified
Textbook wording (Singal, Garg); 6G material (overview level, no primary source); the OCR text of the new paper's Q6/Q7 matches the PDF text layer but I did not view the page images.
