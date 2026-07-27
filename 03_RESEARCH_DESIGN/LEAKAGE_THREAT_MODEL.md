# Leakage Threat Model (Phase 2, Gate B9) — FROZEN

**Status: FROZEN.** Every **data-independent** consistency check has been **executed** and passes
(harness: `04_CODE/leakage_verification.py`, output: `04_CODE/leakage_verification_results.txt`). The two
scikit-learn-dependent tests (scaler/imputer fold-locality) are implemented in the same harness and run at
model-implementation time; scikit-learn is not installable in this offline audit sandbox, so those two are
marked PENDING-at-implementation rather than fabricated as passed.

Each threat lists description, failure example, prevention, verification test, execution status, residual risk.

| threat_id | description | failure_example | prevention | verification_test | executed? | residual_risk |
|-----------|-------------|-----------------|------------|-------------------|-----------|---------------|
| L01 Subject leakage | Same subject in train and test | S5 windows in both training and the S5 test fold | LOSO by `subject_id`; one subject per outer test fold; 15 folds | assert train/test subject sets disjoint & sizes 14/1 for all 15 folds | **PASS** | Low |
| L02 Overlapping-window leakage | Overlapping windows duplicate rows across folds | 50 %-overlap windows share samples | non-overlapping 60 s windows (Gate B5) | assert no two windows share source-sample indices | **PASS** | Low |
| L03 Transition-window contamination | Window spanning a label change gets one label | window crossing baseline→stress labelled "stress" | drop windows not 100 % single-label; exclude transient(0) | recompute label purity; assert single-label & no transient kept | **PASS** | Low |
| L04 Scaling leakage | Scaler fit including test/val data | `StandardScaler` fit on all rows before CV | scaler inside `Pipeline`, training-fold only (Gate B6) | assert fitted scaler mean == training-fold mean and ≠ full-data mean | PENDING (sklearn at impl.) | Very low |
| L05 Imputation leakage | Imputer stats over all data | global median fills test NaNs | `SimpleImputer(median)` inside Pipeline, training-fold only | assert imputer fit only on training partition | PENDING (sklearn at impl.) | Very low |
| L06 Feature-selection leakage | Selection uses full-dataset labels | top-k features on all rows then CV | no global selection; any selection inside Pipeline/inner CV | grep pipeline for pre-split selection; assert none | **PASS (none planned)** | Low |
| L07 Hyperparameter / test leakage | Test fold influences tuning or window length | picking k or window length by outer-test macro-F1 | nested CV; window length fixed a priori | assert window length constant; predictions produced once after refit | **PASS (window len constant)** | Low |
| L08 Duplicate-window leakage | Exact/near-duplicate rows across partitions | repeated identical rows in train and test | no overlap (L02) + duplicate check | detect duplicate feature rows spanning folds | at implementation (needs features) | Low |
| L09 Questionnaire / label leakage | Self-report/label-derived signals as features | using a stress questionnaire score as a predictor | features physiological only; questionnaires excluded (scope §10) | assert feature list has no questionnaire/label-derived column | **PASS** | Low |
| L10 Temporal autocorrelation | Adjacent windows correlated within a subject | neighbour is the temporally adjacent same-subject window | subject-level grouping isolates each subject to one side | report subject-level variability; grouping blocks cross-subject case | design (disclosed) | Medium (inherent; disclosed as limitation) |
| L11 Subject-weighting bias | High-window subjects dominate pooled metrics | one subject drives pooled F1 | primary metrics per subject then averaged (Gate B8) | compare per-subject-mean vs pooled; report both | design | Low–medium |
| L12 Pooled-metric distortion | Pooled matrix hides per-subject spread | good pooled score masks near-zero recall subject | pooled secondary + labelled; per-subject spread reported | ensure headline claims cite per-subject stats | design (reporting discipline) | Low |

## Executed results (data-independent)
```
L01_loso_disjoint: PASS        L02_no_window_overlap: PASS
L03_single_label_purity: PASS  L07_window_len_constant: PASS
L09_no_label_derived_features: PASS
L04/L05 scaler+imputer fold-locality: PENDING (scikit-learn not installable offline; runs at implementation)
```

## Verification harness (runs before any metric is reported)
`04_CODE/leakage_verification.py` mechanically asserts L01–L09 (and L04/L05 once scikit-learn is available)
before any KNN result is generated. Threats L10–L12 are handled by design + reporting discipline (Gate B8) and
reviewed in the results audit (Phase 4). No high score will be presented as credible until this harness passes
on the real feature matrix.

## Status
All `[TBD]`/`[CONFIRM]` markers are resolved. The only items not yet *executed* are the two scikit-learn
pipeline tests, which are written and will run at implementation — this is stated honestly rather than claimed
as passed.
