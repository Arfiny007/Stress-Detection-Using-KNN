# Leakage Threat Model (Phase 2, Gate B9)

> **STATUS: CONTINGENT DRAFT — NOT CERTIFIED.**
> Gate B1 is BLOCKED. This threat model is a design-time control catalogue; its verification tests can only be **executed** once the real archive and pipeline exist (Gates B1–B5). No dataset facts or results are asserted here.

Each threat lists: description, a concrete failure example, the prevention built into the design, the verification test that will confirm the prevention, and the residual risk after mitigation.

| threat_id | description | failure_example | prevention | verification_test | residual_risk |
|-----------|-------------|-----------------|------------|-------------------|---------------|
| L01 Subject leakage | Same subject's data in train and test | S5 windows in both training and the S5 test fold → inflated score | LOSO grouping by `subject_id`; one subject per outer test fold | Assert train/test `subject_id` sets are disjoint every outer fold; fail run if not | Low if grouping enforced programmatically |
| L02 Overlapping-window leakage | Overlapping windows put near-duplicate rows across folds | 50%-overlap windows share samples; neighbours across the split are trivially close | Non-overlapping windows (Gate B5); grouping by subject | Check no two windows share source-sample indices; confirm overlap = 0 | Low (design uses no overlap) |
| L03 Transition-window contamination | A window spanning a label change gets a single label | Window crossing baseline→stress labelled "stress" but half is baseline | Drop windows crossing label transitions; one condition per window (Gate B5) | Recompute each window's label purity from raw labels; assert single-label | Low–medium `[verify after B3/B5]` |
| L04 Scaling leakage | Scaler fit on data including test/validation | `StandardScaler` fit on all rows before CV → test statistics leak | Scaler inside `Pipeline`, fit on training fold only (Gate B6) | Inspect fitted scaler params differ per fold; unit-test pipeline on toy data | Very low |
| L05 Imputation leakage | Imputer statistics computed over all data | Global median fills test `NaN`s using test distribution | `SimpleImputer(median)` inside Pipeline, training-fold only | Confirm imputer fit only on training partition | Very low |
| L06 Feature-selection leakage | Feature selection uses full-dataset labels | Selecting top-k features on all rows then CV → optimistic | No global selection; any selection goes inside the Pipeline/inner CV | Grep pipeline for pre-split selection; assert none | Low (none planned) |
| L07 Hyperparameter / test leakage | Test fold influences tuning or window-length choice | Picking k or window length by outer-test macro-F1 | Nested CV: tuning on inner folds of outer-training only; window length fixed a priori (Gate B7) | Audit that test predictions are produced once, after refit; window length constant across runs | Low |
| L08 Duplicate-window leakage | Exact/near-duplicate rows across partitions | Repeated identical feature rows land in train and test | No overlap (L02) + optional duplicate check | Detect duplicate feature rows spanning folds; report count | Low |
| L09 Questionnaire / label leakage | Self-report or label-derived signals used as features | Using a stress questionnaire score as a predictor | Self-reports excluded as predictors (scope §10); features are physiological only | Confirm feature list contains no questionnaire/label-derived column | Low |
| L10 Temporal autocorrelation | Adjacent windows correlated in time within a subject | Neighbour in feature space is the temporally adjacent window of same subject | Subject-level grouping isolates each subject to one side; report subject-level variability | Sensitivity note in results; grouping already blocks cross-subject case | Medium (inherent to physiological time series; disclosed as limitation) |
| L11 Subject-weighting bias | Subjects with more windows dominate pooled metrics | A high-window subject drives pooled F1 | Primary metrics computed per subject then averaged (Gate B8) | Compare per-subject-mean vs pooled; report both | Low–medium (mitigated by per-subject primary unit) |
| L12 Pooled-metric distortion | Pooled confusion matrix hides per-subject spread | Good pooled score masks a subject with near-zero recall | Pooled metrics secondary + labelled; per-subject spread (SD/IQR/CI) reported | Ensure every headline claim cites per-subject stats, not pooled alone | Low (reporting discipline) |

## Verification harness (to run after Gate B1)
A small automated test suite will assert L01–L08 mechanically before any metric is reported: disjoint subject sets per fold, zero window overlap, single-label windows, fold-local scaler/imputer fitting, single-shot test prediction, and duplicate-row detection. Threats L09–L12 are handled by design + reporting discipline and reviewed in the results audit.

## Dependencies
Execution of every verification test requires the real archive (B1), verified labels (B3), frozen features (B4), and the windowed feature matrix (B5). Until then this is a control catalogue, not a passed audit.
