# Decision Log

Only decisions actually justified during Phase 0 are recorded. The final dataset is **NOT** recorded as selected.

| Date | Decision | Rationale | Made By |
|------|----------|-----------|---------|
| 2026-07-25 | Adopt persistent 8-directory project structure (00–08) and 5 governance files. | Existing folders were empty scaffolds; a working foundation was required. | Claude (agent) |
| 2026-07-25 | Assign stable source IDs SRC001–SRC041; SRC001–040 map to the Consensus CSV rows in order, SRC041 = the student-supplied EEG-KNN PDF. | One canonical ID per unique source; keeps IDs independent of eventual IEEE numbering. | Claude (agent) |
| 2026-07-25 | Treat Consensus exports as discovery/screening only (evidence level C); mark only full-text-inspected sources as level A. | Constitution source-authority rules; prevents citing un-inspected papers. | Claude (agent) |
| 2026-07-25 | Correct source types: WESAD (SRC001) and Garg (SRC005) are conference papers, not "Book"; Sinhal (SRC026) is an arXiv preprint, not a journal article. | Verifiable venue metadata contradicts the References-export labels. | Claude (agent) |
| 2026-07-25 | Record SRC023 as a single unique source despite appearing twice in the paper-overview export. | Byte-identical duplicate = export artifact, not two works. | Claude (agent) |
| 2026-07-25 | Classify SRC010 (arXiv-only subject-independent model) as "Pending verification — do not cite". | Formal venue unconfirmed; abstract-only. | Claude (agent) |
| 2026-07-25 | Exclude SRC020 and SRC024 (emotion recognition) from citable set; mark cognitive-task/multiclass papers as context-only. | Off-scope for provisional binary wearable-stress KNN thesis. | Claude (agent) |
| 2026-07-25 | Recommend 11 anchor sources (target 8–12). | Covers dataset, reviews, direct-KNN, KNN theory, subject-independent, comparison, recent work. | Claude (agent) |
| 2026-07-25 | Keep binary classification and WESAD as **provisional** in the charter, not confirmed. | No supervisor confirmation yet; avoids converting preferences into requirements. | Claude (agent) |

## Phase 0 Corrective Audit — 2026-07-25 (additional decisions)

| Date | Decision | Rationale | Made By |
|------|----------|-----------|---------|
| 2026-07-25 | Content-read both templates and record AIUB six-chapter structure, abstract 300–500 words, keywords ≤10, References+Appendix; classify IEEE .doc as citation-style-only (not thesis layout). | Prior inventory logged templates as "not opened"; governing structure must be verified, not assumed. | Claude (agent) |
| 2026-07-25 | Reconcile counts: 41 canonical unique registry sources, 0 duplicate registry rows, 1 duplicate confined to the paper-overview export (SRC023). Add `canonical_source_id`/`duplicate_of` columns. | Resolves the "41 unique vs 1 duplicate" contradiction by separating registry rows from export artifacts. | Claude (agent) |
| 2026-07-25 | Normalize discrepancies to stable IDs MC01–MC06 (1 duplicate + 5 metadata conflicts; MC05, MC06 unresolved). Correct RISK R07 from "3 conflicts" to 5 metadata + 1 duplicate; make R19 an explicit subset of R07. | Prior conflict count was ambiguous/undercounted and double-counted across files. | Claude (agent) |
| 2026-07-25 | Add registry columns `full_text_available_locally`, `full_text_actually_inspected`, `metadata_claims_attachment`; keep level A only for SRC008 and SRC041. | A Consensus "Attachment: PDF" flag is not proof of a local/inspected file; 9 such sources remain level C. | Claude (agent) |
| 2026-07-25 | Repair malformed EVIDENCE_MATRIX.csv rows (unescaped commas) and add `evidence_origin`, `content_access_level`, `verification_required_before_citation`. | Prior CSV had column-shifted rows corrupting several claims; matrix must be machine-parseable and separate source-stated facts from interpretation. | Claude (agent) |
| 2026-07-25 | Reclassify SRC010 from "Excluded" to "Pending verification (not scope-excluded)"; EXCLUDED_SOURCES now lists only scope exclusions (SRC020, SRC024). | Registry said "pending" while the excluded file said "excluded"; SRC010 is a stress paper pending venue confirmation, not off-scope. | Claude (agent) |
| 2026-07-25 | Record provisional deadline dates (proposal 2026-07-26, final 2026-07-28, defense 2026-08-01), each labelled provisional pending supervisor confirmation. | Provides working schedule without converting an inferred date into a fixed requirement. | Claude (agent) |
| 2026-07-25 | Back up pre-correction evidence files to `02_EVIDENCE/_BACKUP_PHASE0_PRECORRECTION/` before structural edits. | Constitution requires backup before destructive structural change; originals preserved. | Claude (agent) |
