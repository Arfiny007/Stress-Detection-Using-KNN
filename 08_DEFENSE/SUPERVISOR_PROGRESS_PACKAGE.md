# Supervisor Progress Package — Stress Detection using K-Nearest Neighbors

**Status:** Consolidated, supervisor-ready progress package (Parallel Writing Track W1.1). This document is
readable on its own, without opening the full chapters. It reports **no classifier results and no expected
accuracy**; no model has been trained. Citations use temporary SRC IDs (A = full text inspected, SRC008; B =
official documentation / verified archive, SRC042 = WESAD, SRC044 = DriveDB).

## 1. Project identity

The thesis, "Stress Detection using K-Nearest Neighbors," is a B.Sc. in Computer Science and Engineering
project at American International University-Bangladesh (AIUB). The primary algorithm is K-Nearest Neighbors
(KNN); the task is binary stress vs non-stress classification on the WESAD wearable-physiology dataset; the
environment is Python/Colab with pandas, NumPy, scikit-learn, SciPy, and matplotlib; and the report follows the
AIUB six-chapter template with IEEE numbered citations. The current technical phase is Phase 2.2: the
design-and-evidence package is frozen and one feature-quality-control (QC) step remains before implementation.

## 2. One-page executive summary

The project has a substantial, verifiable foundation and is ready to move into implementation once one
controlled QC step runs and the supervisor certifies the package. The official WESAD archive has been verified
byte-for-byte, and its 15 usable subjects, per-sample labels, channel alignment, and per-condition durations
were audited directly from the real files. A researcher-defined binary label policy, a definitive 60-second
non-overlapping window index (160 stress / 375 non-stress = 535 windows, all single-label pure), a
pre-registered eleven-feature configuration with an accuracy-independent HRV fallback, a leakage-safe
preprocessing design, a nested subject-independent Leave-One-Subject-Out (LOSO) protocol, an imbalance-aware
metrics-and-statistics plan, and a twelve-threat leakage model are all frozen and internally reconciled. The
one open technical item is executing the exact SciPy feature extractor to produce the QC artifacts and the
automatic HRV-fallback decision. No model has been trained, no accuracy has been estimated, Phase 2 is not yet
certified, the eleven-feature set is not yet finally retained, and implementation is not yet authorized.

## 3. Problem, aim, objectives, and research questions

**Problem.** A reported stress classifier's performance does not always reflect how it would behave on a new
person, because of subject leakage (the same participant in train and test) and preprocessing leakage
(statistics learned from the whole dataset). At least one reviewed comparison study does not establish
participant-independent evaluation clearly [SRC008, A].

**Aim.** To develop and evaluate a reproducible, leakage-aware, subject-independent KNN pipeline that
classifies short windows of chest physiological signals into binary stress vs non-stress on WESAD, reporting
imbalance-aware performance and a transparent KNN hyperparameter analysis, framed as experimental
classification, not clinical diagnosis.

**Objectives.** (1) A reproducible ingestion/windowing/feature pipeline with fixed seeds and recorded
versions; (2) a leakage-safe scikit-learn Pipeline with training-fold-only imputation and scaling; (3)
subject-independent LOSO with nested inner CV; (4) accuracy plus precision, recall, F1, confusion matrix, and
imbalance-aware metrics; (5) a KNN hyperparameter analysis on training data only; (6) an honest comparison
against lightweight baselines.

**Research questions.** RQ1 — what subject-independent performance does the leakage-safe KNN pipeline achieve
(macro-F1, balanced accuracy, precision, recall, subject-level variability)? RQ2 — how do KNN hyperparameters
affect performance? RQ3 — how does KNN compare to lightweight baselines under identical folds?

## 4. Completed work

Complete and internally reconciled: archive verification; the 15-subject structure and label-integer audit; the
frozen researcher-defined binary policy; the definitive 535-window index; the eleven-feature configuration and
its 30% HRV fallback rule; the leakage-safe preprocessing design; the frozen nested-LOSO protocol with
deterministic KNN and Logistic-Regression selection; the imbalance-aware metrics plan with a frozen
subject-level bootstrap; the twelve-threat leakage model with data-independent checks executed and passing; and
the proposal, Chapter 1, and Chapter 3 drafts with a clean evidence ledger (level A/B only, no Consensus).

## 5. Verified dataset facts

| Property | Verified value |
|----------|----------------|
| SHA-256 | `5e15d2606adf16d819ba535c1786d92e94bae5ff5392f7ae01fb63f9938fd71c` |
| Byte size / ZIP integrity | 2,249,444,501 bytes / PASS (all 15 pickles load) |
| Usable subjects | 15 — S2–S11, S13–S17 (S1/S12 absent per README) |
| Chest signals (700 Hz) | ECG, EDA, EMG, RESP, TEMP, ACC |
| Alignment / quality | chest length == label length; no NaN/Inf/flat channels |
| Label integers | 0–7 present as documented |
| License | scientific, non-commercial, with credit |

These are verified from the actual archive files [SRC042, B], not from memory.

## 6. Windowing results

The unit of analysis is a 60-second non-overlapping window (42,000 samples at 700 Hz) with single-label purity;
windows spanning a label change are dropped, and every window is formed within one subject and one contiguous
condition block. Built by scanning contiguous label runs, the definitive index is 160 stress and 375 non-stress
windows, 535 in total, every one with purity 1.0. Per subject, stress ranges 10–12 and non-stress is 25, so
every subject contributes both classes (LOSO viable) and the overall balance is approximately 30% stress —
a real, moderate imbalance that mandates imbalance-aware metrics.

## 7. Proposed feature configuration and QC gate

The pre-registered primary configuration is eleven chest features: mean HR, SDNN, RMSSD, pNN50 (HRV); EDA mean,
std, slope; temperature mean and slope; and respiration rate and std. The chest accelerometer is not a
predictor (QC/context only), and the EDA SCR count is excluded (no validated threshold). The exact extractor is
subject to a QC gate that has **not yet run**: it audits all 15 subjects and records the per-subject HRV-missing
rate. A pre-registered, accuracy-independent fallback governs the HRV features — if any usable subject exceeds a
30% HRV-missing rate, the four HRV features are removed for all subjects on extraction-quality grounds alone.
The inclusion of the four HRV features is therefore contingent on the QC outcome, and no HRV percentage or QC
result is asserted.

## 8. Proposed model and validation

KNN is the primary model, tuned over k ∈ {3,5,7,9,11,15,21}, weights ∈ {uniform, distance}, metric ∈
{manhattan, euclidean}, and scaler ∈ {StandardScaler, RobustScaler}. Two baselines share the same folds: a
DummyClassifier(most_frequent) majority-class reference and a frozen Logistic-Regression pipeline. Evaluation is
nested and subject-independent: an outer 15-fold LOSO loop with an inner grouped 3-fold cross-validation
(StratifiedGroupKFold, GroupKFold fallback) so the held-out subject never influences tuning. Every candidate
configuration is evaluated in inner CV, then an explicit deterministic ranking function selects the winner
(macro-F1, then balanced accuracy, then fixed tie-breakers) — this is not ordinary grid-search refitting. The
winner is refit on all 14 training subjects and applied once to the held-out subject.

## 9. Leakage controls

Twelve leakage threats are enumerated with a prevention and a verification test each; not all have executed, and
none pending is claimed as passed. The data-independent design and window checks have executed and passed:
subject-disjoint LOSO folds (L01), non-overlapping windows (L02), single-label purity (L03), no pre-split
feature selection (L06), constant window length (L07), and no label-derived features (L09). Feature-matrix
checks such as the duplicate-window check (L08) are pending the real feature matrix, and the scikit-learn
pipeline tests for scaler and imputer fold-locality (L04, L05) run at implementation time. No high score will be
presented as credible until this harness passes on the real feature matrix.

## 10. Writing completed

The proposal draft, Chapter 1 (Introduction), and Chapter 3 (Proposed Model) are drafted and internally
consistent with the frozen design, and a supervisor progress report, figure specifications, meeting brief, and
decision-request list have been prepared. All prose cites only inspected level-A/B sources; background
physiology and KNN-property statements carry a visible `[SOURCE VERIFICATION REQUIRED]` marker rather than any
fabricated citation. The Chapter 1 abstract is deliberately deferred until results are frozen.

## 11. Current pending items

The exact feature-QC run (four artifacts + HRV-fallback decision); the two scikit-learn leakage checks at
implementation; supervisor confirmation of the `find_peaks` height rule and the SOS filter change; confirmation
of the provisional deadline dates and the deployment requirement; and attaching inspected sources to the
marked background statements.

## 12. Decisions requested

Confirmation of: WESAD as primary dataset; the binary mapping; the researcher-defined baseline+amusement
pooling; 60-second non-overlapping windows; KNN plus the Dummy and Logistic-Regression baselines; the nested
LOSO protocol; whether deployment is required; the actual submission/defense dates; any page-count requirement;
and conditional approval to implement after the QC gate closes, the methodology is accepted, and there is no
major change to the dataset or target. Details are in `SUPERVISOR_DECISION_REQUESTS.md`.

## 13. Immediate plan after approval

Run the feature-QC notebook in a compatible SciPy environment; paste the real QC rows and record the
HRV-fallback decision; close the open risks; then implement the leakage-safe pipeline and nested LOSO, run the
leakage harness on the real feature matrix, and generate per-subject and pooled metrics. Reproducibility is
built in from the start: a single fixed random seed governs all stochastic components, exact package versions
are recorded, and the subject-to-fold map, chosen hyperparameters, per-window predictions, and per-subject
metrics are all persisted so every reported number can be regenerated. Results are written only after they are
produced by executable code, and each result will be traced to a saved artifact before it enters the thesis.

## 14. Appendix: files available for inspection

- `06_THESIS/PROGRESS_REPORT_DRAFT.md`; `06_THESIS/CHAPTER_DRAFTS/CHAPTER_1_INTRODUCTION_DRAFT.md`;
  `06_THESIS/CHAPTER_DRAFTS/CHAPTER_3_PROPOSED_MODEL_DRAFT.md`; `06_THESIS/FIGURE_SPECIFICATIONS.md`.
- `03_RESEARCH_DESIGN/WESAD_ARCHIVE_AUDIT.md`, `WESAD_DATA_DICTIONARY.md`, `WESAD_WINDOW_SUBJECT_COUNTS.csv`,
  `WINDOWING_SPECIFICATION.md`, `FEATURE_SPECIFICATION.csv`, `EXPERIMENT_PROTOCOL.md`,
  `METRICS_AND_STATISTICS_PLAN.md`, `LEAKAGE_THREAT_MODEL.md`.
- `08_DEFENSE/SUPERVISOR_MEETING_BRIEF.md`, `SUPERVISOR_DECISION_REQUESTS.md`.
- `07_QA/WRITING_CLAIM_LEDGER.csv`, `WRITING_QA_LOG.md`.

**Guardrails honored:** no results, no expected accuracy, no KNN-superiority claim, no clinical/diagnostic
claim, no Consensus citation, no blocked (SRC003/SRC010) or scope-excluded (SRC020/SRC024) source cited;
feature-QC clearly pending; temporary SRC IDs pending IEEE freeze.
