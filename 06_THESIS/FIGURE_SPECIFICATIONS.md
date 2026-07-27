# Figure Specifications — Parallel Writing Track W1

**Status:** DRAFT for supervisor review. These are **methodology and progress diagrams** for a design that is
frozen but not yet implemented; no figure depicts any result, accuracy, or trained-model output. Figure
numbers are placeholders until the chapter order is frozen. Mermaid source is provided for each figure. **No
exported SVG/PNG files are fabricated**: export is only performed when local tooling that reliably renders
Mermaid is available. If a Mermaid renderer (e.g. the Mermaid CLI `mmdc`, or a diagram export in the editor) is
present, these blocks export directly; otherwise the valid Mermaid source below is preserved as the source of
truth.

---

## Figure 1 — Overall thesis workflow

- **Figure number:** [Fig. 3.x — confirm]
- **Proposed caption:** "End-to-end research workflow, from WESAD ingestion through leakage-safe preprocessing
  and nested subject-independent evaluation to per-subject reporting. Feature quality control is a gate that
  precedes modelling."
- **Inputs:** verified `WESAD.zip`; frozen design specifications.
- **Processing stages:** ingestion → windowing → feature extraction → feature-QC gate → fold-wise preprocessing
  → nested LOSO training/selection → evaluation.
- **Outputs:** per-subject and pooled metrics (produced only after implementation).
- **Thesis section:** Chapter 3 §3.2 (Overall research workflow).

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
    J --> K[Reporting<br/>mean/SD/median/IQR + bootstrap CI]
```

---

## Figure 2 — WESAD signal-to-feature pipeline

- **Figure number:** [Fig. 3.x — confirm]
- **Proposed caption:** "Per-window signal-to-feature pipeline for the four chest modalities. All filters use
  fixed, label-independent constants; the accelerometer is used only for quality context."
- **Inputs:** raw 700 Hz chest signals for one 60-second window (ECG, EDA, TEMP, RESP; ACC for context).
- **Processing stages:** per-modality filtering and statistics as frozen in `FEATURE_SPECIFICATION.csv`.
- **Outputs:** two separate records — (1) the eleven-feature candidate vector (F01–F07, F09–F12) for that
  window, with per-modality quality flags; (2) a separate ACC QC/context record that is **not** a model
  feature. The accelerometer never enters the feature vector.
- **Thesis section:** Chapter 3 §3.7 and §3.9.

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

---

## Figure 3 — Contiguous-run 60-second windowing

- **Figure number:** [Fig. 3.x — confirm]
- **Proposed caption:** "Windowing tiles each contiguous single-label condition block into 60-second
  non-overlapping windows; trailing partial segments and transition/excluded labels are dropped. Cohort totals:
  160 stress, 375 non-stress, 535 windows."
- **Inputs:** per-sample label channel per subject.
- **Processing stages:** identify contiguous label runs → keep runs for labels 1/2/3 → tile into 42,000-sample
  windows → drop trailing remainder and non-pure windows.
- **Outputs:** window index with `window_id`, `subject`, start/end, label, purity = 1.0.
- **Thesis section:** Chapter 3 §3.6.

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

---

## Figure 4 — Nested LOSO evaluation

- **Figure number:** [Fig. 3.x — confirm]
- **Proposed caption:** "Nested subject-independent evaluation. The outer Leave-One-Subject-Out loop holds one
  subject out; the inner grouped 3-fold cross-validation over the remaining 14 subjects selects hyperparameters
  without seeing the held-out subject."
- **Inputs:** 535-window feature matrix with `subject_id`.
- **Processing stages:** 15 outer LOSO folds; within each, grouped 3-fold inner CV; refit on 14 subjects; one
  prediction pass on the held-out subject.
- **Outputs:** per-subject predictions and chosen hyperparameters for all 15 folds.
- **Thesis section:** Chapter 3 §3.14 and §3.15.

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

---

## Figure 5 — Leakage-safe scikit-learn Pipeline

- **Figure number:** [Fig. 3.x — confirm]
- **Proposed caption:** "Fold-local preprocessing. The imputer and scaler are fitted on the training partition
  only, then applied to validation/test, so no test information reaches model fitting."
- **Inputs:** training-fold feature rows (with quality-flagged missing values).
- **Processing stages:** median imputation (fit on training fold) → scaler (fit on training fold) → classifier.
- **Outputs:** predictions on the validation/test rows.
- **Thesis section:** Chapter 3 §3.10 and §3.18 (leakage threats L04/L05).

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

---

## Figure 6 — Completed-versus-pending project roadmap

- **Figure number:** [Fig. 3.x or progress-report figure — confirm]
- **Proposed caption:** "The design-and-evidence foundation is frozen; feature-QC and supervisor certification
  precede implementation, evaluation, and results."
- **Inputs:** governance state (Phase 2.2).
- **Processing stages:** completed audit/design work → pending feature-QC → certification → implementation →
  evaluation → results freeze → writing.
- **Outputs:** a clear completed/pending boundary for the supervisor.
- **Thesis section:** Progress report §22; Chapter 5 (milestones).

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

---

**Export note.** No SVG/PNG exports are asserted to exist. If a Mermaid renderer is available locally, each
block above can be exported (for example, `mmdc -i FIGURE_SPECIFICATIONS.md -o figure.svg` per block); until
then, the Mermaid source is the authoritative, valid figure definition. No figure encodes any classifier
result.
