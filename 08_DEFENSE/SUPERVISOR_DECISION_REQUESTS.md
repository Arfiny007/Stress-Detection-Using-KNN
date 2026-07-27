# Supervisor Decision Requests — Stress Detection using K-Nearest Neighbors

**Status:** DRAFT for supervisor sign-off — Parallel Writing Track W1.1. Each item lists the current proposed
choice, the rationale, the consequence if rejected, and a recommended answer. These are genuine decisions the
supervisor needs to confirm; they are not open re-selections of already-frozen design work. **No decision below
has been approved yet** — the response column is for the supervisor to complete.

## Decision response tracker (supervisor to complete)

| # | Decision | Recommended | Supervisor response (Approved / Revise / Discuss) |
|---|----------|-------------|---------------------------------------------------|
| 1 | WESAD as primary dataset | Approve | ☐ Approved ☐ Revise ☐ Discuss |
| 2 | Binary stress/non-stress mapping | Approve | ☐ Approved ☐ Revise ☐ Discuss |
| 3 | Researcher-defined baseline+amusement pooling | Approve | ☐ Approved ☐ Revise ☐ Discuss |
| 4 | 60 s non-overlapping windows | Approve | ☐ Approved ☐ Revise ☐ Discuss |
| 5 | KNN + Dummy + Logistic-Regression baselines | Approve | ☐ Approved ☐ Revise ☐ Discuss |
| 6 | Nested LOSO protocol | Approve | ☐ Approved ☐ Revise ☐ Discuss |
| 7 | No deployment in scientific core | Confirm | ☐ Approved ☐ Revise ☐ Discuss |
| 8 | Confirm submission/defense dates | Confirm/correct | ☐ Approved ☐ Revise ☐ Discuss |
| 9 | No separate page-count requirement | Confirm | ☐ Approved ☐ Revise ☐ Discuss |
| 10 | Proceed to implementation (conditional) | Approve conditionally | ☐ Approved ☐ Revise ☐ Discuss |

---

### 1. Approve WESAD as the primary dataset

- **Proposed choice:** WESAD (verified archive) as primary; DriveDB as conditional fallback only.
- **Rationale:** Multimodal chest physiology, clean per-subject structure, documented labels, 15 subjects for
  LOSO; archive verified byte-for-byte. DriveDB lacks explicit stress ratings (labels would be protocol-derived).
- **Consequence if rejected:** A dataset change would invalidate the frozen window index, feature set, and
  protocol, and would consume the remaining deadline re-auditing a new dataset.
- **Recommended answer:** Approve WESAD as primary.

### 2. Approve the binary stress/non-stress mapping

- **Proposed choice:** stress = label 2; non-stress = label 1 (baseline) + label 3 (amusement); exclude 0, 4,
  5, 6, 7.
- **Rationale:** Yields a defensible binary task using the dataset's documented affective conditions.
- **Consequence if rejected:** Re-mapping changes the window counts and class balance and would require
  rebuilding the window index and re-freezing the protocol.
- **Recommended answer:** Approve, recorded explicitly as a researcher-defined aggregation (not author-endorsed).

### 3. Approve the researcher-defined baseline + amusement pooling

- **Proposed choice:** Pool baseline and amusement into a single non-stress class.
- **Rationale:** The README defines no binary grouping; pooling non-stress affective conditions is a common,
  defensible choice and preserves both classes for every subject.
- **Consequence if rejected:** Alternatives (e.g. baseline-only non-stress, or dropping amusement) reduce
  non-stress windows and change the imbalance; the index and protocol would be re-frozen.
- **Recommended answer:** Approve, with the researcher-defined status stated in the thesis and its limitation
  disclosed.

### 4. Approve 60-second non-overlapping windows

- **Proposed choice:** 60 s, 0% overlap, single-label purity.
- **Rationale:** 60 s gives enough beats for stable HRV; non-overlap removes overlapping-window leakage by
  construction; single-label purity avoids transition contamination.
- **Consequence if rejected:** A different length/overlap changes counts and reintroduces leakage risk;
  window-length tuning by accuracy is prohibited, so this must be fixed a priori.
- **Recommended answer:** Approve 60 s / 0% overlap.

### 5. Approve KNN plus Dummy and Logistic-Regression baselines

- **Proposed choice:** KNN primary; DummyClassifier(most_frequent) mandatory reference; Logistic Regression
  lightweight baseline. No deep learning.
- **Rationale:** A majority-class floor plus a simple linear model places the KNN result in honest context and
  keeps scope feasible under the deadline.
- **Consequence if rejected:** Adding heavier models risks scope creep and weaker reproducibility within the
  emergency window.
- **Recommended answer:** Approve this baseline set.

### 6. Approve the nested LOSO protocol

- **Proposed choice:** Outer 15-fold LOSO; inner grouped 3-fold CV; tune on macro-F1 (secondary balanced
  accuracy); deterministic tie-break; all preprocessing inside training folds.
- **Rationale:** Guarantees subject-independence and prevents preprocessing/selection leakage.
- **Consequence if rejected:** Non-nested or non-grouped evaluation would compromise subject-independence and
  the credibility of reported performance.
- **Recommended answer:** Approve the nested LOSO protocol.

### 7. Whether deployment is required (R12)

- **Proposed choice:** No deployment in the scientific core; an optional minimal demo only after the thesis is
  complete.
- **Rationale:** No explicit deployment requirement has been found; deployment would add scope under a severe
  deadline.
- **Consequence if rejected:** If deployment is required, scope and timeline must be re-planned immediately.
- **Recommended answer:** Confirm no deployment is required (or state the requirement now if it is).

### 8. Confirm the actual submission and defense dates (R01)

- **Proposed choice:** Provisional working dates — progress/proposal 2026-07-26, final thesis 2026-07-28,
  defense 2026-08-01.
- **Rationale:** Derived from the student's relative-date intake; not yet supervisor-confirmed.
- **Consequence if rejected/incorrect:** Milestone planning and the feasibility of remaining work depend on the
  true dates.
- **Recommended answer:** Confirm or correct the three dates.

### 9. Confirm any separate page-count requirement (R13)

- **Proposed choice:** Follow the AIUB template structure; no page-count rule is present in the supplied template.
- **Rationale:** The template content was read; it specifies structure (six chapters, abstract 300–500 words,
  keywords ≤ 10) but no page count.
- **Consequence if rejected:** A departmental page requirement, if it exists, would change the writing plan.
- **Recommended answer:** Confirm no separate page-count requirement (or state it).

### 10. Approve proceeding to implementation after feature-QC closure

- **Proposed choice:** Proceed to Phase 3 implementation **only after all three conditions hold**: (1) the
  feature-QC run produces its artifacts and the HRV-fallback decision; (2) the supervisor accepts the
  methodology; and (3) there is no major change to the dataset or the classification target.
- **Rationale:** The design is frozen; only the QC gate and certification remain before code.
- **Consequence if rejected:** Implementation is blocked and the deadline is at greater risk.
- **Recommended answer:** Approve proceeding **conditionally** on feature-QC closure, supervisor acceptance of
  the methodology, and no major change to dataset or target. Also confirm the carried-forward `find_peaks`
  height rule (0.35·mean) and the SOS filter change (R25).
