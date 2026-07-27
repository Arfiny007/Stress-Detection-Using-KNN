# Submission-Readiness Matrix — Stress Detection using K-Nearest Neighbors

**Updated:** 2026-07-26 (Release V2)
**Document assessed:** `06_THESIS/AIUB_SUPERVISOR_REVIEW_FINAL_V2.docx` / `.pdf` (**47 pages; DOCX/PDF parity
verified by independent render**). Earlier `AIUB_SUPERVISOR_REVIEW_DRAFT.*` and `..._FINAL.*` (48 pp) retained
for audit history.
**Overall status: Polished supervisor-review draft; not yet final-submission ready.**

*Release V2 note: the DOCX now has materialized index fields (populated TOC/List of Figures/List of Tables with
no "Update this field"; same 47 pages and content as the PDF). Under the A/B evidence policy the level-C Schmidt
ICMI 2018 paper (SRC001) was removed and the inspected official WESAD documentation is used for dataset
attribution (references now three entries). Chapter 1 physiology claims were replaced with cautious wording;
visible production notes were removed; the title page carries one controlled author placeholder (author count
unknown — see below); the near-blank Chapter 5 page was corrected. Abstract = 367 words. Every page was visually
inspected (`AIUB_PAGE_BY_PAGE_QA.csv`, 47 rows).*

The thesis is **not** labelled ready to submit: feature quality control, model implementation, results, literature
verification, and supervisor decisions remain incomplete. Statuses used: READY · READY FOR SUPERVISOR REVIEW ·
PENDING TECHNICAL EXECUTION · PENDING SOURCE VERIFICATION · PENDING RESULTS · PENDING IDENTITY FIELD ·
PENDING SUPERVISOR DECISION · NOT APPLICABLE.

| Component | Status | Evidence | Remaining action | Blocks submission | Owner |
|-----------|--------|----------|------------------|-------------------|-------|
| Title page | READY FOR SUPERVISOR REVIEW | Present; AIUB title-page layout; discreet status line | Fill student/supervisor/semester/date placeholders | No | Student |
| Student identity | PENDING IDENTITY FIELD | `[STUDENT NAME]`, `[STUDENT ID]` highlighted placeholders | Insert verified name(s) and ID(s) | Yes | Student |
| Supervisor identity | PENDING IDENTITY FIELD | `[SUPERVISOR NAME]`, `[SUPERVISOR DESIGNATION / DEPARTMENT]` placeholders | Insert verified supervisor details | Yes | Student |
| Declaration | READY | Template wording reproduced verbatim; signature lines blank | Sign at submission | No | Student |
| Approval page | READY FOR SUPERVISOR REVIEW | Signature lines present; no fabricated approval/date | Examiners sign after defense | Yes | Supervisor/Board |
| Acknowledgement | READY FOR SUPERVISOR REVIEW | Restrained draft; no invented names | Personalise before final | No | Student |
| Abstract | READY FOR SUPERVISOR REVIEW | Provisional; 367 words; no results; labelled | Add results paragraph after experiment | No | Student |
| Keywords | READY | 9 lowercase, comma-separated keywords (<=10) | None | No | Student |
| Table of Contents | READY | Automatic TOC field; populated in PDF with page numbers | Re-update field after edits | No | Student |
| List of Figures | READY | Automatic field; 6 figures listed with page numbers | Re-update after edits | No | Student |
| List of Tables | READY | Automatic field; tables listed with page numbers | Re-update after edits | No | Student |
| Abbreviations | READY | 27-entry table present | Extend if new terms added | No | Student |
| Chapter 1 (Introduction) | READY FOR SUPERVISOR REVIEW | Polished; markers removed; general framing where unsupported | Attach background sources (see source gaps) | No | Student |
| Chapter 2 (Literature Review) | PENDING SOURCE VERIFICATION | Preliminary framework (2.1-2.10); only inspected claims cited | Inspect sources; write full critical review | Yes | Student |
| Chapter 3 (Proposed Model) | READY FOR SUPERVISOR REVIEW | Full frozen methodology; figures + tables; QC pending stated | None for review | No | Student |
| Chapter 4 (Implementation & Testing) | PENDING TECHNICAL EXECUTION | Framework 4.1-4.13; empty labelled result shell only | Implement pipeline; run experiment | Yes | Student |
| Chapter 5 (Standards, Constraints, Milestones) | READY FOR SUPERVISOR REVIEW | Substantial; standards, constraints, risks, milestones, roadmap | None for review | No | Student |
| Chapter 6 (Conclusion) | PENDING RESULTS | Conclusion framework 6.1-6.7; no result-based conclusion | Write final conclusion after results | Yes | Student |
| References | PENDING SOURCE VERIFICATION | Provisional IEEE list of 3 inspected level-A/B sources (WESAD docs, Zainudin, DriveDB); SRC001 ICMI paper removed under A/B policy; Rahman pending page range | Inspect ACM full text if the paper is to be cited; verify + expand; freeze numbering | Yes | Student |
| Appendices (A-H) | READY FOR SUPERVISOR REVIEW | 8 appendices with verified tables | None for review | No | Student |
| Dataset audit | READY | Archive SHA-256 verified; 15 subjects; integrity pass | None | No | Done |
| Feature QC | PENDING TECHNICAL EXECUTION | Extractor frozen; run BLOCKED offline (R24) | Run in cloud notebook; produce artifacts | Yes | Student |
| Model implementation | PENDING TECHNICAL EXECUTION | Pipeline specified/frozen; not coded | Implement after certification | Yes | Student |
| Leakage tests | PENDING TECHNICAL EXECUTION | L01-L03,L06,L07,L09 executed PASS; L04,L05,L08 pending | Run pipeline tests on real matrix | Yes | Student |
| Results | PENDING RESULTS | No classifier trained; no metrics exist | Execute certified experiment | Yes | Student |
| Final discussion | PENDING RESULTS | Deferred to Chapter 4/6 | Write after results | Yes | Student |
| Formatting | READY | AIUB template styles; A4; 1" margins; TNR; justified; page breaks | None | No | Done |
| Citation verification | PENDING SOURCE VERIFICATION | 4 provisional IEEE entries; numbering not frozen | Verify + freeze IEEE numbers | Yes | Student |
| Page numbering | READY | Roman front matter; arabic from Chapter 1; verified in PDF | Re-update fields after edits | No | Done |
| Figure rendering | READY | 6 figures rendered (matplotlib) and embedded; fit margins | None | No | Done |
| Supervisor decisions | PENDING SUPERVISOR DECISION | 10 decision requests in Appendix G; none approved | Supervisor to confirm/revise | Yes | Supervisor |
| Submission dates | PENDING SUPERVISOR DECISION | Provisional dates only (R01); unconfirmed | Confirm/correct dates | Yes | Supervisor |

## Unresolved identity fields (must be filled before final submission)

- **Number of authors — unknown.** The title page and declaration carry a single controlled author placeholder
  row; add rows to match the actual submission. No author count is asserted or invented.
- `[STUDENT NAME]` — not available in project files.
- `[STUDENT ID]` — not available.
- `[SUPERVISOR NAME]` and `[SUPERVISOR DESIGNATION / DEPARTMENT]` — not available.
- `[SEMESTER]` — template shows conflicting values; confirm the correct semester.
- `[SUBMISSION DATE]` and `[DATE OF DEFENSE]` — depend on the confirmed timeline (R01).

## Figure-rendering note

All six figures rendered successfully via a local programmatic renderer (matplotlib) and are embedded in the DOCX
and PDF within page margins; no bordered placeholders were needed. The valid Mermaid source for each figure is
retained in `06_THESIS/AIUB_SUPERVISOR_REVIEW_SOURCE.md`.

## Honest overall assessment

**Polished supervisor-review draft; not yet final-submission ready.** The design-and-evidence foundation and the
writing of Chapters 1, 3, and 5 are ready for review; Chapters 2, 4, and 6, the references, the results, and the
identity/date fields remain pending, and several items require supervisor decisions.
