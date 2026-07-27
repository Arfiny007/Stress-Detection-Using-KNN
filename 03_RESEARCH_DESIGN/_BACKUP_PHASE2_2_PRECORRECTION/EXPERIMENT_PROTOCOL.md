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

### 5.2 Deterministic tie-break for hyperparameter selection
1. higher macro-F1; 2. higher balanced accuracy; 3. simpler configuration (smaller grid footprint:
uniform < distance, euclidean/standard preferred, fewer effective parameters); 4. **larger k** when
otherwise effectively tied (favours smoother, lower-variance boundaries).

### 5.3 Baselines (identical outer folds, identical feature rows)
1. **`DummyClassifier(strategy="most_frequent")`** — mandatory majority-class reference.
2. **`LogisticRegression`** — lightweight baseline; small training-only grid (`C` over a short log-spaced
   range; `class_weight ∈ {None, "balanced"}`) selected inside inner CV; scaler in the pipeline. No heavy tuning.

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
