# Feature Feasibility Audit (Phase 2, Gate B4) — VERIFIED

**Status: FROZEN.** Feasibility tested on real signals from the verified archive. The feature set was
selected on **extraction reliability, missing-feature rate, runtime, physiological relevance, compact
dimensionality, and deadline feasibility — NOT on classification accuracy** (no classifier was trained).

## 1. Candidates considered
**Candidate A (SELECTED):** chest EDA, chest TEMP, chest RESP, ECG-derived heart-rate / HRV features.
Chest ACC is used only for signal-quality/context auditing, NOT as a core predictor (Phase 2.1 freeze).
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
- **Runtime / deadline:** ~0.012 s/window → the full cohort's 535 target windows extract in well under
  a minute; LOSO is comfortably Colab-feasible.
- **Physiological relevance:** ECG-derived HR/HRV, EDA (sympathetic arousal), respiration, and skin
  temperature are the canonical autonomic correlates of acute stress; retaining HRV materially
  strengthens physiological validity over Candidate B.
- **Compact dimensionality:** a small, interpretable feature vector (see `FEATURE_SPECIFICATION.csv`),
  appropriate for KNN under a limited subject count (avoids the curse of dimensionality).
- **Windowing consequence:** retaining HRV motivates a **60 s non-overlapping** window (enough beats for
  stable time-domain HRV), consistent with the constitution's preference.

**Candidate A is selected.** **Phase 2.1 freeze:** the core KNN feature matrix is the **exact 11-feature
set** F01–F07, F09–F12 (HRV mean-HR/SDNN/RMSSD/pNN50; EDA mean/std/slope; TEMP mean/slope; RESP rate/std) —
see `FEATURE_SPECIFICATION.csv`. **Chest ACC (F13/F14) is NOT a core predictor** and does **not** enter the
feature matrix; it is retained **only** for signal-quality/motion-artifact context auditing. **EDA SCR count
(F08) is removed from the core** (no fixed, source-backed peak-detection threshold under the deadline). No
core feature is "optional" and none is tuned against outer-test performance.

## 4. Signals used vs. not used
- **Used:** chest ECG (→ HR/HRV), chest EDA, chest TEMP, chest RESP, chest ACC magnitude (signal-quality/context auditing only, NOT a core KNN predictor).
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

## 6. Gate 7 — three-subject QC of the EXACT final extractor (VERIFICATION-PENDING)
**Status: VERIFICATION-PENDING (not PASS) — execution BLOCKED offline (Phase 2.2).** The §2 feasibility test
used a numpy-only Pan–Tompkins-lite detector on S2 as an existence proof. The **final** extractor (frozen in
`FEATURE_SPECIFICATION.csv` / `PREPROCESSING_SPECIFICATION.md`) uses **SciPy** — `butter(output="sos")` +
`sosfiltfilt` zero-phase SOS filters, `find_peaks` R-peak detection, and `periodogram` for respiration rate —
which **cannot be installed in the offline audit sandbox** (pip/apt/conda egress all blocked; see
`04_CODE/PYTHON_ENVIRONMENT_AUDIT.md` and R24). Per the constitution, **no substitute detector was run to
claim the final method passed.**

**Phase 2.2 repair.** The notebook `04_CODE/FEATURE_QC.ipynb` (and its headless twin `04_CODE/FEATURE_QC.py`)
was repaired to: read the definitive `WESAD_WINDOW_INDEX.csv` (535 accepted windows), audit **all 15
subjects** (with detailed diagnostics for **S2, S9, S17**), apply the exact SOS extractor, enforce the
**≥21 R-peaks + ≥20 RR + 40<HR<180** HRV gate, use the **1 s-smoothed** series for both TEMP mean and slope,
fail loudly on any archive/schema/row-count/range mismatch, and **auto-write** four artifacts:
`FEATURE_QC_RESULTS.csv` (535 rows), `FEATURE_QC_SUBJECT_SUMMARY.csv` (15 rows), `FEATURE_QC_FAILURES.csv`,
and `FEATURE_QC_RUN_METADATA.json`. **No classifier is trained and no classification metric is produced.**
Running it in a SciPy environment (Colab) is the one remaining step; it could not be executed in this session.
The filters and algorithms match `PREPROCESSING_SPECIFICATION.md` line-for-line (ECG 5–15 Hz 3rd-order SOS;
150 ms MWI; 0.40 s min RR; RR 300–2000 ms; RESP 0.10–0.50 Hz SOS; TEMP 1 s moving-average; per-window EDA
statistics).

**Pre-registered accuracy-independent fallback (fixed BEFORE any run):** if the **HRV-missing rate exceeds
30 %** on **any** usable subject, ECG/HRV features (F01–F04) are removed for **every** subject and the
EDA+TEMP+RESP configuration is used. The decision is based only on extraction quality, never on
classification performance (logged in `DECISION_LOG.md`, Phase 2.1).

**QC report to be pasted here after the Colab run (do not fabricate):**

| subject | accepted windows | HRV success | HRV missing % | HR median | HR min | HR max | RR rejected | windows <20 peaks | EDA fail | TEMP fail | RESP fail | runtime s |
|---------|------------------|-------------|---------------|-----------|--------|--------|-------------|-------------------|----------|-----------|-----------|-----------|
| S2  | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ |
| S9  | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ |
| S17 | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ | _pending_ |

Gate 7 must **not** be marked PASS until these rows are filled from the notebook's real output and the
fallback decision is recorded. The full 15-subject QC (`FEATURE_QC_SUBJECT_SUMMARY.csv`) is produced by the
same run. Expected accepted windows per subject (from `WESAD_WINDOW_INDEX.csv`): S2 = 35, S9 = 35, S17 = 37
(all 15 subjects sum to 535; see `WESAD_WINDOW_SUBJECT_COUNTS.csv`).

**Phase 2.2 execution outcome: BLOCKED (not fabricated).** The QC artifacts were **not** generated this
session because no SciPy-capable interpreter is reachable from the offline sandbox and SciPy is uninstallable
(egress blocked; no root; no cached wheel — full detail in `PYTHON_ENVIRONMENT_AUDIT.md`). Consistent with the
constitution ("results only after executable code"; "do not substitute a NumPy-only method"), the pending rows
above and the four QC files remain to be produced by running `04_CODE/FEATURE_QC.ipynb` / `FEATURE_QC.py` in
Colab (or the student's Windows Python once `pandas` is installed). R24 stays open until then.
