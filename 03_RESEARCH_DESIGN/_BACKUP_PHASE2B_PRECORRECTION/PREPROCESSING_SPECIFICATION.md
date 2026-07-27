# Preprocessing Specification (Phase 2, Gate B6)

> **STATUS: CONTINGENT DRAFT — NOT CERTIFIED, NOT FROZEN.**
> Gate B1 is BLOCKED, so no signal was inspected. Sampling rates, channel names, and filter choices below are **reported/expected values that MUST be confirmed against the archive README and actual arrays after Gate B1** — they are flagged `[CONFIRM]` and are **not** asserted as verified WESAD facts. Data-dependent thresholds are `[TBD]`. This spec commits to a *structure* (what may be done where), not to results.

The critical principle: **signal-level, subject-local, deterministic preprocessing may happen before feature extraction; anything that learns parameters from data (imputation statistics, scaling statistics, feature selection, balancing, dimensionality reduction) must happen INSIDE the training partition of each cross-validation fold** (see Gate B7). This separation is what prevents leakage.

---

## Part A — Signal-level preprocessing (before feature extraction)
Deterministic and computed per subject/segment; introduces no cross-subject or train/test information flow. All parameters are fixed constants (not learned), so applying them before splitting is leakage-safe.

**Expected WESAD channels and rates `[CONFIRM from README on unzip — not asserted from memory]`:**
- Chest (RespiBAN): ECG, EDA, EMG, RESP, TEMP, 3-axis ACC — reported at 700 Hz.
- Wrist (Empatica E4): BVP ~64 Hz, EDA ~4 Hz, TEMP ~4 Hz, ACC ~32 Hz.
- Label channel: aligned to the chest sampling grid `[CONFIRM shape/rate]`.

**Per-signal deterministic steps (parameters to finalise after B4 feature/modality freeze):**

| Signal | Intended deterministic step | Fixed parameters `[CONFIRM/TBD]` | Quality rule |
|--------|-----------------------------|-----------------------------------|--------------|
| ECG (if Config A) | Band-pass filter → R-peak detection → RR/IBI series | e.g. 5–15 Hz band for QRS; detector = a documented algorithm (e.g. Pan–Tompkins/`neurokit2`) `[TBD choose + cite]` | Reject segment's HRV features if R-peak count implausible for window length or IBI outside physiological bounds (see B4 quality_check); do NOT keep unreliable HRV just to add features |
| EDA | Low-pass filter to remove high-freq noise; optional tonic/phasic split | e.g. cutoff ~1–5 Hz `[TBD]` | Flag flat/railed segments |
| RESP | Band-pass to respiration band | e.g. 0.1–0.35 Hz `[TBD]` | Flag saturated segments |
| TEMP | Light smoothing only | moving-average window `[TBD]` | Range sanity check |
| ACC | Magnitude = √(x²+y²+z²); optional low-pass | — | — |

Resampling/alignment: signals used together are aligned to a common reference grid `[CONFIRM label rate]`. Any downsampling uses a fixed, documented method. Filtering is causal/zero-phase choice to be recorded once implemented.

**Recorded for every signal step (constitution requirement):** filter type + cutoff(s), sampling/resampling rate, peak-detector name+version, artifact-rejection rule, and the quality threshold. These live in `FEATURE_SPECIFICATION.csv` (Gate B4) once frozen.

## Part B — Fold-dependent machine-learning preprocessing (inside the Pipeline)
Applied only within each fold's training partition; fit on training data, then applied to validation/test. Implemented as scikit-learn `Pipeline` steps so leakage is structurally impossible.

**Pipeline (in order):**
1. `SimpleImputer(strategy="median")` — median computed on the **training fold only**.
2. `StandardScaler` **or** `RobustScaler` — fit on the **training fold only** (which scaler is a tuned hyperparameter, Gate B7).
3. `KNeighborsClassifier(...)` — hyperparameters from inner CV (Gate B7).

**Prohibited (all constitution rules):**
- No global imputation, global scaling, or global feature selection over the whole dataset.
- No feature selection / dimensionality reduction fit outside the training folds (if ever added, it goes inside the Pipeline).
- **No SMOTE / resampling in the core experiment**, and never before the split or outside training folds.
- No test-subject statistics used anywhere during tuning.

## Part C — Missing-value policy
- Feature-level missingness (e.g. an HRV feature that failed its quality check) → left as `NaN` and handled by the training-fold `SimpleImputer`; never back-filled using other subjects or the test fold.
- Whole-window rejection rules (incomplete/transition windows) are handled earlier, in the windowing spec (Gate B5), not by imputation.

## Dependencies
Final filter cutoffs, chosen R-peak detector, and all `[TBD]`/`[CONFIRM]` values depend on Gate B1 (archive), B4 (feature/modality freeze), and B5 (windowing). This spec is frozen only when those resolve.
