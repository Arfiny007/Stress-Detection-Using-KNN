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

**Filtering scope:** every filter below is applied **per 60 s window** on that window's raw samples
(not per subject and not per condition block), so no statistic crosses a window, subject, or the eventual
train/test split. All are **zero-phase second-order-section (SOS) filters** — `butter(..., output="sos")`
applied with `scipy.signal.sosfiltfilt` (SOS form is numerically more stable than transfer-function
`filtfilt` for band-pass designs). **Phase 2.2 change:** the earlier transfer-function `butter`/`filtfilt`
formulation is superseded by the SOS/`sosfiltfilt` formulation (higher-authority Phase 2.2 directive;
logged in `DECISION_LOG.md`). All cutoffs, orders, kernels, and thresholds are **fixed a priori,
label-independent constants**.

| Signal | Deterministic step | Filter type / order / cutoffs | Zero-phase & padding | Artifact / quality threshold | Failure action |
|--------|--------------------|-------------------------------|----------------------|------------------------------|----------------|
| ECG | Band-pass → Pan–Tompkins-lite (1st-diff → square → 150 ms MWI) → `find_peaks` → RR series → HRV (F01–F04) | Butterworth **band-pass 5–15 Hz, 3rd order, SOS** (`butter(3,[5,15],fs=700,output="sos")`); MWI window 150 ms (105 samples); `find_peaks` distance 280 samples (0.40 s min RR), height 0.35·mean(integrated) [carried from pre-registration; not restated in Phase 2.2 §4 — flagged for supervisor confirmation]; RR kept in **300–2000 ms** | zero-phase `sosfiltfilt` | ≥ **21** accepted R-peaks **and** ≥ **20** accepted RR intervals **and** **40 < mean_HR < 180** bpm per window | **HRV-only NaN:** set F01–F04 to NaN; **retain the window** and all EDA/TEMP/RESP features |
| EDA (chest) | Statistics on the **raw** µS signal (mean, std **ddof=0**, least-squares slope) — **no band-pass** (SCR count removed) | none (raw µS after WESAD conversion) | n/a (no filter) | window not flat: std > **1e-6** µS | EDA-only NaN: set F05–F07 to NaN; retain window |
| RESP (chest) | Band-pass → dominant-frequency rate (periodogram peak in band ×60) + std (ddof=0) of filtered signal | Butterworth **band-pass 0.10–0.50 Hz, 3rd order, SOS** (`butter(3,[0.10,0.50],fs=700,output="sos")`) (= **6–30 breaths/min**) | zero-phase `sosfiltfilt` | accepted **resp_rate ∈ [6, 30] bpm inclusive** (matches passband — see harmonization note); filtered signal not flat (std > 1e-6) | RESP-only NaN: set F11–F12 to NaN; retain window |
| TEMP (chest) | 1 s moving-average smoothing → mean **and least-squares slope both computed on the SAME smoothed `valid` series** (time axis matches the shortened array) | uniform moving-average kernel **1 s = 700 samples** (`numpy.convolve`, `mode='valid'`); no Butterworth | n/a (FIR moving average, symmetric) | range sanity **20 < temp_mean < 45 °C** (guards S2 sensor-detach note) | **TEMP-only NaN:** set F09–F10 to NaN; **retain the window** and all other features |
| ACC (chest) | Magnitude = √(x²+y²+z²) — **context/QC only, not a model feature** | none | n/a | finite values only | not in the model matrix; QC flag only |

**Respiration contradiction — RESOLVED (Phase 2.1).** The earlier spec paired a 0.1–0.35 Hz band-pass
(≈ 6–21 breaths/min) with an accepted `resp_rate` range of 4–45 bpm, which is internally inconsistent
(the filter attenuates any breathing above ~21 bpm, yet rates up to 45 bpm were "accepted"). The passband
is now **0.10–0.50 Hz** and the accepted-rate quality gate is **6–30 breaths/min**, so the filter and the
acceptance range **agree by construction**. The upper bound was widened to 0.50 Hz (30 bpm) rather than
narrowed, so elevated breathing under TSST stress is not clipped. This is applied consistently in
`FEATURE_SPECIFICATION.csv` (F11/F12) and `FEATURE_FEASIBILITY_AUDIT.md`.

All parameters above are **fixed constants set a priori**; none is learned from data, so applying them
per-window before the split is leakage-safe. Recorded per constitution: filter type + order + cutoffs,
sampling rate (700 Hz), detector name, padding/edge behaviour, artifact-rejection rule, quality threshold,
and per-signal failure action (also in `FEATURE_SPECIFICATION.csv`). **A whole window is never dropped
because a single modality fails** — only that modality's features become NaN and are training-fold-imputed.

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

**Phase 2.2 update (2026-07-26).** ECG and RESP filtering is now **SOS/`sosfiltfilt`** (was transfer-function
`filtfilt`); the ECG/HRV quality gate is **≥21 R-peaks and ≥20 RR intervals** (was ≥20 R-peaks); TEMP slope is
computed on the **same 1 s-smoothed series** as the mean; RESP acceptance is **inclusive [6, 30] bpm**. These
match `FEATURE_SPECIFICATION.csv` and `04_CODE/FEATURE_QC.ipynb` line-for-line. Actual on-signal QC of this
exact extractor is **VERIFICATION-PENDING / BLOCKED** in the offline sandbox (SciPy uninstallable — R24,
`PYTHON_ENVIRONMENT_AUDIT.md`); it must be produced by running the notebook in a SciPy environment (Colab)
before this filter change is certified. The `find_peaks` height rule (0.35·mean) is carried from the
pre-registration and is flagged for supervisor confirmation.
