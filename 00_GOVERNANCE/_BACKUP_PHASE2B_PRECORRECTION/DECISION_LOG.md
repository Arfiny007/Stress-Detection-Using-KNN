# Decision Log

This log records decisions justified across Phases 0–2. **Dataset selection (Phase 1):** WESAD = primary (now CONDITIONAL PASS pending archive verification), DriveDB = fallback (CONDITIONAL FALLBACK), pending supervisor certification. The historical Phase 0 note that "the final dataset is not recorded as selected" applied only to Phase 0 and is superseded by the Phase 1 selection decisions below.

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

## Phase 1 — Task 0 Certification Corrections — 2026-07-25

| Date | Decision | Rationale | Made By |
|------|----------|-----------|---------|
| 2026-07-25 | Clarify that all Phase 0 source-type corrections (MC02 SRC001, MC03 SRC005, MC04 SRC026) are **provisional corrections based on venue strings in the Consensus/References exports**, NOT independently verified publisher metadata. No override is marked "Verified from official publisher". | Constitution evidence rules; venue-string inference must not be presented as publisher-verified fact. | Claude (agent) |
| 2026-07-25 | Reclassify **SRC003** from active anchor to "Candidate anchor — blocked pending verification" while MC05 (preprint 10.1101/... vs final Comput. Biol. Med. DOI) is unresolved. Active provisional anchor count = **10**. | SRC003 must not count as an active anchor or be cited until the preprint/final DOI conflict is resolved. | Claude (agent) |
| 2026-07-25 | Replace CLM007 with an explicit **validation-reporting limitation** claim (SRC008 reports a 70:30 split yet shows a cross-validation figure; description internally inconsistent; subject-independence not established). safe_for_thesis_use = "No until represented explicitly as a limitation". | Prevents presenting an internally inconsistent validation description as evidence of sound validation. | Claude (agent) |
| 2026-07-25 | Set `verification_required_before_citation = "Yes — verify against publisher abstract or full text before thesis citation"` for CLM001, CLM015, CLM017, CLM024 (all abstract-only review claims). | Abstract-only review claims must be verified before citation. | Claude (agent) |
| 2026-07-25 | Replace charter page-length statement with: "No page-count rule appears in the supplied AIUB template. Any separate departmental or supervisor-imposed page requirement remains unverified." | Removes obsolete provisional wording; states verified template fact plus the residual unverified departmental possibility. | Claude (agent) |
| 2026-07-25 | Proceed into **Phase 1** on the basis that the project owner supplied the Phase 0 certification corrections and explicitly authorized Phase 1 execution ("Phase 0 conditionally certified with minor corrections"). | The certification gate is satisfied by the owner's explicit Phase 1 authorization carrying the required corrections. | Claude (agent) |

## Phase 1 — Dataset Selection & Scope Lock — 2026-07-25

| Date | Decision | Rationale | Made By |
|------|----------|-----------|---------|
| 2026-07-25 | Define 10 dataset hard gates; a candidate failing any gate cannot be selected regardless of weighted score. | Enforces access/label/leakage/feasibility discipline before selection. | Claude (agent) |
| 2026-07-25 | Investigate exactly three candidates: WESAD (A), SWELL-KW (B), DriveDB (C). Reject Kaggle/processed derivatives lacking subject IDs or clean provenance. | Constitution Task 2 + time-box; provenance rules. | Claude (agent) |
| 2026-07-25 | Access-test the top two (WESAD route + DriveDB files) non-destructively; do not bulk-download. | Manifest/header partial test establishes feasibility without wasting the deadline. | Claude (agent) |
| 2026-07-25 | **Select WESAD as PRIMARY dataset** (all 10 hard gates PASS; weighted 93/100). | Richest multimodal physiology, clean binary stress labels, 15 subjects, LOSO-ready, strong documentation; access verified 2026-07-25. | Claude (agent) |
| 2026-07-25 | **Select DriveDB as FALLBACK dataset** (all 10 gates PASS with label-derivation caveat; 80/100). | Fully open, ODC-By license, 108.7 MB, subject IDs + signals verified from actual files. | Claude (agent) |
| 2026-07-25 | **Do NOT select SWELL-KW** (74/100; CONDITIONAL hard-gate: DANS access friction + license unverified; thin physiology). | Weaker fit for a physiological/wearable KNN stress thesis; kept only as a distant second fallback pending DANS license/access verification. | Claude (agent) |
| 2026-07-25 | Freeze binary target: WESAD stress = stress condition; non-stress = baseline + amusement; exclude meditation/transient. DriveDB (fallback) stress = city vs non-stress = rest, protocol-derived. | Defensible, literature-consistent binary mapping; label integers to confirm on unzip. | Claude (agent) |
| 2026-07-25 | Require subject-independent LOSO grouped by subject/driver; no window may cross train/test. | Leakage-safety and subject-independence are first-order requirements. | Claude (agent) |
| 2026-07-25 | **No deployment in the scientific core**; optional minimal demo only after thesis complete. | Default under emergency deadline; no explicit deployment requirement found (R12 open). | Claude (agent) |
| 2026-07-25 | Register the three official dataset-documentation artifacts as SRC042 (WESAD), SRC043 (SWELL), SRC044 (DriveDB) at evidence level B (official documentation inspected). | Preserves authoritative dataset provenance distinct from the Consensus abstracts. | Claude (agent) |

## Phase 2 — Gate A Certification Corrections & Gate B1 Block — 2026-07-25

| Date | Decision | Rationale | Made By |
|------|----------|-----------|---------|
| 2026-07-25 | Downgrade WESAD hard-gate to **CONDITIONAL PASS** and its subject-ID status to **provisionally verified** until the real archive is inspected; add 8 auditable component-score columns (access/leakage/label/processing/documentation/knn-relevance/colab + total) to DATASET_CANDIDATE_MATRIX.csv. Component sums preserve the existing totals (WESAD 93, DriveDB 80, SWELL 74). | Phase 1 certification correction; subject IDs and label integers were never inspected from actual files, so full "verified" status was overstated. | Claude (agent) |
| 2026-07-25 | Downgrade DriveDB hard-gate to **CONDITIONAL FALLBACK**; record explicitly that stress ratings are unavailable and labels are protocol-derived; stop claiming all 10 gates passed. | Gates 3–4 (label documentation/mapping) are only conditionally met; the prior "PASS (10 gates)" overstated it. | Claude (agent) |
| 2026-07-25 | Mark the WESAD baseline+amusement→non-stress pooling as **provisional/unverified** in SCOPE_SPECIFICATION until confirmed from the original paper or archive README; if unconfirmed it must be recorded as a researcher-defined mapping, not author-endorsed. Replace RQ1 with the subject-independent performance-characterisation wording. | Binary-policy pooling must be source-supported before it is frozen; RQ1 reframed to a measurable characterisation question. | Claude (agent) |
| 2026-07-25 | Soften the PROPOSAL_BLUEPRINT problem-statement sentence to "Some reported stress-classification studies do not clearly establish participant-independent evaluation or provide sufficient information to rule out leakage." | Avoids an overbroad universal claim about the literature. | Claude (agent) |
| 2026-07-25 | **Gate B1 BLOCKED — do not substitute an unofficial WESAD copy and do not fabricate archive contents.** The sandbox network allowlist refuses all official hosts (`403 blocked-by-allowlist`); no archive exists locally. Halt Phase 2 at Gate B1; do not attempt B2–B5 or draft Gate C methodology as settled. | Constitution: return BLOCKED if the official archive cannot be obtained; never substitute; never invent dataset facts. | Claude (agent) |
| 2026-07-25 | Do **not** draft the data-independent design specs (B6–B9) as settled this session; offer them only as clearly-marked contingent drafts. | Constitution: "do not draft the proposal methodology as settled" when archive access cannot be verified; avoids anchoring methodology to an unverified dataset. | Claude (agent) |
| 2026-07-25 | Back up all files modified this phase to `_BACKUP_PHASE2_PRECORRECTION/` before edits. | Constitution requires backup before structural change. | Claude (agent) |
| 2026-07-25 | Per user choice ("specs now, then data"), draft the data-independent gates **B6–B9 as CONTINGENT drafts** (PREPROCESSING_SPECIFICATION, EXPERIMENT_PROTOCOL, METRICS_AND_STATISTICS_PLAN, LEAKAGE_THREAT_MODEL), each headed NOT CERTIFIED/NOT FROZEN with data-dependent values as `[TBD]`. B2–B5 and Gate C remain withheld. | User requested parallel progress under the deadline; these design specs fabricate no data and do not lift the Gate B1 block. | Claude (agent) + user |
