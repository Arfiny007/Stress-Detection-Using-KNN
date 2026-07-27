# Preprocessing Specification (Phase 2, Gate B6) — FROZEN

**Status: FROZEN** against the verified WESAD archive (Gate B1 PASS). Channel names and sampling rates
below are **confirmed from the real `SX.pkl` files and `wesad_readme.pdf`**, not assumed. No classifier
is trained here.

**Critical principle:** signal-level, subject-local, deterministic preprocessing with **fixed constants
(independent of class labels)** may run before feature extraction and before the ML split; anything that
**learns parameters from data** (imputation statistics, scaling statistics, feature selection, balancing,
dimensionality reduction) must run **inside the training partition of each cross-validation fold** (Gate B7).
This separation is what prevents leakage.

---

## Part A — Signal-level preprocessing (before feature extraction)
Deterministic, per-subject/per-window, using fixed constants only → leakage-safe before splitting.

**Confirmed chest (RespiBAN) channels @ 700 Hz** (all label-aligned; used by this thesis):
`ECG, EDA, TEMP (key 'Temp'), RESP (key 'Resp'), ACC (3-axis)`. EMG present but not used. Wrist E4 not used.
Label channel is at 700 Hz and equals the chest length for every subject (verified).

| Signal | Deterministic step | Fixed parameters | Quality rule |
|--------|--------------------|------------------|--------------|
| ECG | Band-pass → R-peak detection → RR/IBI series → HRV features | Band-pass **5–15 Hz, 3rd-order Butterworth**; detector = derivative→square→moving-window-integrate (Pan–Tompkins-lite), **min RR 0.4 s**; physiological RR bound **300–2000 ms** | Require ≥20 R-peaks and 40<HR<180 per 60 s window; else leave HRV features NaN (do not fabricate) |
| EDA (chest) | Optional phasic band-pass for SCR count | **0.05–1 Hz** band-pass (fixed) for phasic; tonic uses raw µS | Flag flat/railed segment (std < 1e-6) |
| RESP (chest) | Band-pass to respiration band | **0.1–0.35 Hz, 3rd-order Butterworth** | Flag saturated/flat segment |
| TEMP (chest) | Light smoothing only | moving-average **1 s** window | Range sanity **20–45 °C** (guards S2 sensor-detach note) |
| ACC (chest) | Magnitude = √(x²+y²+z²) | — | finite values only |

All parameters above are **fixed constants set a priori**; none is learned from data, so applying them
before the split is leakage-safe. Recorded per constitution: filter type + cutoffs, sampling rate (700 Hz),
detector name, artifact-rejection rule, and quality threshold (also in `FEATURE_SPECIFICATION.csv`).

## Part B — Fold-dependent ML preprocessing (inside the Pipeline)
Fit on the training partition of each fold only, then applied to validation/test. Implemented as a
scikit-learn `Pipeline` so leakage is structurally impossible.

**Pipeline (in order):**
1. `SimpleImputer(strategy="median")` — median from the **training fold only** (fills quality-failed HRV NaNs).
2. `StandardScaler` **or** `RobustScaler` — fit on the **training fold only** (which scaler is a tuned
   hyperparameter, Gate B7).
3. `KNeighborsClassifier(...)` — hyperparameters from inner CV (Gate B7).

**Prohibited (constitution):** no global imputation/scaling/feature-selection over the whole dataset;
no feature selection or dimensionality reduction fit outside training folds; **no SMOTE/resampling** in
the core experiment, and never before the split or outside training folds; no test-subject statistics in tuning.

## Part C — Missing-value policy
- Feature-level missingness (e.g. HRV feature failing its quality check) → left as `NaN`, imputed by the
  **training-fold** `SimpleImputer`; never back-filled from other subjects or the test fold.
- Whole-window rejection (incomplete/transition windows) is handled in `WINDOWING_SPECIFICATION.md` (Gate B5),
  not by imputation. A window is never dropped solely for HRV failure.

## Status
All previously-`[TBD]`/`[CONFIRM]` values are now resolved from the archive and fixed above. This spec is
**frozen** and awaits external certification with the rest of the Phase 2 package.
