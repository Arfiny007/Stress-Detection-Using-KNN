# Supervisor Meeting Brief — Stress Detection using K-Nearest Neighbors

**Status:** DRAFT for a supervisor progress meeting — Parallel Writing Track W1. No classifier results exist;
none are claimed.

## One-paragraph project summary

This thesis builds a reproducible, leakage-aware, subject-independent K-Nearest Neighbors (KNN) pipeline that
classifies 60-second windows of chest physiological signals from the WESAD dataset into binary stress vs
non-stress states, reporting imbalance-aware, per-subject metrics and comparing KNN honestly against a
majority-class reference and Logistic Regression. The dataset has been verified from the actual archive, and
the full methodology — binary-label policy, windowing, features, preprocessing, nested Leave-One-Subject-Out
evaluation, metrics, and leakage controls — is frozen. One quality-control step (running the exact SciPy
feature extractor) remains before implementation, and no model has been trained.

## 90-second verbal progress summary

"The approved title is Stress Detection using K-Nearest Neighbors. **The dataset audit is complete**: I selected
WESAD and verified the official archive byte-for-byte — the checksum matches, and I confirmed **15 usable
subjects**, all chest channels aligned to the label channel, and no missing or flat channels. I froze the
binary task as stress equals label 2 and non-stress equals baseline plus amusement, with meditation and
transient excluded; pooling baseline and amusement is a researcher-defined design choice, not something the
WESAD authors endorsed. From contiguous label runs I built the definitive window index: **535 pure,
non-overlapping windows** — 160 stress and 375 non-stress, about 30% stress. **The methodology is fully
designed**: eleven chest features covering HRV, EDA, temperature, and respiration; nested subject-independent
evaluation with an outer 15-fold Leave-One-Subject-Out loop and an inner grouped 3-fold cross-validation, tuned
on macro-F1, with all scaling and imputation kept inside training folds; per-subject metrics with a
subject-level bootstrap; and majority-class and Logistic-Regression baselines. **Chapters 1 and 3 are
drafted.** The one controlled gate that remains is the **exact feature-QC run**, which confirms the HRV
features meet the pre-registered 30% quality threshold before any modelling — that is a deliberate
methodological checkpoint, not a result. **No model result exists yet, and none has been invented.** I am
**requesting your approval of the dataset, the label mapping, and the protocol before I proceed to
implementation.**"

## Major completed work

Archive verification (SHA-256, ZIP integrity, README/license); 15-subject structure and label-integer audit
from the real files; frozen researcher-defined binary policy; definitive 60-second non-overlapping window index
(160/375/535, all single-label pure); eleven-feature configuration with an accuracy-independent 30% HRV
fallback; leakage-safe preprocessing design; frozen nested-LOSO protocol with deterministic KNN and
Logistic-Regression selection orders; imbalance-aware metrics-and-statistics plan with a frozen subject-level
bootstrap; twelve-threat leakage model with data-independent checks executed and passing; and a proposal draft
with a clean 4-row evidence ledger (all level A/B, no Consensus citation).

## Verified quantitative audit facts

| Fact | Value |
|------|-------|
| Usable subjects | 15 (S2–S11, S13–S17); S1/S12 absent |
| Archive SHA-256 | `5e15d2606adf16d819ba535c1786d92e94bae5ff5392f7ae01fb63f9938fd71c` |
| Stress windows | 160 |
| Non-stress windows | 375 |
| Total windows | 535 (all single-label purity 1.0) |
| Class balance | ≈ 30% stress / 70% non-stress |
| Window length / overlap | 60 s / 0% |
| Core features | 11 (contingent on HRV-QC gate) |
| Outer folds | 15 (LOSO) |
| Inner CV | grouped 3-fold |

## Current methodology (one line each)

Data: WESAD chest signals. Target: binary stress (2) vs non-stress (1+3). Unit: 60 s non-overlapping windows.
Features: 11 chest features. Preprocessing: fixed signal filters + training-fold-only impute/scale in a
Pipeline. Models: KNN (primary), Dummy, Logistic Regression. Evaluation: nested subject-independent LOSO.
Metrics: per-subject macro-F1, balanced accuracy, precision/recall/F1, specificity, with subject-level
bootstrap CIs.

## What is still pending

The feature-QC run of the exact SciPy extractor across all 15 subjects, which produces four QC artifacts and
the automatic HRV-fallback decision. The two scikit-learn-dependent leakage checks (scaler/imputer
fold-locality) run at implementation. Supervisor confirmation of the `find_peaks` height rule and the SOS
filter change. Provisional deadline dates and the deployment requirement remain to be confirmed.

## Why model results are not yet shown

Per the project's own methodology rule, results are written only after they are produced by executable code. No
classifier has been trained, no accuracy has been estimated, and the feature-QC step is a controlled
methodological gate that has not yet been executed in a compatible SciPy environment. Presenting any number now
would be fabrication.

## Evidence that no data or result was fabricated

Every quantitative fact traces to an inspected archive file or a frozen design document; the feature-QC report
rows are explicitly marked "pending"; the results folder contains no trained-model output; the leakage harness
records which checks executed and which remain pending; and the proposal cites only independently inspected
level-A/B sources with a matching claim ledger.

## Work planned immediately after approval

Run the feature-QC notebook in Colab; paste the real QC rows and record the HRV-fallback decision; close the
open risks; then implement the leakage-safe pipeline and nested LOSO, run the leakage harness on the real
feature matrix, and generate per-subject and pooled metrics.

## Files to show in order

1. **Supervisor Progress Report** — `06_THESIS/PROGRESS_REPORT_DRAFT.md` (or the consolidated
   `08_DEFENSE/SUPERVISOR_PROGRESS_PACKAGE.md`).
2. **Verified archive and window-summary table** — `03_RESEARCH_DESIGN/WESAD_ARCHIVE_AUDIT.md`,
   `WESAD_DATA_DICTIONARY.md`, and `WESAD_WINDOW_SUBJECT_COUNTS.csv`.
3. **Chapter 1** — `06_THESIS/CHAPTER_DRAFTS/CHAPTER_1_INTRODUCTION_DRAFT.md`.
4. **Chapter 3** — `06_THESIS/CHAPTER_DRAFTS/CHAPTER_3_PROPOSED_MODEL_DRAFT.md`.
5. **Nested LOSO diagram** — Figure 4 in `06_THESIS/FIGURE_SPECIFICATIONS.md`.
6. **Leakage-control table** — `03_RESEARCH_DESIGN/LEAKAGE_THREAT_MODEL.md` (and Table H in the progress report).
7. **Supervisor decision requests** — `08_DEFENSE/SUPERVISOR_DECISION_REQUESTS.md`.
8. **Technical next-action plan** — `00_GOVERNANCE/NEXT_ACTION.md` (feature-QC run, then certification).
