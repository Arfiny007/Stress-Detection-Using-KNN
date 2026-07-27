# Project Charter

**Updated:** 2026-07-26 (**Phase 2.2 — Phase 2 final closure; awaiting external certification**) — records only currently confirmed facts. Items marked *(provisional)* are preferences not yet formally confirmed and must not be treated as fixed requirements. **Phase 2 status:** the official WESAD archive was placed in the workspace and **Gate B1 PASSES** (verified SHA-256, integrity, README/license/citation); real-data gates **B2–B5** are complete (15 subjects audited, label integers 0–7 verified, binary policy/features/windowing frozen); design gates **B6–B9** are frozen; the proposal draft (Gate C) is written. **Phase 2.2:** the feature-extractor is re-frozen to **SOS** filters (`sosfiltfilt`) with a ≥21-R-peak/≥20-RR HRV gate; the Logistic-Regression grid, KNN/LR lexicographic selection callables, and the 10,000-resample subject-level bootstrap are frozen; the proposal was cleared of all unverified level-C claims (ledger = 4 A/B rows). The **feature-QC notebook was repaired** to audit all 15 subjects and auto-write its artifacts, but **its execution is BLOCKED offline** (SciPy uninstallable) and must run in Colab; **Gate 7 stays VERIFICATION-PENDING** and the SOS change is **not yet certified** (R24/R25). No classifier trained, no result invented. See `03_RESEARCH_DESIGN/WESAD_ARCHIVE_AUDIT.md` and `04_CODE/PYTHON_ENVIRONMENT_AUDIT.md`. Risk R23 (archive access) is **resolved**.

## Confirmed facts
- **Institution:** American International University-Bangladesh (AIUB).
- **Degree:** B.Sc. in Computer Science and Engineering.
- **Approved thesis title:** "Stress Detection using K-Nearest Neighbors".
- **Primary algorithm:** K-Nearest Neighbors (KNN).
- **Environment:** Python, Google Colab; pandas, NumPy, scikit-learn, matplotlib (other libraries only if justified in the experiment specification).
- **Governing document structure:** the AIUB thesis-report template (`Thesis Report Template for Spring 2025-26.docx`), **content-read this session**. It governs: front matter (Declaration [verbatim], Approval, Acknowledgement, Table of Content, List of Figures, List of Tables, List of Abbreviations), **Abstract (300–500 words)**, **Keywords (maximum 10, lower case, comma-separated)**, and a **six-chapter body**: Ch.1 Introduction, Ch.2 Literature Review, Ch.3 Proposed Model, Ch.4 Implementation and Testing, **Ch.5 Standards, Constraints and Milestones**, Ch.6 Conclusion; followed by **References** and **Appendix**. The template's References section says "APA or any other recognized standard"; the IEEE numbered style adopted here qualifies as such. **No 25-page (or any page-count) rule is present in the template.** The IEEE manuscript template (`IEEE-Template.doc`), also content-read, is an IEEE **journal** template (two-column layout, Index Terms, submission instructions) used **only** for citation/reference-style guidance — its two-column journal layout must **not** be applied to the AIUB thesis.
- **Citation style:** IEEE numbered.
- **No original human-data collection**; **no ethics-approved new participant study** — public/secondary datasets only.
- **Deadline:** severe / emergency short submission window. **Provisional working dates** (derived from the student's relative-date intake; explicit supervisor confirmation pending — *see risk R01*): proposal/progress target **2026-07-26**, final thesis target **2026-07-28**, defense target **2026-08-01**.
- **Reproducibility** is a first-order requirement (seeds, package versions, leakage-safe pipeline).
- **Execution model:** Claude acts as execution agent; **external supervisor certification is required after every phase.**

## Phase 2 frozen decisions — awaiting external certification (NOT Phase 3 selections)
The following are **decisions frozen in the Phase 2 design package and awaiting external supervisor
certification**. They are not open items to be "selected" in Phase 3; Phase 3 only *implements* them.
- **Classification target:** **binary stress vs non-stress** — frozen (stress = label 2; non-stress = label 1 + label 3, researcher-defined pooling). Awaiting certification.
- **Primary model:** **KNN** (primary/central), with **DummyClassifier(most_frequent)** (mandatory reference) and **Logistic Regression** (lightweight baseline) — the baseline set is **frozen in `EXPERIMENT_PROTOCOL.md`**, not deferred to Phase 3.
- **Evaluation design:** **nested subject-independent LOSO** (15 outer folds; grouped 3-fold inner CV) — frozen in `EXPERIMENT_PROTOCOL.md`.
- **Deployment:** **no deployment in the scientific core** — frozen decision (optional post-thesis demo only).

## Provisional (not yet confirmed by supervisor)
- **Baseline comparison models:** the *specific* baselines above (Dummy + Logistic Regression) are frozen in the protocol; only **supervisor confirmation** of the overall package remains outstanding (they are **not** re-openable Phase 3 selections).
- **Dataset:** **Primary = WESAD (selected); fallback = DriveDB (Stress Recognition in Automobile Drivers).** Weighted scores: WESAD **98/100** (Phase 2.1, after archive verification; Phase-1 provisional was 93/100), DriveDB 80/100, SWELL-KW 74 (not selected). **Phase 2 update:** WESAD is now **VERIFIED from the actual archive** (SHA-256 recorded; 15 subjects; label integers 0–7 confirmed; all hard-gate criteria pass on real files) — no longer merely conditional. **DriveDB remains a CONDITIONAL FALLBACK only** (explicit stress ratings unavailable; labels protocol-derived) and is **not** an all-gates-pass equivalent of WESAD; it is used only if WESAD becomes unusable. See `03_RESEARCH_DESIGN/DATASET_CANDIDATE_MATRIX.csv`.
- **Deployment / real-time requirement:** Phase 1 decision — **no deployment is part of the scientific core**; a minimal demo is optional only after the thesis is complete. Requirement still unconfirmed with supervisor (R12); override only if an explicit requirement is found.
- **Page-length / formatting specifics:** No page-count rule appears in the supplied AIUB template. Any separate departmental or supervisor-imposed page requirement remains unverified.

## Problem statement (draft framing only)
Experimental classification of physiological/wearable-sensor data into stress vs non-stress states using KNN. Framed strictly as **experimental stress classification, not clinical diagnosis.** Stress is kept distinct from mental workload, anxiety, depression, emotion, and arousal.

## Objectives (provisional)
1. Assemble a verified, leakage-audited public dataset and reproducible KNN pipeline.
2. Report accuracy **plus** precision, recall, F1, confusion matrix, and an imbalance-aware metric.
3. Prefer subject-independent evaluation where the dataset supports it.
4. Position KNN honestly against lightweight baselines without overclaiming novelty.

## Scope boundaries
- In scope: public-dataset KNN stress classification, reproducibility, AIUB-format thesis.
- Out of scope: new data collection, clinical/diagnostic claims, heavy deep-learning architectures, multiclass emotion recognition.

## Stakeholders / advisors
- Student author (project owner).
- External thesis supervisor (certifies each phase).
- Claude (execution agent).

## Key milestones
- Phase 0 — Bootstrap & source hygiene — conditionally certified.
- Phase 1 — Dataset feasibility & scope lock — conditionally certified (corrections applied in Phase 2 Gate A).
- Phase 2 — WESAD data audit, protocol lock, proposal draft — **complete; awaiting external certification.** Gate B1 verified; B2–B5 done from real files; B6–B9 frozen; Gate C proposal drafted.
- Phase 3 onward — awaiting external supervisor certification of the Phase 2 package before any implementation.
