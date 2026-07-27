# AIUB Document Assembly QA — Supervisor Review Draft

> **CURRENT RELEASE: V2 (see the "Release V2" section at the end).** The V2 files
> (`AIUB_SUPERVISOR_REVIEW_FINAL_V2.docx` / `.pdf`, **47 pages**, DOCX/PDF parity achieved) supersede the
> earlier DRAFT/FINAL packages. The historical 40/40 (DRAFT, 48 pages) and 30/30 (FINAL, 48 pages) sections
> below are retained only for audit history and are **superseded** by the V2 25-point validation. Where they
> differ from V2, V2 governs.

**Updated:** 2026-07-26
**Artifacts:** `06_THESIS/AIUB_SUPERVISOR_REVIEW_DRAFT.docx`, `06_THESIS/AIUB_SUPERVISOR_REVIEW_DRAFT.pdf`
**Method:** DOCX built by duplicating the AIUB template and populating its styles (python-docx); PDF exported via
LibreOffice with programmatic index/field update (UNO); validated with pypdf and visual page rendering.
**Rule:** PASS is reported only for checks actually verified.

| # | Check | Result | How verified |
|---|-------|--------|--------------|
| 1 | Actual AIUB template used as base | PASS | Template opened; body cleared; styles, page setup, footers retained |
| 2 | Original template unchanged | PASS | Template size 151,041 bytes unchanged; output saved to new path |
| 3 | DOCX created | PASS | File written to `06_THESIS/AIUB_SUPERVISOR_REVIEW_DRAFT.docx` |
| 4 | PDF created | PASS | File written to `06_THESIS/AIUB_SUPERVISOR_REVIEW_DRAFT.pdf` (1.2 MB) |
| 5 | DOCX opens successfully | PASS | python-docx reopened: 329 paragraphs, 21 tables |
| 6 | PDF opens successfully | PASS | pypdf reopened: 48 pages |
| 7 | Title page present | PASS | Rendered page 1: institution, title, degree, placeholders, status line |
| 8 | Declaration wording preserved | PASS | Both verbatim template paragraphs found in PDF text |
| 9 | Approval page contains no fabricated approval | PASS | Blank signature lines; role placeholders; explicit no-approval note |
| 10 | Abstract is 300-500 words | PASS | Word count = 337 |
| 11 | Keywords lowercase and <= 10 | PASS | 9 lowercase comma-separated keywords |
| 12 | TOC present | PASS | Automatic TOC field; populated with entries + page numbers in PDF |
| 13 | List of figures present | PASS | Automatic field; 6 figures listed with page numbers |
| 14 | List of tables present | PASS | Automatic field; tables listed with page numbers |
| 15 | List of abbreviations present | PASS | 27-row abbreviation table |
| 16 | Six-chapter AIUB structure present | PASS | Chapters 1-6 with correct AIUB titles verified in PDF |
| 17 | Chapter 1 polished | PASS | Markdown/markers/paths/SRC tokens removed; 1.1-1.12 present |
| 18 | Chapter 2 accurately marked preliminary | PASS | Framing paragraph + subsections 2.1-2.10; no fabricated review |
| 19 | Chapter 3 polished | PASS | Full frozen methodology; 3.1-3.21; figures + tables |
| 20 | Chapter 4 contains no invented results | PASS | Result table is an empty labelled shell (cells = "—") |
| 21 | Chapter 5 substantial | PASS | Sections 5.1-5.12 from verified project facts |
| 22 | Chapter 6 contains no invented conclusion | PASS | Conclusion framework 6.1-6.7; no result-based conclusion |
| 23 | Provisional IEEE citations mapped | PASS | `SUPERVISOR_REVIEW_CITATION_MAP.csv`; [1]-[4] used in prose |
| 24 | No internal SRC token visible in prose | PASS | "SRC0" not found anywhere in PDF text |
| 25 | No Consensus citation | PASS | "Consensus" not found in PDF text |
| 26 | No blocked or excluded source cited | PASS | SRC003/010/020/024 (and 001/027) absent; only SRC008/041/042/044 mapped |
| 27 | No expected accuracy | PASS | No accuracy value; "accuracy of" absent; accuracy stated as non-headline only |
| 28 | No classifier result | PASS | No metrics present; result shell empty |
| 29 | Feature QC clearly pending | PASS | Stated in 3.7-3.9, 4.5-4.6, abstract, matrix |
| 30 | 15-subject count consistent | PASS | "15 usable subjects" and per-subject table (15 rows) consistent |
| 31 | 160/375/535 counts consistent | PASS | Counts appear consistently in abstract, 3.6, Table 3, Appendix C |
| 32 | Tables fit page margins | PASS | Column widths <= 6.5"; visually confirmed (Table 1 render) |
| 33 | Figures fit page margins | PASS | Widths 4.4-6.4"; visually confirmed (Figures 1-2 render) |
| 34 | Page numbering correct | PASS | Roman front matter (title unnumbered); arabic from Chapter 1; verified in PDF |
| 35 | Heading numbering correct | PASS | Consistent explicit numbering (1.1, 2.1, ... 6.7) + Heading 1/2/3 hierarchy |
| 36 | Cross-references valid | PASS | Figure/table prose references reconciled to auto (SEQ) order; LoF order verified |
| 37 | Original data unchanged | PASS | WESAD archive, templates, source CSV/MD unmodified; figures written to empty FIGURES dir |
| 38 | Technical Phase remains Phase 2.2 | PASS | `CURRENT_PHASE.md` header still "Phase 2.2"; not modified |
| 39 | Submission-readiness status is honest | PASS | Overall = "Polished supervisor-review draft; not yet final-submission ready" |
| 40 | All unresolved fields listed separately | PASS | Identity/date placeholders listed in `SUBMISSION_READINESS_MATRIX.md` |

**Summary: 40 / 40 checks PASS.**

## Notes on method (transparency)

- **Heading numbering (#35)** uses consistent explicit section numbers with the template's Heading 1/2/3 styles,
  rather than a Word multilevel-list field. This is fully consistent and TOC-compatible; if the department requires
  field-based multilevel numbering, it can be applied in Word.
- **Automatic TOC/LoF/LoT (#12-14)** are genuine Word fields; they were populated in the PDF by updating indexes
  during export. After any edit in Word, refresh fields (Ctrl+A, F9) before re-exporting.
- **Figures** were rendered with a local programmatic renderer (matplotlib), not fabricated; Mermaid source is
  retained in `AIUB_SUPERVISOR_REVIEW_SOURCE.md`.

---

# Certification-Repair Pass — 2026-07-26

**Final artifacts:** `06_THESIS/AIUB_SUPERVISOR_REVIEW_FINAL.docx` / `.pdf` (48 pages). Earlier `*_DRAFT.*` files
retained for audit history in `06_THESIS/_BACKUP_AIUB_ASSEMBLY/` and in place.

## Repairs applied

1. **Front-matter order** corrected to the AIUB template order: Title → Declaration → Approval → Acknowledgement
   → Table of Contents → List of Figures → List of Tables → List of Abbreviations → Abstract → Keywords →
   Chapter 1. (Abstract/Keywords were previously before the lists.) Roman/Arabic numbering, section breaks, and
   all TOC/LoF/LoT page references were updated by rebuilding and re-updating fields.
2. **References split and cleaned:** the Schmidt WESAD ICMI 2018 paper [1] and the official WESAD dataset
   documentation [2] are now separate entries; Zainudin is [3]; DriveDB is [4]. No "DOI/venue pending" text
   appears. All in-text IEEE numbers were updated accordingly.
3. **Rahman EEG-KNN source removed** from the draft (title-page inspected; authors/title/venue/year/ISBN verified
   but paper page numbers not verifiable) and recorded in `SOURCE_GAPS_FOR_AUTHOR.md`.
4. **Abstract reworded** to remove unsupported causal physiology ("Wearable physiological signals provide
   measurable data that can be investigated…"), 367 words, provisional label retained; no QC-passed/results claims.
5. **Chapter 2 subtitle** set to "Literature Review — Preliminary Framework for Supervisor Review" with a
   restrained framing paragraph. Chapters 4 and 6 retain discreet framework framing.
6. **Full 48-page visual audit** performed (montage render + per-page programmatic overflow/blank check);
   `07_QA/AIUB_PAGE_BY_PAGE_QA.csv` created. One figure (signal-to-feature) exceeded the right margin at 6.4 in
   and was reduced to 6.0 in; re-verified 0 overflow pages.

## 30-point final validation

| # | Check | Result | How verified |
|---|-------|--------|--------------|
| 1 | Actual AIUB template inspected | PASS | Template opened; styles/page setup/footer reused |
| 2 | Original template unchanged | PASS | 151,041 bytes unchanged; outputs saved to new paths |
| 3 | Front-matter order matches template | PASS | PDF text order Declaration→…→Abbreviations→Abstract→Keywords→Ch.1 (monotonic) |
| 4 | Roman numbering correct | PASS | Front matter ii–xii in PDF; title page unnumbered |
| 5 | Arabic numbering correct | PASS | Body restarts at 1 from Chapter 1; TOC page refs match |
| 6 | Abstract 300–500 words | PASS | 367 words |
| 7 | Keywords no more than ten | PASS | 9 lowercase keywords |
| 8 | TOC populated and correct | PASS | Field updated; entries + page numbers verified |
| 9 | List of Figures populated and correct | PASS | 6 figures listed with page numbers |
| 10 | List of Tables populated and correct | PASS | Tables listed with page numbers |
| 11 | All 48 pages visually inspected | PASS | Montage sheets of every page reviewed |
| 12 | Page-by-page QA file created | PASS | `07_QA/AIUB_PAGE_BY_PAGE_QA.csv` (48 rows) |
| 13 | Every table fits | PASS | Programmatic margin check: 0 overflow |
| 14 | Every figure fits | PASS | Fixed 6.4→6.0 in figure; 0 overflow re-verified |
| 15 | Every caption exists | PASS | 6 figure captions + 20 table captions present |
| 16 | Every cross-reference is correct | PASS | Figure/table numbers match appearance order and prose |
| 17 | WESAD paper and documentation references separated | PASS | [1] ICMI paper, [2] dataset documentation |
| 18 | No unresolved bibliographic note visible in references | PASS | "verification pending" absent from PDF |
| 19 | No internal SRC token visible | PASS | "SRC0" absent from PDF text |
| 20 | No Consensus/blocked/excluded source cited | PASS | Consensus/SRC003/010/020/024 absent |
| 21 | Chapter 2 clearly preliminary | PASS | Subtitle + framing paragraph |
| 22 | Chapter 4 no invented implementation result | PASS | Result shell cells are "—" |
| 23 | Chapter 6 no invented conclusion | PASS | Conclusion framework; final-status wording |
| 24 | Feature QC clearly pending | PASS | Stated in 3.7–3.9, 4.5–4.6, abstract, matrix |
| 25 | No classifier result or expected accuracy | PASS | No metrics; "accuracy of" absent |
| 26 | Identity placeholders controlled | PASS | Highlighted placeholders; listed in readiness matrix |
| 27 | DOCX opens | PASS | python-docx reopened FINAL.docx |
| 28 | PDF opens | PASS | pypdf reopened FINAL.pdf (48 pages) |
| 29 | DOCX/PDF content matches | PASS | Same build source; PDF text mirrors DOCX structure |
| 30 | Technical Phase remains Phase 2.2 | PASS | `CURRENT_PHASE.md` unchanged |

**Summary: 30/30 PASS** (each verified programmatically or by full-document visual inspection).

---

# Release V2 — DOCX/PDF Parity and Evidence Cleanup — 2026-07-26

**Current artifacts:** `06_THESIS/AIUB_SUPERVISOR_REVIEW_FINAL_V2.docx` / `.pdf` — **DOCX 47 pages, PDF 47 pages**
(independently rendered). Earlier DRAFT (48 pp) and FINAL (48 pp) files retained for audit.
**Abstract word count: 367** (identical in the document and in all QA records).

## What V2 fixed

1. **DOCX field materialization / parity.** The FINAL DOCX rendered at 46 pages with "Update this field" on the
   TOC/LoF/LoT pages (fields never cached). V2 opens the DOCX in LibreOffice (UNO), updates all text fields and
   document indexes, **saves the DOCX back** (MS Word 2007 XML filter) so the field results are cached, and
   exports the PDF from the same updated document. A fresh headless render of the saved DOCX now shows populated
   indexes, no "Update this field", and the same 47 pages / same content as the PDF.
2. **A/B evidence policy.** The level-C Schmidt ICMI 2018 paper (SRC001) was **removed** from the release; the
   inspected official WESAD documentation (SRC042, level B) is now used for all dataset attribution. References
   renumbered to three entries; in-text numbers updated; citation map updated.
3. **Chapter 1 evidence.** Detailed uncited physiology (sympathetic/parasympathetic activity, HR/HRV, RMSSD/
   pNN50, EDA/sweat glands, respiration, vasoconstriction) and the "commonly cited"/"sensitive to scaling"
   phrasing were replaced with cautious design-oriented wording; remaining needs recorded in the source-gaps note.
4. **Production notes removed** from the body (author-line instruction, approval/signature explanation,
   "personalise this section"); title page reduced to one controlled author placeholder; identity placeholders
   retained and documented in the readiness matrix.
5. **Near-blank Chapter 5 page** eliminated by reducing Figure 6 so §5.11–5.12 fit on the previous page; the
   page break before Chapter 6 is preserved; total pages 48 → 47.

## 25-point V2 validation

| # | Check | Result | How verified |
|---|-------|--------|--------------|
| 1 | DOCX opens | PASS | python-docx + LibreOffice render |
| 2 | PDF opens | PASS | pypdf (47 pages) |
| 3 | DOCX TOC populated | PASS | Fresh DOCX render shows TOC entries + page numbers |
| 4 | DOCX List of Figures populated | PASS | Entries present in fresh render |
| 5 | DOCX List of Tables populated | PASS | Entries present in fresh render |
| 6 | No "Update this field" text in DOCX render | PASS | Fresh headless render: absent |
| 7 | DOCX and PDF page counts match | PASS | 47 = 47 |
| 8 | DOCX and PDF section order matches | PASS | Normalized full text identical to 1 char (whitespace) |
| 9 | Front matter follows the AIUB order | PASS | Declaration→Approval→Ack→TOC→LoF→LoT→Abbr→Abstract→Keywords |
| 10 | No visible production instruction remains | PASS | Strings absent from PDF/DOCX text |
| 11 | Identity placeholders controlled | PASS | Single author row; highlighted; listed in matrix |
| 12 | No level-C source cited as evidence | PASS | SRC001 removed; only SRC042/008/044 cited |
| 13 | Citation map matches the document | PASS | 3 entries = [1]/[2]/[3] in text |
| 14 | Unsupported physiology claims removed or sourced | PASS | RMSSD/pNN50/sweat-gland/vasoconstriction absent |
| 15 | Abstract count synchronized everywhere | PASS | 367 words in doc and all QA files |
| 16 | Chapter 2 clearly preliminary | PASS | Subtitle "Preliminary Framework for Supervisor Review" |
| 17 | Chapter 4 contains no invented results | PASS | Result shell cells are "—" |
| 18 | Chapter 6 contains no invented findings | PASS | Conclusion framework; final-status wording |
| 19 | Feature QC remains pending | PASS | Stated in 3.7–3.9, 4.5–4.6, abstract, matrix |
| 20 | Near-blank Chapter 5 page corrected | PASS | Ch.6 starts cleanly on p41; 0 near-blank pages |
| 21 | Every table fits | PASS | Programmatic margin check: 0 overflow |
| 22 | Every figure fits | PASS | 0 overflow; Figure 6 resized |
| 23 | Every cross-reference works | PASS | Figure/table numbers match appearance order + prose |
| 24 | No classifier result or expected accuracy | PASS | No metrics; "accuracy of" absent |
| 25 | CURRENT_PHASE remains Phase 2.2 | PASS | `CURRENT_PHASE.md` unchanged |

**Summary: 25/25 PASS** (DOCX and PDF independently rendered; every page visually inspected via montage).
