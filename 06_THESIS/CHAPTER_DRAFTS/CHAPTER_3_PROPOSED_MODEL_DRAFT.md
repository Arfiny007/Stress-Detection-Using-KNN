# Chapter 3 — Proposed Model (Draft)
### Stress Detection using K-Nearest Neighbors

**Status:** DRAFT for supervisor review — Parallel Writing Track W1. This chapter specifies the **proposed and
frozen design**; it is not an implementation report and contains **no results, no expected performance, and no
claim that the extractor has passed quality control**. Citations use **temporary SRC IDs** (A = full text
inspected, SRC008; B = official documentation / verified archive, SRC042 = WESAD, SRC044 = DriveDB). No
abstract-only source is cited.

---

## 3.1 Chapter overview

This chapter defines the complete proposed model for binary stress detection with K-Nearest Neighbors (KNN) on
the WESAD dataset. It proceeds from the overall research workflow through the dataset and its verified
structure, the binary-label construction, the definitive window-generation policy, the eleven-feature
physiological configuration and its quality-control gate, the two-stage preprocessing design, the KNN and
baseline models, the nested subject-independent evaluation, the hyperparameter-selection procedure, the
evaluation metrics and statistical reporting, and finally the leakage, reproducibility, and ethical controls.
Everything described here is a **frozen design decision** established before any modelling. Values that depend
on running the feature extractor — in particular the per-subject heart-rate-variability (HRV) missing rate and
the resulting feature set — are explicitly marked as pending the quality-control run and are not asserted.

## 3.2 Overall research workflow

The workflow has six stages. First, **data ingestion** reads each subject's synchronised signal-and-label
pickle from the verified archive. Second, **windowing** segments each subject's signals into 60-second
non-overlapping windows tagged with a single condition label. Third, **feature extraction** computes a compact
physiological feature vector per window using fixed, label-independent signal processing. Fourth, **fold-wise
preprocessing** (median imputation and scaling) is fitted inside the training partition of each cross-validation
fold. Fifth, **model training and selection** tunes KNN and the Logistic-Regression baseline within a nested,
subject-independent cross-validation. Sixth, **evaluation** produces per-subject and pooled metrics through a
leakage-verification harness. Stages one to three use only fixed constants and per-subject/per-window
operations, so they are leakage-safe before any train/test split; stages four and five contain all learned
statistics and are therefore confined to training partitions.

## 3.3 WESAD dataset

WESAD (Wearable Stress and Affect Detection) is a public multimodal dataset for wearable stress and affect
research [SRC042, B]. It records chest signals from a RespiBAN device and wrist signals from an Empatica E4
device while participants underwent a protocol including baseline, stress, and amusement conditions, with a
per-sample condition label. The official archive used in this thesis was verified from the actual files: its
byte size is 2,249,444,501 bytes, its SHA-256 digest is
`5e15d2606adf16d819ba535c1786d92e94bae5ff5392f7ae01fb63f9938fd71c`, and its ZIP integrity passes with all 15
subject pickles loading successfully. The dataset license permits scientific, non-commercial use with credit,
which this academic thesis observes; raw data is not redistributed. DriveDB (PhysioNet) is retained only as a
conditional fallback with protocol-derived labels and no explicit stress ratings [SRC044, B], to be used only
if WESAD becomes unusable.

## 3.4 Subject and signal structure

The archive contains **15 usable subjects** — S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S13, S14, S15, S16,
and S17. Subjects S1 and S12 are absent because the dataset documentation states their data was discarded for
sensor malfunction, so the numbering skips 1 and 12. Each subject's pickle holds the subject identifier, a
`signal` dictionary with `chest` and `wrist` sub-dictionaries, and an integer `label` array sampled at 700 Hz.
The chest (RespiBAN) channels used or audited are ECG, EDA, EMG, RESP, TEMP, and 3-axis ACC, all at 700 Hz;
the wrist (Empatica E4) channels are BVP at 64 Hz, EDA and TEMP at 4 Hz, and ACC at 32 Hz. A programmatic
structure audit of all 15 subjects confirmed that, for every subject, the chest signal length equals the label
length exactly, and that no chest or wrist channel contains NaN, Inf, or flat (zero-variance) segments. This
thesis uses only the chest signals; wrist channels and chest EMG are excluded to bound scope and because the
chest RespiBAN provides the cleanest synchronised physiology.

## 3.5 Binary-label construction

The dataset README defines per-sample condition integers: 0 = transient/undefined, 1 = baseline, 2 = stress
(the socially evaluative task), 3 = amusement, 4 = meditation, and 5/6/7 = ignore. From these, the binary
target is constructed as follows: the **positive class is stress = label 2**; the **negative class is
non-stress = label 1 (baseline) + label 3 (amusement)**; and labels 0, 4, 5, 6, and 7 are **excluded**. The
README defines the condition integers but does **not** define any binary grouping. **The binary aggregation is
a researcher-defined design choice made for this study. It is not defined or endorsed by the WESAD authors.**
Pooling baseline and amusement into a single non-stress class uses the available non-stress affective
conditions and is adopted for a defensible binary task; it is never described as author-endorsed. The original authors' own binary result, where referenced, is
attributed to them and is not adopted as a target for this thesis.

## 3.6 Definitive window-generation policy

The unit of analysis is a **60-second, non-overlapping window** — 42,000 samples at the 700 Hz chest/label
rate — with **0% overlap**. A window is assigned a condition only if **100% of its samples share the same
protocol label** (single-label purity); windows spanning a label change are dropped, and every window is formed
strictly within one subject and one contiguous condition block, so no window crosses subjects or conditions.
The 60-second duration is a pre-registered design choice intended to provide sufficient cardiac cycles for the
selected time-domain features; its extraction adequacy remains subject to the feature-QC gate. Non-overlap
eliminates overlapping-window leakage by construction. The definitive window index was built by
scanning contiguous label runs rather than by dividing aggregate per-condition durations; the latter had
double-counted two non-stress windows (for S5 and S13) by flooring a summed baseline-plus-amusement duration
instead of tiling each contiguous block separately. The resulting counts are **160 stress and 375 non-stress
windows, 535 in total**, every one with label purity 1.0. Per subject, stress windows range from 10 to 12 and
non-stress is 25 for every subject, so every subject contributes both classes and LOSO is viable. The overall
balance is approximately 30% stress / 70% non-stress — a real, moderate imbalance that mandates imbalance-aware
metrics.

## 3.7 Proposed physiological feature configuration

The pre-registered primary configuration contains **eleven chest-signal features**: mean heart rate, SDNN,
RMSSD, and pNN50 from ECG-derived HRV; EDA mean, EDA standard deviation, and EDA slope; temperature mean and
temperature slope; and respiration rate and respiration standard deviation. Each feature is computed per
60-second window. The four HRV features derive from R-peaks detected on a band-passed ECG; the EDA features are
computed on the raw micro-siemens signal; the temperature features are computed on a 1-second moving-average
smoothed series; and the respiration features derive from a band-passed respiration signal and its periodogram.
The chest accelerometer is **not** a model predictor — it is retained only for signal-quality and motion-artifact
context auditing — and the EDA skin-conductance-response count is **excluded** from the core because no fixed,
source-backed detection threshold was validated under the deadline. The feature set was selected on extraction
reliability, runtime, physiological relevance, compact dimensionality, and deadline feasibility, **not** on
classification accuracy, and a compact vector is deliberately chosen to suit KNN under a limited subject count.
This is the **pre-registered primary configuration**; the exact extractor QC is pending, and the inclusion of
the four ECG/HRV features is contingent on the 30% HRV quality gate described in §3.8. The chest accelerometer
is not a predictor, and the EDA SCR count is excluded.

## 3.8 Feature-QC gate and registered fallback

The exact extractor is subject to a **quality-control (QC) gate that has not yet been executed**, and this
chapter does not claim that the eleven-feature configuration has passed extraction QC. The QC run applies the
exact SciPy extractor to all 15 subjects, records the per-subject HRV-missing rate, and writes its artifacts
automatically. A **pre-registered, accuracy-independent fallback** governs the HRV features: if any usable
subject exceeds a **30% HRV-missing rate**, the four ECG/HRV features (mean HR, SDNN, RMSSD, pNN50) are removed
for **all** subjects and the EDA-plus-temperature-plus-respiration configuration is used instead. This decision
is fixed before modelling, is based solely on extraction quality, and will **not** consult classifier
performance. The inclusion of the four HRV features is therefore contingent on the QC outcome; until the run is
executed, their inclusion is recorded as pending. The QC run could not be executed in the offline environment
because SciPy is not installable there; it is scheduled to run in Google Colab, and no QC result values have
been produced or invented.

## 3.9 Signal-level preprocessing

Signal-level preprocessing is deterministic, per-subject, per-window, and uses **fixed constants that do not
depend on class labels**, which makes it leakage-safe before the train/test split. Every filter is applied per
60-second window on that window's raw samples, so no statistic crosses a window, subject, or split. ECG is
band-pass filtered (5–15 Hz, 3rd-order Butterworth, zero-phase second-order-section form) and passed through a
Pan–Tompkins-lite chain (first difference, squaring, 150 ms moving-window integration) with R-peaks located by
peak detection; RR intervals are kept within 300–2000 ms, and HRV statistics are computed with NumPy.
Respiration is band-pass filtered (0.10–0.50 Hz, equivalently 6–30 breaths per minute), with rate taken as the
dominant periodogram frequency in-band and variability as the filtered-signal standard deviation. Temperature
is smoothed with a 1-second moving average, and both its mean and slope are computed on that same smoothed
series. EDA statistics are computed on the raw signal. The chest accelerometer magnitude is computed for
context only. A per-modality quality check governs each feature group, and a window is **never dropped because
a single modality fails** — only the failing modality's features are set to missing and later imputed, so no
stress or non-stress window is silently lost. The exact extractor implementing these steps has **not yet passed
its quality-control run** (§3.8); no per-subject HRV-missing rate or QC outcome is asserted here.

## 3.10 Fold-dependent machine-learning preprocessing

Everything that **learns parameters from data** is confined to the training partition of each cross-validation
fold and implemented as a scikit-learn `Pipeline`, so leakage is structurally impossible. The pipeline applies,
in order, a `SimpleImputer(strategy="median")` whose median is computed on the training fold only (filling
quality-failed features), then a scaler (`StandardScaler` or `RobustScaler`, chosen as a hyperparameter) fitted
on the training fold only, then the classifier. Global imputation or scaling over the whole dataset, any
feature selection or dimensionality reduction fitted outside training folds, and any SMOTE or resampling are
**prohibited** in the core experiment. This separation between fixed signal-level constants and fold-local
learned statistics is the mechanism that prevents preprocessing leakage.

## 3.11 K-Nearest Neighbors

KNN is the primary and central model. A window is classified by the labels of its nearest training windows in
the standardised feature space. The hyperparameters searched in the inner cross-validation are the number of
neighbours `n_neighbors` ∈ {3, 5, 7, 9, 11, 15, 21}, the neighbour weighting `weights` ∈ {uniform, distance},
the distance `metric` ∈ {manhattan, euclidean}, and the scaler step ∈ {StandardScaler, RobustScaler}. A value
of k is treated as invalid only when it exceeds the available inner-training samples, which is checked
programmatically per fold; with roughly 148 minority (stress) training windows per outer fold, all listed
values of k are structurally valid, but validity is still verified. Because a large k can wash out the minority
class, stress recall is examined explicitly whenever k is large relative to minority support.

## 3.12 Dummy baseline

`DummyClassifier(strategy="most_frequent")` is a mandatory majority-class reference. It always predicts the
most frequent class in the training fold and is not tuned. Its role is to establish the floor that class
imbalance alone produces: any useful classifier must clearly exceed it on imbalance-aware metrics, and reporting
it prevents a high accuracy that merely reflects the majority class from being mistaken for genuine skill.

## 3.13 Logistic Regression baseline

Logistic Regression is a lightweight, interpretable linear baseline that provides a fairer comparison than the
dummy reference. Its pipeline is frozen as `SimpleImputer(strategy="median")` → scaler →
`LogisticRegression(penalty="l2", solver="liblinear", max_iter=2000, random_state=42)`, and its grid, searched
inside grouped inner CV, is the scaler ∈ {StandardScaler, RobustScaler}, `C` ∈ {0.01, 0.1, 1, 10, 100}, and
`class_weight` ∈ {None, balanced}. All fitting occurs inside the training folds. Comparing KNN against both a
majority-class reference and a simple linear model places the KNN result in an honest context.

## 3.14 Nested LOSO evaluation

Evaluation is nested and subject-independent. The **outer loop is Leave-One-Subject-Out (LOSO)** with 15 folds:
one subject is held out as the test fold while the other 14 form the outer-training set, repeated for every
subject. The held-out subject is never used for scaling, imputation, feature selection, hyperparameter choice,
or window-length choice. The **inner loop** uses only the 14 outer-training subjects and applies
`StratifiedGroupKFold(n_splits=3, shuffle=True, random_state=42)`, falling back to `GroupKFold(n_splits=3)` if
a fold's class distribution makes the stratified-group split invalid (the fallback is logged when triggered).
Because grouping is by `subject_id` at both levels, **no window from one subject ever appears on both sides of
any split**, which is the structural guarantee of subject-independence: the reported behaviour reflects
generalisation to unseen people rather than memorisation of known ones. Every outer-fold prediction is saved
per window for pooled analysis.

## 3.15 Hyperparameter-selection procedure

Within each outer fold, **every candidate configuration in the grid is evaluated by grouped inner
cross-validation**, and then an **explicit deterministic ranking function selects the winner** from the
inner-CV summary by a fixed lexicographic order. This is not ordinary grid-search refitting: an ordinary refit
would break ties by first-seen row, so the winner is instead chosen by an explicit callable that applies the
order below, making selection fully reproducible and independent of grid iteration order. For KNN
the order is: mean inner macro-F1 (descending), then mean inner balanced accuracy (descending), then weights
(uniform before distance), metric (euclidean before manhattan), scaler (StandardScaler before RobustScaler),
and k (larger first). Two scores are treated as tied only when they are numerically indistinguishable to a
tight tolerance. The ranking callable sorts candidates by this exact tuple and is unit-tested on a synthetic
tie before use. The Logistic-Regression baseline uses an analogous frozen order (macro-F1, balanced
accuracy, class_weight, scaler, C closest to 1, then smaller C). The winning configuration is refit on all 14
training subjects and applied once to the held-out subject.

## 3.16 Evaluation metrics

The **subject is the primary reporting unit**: because windows within a subject are correlated, each metric is
computed per held-out subject (one value per LOSO fold, N = 15) and then summarised across subjects. Per
subject, the plan reports macro-F1 (primary), balanced accuracy, stress-class precision, stress-class recall
(sensitivity), stress-class F1, and specificity = TN/(TN+FP). Accuracy is recorded but is **not** the headline
metric, because class imbalance makes accuracy alone insufficient. Pooled window-level metrics — a single
confusion matrix and pooled precision, recall, F1, balanced accuracy, and specificity from all saved outer-fold
predictions — are reported only as clearly-labelled secondary results, since pooling can be distorted by
per-subject window-count imbalance. ROC-AUC is reported only if valid continuous scores or probabilities exist
for the chosen configuration and its interpretation is justified; otherwise it is omitted rather than
fabricated.

## 3.17 Statistical reporting

Across the 15 per-subject values for each metric, the plan reports the mean, standard deviation, median, and
interquartile range, together with a 95% confidence interval from a **subject-level bootstrap** with frozen
settings: 10,000 resamples, `random_state=42`, resampling **subjects with replacement** (never windows), and
the percentile method. Subject-level variability is itself a reported finding. Model comparison uses paired
per-subject differences (for example, KNN macro-F1 minus Logistic-Regression macro-F1 on identical folds), with
a bootstrap confidence interval of the difference computed under the same settings while **preserving paired
subject indices** so the paired structure is maintained. A Wilcoxon signed-rank test on the paired differences
is reported as **exploratory only**, treated as under-powered at N = 15. No strong statistical-superiority claim
is drawn from overlapping-training LOSO folds; language remains cautious, and KNN superiority is never asserted
merely because KNN is the focus.

## 3.18 Leakage threat controls

Twelve leakage threats are enumerated, each with a prevention and a verification test. **Not all tests have
been executed, and none of the pending tests is claimed as passed.** The checks fall into three groups. First,
the **data-independent design and window checks that have already executed and passed**: subject-disjoint LOSO
folds (L01), non-overlapping windows with no shared source samples (L02), single-label purity with transient
exclusion (L03), no pre-split feature selection (L06), constant window length (L07), and no label-derived or
questionnaire features (L09). Second, the **feature-matrix checks that are pending the real feature matrix**,
such as the duplicate-window check (L08), which cannot run until features exist. Third, the **scikit-learn
pipeline tests that run at implementation time** — scaler and imputer fold-locality (L04, L05) — which are
written but marked pending rather than claimed as passed. Temporal autocorrelation within a subject (L10) is inherent to physiological
time series; it is disclosed as a limitation and partly mitigated by subject-level grouping and per-subject
reporting. No high score will be presented as credible until this harness passes on the real feature matrix.

## 3.19 Reproducibility controls

Reproducibility is a first-order requirement. A single fixed random seed (`random_state=42`) governs all
stochastic components, including inner-fold shuffling and the bootstrap. Exact package versions for Python,
NumPy, pandas, scikit-learn, and the signal-processing library are recorded, and the environment is captured at
run time. The pipeline persists the subject-to-fold map, the chosen hyperparameters per outer fold, the
per-window predictions, and the per-subject metrics, so that every reported number can be regenerated from the
saved artifacts. Results are written only after they are produced by executable code.

## 3.20 Ethical and privacy considerations

The project uses public, secondary data only; there is no new human-data collection and no ethics-approved
participant study. The WESAD license (scientific, non-commercial, with credit) is respected, and no
re-identification of participants is attempted. The system performs **experimental stress classification, not
clinical diagnosis**, and stress is kept distinct from anxiety, depression, emotion, mental workload, and
arousal. Questionnaire scores are used only as ground-truth aids in the dataset, never as predictors, which is
also a leakage control. AI assistance is disclosed, no text-obfuscation tools are used, and no fabricated
quotations or citations appear.

## 3.21 Chapter summary

This chapter has specified a complete, frozen, leakage-safe design for subject-independent binary stress
detection with KNN on WESAD: a verified dataset, a researcher-defined binary-label policy, a definitive
60-second non-overlapping window index of 535 single-label windows, an eleven-feature chest-physiology
configuration with an accuracy-independent HRV fallback, a two-stage preprocessing design that confines all
learned statistics to training folds, KNN with two lightweight baselines, a nested LOSO protocol with
deterministic hyperparameter selection, imbalance-aware per-subject metrics with a subject-level bootstrap, and
a twelve-threat leakage model. One quality-control step — running the exact SciPy extractor to confirm the
feature set and the HRV-fallback decision — remains pending, and no classifier has been trained. The executed
pipeline and its results are presented in Chapter 4 only after they are generated by code.
