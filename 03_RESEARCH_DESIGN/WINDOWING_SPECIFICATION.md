# Windowing Specification (Phase 2, Gate B5) — VERIFIED & FROZEN

**Status: FROZEN** against the real archive. Window counts below are computed from the actual per-subject
label channels by **scanning contiguous label runs** (`04_CODE/build_window_index.py` →
`WESAD_WINDOW_INDEX.csv`), not by dividing aggregate per-condition durations. **Phase 2.1 correction:** the
definitive index yields **160 stress / 375 non-stress = 535 windows** (all purity = 1.0), superseding the
earlier 160/377/537 figure, which had double-counted 2 non-stress windows by flooring the *summed*
baseline+amusement duration instead of tiling each contiguous block separately (reconciliation in §3).

## 1. Window definition (frozen)
- **Length:** **60 seconds** = 42,000 samples at the 700 Hz chest/label rate.
- **Overlap:** **none (0 %)** — non-overlapping, tiling windows. Retaining HRV (which needs enough beats
  for stable time-domain estimates) motivates the 60 s length; non-overlap eliminates overlapping-window
  leakage (threat L02) by construction.
- **Unit of analysis:** one feature row per window, tagged with `subject_id` and the window's condition label.
- Window length is **fixed a priori** and is **never** tuned against outer-test performance (constitution).

## 2. Label assignment & transition handling (frozen)
- A window is assigned a condition only if **100 % of its samples share the same protocol label**
  (single-label purity). Windows spanning a label change are **dropped** (threat L03).
- Included conditions: **stress = label 2 (positive)**; **non-stress = label 1 (baseline) + label 3 (amusement)**.
- Excluded from all windows: **label 0 (transient), 4 (meditation), 5/6/7 (ignore)** — see binary policy in
  `SCOPE_SPECIFICATION.md` §8. The baseline+amusement pooling is **researcher-defined** (the README does not
  define a binary grouping), not author-endorsed.
- Windows are formed **within a single subject and single condition block**; no window crosses subjects.

## 3. Realised window counts (verified, 60 s non-overlap, per-condition single-label)
Per-subject counts are in `WESAD_WINDOW_SUBJECT_COUNTS.csv` (derived from `WESAD_WINDOW_INDEX.csv`) and
mirrored in `WESAD_SUBJECT_AUDIT.csv`. Cohort totals (contiguous-run method):

| Class | Definition | Total 60 s windows |
|-------|------------|--------------------|
| Stress | label 2 | **160** |
| Non-stress | label 1 + label 3 | **375** |
| **Total** | | **535** |

Approximate class balance: **≈ 30 % stress / 70 % non-stress** — a real, moderate imbalance that mandates
imbalance-aware metrics (macro-F1, balanced accuracy) and forbids reporting accuracy alone. Per-subject
stress windows range 10–12 and non-stress is 25 for every subject, so every subject contributes both
classes (LOSO viable).

**Reconciliation with the earlier 160/377 figure.** The windows are now built by tiling **each contiguous
condition block separately** and dropping each block's trailing remainder (< 60 s). Because non-stress
pools two *separate* blocks (baseline, then amusement), the correct count is
`floor(baseline_samples/W) + floor(amusement_samples/W)`, which is ≤ the earlier
`floor((baseline+amusement)/W)`. For **S5** and **S13** the earlier aggregate floor over-counted by exactly
one non-stress window each (S5: 19+6=25 vs 26; S13: 19+6=25 vs 26; W = 42,000 samples), so non-stress falls
377 → **375**. **Stress is unchanged at 160** (label 2 is a single contiguous block per subject, so
per-block and aggregate flooring coincide). No purity-1.0 window was lost; only two never-valid
cross-block remainders were removed. All 535 accepted windows have `label_purity == 1.0` by construction
(windows are formed strictly inside one single-label run). Rejected trailing/short/excluded-label runs are
enumerated in `WESAD_WINDOW_REJECTIONS.csv`.

## 4. Feasibility for KNN / LOSO
535 windows × a compact feature vector (`FEATURE_SPECIFICATION.csv`) across 15 subjects is small and
Colab-feasible. Each LOSO outer fold trains on 14 subjects (~500 windows) and tests on 1 (~35 windows).
Minority (stress) support per training fold is ~148 windows — comfortably larger than the largest planned
`k` (21), so no `k` in the grid is structurally invalid on training data (validated per fold at run time).

## 5. Quality / artifact handling at the window level
- **Per-modality NaN, never whole-window drop for a signal failure.** A window whose HRV features fail their
  quality check keeps all other features and leaves only F01–F04 as `NaN` (training-fold imputed). Likewise a
  temperature-range failure (e.g. S2 sensor-detach) sets **only** F09–F10 to `NaN`; an EDA-flat failure sets
  only F05–F07; a RESP failure sets only F11–F12. The window is **retained** in every case — no stress or
  non-stress window is silently dropped because one modality failed (see `PREPROCESSING_SPECIFICATION.md`
  Part A "failure action" and `FEATURE_SPECIFICATION.csv`).
- A window is **dropped only** by the pre-registered rules in §2 (not 100 % single-label, or an
  excluded/transient label, or an incomplete trailing remainder) — never by an ad-hoc post-hoc rule.

## 6. Prohibitions (restated)
No overlapping windows; no cross-subject or cross-condition windows; no window-length tuning by accuracy;
window/label logic is fixed before any modelling.
