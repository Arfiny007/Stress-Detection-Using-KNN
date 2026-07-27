# Stress Detection using K-Nearest Neighbors — Consolidated Source (Supervisor Review Draft)

**Status:** Supervisor Review Draft — Methodology and writing-progress version. Feature-quality control,
implementation, results, and final reference verification remain pending. This markdown is the clean source of
truth behind `AIUB_SUPERVISOR_REVIEW_FINAL_V2.docx` / `.pdf`. It contains no results and no invented values.

**Provisional IEEE citations used here (Release V2):** [1] WESAD official dataset documentation (SRC042, level B); [2] Zainudin et al. 2021 (SRC008, level A); [3] DriveDB/PhysioNet documentation (SRC044, level B). Under the A/B evidence policy the level-C Schmidt ICMI 2018 paper (SRC001) is not cited; the Rahman EEG-KNN source (SRC041) was inspected but removed (page numbers not verifiable). Both are recorded in the source-gaps note. Numbering is provisional (`final_number_frozen = No`).

---

## Front matter

**Institution:** American International University-Bangladesh (AIUB) — Faculty of Science and Technology.
**Degree:** B.Sc. in Computer Science and Engineering (CSE).
**Authors / Supervisor / Semester / Dates:** `[STUDENT NAME] ([STUDENT ID])`, `[SUPERVISOR NAME]`, `[SEMESTER]`,
`[SUBMISSION DATE]`, `[DATE OF DEFENSE]` — highlighted placeholders; not available in project files.

### Declaration (verbatim from the AIUB template)

*(All candidates to reproduce this section in their thesis verbatim)*

This thesis is composed of our original work, and contains no material previously published or written by another
person except where due reference has been made in the text. We have clearly stated the contribution of others to
our thesis as a whole, including statistical assistance, survey design, data analysis, significant technical
procedures, professional editorial advice, financial and any other original research work used or reported in our
thesis. The content of our thesis is the result of work we have carried out since the commencement of the Thesis.

We acknowledge that copyright of all material contained in my thesis resides with the copyright holder(s) of that
material. Where appropriate we have obtained copyright permission from the copyright holder to reproduce material
in this thesis and have sought permission from co-authors for any jointly authored works included in the thesis.

### Approval

The thesis titled "Stress Detection using K-Nearest Neighbors" has been submitted to the following respected
members of the board of examiners of the department of computer science in partial fulfilment of the requirements
for the degree of Bachelor of Science in Computer Science and Engineering on `[DATE OF DEFENSE]` and has been
accepted as satisfactory. *(Signature lines left blank; no approval, signature, or defense date fabricated.)*

### Acknowledgement (restrained draft)

We would like to express our sincere gratitude to our supervisor for continued guidance and constructive feedback
throughout the development of this thesis. We also thank the Faculty of Science and Technology at AIUB for the
academic environment and resources that supported this work. We acknowledge the authors and maintainers of the
public WESAD dataset, whose openly documented data made this study possible, and we thank our families and peers
for their encouragement. Any remaining errors are our own. *(Names to be personalised before final submission.)*

### Abstract (provisional; results paragraph pending — 367 words)

Wearable physiological signals provide measurable data that can be investigated for experimental stress
classification, an active area of applied machine learning. Cardiac activity, electrodermal activity,
respiration, and skin temperature are commonly studied in this context, and this thesis treats their
relationship to stress as a matter for data-driven investigation rather than assumed physiological fact. It
proposes and specifies a reproducible, leakage-aware, subject-independent K-Nearest Neighbors (KNN) pipeline for
binary stress versus non-stress classification on the public WESAD (Wearable Stress and Affect Detection)
dataset, framed strictly as experimental stress classification rather than clinical diagnosis. The dataset
archive was verified byte-for-byte and comprises fifteen usable subjects with synchronised chest physiological
signals. The binary target is defined as a researcher-defined aggregation: the stress condition forms the
positive class, while baseline and amusement are pooled into a single non-stress class; transient, meditation,
and ignore labels are excluded. The unit of analysis is a sixty-second, non-overlapping, single-label window,
yielding a definitive index of 535 windows (160 stress, 375 non-stress) with an approximate 30% stress
prevalence that mandates imbalance-aware evaluation. A pre-registered eleven-feature primary configuration
spanning heart-rate variability, electrodermal activity, skin temperature, and respiration is proposed, subject
to an accuracy-independent feature-quality-control gate that would remove the four heart-rate-variability
features for all subjects if any subject exceeds a 30% missing-rate threshold; this gate has not yet been
executed. All learned preprocessing — median imputation and scaling — is confined to the training partition of
each fold inside a scikit-learn pipeline, so preprocessing leakage is structurally prevented. KNN is the central
model and is compared against a majority-class dummy reference and a Logistic Regression baseline under identical
folds. Evaluation uses nested Leave-One-Subject-Out cross-validation with deterministic hyperparameter selection,
and performance will be reported per subject using macro-F1, balanced accuracy, precision, recall, and
specificity, summarised with a subject-level bootstrap confidence interval. A twelve-threat leakage model with a
mechanical verification harness governs the design. The intended contribution is methodological rigour rather
than algorithmic novelty: verified data provenance, subject-disjoint folds, training-fold-only preprocessing,
and honest imbalance-aware reporting. At the time of this draft the design and evidence foundation is frozen and
one feature-quality-control step remains to be executed before implementation; no classifier has been trained
and no performance result is reported.

### Keywords

stress detection, k-nearest neighbors, wesad, wearable sensors, physiological signals, subject-independent
evaluation, leave-one-subject-out, imbalanced classification, reproducibility

---

## Chapter 1 — Introduction

**1.1 Background.** Stress is widely understood as a response to demanding or threatening stimuli, and it is
associated with changes in physiological signals that can be recorded by wearable and chest-worn sensors. Because
such signals can be captured continuously and without interrupting the person, their use for experimental stress
classification is an active area of applied machine learning. This thesis treats the relationship between these
signals and stress as a matter for data-driven investigation rather than as established physiological fact. WESAD
provides synchronised chest and wrist recordings (ECG, EDA, respiration, skin temperature) under baseline,
stress, and amusement conditions with a per-sample label [1], enabling reproducible study. The study investigates
ECG-derived heart-rate variability, electrodermal activity, skin temperature, and respiration as candidate
signal modalities, with their inclusion subject to the registered extraction-quality gate; no single modality is
treated as a definitive stress marker, which motivates a multimodal, data-driven classifier. Stress is treated as
an experimental classification target and kept distinct from mental workload, anxiety, depression, emotion, and
generic arousal; no clinical or diagnostic claim is made.

**1.2 Problem statement.** Reported performance does not always reflect behaviour on a new person. Subject leakage
(same participant in train and test) and preprocessing leakage (statistics computed before splitting) inflate
scores. At least one reviewed comparison study does not establish participant-independent evaluation clearly (a
70:30 split described alongside cross-validation) [2]; this thesis therefore adopts an explicitly
subject-independent, leakage-audited protocol and imbalance-aware metrics with a majority-class reference.

**1.3 Research motivation.** KNN is non-parametric, interpretable, and has few hyperparameters, making a complete
honest hyperparameter analysis tractable; as a distance-based classifier its predictions depend on feature scale
and neighbour voting is affected by class balance, so it is a clear vehicle for demonstrating leakage-safe
preprocessing and imbalance-aware evaluation. The motivation is methodological rigour, not novelty.

**1.4 Aim.** Develop and evaluate a reproducible, leakage-aware, subject-independent KNN pipeline for binary
stress vs non-stress on WESAD, reporting imbalance-aware performance and a transparent hyperparameter analysis.

**1.5 Main objective.** Build a subject-independent (LOSO) KNN classifier using a scikit-learn pipeline that
structurally prevents leakage, characterised honestly against lightweight baselines under identical folds.

**1.6 Specific objectives.** (i) reproducible ingestion/windowing/feature pipeline with fixed seeds; (ii)
leakage-safe pipeline (imputation/scaling in training fold only); (iii) nested LOSO with inner CV; (iv) accuracy
plus precision/recall/F1/confusion matrix and imbalance-aware metrics; (v) KNN hyperparameter analysis on
training data only; (vi) comparison against Dummy and Logistic Regression under identical folds.

**1.7 Research questions.** RQ1 — subject-independent performance (macro-F1, balanced accuracy, precision, recall,
per-subject variability); RQ2 — effect of KNN hyperparameters; RQ3 — KNN vs lightweight baselines under identical
evaluation. These are characterisation questions, not superiority claims.

**1.8 Scope.** Single primary dataset (WESAD), binary target, chest (RespiBAN) signals, a pre-registered
eleven-feature primary configuration subject to the accuracy-independent HRV quality gate, KNN with two
lightweight baselines, subject-independent LOSO. Baseline+amusement pooling is a researcher-defined aggregation.
Wrist signals, chest EMG, questionnaire predictors, and deep learning are out of scope. DriveDB is a conditional
fallback only [3].

**1.9 Intended contribution.** A reproducible, leakage-aware, subject-independent KNN evaluation and
hyperparameter analysis with imbalance-aware reporting and honest baselines; the value is evaluation discipline,
not a new algorithm. No novelty or superiority is claimed merely because KNN is used.

**1.10 Ethical and clinical boundary.** Public secondary data only; no new collection; WESAD licence respected;
no re-identification. Experimental stress classification, not clinical diagnosis. AI assistance disclosed; no
text-obfuscation; no fabricated quotations or citations.

**1.11 Limitations.** Small subject count (15); laboratory-induced stress; ~30% class imbalance; within-subject
temporal autocorrelation; the eleven-feature configuration's HRV component is contingent on the QC gate; KNN may
trail stronger models and any such outcome will be reported honestly.

**1.12 Organization.** Ch.2 literature review and gap; Ch.3 proposed model; Ch.4 implementation and results (after
code); Ch.5 standards, constraints, milestones; Ch.6 conclusion. References and appendices follow.

---

## Chapter 2 — Literature Review (Preliminary Framework)

*Presented as a preliminary framework; populated only with inspected-source claims. The full critical review and
final reference set are pending source verification.*

**2.1 Stress and experimental stress classification** — stress as an experimental target distinct from workload,
anxiety, depression, emotion, and arousal. **2.2 Wearable physiological sensing** — ECG/HRV, EDA, respiration,
temperature and their autonomic interpretations (general background). **2.3 Public stress datasets** — comparison
of modalities, labels, subject counts, licensing; datasets without explicit stress ratings treated as fallbacks
[3]. **2.4 The WESAD dataset** — RespiBAN/E4 recordings, baseline/stress/amusement protocol, per-sample labels,
scientific non-commercial licence [1]; no binary grouping defined by authors. **2.5 Machine-learning approaches**
— classical classifiers incl. KNN; one inspected comparison reports several classifiers and shows the importance
of unambiguous validation [2]. Prior KNN-on-physiological-signals work is a methodological precedent and will be
cited from verified sources in the final review. **2.6 K-Nearest Neighbors** — decision rule, hyperparameters, sensitivity to scaling/imbalance.
**2.7 Validation strategies and subject leakage** — record-wise vs subject-independent (LOSO); leakage inflation;
[2] as motivating example. **2.8 Metrics for imbalanced classification** — macro-F1, balanced accuracy,
precision/recall, specificity, ROC-AUC where valid; per-subject variability. **2.9 Research gap** — a
methodological gap in evaluation rigour rather than an algorithmic one [2]. **2.10 Chapter summary** — structure
laid out; full review pending verification.

---

## Chapter 3 — Proposed Model

**3.1 Chapter overview** — complete frozen design; QC-dependent values marked pending. **3.2 Overall research
workflow** — six stages (ingestion → windowing → feature extraction → fold-wise preprocessing → training/selection
→ evaluation); stages 1-3 leakage-safe by construction, 4-5 confined to training partitions (Figure 1). **3.3
WESAD dataset** — verified archive (2,249,444,501 bytes; SHA-256 5e15d260…938fd71c; ZIP OK; 15 records load) [1];
DriveDB conditional fallback [3] (Table 1). **3.4 Subject and signal structure** — 15 subjects (S2-S11, S13-S17);
S1/S12 discarded; chest length = label length; no NaN/Inf/flat; chest signals only. **3.5 Binary-label
construction** — stress=2 positive; non-stress = baseline(1)+amusement(3); exclude 0/4/5/6/7; researcher-defined,
not author-endorsed (Table 2). **3.6 Definitive window policy** — 60 s, 0% overlap, 100% single-label purity;
contiguous-run tiling; 160 stress / 375 non-stress / 535 total; ~30% stress (Figure 2 [windowing], Table 3). **3.7
Feature configuration** — eleven chest features (mean HR, SDNN, RMSSD, pNN50; eda_mean/std/slope; temp_mean/slope;
resp_rate/std); ACC context-only; SCR excluded; selected on extraction reliability, not accuracy (Table 4, Figure
3 [signal-to-feature]). **3.8 Feature-QC gate** — not executed; accuracy-independent 30% HRV-missing fallback
drops the four HRV features for all subjects if any subject exceeds the threshold; run scheduled in a cloud
notebook. **3.9 Signal-level preprocessing** — per-window fixed-constant filters (ECG 5-15 Hz SOS + Pan-Tompkins-
lite; RESP 0.10-0.50 Hz SOS + periodogram; TEMP 1 s smoothing; EDA raw); per-modality quality; window never
dropped for single-modality failure. **3.10 Fold-dependent preprocessing** — median imputer → scaler → classifier,
fitted in training fold only; global scaling/imputation/selection and SMOTE prohibited (Figure 4 [leakage-safe
pipeline]). **3.11 KNN** — grid k∈{3,5,7,9,11,15,21}, weights, metric, scaler; k-validity checked per fold; stress
recall examined at large k (Table 5). **3.12 Dummy baseline** — most_frequent majority-class reference. **3.13
Logistic Regression baseline** — imputer→scaler→liblinear L2 (max_iter=2000, seed 42); grid C∈{0.01,0.1,1,10,100},
class_weight∈{None,balanced}. **3.14 Nested LOSO** — 15 outer folds; inner StratifiedGroupKFold(3) with GroupKFold
fallback; grouping by subject_id at both levels (Figure 5 [nested LOSO], Table 6). **3.15 Hyperparameter
selection** — explicit deterministic lexicographic ranking callable (not default refit), unit-tested on a tie.
**3.16 Evaluation metrics** — per-subject macro-F1 (primary), balanced accuracy, precision/recall/F1, specificity;
accuracy recorded, not headline; pooled metrics secondary; ROC-AUC only if valid (Table 7). **3.17 Statistical
reporting** — mean/SD/median/IQR + subject-level bootstrap 95% CI (10,000 resamples, seed 42, resample subjects);
paired per-subject differences with preserved indices; Wilcoxon exploratory only. **3.18 Leakage threat controls**
— twelve threats; L01-L03/L06/L07/L09 executed PASS; L04/L05/L08 pending; L10-L12 by design (Table 8). **3.19
Reproducibility** — fixed seed; recorded versions; persisted artifacts. **3.20 Ethics/privacy** — public data;
questionnaires never predictors; AI disclosed. **3.21 Chapter summary** — complete frozen leakage-safe design; QC
run pending; no classifier trained.

---

## Chapter 4 — Implementation and Testing (Framework)

*Framework distinguishing implemented/executed components from planned ones. No results reported; result tables
are empty labelled shells.*

**4.1 Overview** — implemented components in past tense, pending in future tense. **4.2 Development environment** —
Python + pandas/NumPy/scikit-learn/matplotlib + signal-processing library in a cloud notebook; seed 42; versions
recorded. **4.3 Data-ingestion implementation** — implemented and audited (length=label length; no NaN/Inf/flat).
**4.4 Window-index implementation** — implemented and executed; 535-window index produced. **4.5 Feature-extraction
implementation** — written and frozen; not yet executed (library unavailable offline). **4.6 Feature-quality
verification** — prepared to fail loud and auto-write artifacts; not yet executed; no HRV rates asserted. **4.7
Machine-learning pipeline** — specified/frozen; not coded. **4.8 Nested-LOSO implementation** — specified/frozen;
not coded. **4.9 Leakage-verification tests** — data-independent checks executed PASS; L04/L05/L08 pending. **4.10
Result-artifact plan** — persist fold map, hyperparameters, predictions, per-subject metrics; Table 9 is an empty
shell. **4.11 Testing strategy** — component, unit (ranking callable), pipeline (fold-locality), and leakage-
harness tests; data-independent tests passed, others pending. **4.12 Current implementation status** — completed
vs pending (Table 10). **4.13 Chapter summary** — results and discussion added only after certified execution.

---

## Chapter 5 — Standards, Constraints and Milestones

**5.1 Overview.** **5.2 Academic and documentation standards** — AIUB template governs layout (front matter,
abstract 300-500 words, ≤10 keywords, six chapters, references, appendix); integrity controls; claim ledger.
**5.3 IEEE citation standard** — numbered citations; provisional numbering here; IEEE journal template informs
style only, not layout. **5.4 Reproducibility standards** — fixed seed; recorded versions; persisted artifacts.
**5.5 Data-license and ethical constraints** — WESAD scientific/non-commercial licence; no raw-data
redistribution; no new human-data collection; no re-identification; experimental classification not diagnosis;
questionnaires not predictors. **5.6 Technical constraints** — classical classifiers, compact features, chest
signals only; no deployment in core; signal-processing library unavailable offline. **5.7 Methodological
constraints** — subject-independent evaluation; window/feature matrix fixed a priori; training-fold-only
preprocessing; no SMOTE; HRV fallback on quality only. **5.8 Time and resource constraints** — emergency window;
provisional unconfirmed dates. **5.9 Risk management** — key risks R01, R24, R25, R05/R06, R09/R11, R19 (Table 11).
**5.10 Project milestones** — phase-gated; Phases 0-2.2 complete/frozen; QC, implementation, evaluation, results,
finalisation remain (Table 12, Figure 6 [roadmap]). **5.11 Current completion status** — Phase 2.2; no classifier
trained; implementation authorised only after QC artifacts + certification + no major dataset/target change. **5.12
Chapter summary.**

---

## Chapter 6 — Conclusion (Framework for Supervisor Review)

*No result-based conclusion, because no experiment has been run.*

**6.1 Thesis summary** — reproducible, leakage-aware, subject-independent KNN pipeline for binary stress on
verified WESAD. **6.2 Methodological contribution** — verified provenance, subject-disjoint folds, training-fold-
only preprocessing, deterministic selection, per-subject bootstrap CIs, mechanical leakage harness. **6.3 Work
completed** — archive verified; 15-subject/label audit; frozen policy/index/features/preprocessing/protocol/
metrics/leakage; data-independent checks pass; proposal drafted. **6.4 Work remaining** — feature-QC run;
pipeline + nested LOSO implementation; pipeline leakage tests; experiment execution; literature review + reference
set; each gated by certification. **6.5 Current limitations** — small N; laboratory stress; imbalance; temporal
autocorrelation; HRV contingency. **6.6 Future work** — additional lightweight classifiers under the same
protocol; alternative windows/features on quality grounds; cross-dataset generalisation via the fallback; optional
post-thesis demo. **6.7 Final conclusion status** — "The final interpretation of model performance will be
completed only after the certified experiment produces the required subject-level and pooled artifacts."

---

## References (provisional IEEE — numbering not frozen)

[1] P. Schmidt, A. Reiss, R. Duerichen, C. Marberger, and K. Van Laerhoven, "WESAD (Wearable Stress and Affect
Detection) dataset — official documentation," Univ. of Siegen (ubicomp host) and UCI Machine Learning
Repository, 2018. [Online]. Available: official author host page and UCI Machine Learning Repository.

[2] Z. Zainudin, S. Hasan, S. Shamsuddin, and S. Argawal, "Stress Detection using Machine Learning and Deep
Learning," Journal of Physics: Conference Series, vol. 1997, no. 1, art. no. 012019, 2021.
doi: 10.1088/1742-6596/1997/1/012019.

[3] J. A. Healey and R. W. Picard, "Stress Recognition in Automobile Drivers (DriveDB) — official documentation,"
PhysioNet, dataset v1.0.0, 2008. doi: 10.13026/C2SG6B. Originally published in IEEE Trans. Intelligent
Transportation Systems, vol. 6, no. 2, pp. 156-166, 2005.

Note: under the A/B evidence policy the level-C Schmidt et al. ICMI 2018 paper (SRC001) is not cited in this
release; the inspected official WESAD documentation ([1]) carries the dataset attribution. The Rahman EEG-KNN
source (SRC041) was inspected but removed because page numbers could not be verified. Both are recorded in
`07_QA/SOURCE_GAPS_FOR_AUTHOR.md`.

---

## Appendices

- **A — Verified WESAD dataset summary** (see Table 1).
- **B — Binary-label policy** (see Table 2): stress=2 positive; baseline(1)+amusement(3) non-stress; exclude
  0/4/5/6/7; researcher-defined.
- **C — Definitive per-subject window counts** (see Table 3): 535 windows; every subject has both classes.
- **D — Feature specification and QC gate** (see Table 4): eleven features; 30% HRV-missing fallback (quality only).
- **E — Nested LOSO protocol** (see Table 6): KNN grid k∈{3,5,7,9,11,15,21}, weights, metric, scaler; LR grid
  C∈{0.01,0.1,1,10,100}, class_weight∈{None,balanced}.
- **F — Leakage threat controls** (see Table 8).
- **G — Supervisor decision requests** (10 items; none approved).
- **H — Submission-readiness summary** (condensed; full matrix in `07_QA/SUBMISSION_READINESS_MATRIX.md`).

---

## Figure sources (Mermaid — authoritative diagram definitions)

The DOCX/PDF embed rendered PNGs of these; the valid Mermaid source is retained here.

### Figure 1 — Overall workflow
```mermaid
flowchart TD
    A[WESAD archive verified<br/>SHA-256 checked] --> B[Data ingestion<br/>15 subjects S2-S11, S13-S17]
    B --> C[Windowing<br/>60 s, non-overlapping, single-label]
    C --> D[Feature extraction<br/>11 chest features]
    D --> E{Feature-QC gate<br/>HRV-missing > 30%?}
    E -->|No| F[Keep 11 features]
    E -->|Yes| G[Drop 4 HRV features<br/>use EDA+TEMP+RESP]
    F --> H[Fold-wise preprocessing<br/>impute + scale in training fold]
    G --> H
    H --> I[Nested LOSO<br/>KNN + Dummy + LogReg]
    I --> J[Per-subject metrics<br/>+ pooled secondary]
```

### Figure 2 — Contiguous-run 60-second windowing
```mermaid
flowchart TD
    A[Per-sample label channel<br/>700 Hz] --> B[Find contiguous label runs]
    B --> C{Label in 1,2,3?}
    C -->|No: 0,4,5,6,7| X[Exclude run]
    C -->|Yes| D[Tile run into 60 s = 42000-sample windows]
    D --> E[Drop trailing remainder < 60 s]
    E --> F{100% single-label?}
    F -->|Yes| G[Accept window<br/>purity 1.0]
    F -->|No| Y[Drop transition window]
    G --> H[Window index<br/>160 stress / 375 non-stress / 535]
```

### Figure 3 — Signal-to-feature pipeline
```mermaid
flowchart LR
    subgraph ECG
    E1[ECG 700 Hz] --> E2[Band-pass 5-15 Hz SOS] --> E3[Pan-Tompkins-lite MWI] --> E4[R-peaks -> RR] --> E5[mean_HR, SDNN, RMSSD, pNN50]
    end
    subgraph EDA
    D1[EDA raw microS] --> D2[eda_mean, eda_std, eda_slope]
    end
    subgraph TEMP
    T1[TEMP] --> T2[1 s moving average] --> T3[temp_mean, temp_slope]
    end
    subgraph RESP
    R1[RESP] --> R2[Band-pass 0.10-0.50 Hz SOS] --> R3[periodogram + std] --> R4[resp_rate, resp_std]
    end
    E5 --> V[11-feature candidate vector]
    D2 --> V
    T3 --> V
    R4 --> V
    ACC[ACC magnitude] --> Q[Separate ACC QC/context record<br/>NOT a model feature]
```

### Figure 4 — Leakage-safe scikit-learn pipeline
```mermaid
flowchart LR
    subgraph TrainFold[Training fold only]
    A[SimpleImputer median<br/>FIT] --> B[Scaler Standard/Robust<br/>FIT] --> C[KNN / LogReg<br/>FIT]
    end
    subgraph TestFold[Validation/Test fold]
    D[Apply fitted imputer] --> E[Apply fitted scaler] --> F[Predict]
    end
    A -. params .-> D
    B -. params .-> E
    C -. model .-> F
```

### Figure 5 — Nested LOSO evaluation
```mermaid
flowchart TD
    A[15 subjects] --> B[Outer LOSO: hold out subject i]
    B --> C[14 training subjects]
    C --> D[Inner StratifiedGroupKFold k=3<br/>GroupKFold fallback]
    D --> E[Evaluate candidate grid in grouped inner CV]
    E --> R[Apply explicit frozen ranking rule]
    R --> F[Refit best config on all 14 subjects]
    F --> G[Predict once on held-out subject i]
    G --> H{All 15 subjects held out?}
    H -->|No| B
    H -->|Yes| I[Per-subject metrics + pooled secondary]
```

### Figure 6 — Completed-versus-pending roadmap
```mermaid
flowchart TD
    subgraph Done[Completed]
    A1[Archive verified] --> A2[15-subject + label audit] --> A3[Binary policy frozen] --> A4[535-window index] --> A5[11-feature config + HRV fallback] --> A6[Preprocessing / protocol / metrics / leakage frozen] --> A7[Proposal draft + clean ledger]
    end
    subgraph Pending[Pending / future]
    B1[Feature-QC run in Colab] --> B2[Close R24/R25] --> B3[Supervisor certification] --> B4[Phase 3 implementation] --> B5[Phase 4 evaluation] --> B6[Phase 5 results freeze] --> B7[Phase 6 thesis + defense]
    end
    A7 --> B1
```
