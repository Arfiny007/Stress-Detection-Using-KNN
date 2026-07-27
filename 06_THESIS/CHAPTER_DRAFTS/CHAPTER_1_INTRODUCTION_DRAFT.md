# Chapter 1 — Introduction (Draft)
### Stress Detection using K-Nearest Neighbors

**Status:** DRAFT for supervisor review — Parallel Writing Track W1. This chapter contains **no results and no
expected performance**; the model has not been trained. Citations use **temporary SRC IDs** (A = full text
inspected, SRC008; B = official documentation / verified archive, SRC042 = WESAD, SRC044 = DriveDB). No
abstract-only source is cited. The abstract is not written here (it is drafted only after the experiment and
final results are frozen).

---

## 1.1 Background

Stress is a physiological and psychological response to demanding or threatening stimuli, mediated in large
part by the autonomic nervous system. When a person perceives a demand, sympathetic activity tends to rise and
parasympathetic activity to fall, producing measurable changes in heart activity, skin conductance,
respiration, and peripheral skin temperature `[SOURCE VERIFICATION REQUIRED — autonomic stress-response
physiology; attach an inspected physiology/review source before final]`. Because these responses are
involuntary and continuous, they can in principle be observed from wearable physiological sensors without
interrupting the person, and automatic stress monitoring from such signals is an area of applied machine
learning `[SOURCE VERIFICATION REQUIRED — characterisation of wearable stress monitoring as an active research
area; attach an inspected review before final]`.

A central resource in this area is the availability of public, well-documented physiological datasets that
record several signals simultaneously under a controlled affect-induction protocol. WESAD (Wearable Stress and
Affect Detection) is one such dataset: it provides synchronised chest and wrist recordings — including the
electrocardiogram (ECG), electrodermal activity (EDA), respiration, and skin temperature — collected while
participants experienced baseline, stress, and amusement conditions, together with a per-sample condition label
[SRC042, B]. Datasets of this kind make it possible to study stress classification reproducibly, because every
researcher works from the same raw signals and the same subject identifiers.

The physiological signals used here each carry a commonly cited autonomic interpretation, which this thesis
records as background requiring formal support rather than as established fact. The electrocardiogram yields
heart rate and heart-rate variability (HRV): under acute stress, mean heart rate is generally reported to rise
while short-term HRV indices such as RMSSD and pNN50 are generally reported to fall, associated with reduced
parasympathetic influence. Electrodermal activity measures skin conductance, generally reported to increase
with sympathetic arousal as sweat-gland activity rises. Respiration rate and its variability are reported to
change as breathing quickens or becomes irregular under demand, and peripheral skin temperature can shift with
vasoconstriction `[SOURCE VERIFICATION REQUIRED — ECG/HRV, EDA, respiration, and temperature stress
correlates; each requires an inspected physiology/review source before final]`. No single one of these signals
is treated as a definitive stress marker in isolation, which is precisely why a multimodal representation and a
data-driven classifier are appropriate: the classifier learns a combination of features rather than relying on
any one physiological rule.

It is important to be precise about what "stress" means in this work. Here, stress is an **experimental
classification target** defined by the dataset's affect-induction protocol, and it is kept conceptually
distinct from related but different constructs: mental workload (cognitive demand on working memory), anxiety
(a sustained emotional state), depression (a clinical mood disorder), emotion (discrete affective categories
such as happiness or fear), and generic physiological arousal (which can accompany positive as well as negative
states). This distinction matters both scientifically and ethically: a model trained to separate a labelled
stress condition from baseline and amusement conditions is not a detector of anxiety or depression, and it must
not be presented as one. Conflating these constructs would make results uninterpretable, so this thesis treats
stress narrowly as the labelled stress condition versus the non-stress conditions in WESAD, and it makes no
clinical or diagnostic claim.

## 1.2 Problem statement

A reported stress classifier's performance does not always reflect how the model would behave on a **new
person**. Two methodological issues can produce this gap. First, **subject leakage**: if windows from the same
participant appear in both the training and the test set, the model can recognise that individual's
physiological signature rather than a general stress pattern, inflating scores. Second, **preprocessing
leakage**: if scaling or imputation statistics are computed over the whole dataset before splitting,
information from the test data influences the model. **At least one reviewed comparison study does not
establish participant-independent evaluation clearly**: it reports a 70:30 train/test split alongside a figure
that refers to cross-validation — an internally inconsistent validation description from which
participant-independence cannot be established [SRC008, A]. **This thesis therefore adopts an explicitly
subject-independent and leakage-audited protocol.** A further consideration is that headline accuracy on
imbalanced data can be misleading, because a classifier that simply predicts the majority class can appear
strong; the evaluation here therefore uses imbalance-aware metrics alongside a majority-class reference. This
observation is made about the one inspected comparison study and is not generalised to the wider literature,
which is surveyed in Chapter 2.

## 1.3 Research motivation

The K-Nearest Neighbors (KNN) algorithm is a natural choice for a rigorous baseline study. It is
non-parametric, conceptually simple, and interpretable: a window is classified by the labels of the most
similar training windows in feature space. It has few hyperparameters — the number of neighbours k, the
distance metric, and the neighbour-weighting scheme — which makes a complete, honest hyperparameter analysis
tractable within a tight timeframe. It is also commonly described as sensitive to feature scaling and to class
imbalance, which makes it an instructive vehicle for demonstrating leakage-safe preprocessing and
imbalance-aware evaluation `[SOURCE VERIFICATION REQUIRED — KNN algorithmic properties (non-parametric,
scaling/imbalance sensitivity) require academic attribution; attach an inspected machine-learning reference
before final]`. The motivation of this work is thus methodological rigour rather than algorithmic
novelty: to show what a carefully evaluated KNN pipeline actually achieves on a public wearable-stress
benchmark, under a protocol that prevents the common ways of over-reporting performance.

## 1.4 Aim

The aim of this thesis is to develop and evaluate a reproducible, leakage-aware, subject-independent KNN
pipeline that classifies short windows of physiological wearable-sensor data into **binary stress vs
non-stress** states on the WESAD benchmark, reporting imbalance-aware performance and a transparent KNN
hyperparameter analysis, and framed strictly as experimental stress classification rather than clinical
diagnosis.

## 1.5 Main objective

The main objective is to build a subject-independent (Leave-One-Subject-Out, LOSO) KNN classifier for binary
stress detection on WESAD using a scikit-learn `Pipeline` that structurally prevents data leakage, and to
characterise its behaviour honestly against lightweight baselines under identical evaluation folds.

## 1.6 Specific objectives

1. Assemble a reproducible WESAD ingestion, windowing, and feature-extraction pipeline with fixed random seeds
   and recorded package versions.
2. Implement a leakage-safe scikit-learn `Pipeline` in which imputation and scaling are fitted inside the
   training partition of each fold only, combined with the KNN classifier.
3. Evaluate under subject-independent LOSO cross-validation with a nested inner cross-validation, so the
   held-out subject never influences hyperparameter tuning or scaling.
4. Report accuracy together with precision, recall, F1-score, a confusion matrix, and imbalance-aware metrics
   (macro-F1 and balanced accuracy); use ROC-AUC only where valid probability scores exist and are justified.
5. Conduct a KNN hyperparameter analysis over k, distance metric, neighbour weighting, and scaler, selected on
   training data only.
6. Compare KNN against lightweight, protocol-justified baselines (a majority-class DummyClassifier and Logistic
   Regression) under identical folds, reporting differences cautiously.

## 1.7 Research questions

- **RQ1:** What subject-independent binary stress-classification performance does a leakage-safe KNN pipeline
  achieve on WESAD, as measured by macro-F1, balanced accuracy, precision, recall, and subject-level variability?
- **RQ2:** How do KNN hyperparameters (k, distance metric, weighting) affect subject-independent
  stress-detection performance?
- **RQ3:** How does KNN compare to lightweight baselines under identical subject-independent evaluation?

These questions are deliberately characterisation questions rather than superiority claims: they ask what the
pipeline does and how it responds to its settings, not whether KNN is the best possible classifier.

## 1.8 Scope

This thesis is scoped to a single primary dataset (WESAD), a binary target (stress vs non-stress), chest
(RespiBAN) physiological signals, a pre-registered eleven-feature primary configuration subject to the
accuracy-independent HRV quality gate, the KNN classifier as the central model with two lightweight baselines,
and subject-independent LOSO evaluation. The binary target is defined
from the dataset's condition labels: stress is the labelled stress condition, and non-stress pools the baseline
and amusement conditions; meditation, transient, and ignore labels are excluded. Pooling baseline and amusement
into a single non-stress class is a **researcher-defined aggregation** consistent with the available affective
conditions, not an author-endorsed grouping, because the dataset documentation defines only the per-sample
condition integers and no binary grouping. Wrist signals, chest EMG, questionnaire scores as predictors, and
any deep-learning architecture are out of scope. DriveDB is retained only as a conditional fallback dataset
[SRC044, B] and is used only if WESAD becomes unusable.

## 1.9 Intended contribution

The intended contribution is a reproducible, leakage-aware, **subject-independent** KNN evaluation and
hyperparameter analysis for binary stress detection on a public wearable dataset, with imbalance-aware
reporting and an honest baseline comparison. The value lies in the discipline of the evaluation — verified data
provenance, subject-disjoint folds, training-fold-only preprocessing, per-subject reporting with confidence
intervals, and a mechanical leakage-verification harness — rather than in a new algorithm. **No novelty is
claimed merely because KNN is used**, and no claim is made that KNN is superior to other classifiers.

## 1.10 Ethical and clinical boundary

This work uses public, secondary data only; it involves no new human-data collection and no ethics-approved
participant study. The WESAD license (scientific, non-commercial, with credit) is respected, and raw data is
not redistributed; no attempt is made to re-identify participants. Critically, the system performs
**experimental stress classification, not clinical diagnosis.** It must not be read as a medical device or as a
tool for diagnosing any psychological or physiological condition, and stress is kept distinct from anxiety,
depression, and other clinical constructs throughout. The use of AI assistance in preparing this work is
disclosed; no text-obfuscation tools are used; and no fabricated quotations or citations appear.

## 1.11 Limitations

Several limitations are acknowledged from the outset. The subject count is small (15 usable subjects), which
limits generalisability and the statistical power of any model comparison. The stress condition is induced in a
laboratory setting (a socially evaluative task), so it may not reflect the character of real-world stress. The
class distribution is imbalanced (approximately 30% stress), so accuracy alone is uninformative and
imbalance-aware metrics are required. Windows within a subject are temporally autocorrelated, an inherent
property of physiological time series; this is disclosed and partly mitigated by subject-level grouping and
per-subject reporting. The eleven-feature configuration is pre-registered but not yet finalised: the inclusion
of the four ECG/HRV features is **contingent on the feature-quality-control gate**, and if any usable subject
exceeds the pre-registered 30% HRV-missing threshold, those four features are removed for all subjects on
extraction-quality grounds alone. Finally, KNN may trail stronger models, and any such outcome will be reported
honestly rather than hidden. These limitations shape the cautious language used throughout and the decision to report
per-subject variability alongside every headline metric.

## 1.12 Organization of the thesis

The remainder of the thesis follows the AIUB structure. **Chapter 2 (Literature Review)** surveys related work
on wearable stress detection and on KNN, and positions the research gap. **Chapter 3 (Proposed Model)**
specifies the dataset, the binary-label construction, the windowing policy, the feature configuration and its
quality-control gate, the leakage-safe preprocessing, the KNN and baseline models, the nested LOSO evaluation,
the metrics and statistics, and the leakage and reproducibility controls. **Chapter 4 (Implementation and
Testing)** will present the executed pipeline and the results once they are generated by code. **Chapter 5
(Standards, Constraints and Milestones)** covers the applicable standards, project constraints, and milestones.
**Chapter 6 (Conclusion)** summarises findings and future work. References and appendices follow. At the time
of this draft, the design and evidence foundation is frozen and one feature-quality-control step remains to be
executed before implementation begins; Chapters 4 and 6, and the abstract, are therefore written only after the
experiment and final results are frozen.
