# Deep Learning and ISR: May/Jun 2026 update (1 Nov 2026)

The earlier reviews of these two subjects counted 7 papers (116 and 133 sub-questions). Both subjects have an 8th end-sem paper, **May/Jun 2026** (Deep Learning `[6627]-165`, ISR `[6627]-163`), found in `Endsem_pyq.zip`. It was added.

| Subject | Before | After | New paper | New topics needed |
|---|---|---|---|---|
| Deep Learning | 116 | 136 | 20 sub-questions, 140 marks | None |
| ISR | 133 | 153 | 20 sub-questions, 140 marks | None |

- Every new question has the same wording as an earlier question, so each was filed under the same topic (matched by text similarity, 0.97 to 1.00).
- Deep Learning May/Jun 2026: 19 of its 20 sub-questions are identical to Nov/Dec 2024 questions (the other matches an older paper). ISR May/Jun 2026: all 20 sub-questions repeat questions from 2022-2025 (topics 3.4, 3.1, 3.3, 3.9, 3.5, 3.8, 4.1/4.11, 4.3, 4.9, 4.7, 5.1-5.4, 5.11, 5.12, 6.2-6.5).
- Counts, tags, "Fits:" lines, revision cards and likely-question tables were updated; topics re-ordered and figures renumbered. Fixed in the text: ISR "User-oriented measures asked in every paper" now says 8 papers; DL "recommender pros/cons asked 3 times" now 4.
- Coverage check after the update: Deep Learning 136 of 136 (U3 32, U4 36, U5 36, U6 32), ISR 153 of 153 (U3 45, U4 32, U5 44, U6 32); 0 missing, 0 mark mismatches.
- One diagram label wider than its box in Deep Learning Fig 5.7 was shortened.
- The numerical, source and quality findings from the earlier reviews of these two subjects still apply and were not repeated; the earlier E-measure direction warning (ISR 3.5) is still open.
- ISR Unit 4 now has a nearly empty page (page 23, end of the last topic before the supplement); cosmetic.

## Fixes from the earlier reviews, now applied (1 Nov 2026)
**Deep Learning:** Deep Speech 2 changed from "BiLSTM + CTC" to "bidirectional recurrent (BiRNN / BiGRU) + CTC" in three places; LSTM history now credits Gers et al. (2000) for the forget gate (Topic 3.3); one time rule (1.7 minutes per mark; 9 marks = 15 minutes, 5 marks = 9 minutes, about 30 minutes left to review) in Units 3, 4 and 5; closeness given in both forms (normalised and plain 1 / sum d) with the worked numbers; Unit I / II spill-over sheet added to Unit 5 (activation functions incl. Leaky ReLU and ELU, momentum, L1 / L2, dropout, DropConnect, early stopping, initialisation, AlexNet); cross-links between Topics 3.5 and 4.1 (3.4 and 5.8 already linked); write-ready answers now cover 15 questions (RNN types, LSTM, RvNN vs RNN, FFNN vs RNN, seq2seq, autoencoder, sparse AE, transfer learning, DenseNet, greedy layer-wise pre-training, domain adaptation, image classification, recommenders, NLP, centrality measures).
**ISR:** E-measure now carries the safe wording (b sets the relative weight of P and R; b = 1 gives E = 1 - F) and the note that books disagree on the direction; Yahoo Directory and DMOZ marked closed (2014, 2017); context-resemblance formula CR = (1 + |cq|) / (1 + |cd|) with an example and the phrase "lexicalized subtree" added to Topic 6.5; mean-centred collaborative-filtering formula added to Topic 6.2; the four syllabus gaps (time series and colour images, indices / browsing / meta-searchers, basic XML concepts, evaluation of XML retrieval) have supplement sections; write-ready answers added for NDCG, GEMINI, MULTOS and CF vs content-based filtering.
**Not done:** the E-measure direction in the Baeza-Yates book itself was not checked; the DL notes still contain no code (no past question asked for it).
