# Experiment Protocol — Nested Subject-Independent Validation (Phase 2, Gate B7)

> **STATUS: CONTINGENT DRAFT — NOT CERTIFIED, NOT FROZEN.**
> This document specifies the intended evaluation design only. It is **not** validated against the real WESAD archive because Gate B1 is BLOCKED (see `WESAD_ARCHIVE_AUDIT.md`). Every value that depends on the actual data — the usable subject list, per-class window counts, label integers, and any grid entry that must respect real sample counts — is marked **`[TBD — confirm after Gate B1]`**. Do not treat this as settled methodology or run it until the archive is inspected and Gates B2–B5 pass. No results, no expected performance, and no dataset facts are asserted here.

## 1. Purpose
Define a leakage-safe, subject-independent evaluation for a KNN binary stress classifier on WESAD, plus lightweight baselines, so that reported performance reflects generalisation to **unseen subjects**, not memorisation of individuals.

## 2. Evaluation unit and grouping
- **Grouping key:** `subject_id`. Every feature row carries its `subject_id` (enforced by the windowing spec).
- **Usable subjects:** `[TBD — confirm from WESAD_SUBJECT_AUDIT after Gate B1]` (WESAD is widely reported as 15 subjects S2–S17, but the exact usable set, including any excluded subject, must be read from the actual archive — not assumed here).
- **Hard rule:** no window from a subject may appear in both a training and a test partition at any level (outer or inner).

## 3. Outer evaluation — Leave-One-Subject-Out (LOSO)
- One complete subject is held out as the **test fold**; all remaining usable subjects form the **outer-training set**. Repeat until every subject has been the test fold exactly once → *N* outer folds where *N* = number of usable subjects `[TBD]`.
- The held-out subject's data is **never** used for scaling, imputation, feature selection, hyperparameter choice, or window-length choice.
- **Save every outer-fold prediction** (per window: `subject_id`, true label, predicted label, and predicted score/probability if valid) to a predictions file for pooled analysis in Gate B8.

## 4. Inner model selection (within each outer fold)
- Uses **only the outer-training subjects**. The held-out test subject is invisible here.
- **Group-aware inner cross-validation by subject:** prefer `StratifiedGroupKFold` (keeps class balance while never splitting a subject across inner train/validation); fall back to `GroupKFold` if stratified-group is invalid for the fold's class distribution.
- **Inner folds:** 3, unless the realised per-fold subject/class counts `[TBD after Gate B1]` justify another value (justification, if any, to be recorded in the decision log — not chosen from outer-test performance).
- **Primary tuning score:** macro-F1. **Secondary tuning score:** balanced accuracy (tie-break / reporting).
- The winning hyperparameter configuration is refit on the **full outer-training set** and applied once to the held-out subject.

## 5. Model pipelines (all leakage-safe)
Every model is a scikit-learn `Pipeline` so that all fitting happens inside the training partition of each fold (see Gate B6). The scaler/imputer are fit on training data only.

### 5.1 KNN (primary model) — hyperparameter grid
Grid is searched in the inner CV only; entries invalid for the realised sample counts are dropped `[TBD — validate k ≤ smallest inner-train class support after Gate B1]`.

| Hyperparameter | Values |
|----------------|--------|
| `n_neighbors` | 3, 5, 7, 9, 11, 15, 21 |
| `weights` | uniform, distance |
| `metric` | manhattan, euclidean |
| scaler (pipeline step) | StandardScaler, RobustScaler |

### 5.2 Baselines (identical outer folds, identical feature rows)
1. **`DummyClassifier(strategy="most_frequent")`** — mandatory majority-class reference.
2. **`LogisticRegression`** — small training-only grid (e.g. `C` over a short log-spaced range); `class_weight ∈ {None, "balanced"}` selected **inside inner CV**; scaler in the pipeline. No heavy tuning.

## 6. Fairness / comparability constraints
- All models (KNN, Dummy, LogReg) use the **same outer folds** and the **same feature matrix / window rows**.
- **Window length is fixed before evaluation** (Gate B5) and is **never** tuned on outer-test performance.
- Feature set is frozen in Gate B4 `[TBD]`; no per-fold feature engineering outside the pipeline.

## 7. Reproducibility
- Fixed `random_state` for every stochastic component (fold shuffling, LogReg solver where applicable); the seed value is recorded here once code exists `[TBD — record seed]`.
- Record exact package versions (`python`, `numpy`, `pandas`, `scikit-learn`, and any signal-processing library) in `04_CODE/requirements.txt` and an environment capture at run time.
- Persist: fold definitions (subject → fold map), chosen hyperparameters per outer fold, per-window predictions, and per-subject metrics.

## 8. Explicit prohibitions (restated)
No SMOTE in the core experiment; no global scaling/imputation/feature-selection; no test-subject information in tuning; no window-length selection by accuracy; no model trained until Gate B1 is unblocked and B2–B5 pass. High scores are not to be presented as credible until leakage and subject-independence are audited (Gate B9).

## 9. Dependencies
Requires (all currently blocked/pending): B2 subject structure, B3 label integers, B4 frozen features, B5 window policy with real per-subject/per-class counts. This protocol is frozen only when those are verified and this file's `[TBD]` markers are resolved.
