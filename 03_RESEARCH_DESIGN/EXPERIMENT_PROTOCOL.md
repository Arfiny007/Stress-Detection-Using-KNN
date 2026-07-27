# Experiment Protocol — Nested Subject-Independent Validation (Phase 2, Gate B7) — FROZEN

**Status: FROZEN** against the verified WESAD archive (Gate B1 PASS; B2–B5 complete). The usable subject
list and per-class window counts are now real (`WESAD_SUBJECT_AUDIT.csv`). No classifier is trained in
Phase 2; this document is the frozen design to be executed after external certification. No results,
expected performance, or invented numbers appear here.

## 1. Purpose
A leakage-safe, subject-independent evaluation of a KNN binary stress classifier on WESAD, plus lightweight
baselines, so reported performance reflects generalisation to **unseen subjects**, not memorisation.

## 2. Evaluation unit and grouping
- **Grouping key:** `subject_id` on every feature row (enforced by the windowing spec).
- **Usable subjects (verified):** 15 — S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S13, S14, S15, S16, S17
  (S1, S12 absent). → **N = 15 outer folds.**
- **Hard rule:** no window from a subject may appear in both a training and a test partition at any level.

## 3. Outer evaluation — Leave-One-Subject-Out (LOSO)
- One subject held out as the **test fold**; the other 14 form the outer-training set. Repeat for all 15.
- The held-out subject is **never** used for scaling, imputation, feature selection, hyperparameter choice,
  or window-length choice.
- **Save every outer-fold prediction** (per window: `subject_id`, true label, predicted label, predicted
  score/probability if valid) for pooled analysis (Gate B8).

## 4. Inner model selection (within each outer fold)
- Uses **only the 14 outer-training subjects**; the test subject is invisible.
- **Group-aware inner CV by subject:** `StratifiedGroupKFold(n_splits=3, shuffle=True, random_state=42)`
  — keeps class balance while never splitting a subject across inner train/validation. **Fallback:**
  `GroupKFold(n_splits=3)` if a fold's class distribution makes stratified-group invalid; the fallback is
  logged in the decision log when triggered.
- **Inner folds:** 3 (justified by 14 training subjects; not chosen from outer-test performance).
- **Primary tuning metric:** macro-F1. **Secondary:** balanced accuracy.
- The winning configuration is refit on the **full 14-subject outer-training set** and applied once to the
  held-out subject.

## 5. Model pipelines (all leakage-safe scikit-learn `Pipeline`s)
Scaler/imputer fit on training data only (Gate B6).

### 5.1 KNN (primary) — hyperparameter grid (searched in inner CV only)
| Hyperparameter | Values |
|----------------|--------|
| `n_neighbors` (k) | 3, 5, 7, 9, 11, 15, 21 |
| `weights` | uniform, distance |
| `metric` | manhattan, euclidean |
| scaler (pipeline step) | StandardScaler, RobustScaler |

- **k validity:** a `k` is invalid **only when it exceeds the available inner-training samples**; such entries
  are dropped per fold at run time. With ~148 stress (minority) training windows per outer fold, all listed k
  (≤21) are valid, but validity is still checked programmatically. When k is large relative to minority
  support, **stress recall is examined explicitly** (large k can wash out the minority class).

### 5.2 KNN selection — FROZEN deterministic lexicographic order (Phase 2.2)
Within each outer fold, the winning KNN configuration is chosen by the following **exact lexicographic
order** over the inner-CV summary (highest priority first). Two scores are treated as tied **only** when
`numpy.isclose(a, b, rtol=0, atol=1e-12)`; otherwise the strictly larger value wins:
1. **Mean inner macro-F1** — descending
2. **Mean inner balanced accuracy** — descending
3. `weights` — `"uniform"` **before** `"distance"`
4. `metric` — `"euclidean"` **before** `"manhattan"`
5. scaler — `StandardScaler` **before** `RobustScaler`
6. `k` (`n_neighbors`) — **descending** (larger k wins)

**Implementation note (required):** ordinary `GridSearchCV(refit="macro_f1")` does **not** apply this full
order — its default refit breaks ties by the first-seen row, which depends on grid iteration order, not on
rules 3–6. Selection is therefore implemented with an **explicit callable refit** (or a post-hoc selector
over `cv_results_`) that sorts candidates by the tuple
`(-mean_macro_f1, -mean_balanced_accuracy, weights_rank, metric_rank, scaler_rank, -k)` using the
`numpy.isclose(atol=1e-12)` tie definition above, and returns the top row's index. The selector is unit-tested
on a synthetic tie before use. `k` validity (rule from §5.1) is applied **before** ranking.

### 5.3 Baselines (identical outer folds, identical feature rows)
1. **`DummyClassifier(strategy="most_frequent")`** — mandatory majority-class reference. Not tuned.
2. **`LogisticRegression` — FROZEN pipeline and grid (Phase 2.2).**
   Pipeline (in order): `SimpleImputer(strategy="median")` → scaler → `LogisticRegression(penalty="l2",
   solver="liblinear", max_iter=2000, random_state=42)`. All fitting occurs **inside grouped inner CV**
   (training folds only). Exact grid searched in inner CV:

   | Hyperparameter | Values |
   |----------------|--------|
   | scaler (pipeline step) | `StandardScaler`, `RobustScaler` |
   | `C` | 0.01, 0.1, 1, 10, 100 |
   | `class_weight` | `None`, `"balanced"` |

### 5.4 Logistic-Regression selection — FROZEN deterministic lexicographic order (Phase 2.2)
Same `numpy.isclose(rtol=0, atol=1e-12)` tie definition as §5.2. Order (highest priority first):
1. **Mean inner macro-F1** — descending
2. **Mean inner balanced accuracy** — descending
3. `class_weight` — `None` **before** `"balanced"`
4. scaler — `StandardScaler` **before** `RobustScaler`
5. `C` — **closest to 1** (minimise `|log10(C)|`)
6. tie in rule 5 → **smaller C** (the value equally distant from 1 but smaller)

Implemented with the same explicit-callable-refit strategy as §5.2 (not left to `GridSearchCV`'s default
tie-break). The winning configuration is refit on the full 14-subject outer-training set and applied once to
the held-out subject.

## 6. Fairness / comparability constraints
- KNN, Dummy, and LogReg use the **same outer folds** and the **same feature matrix / window rows**.
- **Window length is fixed a priori** (Gate B5; definitive index = 160 stress / 375 non-stress = 535
  windows) and **never** tuned on outer-test performance.
- **Feature matrix frozen (Phase 2.1):** exactly the **11 core features** F01–F07, F09–F12
  (`FEATURE_SPECIFICATION.csv`); chest ACC and EDA SCR count are excluded from the matrix. No per-fold
  feature engineering outside the Pipeline. The HRV-extraction fallback (drop F01–F04 for **all** subjects
  if the HRV-missing rate exceeds the pre-registered 30 % threshold on any subject) is decided on
  extraction quality only, never on classification performance, and is fixed **before** modelling.

## 7. Reproducibility
- `random_state=42` for all stochastic components (inner-fold shuffling, LogReg solver where applicable).
- Record exact package versions (`python`, `numpy`, `pandas`, `scikit-learn`, signal-processing library) in
  `04_CODE/requirements.txt` and capture the environment at run time.
- Persist: subject→fold map, chosen hyperparameters per outer fold, per-window predictions, per-subject metrics.

## 8. Explicit prohibitions (restated)
No SMOTE in the core experiment; no global scaling/imputation/feature-selection; no test-subject information
in tuning; no window-length selection by accuracy; **no model trained until external certification of Phase 2**.
High scores are not credible until leakage and subject-independence are audited (Gate B9).

## Status
All previously-`[TBD]` values (usable subject list, N, k-validity threshold, seed) are resolved from the real
archive and fixed above. This protocol is **frozen** pending external certification.

**Phase 2.2 freeze (2026-07-26).** The KNN selection order (§5.2), the exact Logistic-Regression pipeline and
grid (§5.3: `SimpleImputer(median)` → {StandardScaler, RobustScaler} → `LogisticRegression(penalty="l2",
solver="liblinear", max_iter=2000, random_state=42)`; `C ∈ {0.01,0.1,1,10,100}`; `class_weight ∈ {None,
"balanced"}`), and the LR selection order (§5.4) are now **frozen** with an **explicit-callable-refit**
selector (not `GridSearchCV`'s default tie-break) and the `numpy.isclose(rtol=0, atol=1e-12)` tie definition.
No model is executed in Phase 2.2.
