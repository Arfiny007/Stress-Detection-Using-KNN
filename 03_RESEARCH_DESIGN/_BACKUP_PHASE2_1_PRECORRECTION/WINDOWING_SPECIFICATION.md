# Windowing Specification (Phase 2, Gate B5) — VERIFIED & FROZEN

**Status: FROZEN** against the real archive. Window counts below are computed from the actual per-subject
label channels (`WESAD_SUBJECT_AUDIT.csv`, `WESAD_LABEL_AUDIT.csv`), not assumed.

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
Per-subject counts are in `WESAD_SUBJECT_AUDIT.csv`. Cohort totals:

| Class | Definition | Total 60 s windows |
|-------|------------|--------------------|
| Stress | label 2 | **160** |
| Non-stress | label 1 + label 3 | **377** |
| **Total** | | **537** |

Approximate class balance: **≈ 30 % stress / 70 % non-stress** — a real, moderate imbalance that mandates
imbalance-aware metrics (macro-F1, balanced accuracy) and forbids reporting accuracy alone. Per-subject
stress windows range ~10–12 and non-stress ~25–26, so every subject contributes both classes (LOSO viable).

## 4. Feasibility for KNN / LOSO
537 windows × a compact feature vector (`FEATURE_SPECIFICATION.csv`) across 15 subjects is small and
Colab-feasible. Each LOSO outer fold trains on 14 subjects (~500 windows) and tests on 1 (~35 windows).
Minority (stress) support per training fold is ~148 windows — comfortably larger than the largest planned
`k` (21), so no `k` in the grid is structurally invalid on training data (validated per fold at run time).

## 5. Quality / artifact handling at the window level
- A window whose HRV features fail their quality check (Gate B4) keeps physiological features but leaves
  HRV features as `NaN`, handled by the training-fold imputer — the window is **not** discarded solely for
  HRV failure (avoids silently dropping stress windows).
- Windows failing the temperature range sanity (e.g. sensor-detach) are flagged; a window is dropped only
  by the pre-registered single-label / physiological-range rules above, never by an ad-hoc post-hoc rule.

## 6. Prohibitions (restated)
No overlapping windows; no cross-subject or cross-condition windows; no window-length tuning by accuracy;
window/label logic is fixed before any modelling.
