# Feature Feasibility Audit (Phase 2, Gate B4) — VERIFIED

**Status: FROZEN.** Feasibility tested on real signals from the verified archive. The feature set was
selected on **extraction reliability, missing-feature rate, runtime, physiological relevance, compact
dimensionality, and deadline feasibility — NOT on classification accuracy** (no classifier was trained).

## 1. Candidates considered
**Candidate A (SELECTED):** chest EDA, chest TEMP, chest RESP, ECG-derived heart-rate / HRV features,
optional chest ACC magnitude.
**Candidate B (rejected):** chest EDA, chest TEMP, chest RESP, chest ACC magnitude; no ECG/HRV.

## 2. Feasibility test (real data)
A numpy-only pipeline (derivative → squaring → moving-window integration → refined local maxima; the
same family as Pan–Tompkins) was run on subject **S2** over all non-overlapping 60 s windows of the
target conditions (baseline, stress, amusement).

| Metric | Result |
|--------|--------|
| 60 s windows tested (S2) | 35 |
| HRV feature extraction success | 35 / 35 |
| **Missing-feature rate** | **0.0 %** |
| Heart-rate range recovered | 64–83 bpm (physiological) |
| Runtime | 0.43 s total (≈ **0.012 s / window**) |
| EDA / TEMP / RESP window statistics | computed without error |

Combined with the Gate B2/B3 finding that **no chest channel contains NaN/Inf/flat segments in any of
the 15 subjects**, ECG-derived HRV is reliably extractable, cheap, and well-conditioned on this dataset.

## 3. Decision rationale (accuracy played no part)
- **Extraction reliability:** 0 % missing HRV on the tested subject; clean ECG across the cohort.
- **Runtime / deadline:** ~0.012 s/window → the full cohort's ≈ 537 target windows extract in well under
  a minute; LOSO is comfortably Colab-feasible.
- **Physiological relevance:** ECG-derived HR/HRV, EDA (sympathetic arousal), respiration, and skin
  temperature are the canonical autonomic correlates of acute stress; retaining HRV materially
  strengthens physiological validity over Candidate B.
- **Compact dimensionality:** a small, interpretable feature vector (see `FEATURE_SPECIFICATION.csv`),
  appropriate for KNN under a limited subject count (avoids the curse of dimensionality).
- **Windowing consequence:** retaining HRV motivates a **60 s non-overlapping** window (enough beats for
  stable time-domain HRV), consistent with the constitution's preference.

**Candidate A is selected.** Chest ACC magnitude is retained as an **optional motion/quality feature**
(mean and standard deviation) and may be dropped if it adds noise; this choice is fixed a priori and is
never tuned against outer-test performance.

## 4. Signals used vs. not used
- **Used:** chest ECG (→ HR/HRV), chest EDA, chest TEMP, chest RESP, chest ACC magnitude (optional).
- **Not used:** wrist Empatica E4 channels (kept out to bound scope and because chest RespiBAN gives the
  cleanest synchronised physiology); chest EMG (facial/muscle EMG not a primary stress correlate here);
  questionnaire scores (ground-truth aids, never predictors — leakage control L09).
  These exclusions are scope decisions, not accuracy-driven.

## 5. Caveats carried to preprocessing
- S2's readme notes the chest temperature sensor was not fully attached throughout; TEMP is used only as
  one of several features and its per-window quality is checked (range sanity). No subject is dropped on
  this basis without an explicit, pre-registered rule (see `FEATURE_SPECIFICATION.csv` quality checks).
- The R-peak detector and all filter parameters are fixed constants defined a priori (see
  `PREPROCESSING_SPECIFICATION.md`); any *learned* statistic stays inside training folds.
