# Metrics and Statistics Plan (Phase 2, Gate B8) — FROZEN

**Status: FROZEN** against the verified archive (N = 15 subjects; ~30 % stress / 70 % non-stress). Defines
*which* quantities are computed and *how* they are reported. Contains **no results and no expected numbers**.
Nothing is run until external certification.

## 1. Class convention
- **Positive class = stress (label 2).**
- **Negative class = non-stress (label 1 baseline + label 3 amusement).**

## 2. Primary reporting unit: the subject (not the pooled window)
Windows within a subject are correlated, so headline results are computed **per held-out subject** (one value
per LOSO outer fold, N = 15), then summarised across subjects. Pooled-window metrics are secondary and labelled.

## 3. Per-subject metrics (each LOSO held-out subject)
- Macro-F1 (primary)
- Balanced accuracy
- Stress-class precision
- Stress-class recall / sensitivity
- Stress-class F1
- **Specificity = TN / (TN + FP)** (true-negative rate on non-stress)
- Number of stress and non-stress windows in that subject (from `WESAD_SUBJECT_AUDIT.csv`)

Accuracy is recorded but is **not** the headline metric (imbalance makes it insufficient — constitution rule).

## 4. Across-subject summary (over the 15 per-subject values, per metric)
- **Mean and standard deviation**
- **Median and interquartile range (IQR)**
- **95 % confidence interval over subjects by subject-level bootstrap.**

**Bootstrap — FROZEN settings (Phase 2.2):**
- **10,000** bootstrap resamples.
- **`random_state=42`** (single fixed seed for the whole bootstrap procedure; the resampling RNG is seeded once).
- **Resample subjects, never windows** — each resample draws 15 subjects **with replacement** from the 15
  held-out subjects, then recomputes the statistic (e.g. the mean of the per-subject metric).
- **Percentile 95 % CI** — the 2.5th and 97.5th percentiles of the 10,000 bootstrap statistics.
- Report **mean, SD, median, and IQR** of the per-subject values alongside the CI.

The **normal-approximation CI fallback is removed**: with only 15 subjects the subject-level percentile
bootstrap is the sole CI method, and small-N uncertainty is stated plainly. Subject-level variability (SD/IQR)
is itself a reported finding (answers part of RQ1).

## 5. Secondary pooled reporting (all outer-fold predictions combined; labelled "pooled, secondary")
- One confusion matrix from all saved outer-fold predictions.
- Pooled precision, recall, F1, balanced accuracy, specificity.
- **ROC-AUC only if** valid continuous scores/probabilities exist for the chosen KNN configuration (e.g.
  `weights="distance"` neighbour-vote proportions) **and** the interpretation is justified; otherwise omitted,
  not fabricated. Pooled metrics are flagged as distortable by per-subject window-count imbalance (Gate B9, L12).

## 6. Model comparison (KNN vs Logistic Regression; KNN vs Dummy)
- Paired **per-subject difference** `Δ_s = macroF1_KNN(s) − macroF1_LogReg(s)` on identical outer folds.
- Report the **median of Δ** and a **subject-level bootstrap CI of Δ** using the **same frozen bootstrap
  settings as §4** (10,000 resamples, `random_state=42`, percentile 95 % CI, resampling **subjects**).
  **Paired subject indices are preserved:** each bootstrap resample draws a set of subject indices **once**
  and uses those **same** indices for both models' per-subject scores, so the paired difference structure is
  maintained (never resample the two models independently).
- A **Wilcoxon signed-rank test** on the paired differences is reported **exploratory only**, and only when
  its assumptions and the count of non-zero pairs permit (checked at run time; with N = 15 the test is
  under-powered and treated as descriptive). **No normal-approximation fallback.**
- **No strong statistical-superiority claim** from overlapping-training LOSO folds; language stays cautious
  ("in this dataset, under this protocol…"). KNN superiority is never asserted merely because KNN is the focus.

## 7. Reporting hygiene
- Every reported number traces to a saved artifact (per-subject metrics table, pooled predictions) generated
  by executable code (constitution: results only after code).
- KNN and baselines reported side by side on identical folds.
- CIs and variability accompany every headline metric; no point estimate stands alone.

## Status
Previously-`[TBD]` values (N, per-class counts, pair counts) are resolved from the real archive. Frozen pending
external certification.
