# Thesis Proposal (Draft) — Stress Detection using K-Nearest Neighbors

**Institution:** American International University-Bangladesh (AIUB) · B.Sc. in Computer Science and Engineering
**Status:** DRAFT for external supervisor certification. **Not final thesis prose; not the abstract.**
No results are reported — no classifier has been trained (constitution: results only after executable code,
Phase 3+). Citations use **temporary SRC IDs**; IEEE numbering is assigned only when the reference order is
frozen (Phase 6). Every evidence-backed claim is registered in `PROPOSAL_CLAIM_LEDGER.csv`.

**Source-status legend:** A = full text inspected (SRC008); B = official documentation inspected
(SRC042 = WESAD dataset; SRC044 = DriveDB). **No abstract-only (Consensus, level C) source is cited in this
proposal** — unverified level-C claims were removed rather than retained on Consensus authority (Phase 2.2,
`SOURCE_AUDIT.md`). SRC003 (MC05) and SRC010 (MC06) remain **blocked** and are not cited; scope-excluded
emotion sources (SRC020, SRC024) are not cited.

---

## 1. Background
Stress is a physiological and psychological response to demanding stimuli, and there is broad interest in
monitoring it continuously and unobtrusively from wearable physiological signals such as the electrocardiogram
and electrodermal activity. A publicly available multimodal wearable dataset, **WESAD**, provides synchronised
chest and wrist physiological recordings for stress and affect research [SRC042, B]. Throughout, "stress" is
treated as an **experimental classification target**, kept conceptually distinct from mental workload,
anxiety, depression, emotion, and arousal, and never as a clinical diagnosis.

## 2. Problem statement
Some reported stress-classification studies do not clearly establish participant-independent evaluation or
provide sufficient information to rule out data leakage; for example, one comparison study reports a 70:30
train/test split alongside a figure referring to cross-validation, an internally inconsistent validation
description from which participant-independence cannot be established [SRC008, A]. This motivates a
transparent, leakage-audited, **subject-independent** evaluation of a simple, interpretable classifier for
binary stress detection on public data.

## 3. Aim
To develop and evaluate a reproducible, leakage-aware, subject-independent **K-Nearest Neighbors (KNN)**
pipeline that classifies short windows of physiological wearable-sensor data into **binary stress vs
non-stress** states on the WESAD benchmark, reporting imbalance-aware performance and a transparent KNN
hyperparameter analysis — framed strictly as experimental stress classification, not clinical diagnosis.

## 4. Objectives
1. Assemble a reproducible WESAD ingestion, windowing, and feature-extraction pipeline with fixed random
   seeds and recorded package versions.
2. Implement a leakage-safe scikit-learn `Pipeline` (imputation and scaling fitted inside training folds
   only) combining a scaler with KNN.
3. Evaluate under subject-independent Leave-One-Subject-Out (LOSO) cross-validation, with nested inner
   cross-validation so the held-out subject never influences tuning.
4. Report accuracy **plus** precision, recall, F1-score, confusion matrix, and imbalance-aware metrics
   (macro-F1, balanced accuracy); use ROC-AUC only where valid probability scores exist and are justified.
5. Conduct a KNN hyperparameter analysis (k, distance metric, weighting, scaler) selected on training data only.
6. Compare KNN against lightweight, protocol-justified baselines (a majority-class DummyClassifier and
   Logistic Regression) under identical folds, reporting differences cautiously.

## 5. Research questions
- **RQ1:** What subject-independent binary stress-classification performance does a leakage-safe KNN pipeline
  achieve on WESAD, as measured by macro-F1, balanced accuracy, precision, recall, and subject-level variability?
- **RQ2:** How do KNN hyperparameters (k, distance metric, weighting) affect subject-independent performance?
- **RQ3:** How does KNN compare to lightweight baselines under identical subject-independent evaluation?

## 6. Motivation
KNN is a simple, non-parametric, interpretable classifier with few hyperparameters, which makes it a suitable
subject for a rigorous, reproducible baseline study. Because stress datasets are typically class-imbalanced,
accuracy alone is insufficient, so precision, recall, and F1 are reported as standard companion metrics. The
emphasis here is methodological rigor (leakage-safety, subject-independence, honest reporting) rather than a
novel algorithm.

## 7. Research gap
At least one reviewed comparison study does not establish participant-independent evaluation clearly
[SRC008, A]. This thesis therefore adopts an explicitly subject-independent and leakage-audited protocol,
targeting that gap for KNN specifically. **No novelty is claimed merely for using KNN.**

## 8. Proposed methodology
**Data unit.** Non-overlapping 60-second windows of chest (RespiBAN) signals, each tagged with `subject_id`
and a single condition label (single-label purity enforced; transition windows dropped).

**Features (frozen — 11-feature core).** From chest signals: ECG-derived heart-rate/HRV features (mean HR,
SDNN, RMSSD, pNN50), EDA statistics (mean, std, linear slope), skin-temperature statistics (mean, linear
slope), and respiration features (rate, variability/std) — **11 features total**. Chest accelerometer is
**not** a model predictor (retained only for signal-quality/context auditing) and the EDA SCR count is
**excluded** (no fixed, source-backed detection threshold under the deadline). Exact definitions, units,
extraction libraries, quality checks, per-modality failure actions, and missing-value policy are frozen in
`FEATURE_SPECIFICATION.csv`. Feature choice was made on extraction reliability, runtime, physiological
relevance, compact dimensionality, and deadline feasibility — **not on accuracy**
(`FEATURE_FEASIBILITY_AUDIT.md`).

**Preprocessing & leakage control.** Fixed, label-independent signal filters (defined a priori) run before
windowing; all *learned* statistics (median imputation, feature scaling) are fitted **inside training folds**
within a scikit-learn `Pipeline`. No SMOTE/resampling is used. Questionnaire scores are never used as predictors.

**Evaluation.** Nested subject-independent cross-validation: an outer **Leave-One-Subject-Out** loop (15 folds)
with an inner **group-aware 3-fold** cross-validation (`StratifiedGroupKFold(shuffle=True, random_state=42)`,
`GroupKFold` fallback) for hyperparameter selection. The held-out subject never participates in tuning.
Primary tuning metric: macro-F1; secondary: balanced accuracy; with a deterministic tie-break. See
`EXPERIMENT_PROTOCOL.md`. A verification harness asserts subject-disjoint folds, non-overlapping single-label
windows, and training-fold-only fitting before any metric is reported (`LEAKAGE_THREAT_MODEL.md`).

**Models.** KNN (primary); `DummyClassifier(strategy="most_frequent")` (mandatory reference); Logistic
Regression (lightweight baseline). No heavy deep-learning architectures.

## 9. Dataset
**WESAD** (Schmidt et al., ICMI 2018) [SRC042, B — official dataset documentation, which records the
originating paper citation]. **Verified from the actual archive** (SHA-256
`5e15d260…8fd71c`): **15 subjects** (S2–S11, S13–S17; S1 and S12 absent per the dataset README), chest
RespiBAN (ECG, EDA, EMG, RESP, TEMP, ACC @ 700 Hz) and wrist Empatica E4 signals, with a per-sample label
channel. Label integers (from the archive README) are 0 = transient, 1 = baseline, 2 = stress, 3 = amusement,
4 = meditation, 5/6/7 = ignore. All chest channels are label-aligned; no NaN/Inf/flat channels were found
(`WESAD_DATA_DICTIONARY.md`, `WESAD_SUBJECT_AUDIT.csv`). License: scientific, non-commercial, with credit.

**Binary policy (frozen).** stress = label 2; non-stress = label 1 (baseline) + label 3 (amusement);
excluded = labels 0, 4, 5, 6, 7. The README defines no binary grouping, so pooling baseline + amusement into
non-stress is a **researcher-defined binary aggregation consistent with the available affective conditions**,
**not** author-endorsed. Under 60 s non-overlapping windows the definitive contiguous-run index
(`WESAD_WINDOW_INDEX.csv`) yields **160 stress and 375 non-stress windows (535 total, ≈30 % stress)** — a
real, moderate imbalance (`WINDOWING_SPECIFICATION.md`).

**Fallback.** DriveDB (PhysioNet) [SRC044, B] is a **conditional fallback only** (explicit stress ratings
unavailable; labels protocol-derived); it is used only if WESAD becomes unusable and is not an all-gates-pass
equivalent of WESAD.

## 10. Expected evaluation (metrics, not numbers)
Per-subject macro-F1, balanced accuracy, stress precision/recall/F1, and specificity = TN/(TN+FP), summarised
across the 15 subjects by mean, SD, median, IQR, and subject-level **bootstrap** confidence intervals. A
pooled confusion matrix and pooled metrics are reported as clearly-labelled secondary results. Model
comparison uses paired per-subject differences with a bootstrap CI; a Wilcoxon signed-rank test is reported as
exploratory only. **No expected accuracy or any result is stated** (`METRICS_AND_STATISTICS_PLAN.md`).

## 11. Expected contribution (cautious)
A reproducible, leakage-aware, **subject-independent** KNN evaluation and hyperparameter analysis for binary
stress detection on a public wearable dataset, with imbalance-aware reporting and an honest baseline
comparison. **Explicit non-contributions:** no new KNN algorithm; no clinical/diagnostic tool; no
deep-learning benchmark; no multiclass emotion recognition; no deployed product; no new data collection.

## 12. Ethical considerations
Public/secondary data only; no new human-data collection and no ethics-approved participant study. The WESAD
license (scientific, non-commercial, with credit) is respected; raw data is not redistributed. The system
performs experimental stress classification, **not** clinical diagnosis. AI assistance in producing this work
is disclosed; no text-obfuscation tools are used; no fabricated quotations or citations.

## 13. Limitations
The small subject count (15) limits generalisability and the power of statistical comparisons; lab-induced
(TSST) stress may not reflect real-world stress; KNN may trail stronger models and this will be reported
honestly rather than hidden; the baseline+amusement→non-stress pooling is a researcher-defined choice;
temporal autocorrelation within a subject is an inherent property of physiological time series and is disclosed
(mitigated by subject-level grouping and per-subject reporting) [SRC008, A for the validation-reporting caution].

## 14. Work plan (provisional dates — R01, confirm with supervisor)
Phase 2 (this package: archive audit + frozen protocol + proposal) → **external certification** → Phase 3
implementation (leakage-safe pipeline + nested LOSO) → Phase 4 evaluation and leakage audit → Phase 5 results
freeze → Phase 6 thesis writing (IEEE reference order frozen) → QA and defense. Each phase is gated by
supervisor certification; results are written only after they are generated by executable code.

---
**Guardrails honored:** no invented results; no predicted accuracy; no KNN-superiority claim; no Consensus
citation; **no abstract-only (level-C) source cited** (unverified C-claims removed in Phase 2.2 rather than
retained on Consensus authority); SRC003/SRC010 not cited (blocked); SRC020/SRC024 not cited (scope-excluded);
no medical/diagnostic claim; temporary SRC IDs pending IEEE freeze. Every remaining external factual statement
(SRC008 = A; SRC042/SRC044 = B) has a matching row in `PROPOSAL_CLAIM_LEDGER.csv` with independently inspected
evidence.
