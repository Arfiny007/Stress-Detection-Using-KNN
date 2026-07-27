# Scope Specification — Phase 1 (Research-Scope Lock)

**Status:** Locked for Phase 1, pending external supervisor certification of the Phase 1 package. **Provisional** where marked; do not treat provisional items as fixed requirements.
**Updated:** 2026-07-25.

## 1. Approved title
Stress Detection using K-Nearest Neighbors.

## 2. Final working aim
To develop and evaluate a reproducible, leakage-aware, subject-independent K-Nearest Neighbors (KNN) pipeline that classifies short windows of physiological/wearable-sensor data into **binary stress vs non-stress** states on a public benchmark dataset (WESAD), reporting imbalance-aware performance and a transparent KNN hyperparameter analysis. Framed strictly as **experimental stress classification, not clinical diagnosis.**

## 3. Main objective
Build a subject-independent (Leave-One-Subject-Out) KNN classifier for binary stress detection on WESAD, with a scikit-learn Pipeline that prevents data leakage, and characterise its behaviour honestly against lightweight baselines.

## 4. Specific objectives (measurable)
1. Assemble a reproducible WESAD ingestion + windowing + feature-extraction pipeline with fixed random seeds and recorded package versions.
2. Implement a leakage-safe scikit-learn Pipeline (scaling fitted inside training folds only) combining a scaler with KNN.
3. Evaluate under subject-independent Leave-One-Subject-Out (LOSO) cross-validation, keeping a held-out policy so tuning never touches the test fold.
4. Report accuracy **plus** precision, recall, F1-score, confusion matrix, and at least one imbalance-aware metric (e.g., macro-F1 or balanced accuracy); use ROC-AUC only if valid scores are available and justified.
5. Conduct a KNN hyperparameter analysis (k, distance metric, weighting) selected on training data only.
6. Compare KNN against at least one lightweight, protocol-justified baseline under identical folds, reporting differences cautiously.

## 5. Research questions
- RQ1: What subject-independent binary stress-classification performance does a leakage-safe KNN pipeline achieve on WESAD, as measured by macro-F1, balanced accuracy, precision, recall, and subject-level variability? *(RQ1 replaced 2026-07-25, Phase 2 Gate A certification correction; prior wording archived in `_BACKUP_PHASE2_PRECORRECTION/`.)*
- RQ2: How do KNN hyperparameters (k, distance metric, weighting) affect subject-independent stress-detection performance?
- RQ3: How does KNN compare to a lightweight baseline under identical subject-independent evaluation?

## 6. Primary dataset
**WESAD** (Wearable Stress and Affect Detection; Schmidt et al., ICMI 2018). **Archive verified from actual
files 2026-07-25** (SHA-256 `5e15d260…8fd71c`; 15 subjects S2–S11, S13–S17; S1/S12 absent per README;
chest RespiBAN + wrist Empatica E4; all chest channels label-aligned; no NaN/Inf/flat). License: scientific,
non-commercial, with credit. See `WESAD_ARCHIVE_AUDIT.md`, `WESAD_DATA_DICTIONARY.md`.

## 7. Fallback dataset
**DriveDB — Stress Recognition in Automobile Drivers** (Healey & Picard; PhysioNet v1.0.0, DOI 10.13026/C2SG6B). ~17 drivers; ECG/EMG/GSR(hand+foot)/RESP/HR; ODC-By v1.0 license; 108.7 MB. Used **only** if WESAD becomes inaccessible/unusable. Binary labels derived from the rest-vs-city driving protocol (documented limitation; explicit stress ratings are not in the release). See `DRIVEDB_official_documentation.md`.

## 8. Binary target definition (FROZEN — verified from the real archive, Phase 2 Gate B3)
Two classes: **stress** and **non-stress**.
- **Label integers (verified from `wesad_readme.pdf`, Section II.3):** 0 = transient/undefined, 1 = baseline,
  2 = stress, 3 = amusement, 4 = meditation, 5/6/7 = ignore. All confirmed present across the 15 subjects
  (see `WESAD_LABEL_AUDIT.csv`).
- **WESAD (primary):** **stress = label 2** (TSST stress condition, positive class);
  **non-stress = label 1 (baseline) + label 3 (amusement)**. **Excluded:** label 0 (transient),
  label 4 (meditation), labels 5/6/7 (ignore).
- **Aggregation status — RESEARCHER-DEFINED, NOT author-endorsed:** the official README defines the
  per-sample condition integers but does **not** define a binary stress/non-stress grouping. Pooling
  baseline + amusement into a single non-stress class is therefore a **researcher-defined binary
  aggregation consistent with the available affective conditions**, adopted for a defensible, literature-
  common binary task. It must never be described as author-endorsed. (The original Schmidt et al. 2018
  binary result is cited only as the authors' own; this thesis's class composition is our own choice.)
- **DriveDB (fallback):** stress = city-driving segments; non-stress = rest segments; highway (medium) handling to be decided and documented; derived from protocol timing + marker channel.

## 9. Included modalities/features (FROZEN — Phase 2 Gate B4, Candidate A)
**Chest (RespiBAN) only.** Core predictor signals: **ECG** (→ HR/HRV features), **EDA**, **TEMP**, **RESP**.
**Phase 2.1 freeze:** the core KNN matrix is exactly **11 features** (HRV mean-HR/SDNN/RMSSD/pNN50; EDA
mean/std/slope; TEMP mean/slope; RESP rate/std). **Chest ACC is NOT a core predictor** — it is retained only
for signal-quality/context auditing and never enters the feature matrix. **EDA SCR count is removed** from
the core (no fixed, source-backed threshold under the deadline). The exact feature list, definitions, units,
quality checks, extraction libraries, and missing-value policy are frozen in `FEATURE_SPECIFICATION.csv`; no
core feature is "optional". The window policy (60 s, non-overlapping)
is frozen in `WINDOWING_SPECIFICATION.md`. Feature selection was made on extraction reliability, runtime,
physiological relevance, compact dimensionality, and deadline feasibility — **not on accuracy** (see
`FEATURE_FEASIBILITY_AUDIT.md`). Wrist Empatica E4 channels and chest EMG are **excluded** to bound scope.

## 10. Excluded modalities/features (with reasons)
- Camera/video, facial expression, and Kinect posture (not part of WESAD; belong to SWELL) — out of scope for a physiological KNN thesis.
- Self-report questionnaire scores as *predictors* — they are context/ground-truth aids, not input features, to avoid label leakage.
- Meditation-state and transient segments — excluded from the binary target.

## 11. KNN's role
KNN is the **primary and central model** of the thesis. The contribution is a careful, reproducible, subject-independent evaluation and hyperparameter analysis of KNN for stress detection — not a new KNN algorithm.

## 12. Permitted comparison models
Lightweight, protocol-justified baselines only (to be fixed in Phase 3): e.g., a majority-class/dummy baseline (mandatory reference) and one simple classifier such as logistic regression or a shallow decision tree. **No heavy deep-learning architectures.**

## 13. Participant-independence requirement
Subject-independent evaluation is **required**: Leave-One-Subject-Out (LOSO) cross-validation grouped by subject ID. Repeated windows from one subject must never span train and test. This is feasible on WESAD (15 subjects) and DriveDB (grouped by driver).

## 14. Evaluation categories
Classification quality (accuracy, precision, recall, F1, confusion matrix), imbalance-aware performance (macro-F1 / balanced accuracy), hyperparameter sensitivity (k, metric, weighting), and baseline comparison — all under identical LOSO folds. ROC-AUC only where valid probability scores exist and interpretation is justified.

## 15. Intended contribution (cautious)
A reproducible, leakage-aware, **subject-independent** KNN evaluation and hyperparameter analysis for binary stress detection on a public wearable dataset, with imbalance-aware reporting and an honest baseline comparison. **No claim of a novel KNN algorithm.**

## 16. Explicit non-contributions
Not a new KNN algorithm; not a clinical/diagnostic tool; not a deep-learning benchmark; not a multiclass emotion-recognition system; not a real-time deployed product; not a new data-collection study.

## 17. Ethical and privacy boundary
Public/secondary datasets only; no new human-data collection and no ethics-approved participant study. Dataset licenses respected (WESAD: non-commercial + credit; DriveDB: ODC-By attribution). No re-identification attempts.

## 18. Clinical-claim prohibition
The system performs **experimental stress classification, not clinical diagnosis.** Stress is kept distinct from mental workload, anxiety, depression, emotion, and arousal. No medical/diagnostic claims.

## 19. Deployment decision
**No deployment is part of the scientific core.** A minimal demonstration interface is optional only after the experiment and thesis are complete. (Deployment/real-time requirement remains unconfirmed — R12; override only if an explicit requirement is found.)

## 20. Feasibility statement (under the deadline)
WESAD is immediately accessible, well-documented, subject-ID-preserving, and Colab-feasible (2.5 GB; per-subject loading), with a defensible binary mapping and LOSO support — a realistic first KNN result is estimated at ~6–10 hours of build time. DriveDB (108.7 MB, fully open, ODC-By) is a lean fallback with a documented label-derivation caveat. The scope (one primary dataset, binary target, KNN + one lightweight baseline, LOSO) is deliberately minimal and defensible for the emergency window.

---
### Consistency check (scope ↔ objectives ↔ questions)
Aim (§2) → binary stress vs non-stress, LOSO KNN, imbalance-aware metrics. Objectives 1–6 (§4) each map to an evaluation category (§14) and to RQ1–RQ3 (§5): O1–O3 → RQ1 (leakage-safe subject-independent result); O5 → RQ2 (hyperparameters); O6 → RQ3 (baseline comparison); O4 underpins all three (metrics). No objective or question references out-of-scope items (§10, §16). Mutually consistent.
