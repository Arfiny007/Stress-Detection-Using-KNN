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
**WESAD** (Wearable Stress and Affect Detection; Schmidt et al., ICMI 2018). 15 subjects; chest (RespiBAN) + wrist (Empatica E4) physiological + motion signals. Access verified 2026-07-25 (2.5 GB, author host + UCI; license: scientific, non-commercial, with credit). See `01_SOURCE_MATERIALS/DATASET_DOCUMENTATION/WESAD_official_documentation.md`.

## 7. Fallback dataset
**DriveDB — Stress Recognition in Automobile Drivers** (Healey & Picard; PhysioNet v1.0.0, DOI 10.13026/C2SG6B). ~17 drivers; ECG/EMG/GSR(hand+foot)/RESP/HR; ODC-By v1.0 license; 108.7 MB. Used **only** if WESAD becomes inaccessible/unusable. Binary labels derived from the rest-vs-city driving protocol (documented limitation; explicit stress ratings are not in the release). See `DRIVEDB_official_documentation.md`.

## 8. Binary target definition (frozen policy)
Two classes: **stress** and **non-stress**.
- **WESAD (primary):** stress = the stress condition; non-stress = baseline (neutral) + amusement. **Excluded:** meditation and transient/undefined label segments. **PROVISIONAL (Phase 2 Gate A):** the pooling of baseline + amusement into a single non-stress class is **provisional and NOT yet verified** — it must be confirmed against the original WESAD paper (Schmidt et al. 2018) or the archive README before it is frozen. If the source does not explicitly endorse this pooling, it must be recorded as a researcher-defined mapping with justification, not as author-endorsed. Exact label-channel integers are likewise to be confirmed against the per-subject readme on first unzip (not asserted from memory).
- **DriveDB (fallback):** stress = city-driving segments; non-stress = rest segments; highway (medium) handling to be decided and documented; derived from protocol timing + marker channel.

## 9. Included modalities/features
Physiological signals from WESAD (chest and/or wrist): candidates include ECG/BVP-derived heart-rate features, EDA, RESP, EMG, TEMP, and ACC-derived motion features. The exact modality subset (chest-only vs chest+wrist) and feature set will be **fixed in the Phase 2/3 experiment specification**; Phase 1 fixes only that the unit of analysis is fixed-length windows with subject-independent evaluation.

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
