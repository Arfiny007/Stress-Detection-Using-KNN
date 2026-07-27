# Writing QA Log — Parallel Writing Track W1

**Date:** 2026-07-26 · **Auditor:** execution agent · **Scope:** the writing artifacts created this session
(PROGRESS_REPORT_DRAFT, CHAPTER_1_INTRODUCTION_DRAFT, CHAPTER_3_PROPOSED_MODEL_DRAFT, FIGURE_SPECIFICATIONS,
SUPERVISOR_MEETING_BRIEF, SUPERVISOR_DECISION_REQUESTS, WRITING_CLAIM_LEDGER). Verified partly by mechanical
grep across all artifacts.

## Audit checklist

| # | Check | Result | Evidence |
|---|-------|--------|----------|
| 1 | All counts consistent: 15 subjects, 535 windows, 160 stress / 375 non-stress | **PASS** | grep across artifacts: 160/375/535 appear only with these values; per-subject table sums to 160/375/535; matches `WESAD_WINDOW_SUBJECT_COUNTS.csv` and `WINDOWING_SPECIFICATION.md` |
| 2 | Class balance stated consistently (~30% stress) | **PASS** | "≈30% stress / 70% non-stress" in progress report, Ch3, brief; Ch1 "approximately 30% stress" |
| 3 | Feature-QC status consistently pending | **PASS** | Progress §12/§21, Ch3 §3.8, brief "what is still pending" all state QC not executed; Table D marks every feature "Pending"; no "QC passed" language |
| 4 | No classifier result appears | **PASS** | grep for accuracy/score values found only metric *names* and negations ("no accuracy estimated", "results only after code"); no numeric result |
| 5 | No expected accuracy appears | **PASS** | Every "accuracy" hit is a metric to report, an "accuracy-independent fallback", or an explicit denial; no predicted value |
| 6 | No KNN-superiority claim appears | **PASS** | All "superior/superiority" hits are negations ("never asserted", "not superiority claims", "no strong statistical-superiority claim") |
| 7 | No clinical/diagnosis claim appears | **PASS** | All "diagnos" hits assert the experimental-not-clinical boundary |
| 8 | No Consensus citation appears | **PASS** | "Consensus" appears only in guardrail statements ("no Consensus citation"); no source cited via Consensus |
| 9 | No blocked/excluded source cited as support | **PASS** | SRC003/SRC010 (blocked) and SRC020/SRC024 (scope-excluded) appear only in guardrail "not cited" lines; SRC021 appears only in a ledger note stating it is NOT cited |
| 10 | Only level-A/B sources cited | **PASS** | Cited sources are SRC008 (A), SRC042 (B), SRC044 (B); no level-C citation |
| 11 | All external factual claims have ledger rows | **PASS** | WC01–WC05 (sourced) + WC06–WC08 (background, flagged) cover every external statement; background physiology carries `[SOURCE VERIFICATION REQUIRED]`, no fabricated citation |
| 12 | Aim, objectives, RQs, methods, and intended contribution align | **PASS** | Aim → binary LOSO KNN + imbalance metrics; objectives 1–6 map to RQ1–RQ3 and to the metrics/protocol; contribution is the leakage-safe subject-independent evaluation — consistent across progress report, Ch1, Ch3 |
| 13 | Chapter 1 and Chapter 3 do not contradict the proposal | **PASS** | Same dataset, binary policy, window counts, feature count, protocol, and metrics as `PROPOSAL_DRAFT.md` and the frozen design files |
| 14 | Temporary SRC IDs used consistently; no IEEE numbers | **PASS** | Only SRC IDs used; no `[1]`-style numbering assigned |
| 15 | Researcher-defined pooling never called author-endorsed | **PASS** | Progress §10, Ch1 §1.8, Ch3 §3.5 each state it is researcher-defined, not author-endorsed |
| 16 | Word-count targets met | **PASS** | Progress ≈3.6k (incl. tables), Ch1 ≈1.86k, Ch3 ≈3.0k — all within/near target |
| 17 | Original research artifacts unchanged | **PASS** | Only new files created + one governance append; no frozen spec, CSV, template, or `WESAD.zip` overwritten |

## Cross-file numeric reconciliation

- Per-subject window table (progress §11 Table C) sums: stress 10+10+10+10+10+10+11+10+12+11+11+11+11+11+12 =
  **160**; non-stress 25×15 = **375**; total **535** — matches `WESAD_WINDOW_SUBJECT_COUNTS.csv`.
- Subject list S2–S11, S13–S17 = **15**; S1/S12 absent — matches `WESAD_DATA_DICTIONARY.md`.
- Feature count = **11** core (F01–F07, F09–F12); ACC and SCR excluded — matches `FEATURE_SPECIFICATION.csv`.
- Outer folds **15**, inner **3** — matches `EXPERIMENT_PROTOCOL.md`.

## Residual notes

- **WC06/WC07 (background physiology)** and **WC08 (KNN background)** carry no citation and are flagged
  `[SOURCE VERIFICATION REQUIRED]`; a verified textbook/review source must be attached before final (Chapter 2
  / reference freeze). They are written as general framing, so no fabricated citation exists in the draft.
- The Chapter 1 abstract is **not** written (correctly deferred until results are frozen).
- Feature-QC report rows remain "pending" everywhere; no HRV percentage or QC outcome is stated.

## Overall

All 17 checks **PASS**. The writing artifacts are internally consistent, consistent with the frozen design and
the proposal, and free of results, expected accuracy, superiority claims, diagnostic claims, Consensus
citations, and blocked/excluded-source citations.
