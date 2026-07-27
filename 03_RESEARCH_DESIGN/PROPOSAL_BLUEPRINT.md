# Proposal Blueprint — Phase 1

**Purpose:** An evidence-linked scaffold for the proposal/progress document. **This is NOT final thesis prose.** No expected accuracy or results are invented anywhere. Every claim is tagged to a source ID and evidence status from `02_EVIDENCE/`. Abstract-only (level C) claims are flagged as requiring verification before citation. SRC003 is BLOCKED (MC05); SRC010 is BLOCKED (MC06) — neither may be cited yet.

**Source-status legend:** A = full text inspected (SRC008, SRC041); B = official dataset documentation inspected (SRC042 WESAD, SRC043 SWELL, SRC044 DriveDB); C = Consensus abstract only (verify before citation).

---

### Section: Background
- **Purpose:** Motivate stress monitoring and physiological/wearable sensing.
- **Required evidence:** SRC027 (Gedam & Paul 2021 review, C), SRC032 (Canul Chacon 2025 SLR, C), SRC042 (WESAD doc, B).
- **Approved claims:** Prolonged stressors can adversely affect wellbeing, motivating continuous monitoring (CLM001 — now flagged verify-before-citation); wearable physiological sensing enables continuous stress monitoring (CLM015 — verify-before-citation); a public multimodal wearable stress dataset (WESAD) exists (SRC042, B).
- **Claims still requiring verification:** CLM001, CLM015 (abstract-only review claims — verify against publisher abstract/full text).
- **Expected length:** ~1–1.5 pages.
- **Dependencies:** None; feeds Problem statement and Motivation.

### Section: Problem statement
- **Purpose:** State the specific gap: leakage-aware, subject-independent KNN stress classification on public data.
- **Required evidence:** CLM007 (SRC008, A — validation-reporting limitation); anchor cautions in ANCHOR_SET.md.
- **Approved claims:** Some reported stress-classification studies do not clearly establish participant-independent evaluation or provide sufficient information to rule out leakage (grounded in CLM007's validation-reporting limitation, A; wording softened 2026-07-25, Phase 2 Gate A certification correction). Frame strictly as experimental classification, not diagnosis.
- **Claims still requiring verification:** Any numeric literature accuracies (all C-level; do not quote until verified).
- **Expected length:** ~0.5 page.
- **Dependencies:** Background.

### Section: Aim
- **Purpose:** One-sentence aim = SCOPE_SPECIFICATION §2.
- **Required evidence:** Internal (scope lock).
- **Approved claims:** As in scope §2.
- **Claims still requiring verification:** None.
- **Expected length:** ~3–4 lines.
- **Dependencies:** Scope specification.

### Section: Objectives
- **Purpose:** Reproduce the 1 main + 6 specific objectives (scope §3–§4).
- **Required evidence:** Internal.
- **Approved claims:** As in scope.
- **Claims still requiring verification:** None.
- **Expected length:** ~0.5 page.
- **Dependencies:** Aim.

### Section: Research questions
- **Purpose:** RQ1–RQ3 (scope §5).
- **Required evidence:** Internal.
- **Approved claims:** As in scope.
- **Claims still requiring verification:** None.
- **Expected length:** ~0.25 page.
- **Dependencies:** Objectives.

### Section: Motivation
- **Purpose:** Why KNN, why subject-independent, why imbalance-aware metrics.
- **Required evidence:** SRC021 (Halder 2024 KNN review, C — KNN theory/background); SRC024-metrics claim CLM024 (SRC032, C — metrics practice); SRC008 (A, comparison).
- **Approved claims:** KNN is a simple, interpretable, low-parameter classifier suitable for a reproducible baseline study (SRC021, background only — not a stress result); accuracy alone is insufficient and F1/precision/recall are standard (CLM024 — verify-before-citation).
- **Claims still requiring verification:** CLM024 (abstract-only review observation).
- **Expected length:** ~0.75 page.
- **Dependencies:** Background, Problem statement.

### Section: Research gap
- **Purpose:** Position the contribution without overclaiming novelty.
- **Required evidence:** CLM017 (SRC032, C — gap statement, verify-before-citation); CLM007 (SRC008, A — validation limitation).
- **Approved claims:** Opportunities remain for rigorous, leakage-aware, subject-independent evaluation and honest hyperparameter reporting (framed cautiously). Do NOT claim novelty merely for using KNN.
- **Claims still requiring verification:** CLM017.
- **Expected length:** ~0.5 page.
- **Dependencies:** Motivation.

### Section: Proposed methodology
- **Purpose:** Describe the leakage-safe scikit-learn Pipeline + LOSO KNN + hyperparameter analysis.
- **Required evidence:** Internal ML rules (constitution §MACHINE-LEARNING RULES); SRC042 (WESAD doc, B) for data; SRC021 (KNN theory, C).
- **Approved claims:** Scaling fitted inside training folds only, combined with KNN in a Pipeline; subject-grouped LOSO; hyperparameters chosen on training data only; seeds and versions recorded.
- **Claims still requiring verification:** None methodological from abstracts — methodology is design, not a cited result. Do NOT state expected performance.
- **Expected length:** ~1.5–2 pages.
- **Dependencies:** Dataset section; feeds Expected evaluation.

### Section: Dataset
- **Purpose:** Describe WESAD (primary) and DriveDB (fallback).
- **Required evidence:** SRC042 (WESAD doc, B), SRC044 (DriveDB doc, B), SRC001 (WESAD paper — metadata only, C; do not use for detailed methodology until ACM full text). SRC003 BLOCKED.
- **Approved claims:** WESAD: 15 subjects, chest+wrist, listed modalities, neutral/stress/amusement, binary stress-vs-non-stress supported by authors (all B, SRC042). DriveDB: ~17 drivers, ECG/EMG/GSR/RESP/HR, rest/highway/city protocol, ODC-By, 108.7 MB, explicit stress ratings not in release (B, SRC044).
- **Claims still requiring verification:** WESAD per-subject label integer encoding (confirm on unzip); DriveDB segment boundaries (confirm from marker channel + Healey thesis).
- **Expected length:** ~1–1.5 pages.
- **Dependencies:** Access test + dataset documentation.

### Section: Expected evaluation
- **Purpose:** State metrics and protocol to be reported (NOT expected numbers).
- **Required evidence:** Internal; CLM024 (metrics practice, C, verify-before-citation).
- **Approved claims:** Report accuracy + precision + recall + F1 + confusion matrix + an imbalance-aware metric under LOSO; ROC-AUC only if valid scores.
- **Claims still requiring verification:** Do NOT invent expected accuracy or any result.
- **Expected length:** ~0.5 page.
- **Dependencies:** Proposed methodology.

### Section: Expected contribution
- **Purpose:** Restate the cautious contribution (scope §15–§16).
- **Required evidence:** Internal.
- **Approved claims:** Reproducible, leakage-aware, subject-independent KNN evaluation + hyperparameter analysis with honest baseline comparison. Explicit non-contributions listed.
- **Claims still requiring verification:** None.
- **Expected length:** ~0.5 page.
- **Dependencies:** Research gap, Methodology.

### Section: Ethical considerations
- **Purpose:** Integrity, licensing, no clinical claims, AI-use disclosure.
- **Required evidence:** Constitution (ACADEMIC-INTEGRITY, user-wellbeing); dataset licenses (SRC042, SRC044, B).
- **Approved claims:** Public/secondary data only; no new human-data collection; licenses respected; experimental classification not diagnosis; AI involvement disclosed; no StealthWriter; no fabricated quotes.
- **Claims still requiring verification:** None.
- **Expected length:** ~0.5 page.
- **Dependencies:** Dataset section.

### Section: Limitations
- **Purpose:** State honest limitations up front.
- **Required evidence:** CLM007 (SRC008, A — validation-reporting limitation); RISK_REGISTER (R05/R06 leakage, R11 small-N).
- **Approved claims:** Small subject counts (15 WESAD / ~17 DriveDB) limit generalisability; lab-induced stress may not reflect real-world stress; KNN may trail stronger models (to be reported honestly); DriveDB labels are protocol-derived, not explicit ratings.
- **Claims still requiring verification:** Any comparative numeric claim (C-level) — verify before citing.
- **Expected length:** ~0.5–0.75 page.
- **Dependencies:** Methodology, Dataset.

### Section: Work plan
- **Purpose:** Map remaining phases to the (provisional) deadline.
- **Required evidence:** Internal (CURRENT_PHASE, provisional dates R01).
- **Approved claims:** Phase 2 experiment spec → Phase 3 implementation → Phase 4 evaluation/leakage audit → Phase 5 results freeze → Phase 6 writing → QA/defense. Each phase-gated by supervisor certification. Deadline dates provisional.
- **Claims still requiring verification:** Deadline dates (R01) — confirm with supervisor.
- **Expected length:** ~0.5 page (table).
- **Dependencies:** All prior sections.

---
**Blueprint guardrails:** No expected accuracy/results invented. All C-level claims flagged verify-before-citation. SRC003 (MC05) and SRC010 (MC06) not cited. Results may only be written after generated by executable code (Phase 4+).
