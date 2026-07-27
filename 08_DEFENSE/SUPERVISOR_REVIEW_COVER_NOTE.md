# Supervisor Review Cover Note

**Thesis title:** Stress Detection using K-Nearest Neighbors
**Prepared:** 2026-07-26
**Status:** Supervisor Review Draft — Methodology and writing-progress version. Feature-quality control,
implementation, results, and final reference verification remain pending.

## What this document is

A polished, AIUB-formatted supervisor-review draft of the thesis (`AIUB_SUPERVISOR_REVIEW_FINAL_V2.docx` /
`.pdf`, **47 pages**; earlier `..._DRAFT.*` and `..._FINAL.*` files retained for audit history). The Word file
and the PDF match (same page count and content; the Word indexes are populated and need no manual field update).
It is built from the actual AIUB template and presents the complete six-chapter structure, front matter (in the
template's order), figures, tables, a provisional three-source reference list, and appendices so you can assess
the work as a near-submission document. It is **not** a final submission.

## What has been completed

The design-and-evidence foundation is frozen: the WESAD archive is verified byte-for-byte (15 subjects); the
binary-label policy, the 60-second contiguous-run window index (160 stress / 375 non-stress / 535 total), the
pre-registered eleven-feature configuration, the leakage-safe preprocessing, the nested LOSO protocol, the metrics
plan, and the twelve-threat leakage model are all specified and frozen. Chapters 1 (Introduction), 3 (Proposed
Model), and 5 (Standards, Constraints and Milestones) are written to review quality, and the data-independent
leakage checks have executed and passed.

## What remains pending

The feature-quality-control run (blocked offline; scheduled for a cloud notebook), the model implementation, the
nested-LOSO execution, all results, the full Chapter 2 literature review with a verified reference set, and the
result-based conclusion. Student and supervisor identity fields and the submission/defense dates are
placeholders pending confirmation.

## No results have been invented

No classifier has been trained; no accuracy, metric, statistical result, or completed test is reported anywhere.
Result tables appear only as empty, clearly labelled shells. No fabricated citations, signatures, or approvals
appear.

## What you are asked to assess

Whether the methodology (dataset, binary target, windowing, features + QC gate, KNN and baselines, nested LOSO,
metrics, leakage controls) is sound and whether the document may proceed toward implementation and, ultimately,
submission — conditional on the pending work.

## Requested decisions

Ten decisions are listed in Appendix G and in `SUPERVISOR_DECISION_REQUESTS.md` (dataset, binary mapping,
pooling, windowing, baseline set, nested LOSO, deployment, submission dates, page-count requirement, and
conditional approval to implement after feature-QC closure). None has been approved; the response column is for
you to complete.

## Suggested review order

1. Executive status / submission-readiness matrix (`SUBMISSION_READINESS_MATRIX.md`)
2. Abstract
3. Chapter 1 (Introduction)
4. Chapter 3 (Proposed Model)
5. Chapter 5 (Standards, Constraints and Milestones)
6. Dataset and validation tables (Tables 1-8; Appendices A-F)
7. Supervisor decision requests (Appendix G)
8. Submission-readiness matrix (detail)

**Honest overall status:** Polished supervisor-review draft; not yet final-submission ready.
