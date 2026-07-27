# Source Audit — Phase 0 (Corrective)

**Updated:** 2026-07-25 (Phase 0 Corrective Source & Governance Audit)
**Auditor:** Claude (execution agent), pending external supervisor certification.
**Scope:** Consensus search CSV, paper-overview export, reference-metadata export, two supplied full-text PDFs, and the two templates. Consensus is treated as a **discovery/screening tool only, not a citable authority**. This file supersedes the pre-correction version (backed up in `_BACKUP_PHASE0_PRECORRECTION/`).

## 1. Count reconciliation (resolves "41 unique vs 1 duplicate")

| Metric | Count | Basis |
|--------|-------|-------|
| Consensus CSV data rows | 40 | `Consensus_Search_Stress_KNN_Wearable.csv`, 40 distinct titles, 40 distinct DOIs → SRC001–SRC040 |
| Student-supplied full-text paper not in any Consensus export | 1 | SRC041 (Tatiur Rahman 2015 EEG-KNN) |
| **Canonical unique academic sources (registry rows)** | **41** | SRC001–SRC041, each `canonical_source_id` = itself, no `duplicate_of` populated |
| Duplicate **registry** rows | 0 | Every SRC ID is unique; no row duplicates another |
| Duplicate records found **only in a secondary export** | 1 | SRC023 appears twice (items 6 & 7, byte-identical) in `Paper_overview_Thesis_Consensus.txt`; once in the CSV |
| Locally available full-text files | 2 | SRC008 (Zainudin), SRC041 (Tatiur Rahman) |
| Full texts actually inspected | 2 | SRC008, SRC041 |
| Metadata/abstract-only records | 39 | all other registry rows (evidence level C) |
| Sources with Consensus "Attachment: PDF" claim but **not** locally held/inspected | 9 | SRC002, SRC003, SRC004, SRC013, SRC021, SRC025, SRC026, SRC027, SRC032 |
| Excluded (scope) sources | 2 | SRC020, SRC024 (emotion, not stress) |
| Pending-verification sources | 25 | includes SRC010 (arXiv-only) — pending, **not** scope-excluded |
| Anchor sources | 11 | SRC001, 003, 005, 008, 009, 015, 021, 023, 027, 032, 041 |

**Resolution:** the "41 unique sources" and the "1 duplicate" refer to **different objects** and are both correct once separated: there are 41 canonical unique sources in the registry (zero duplicate registry rows), while the single duplicate is an **export artifact inside the paper-overview file only** (SRC023 listed twice). The pre-correction wording conflated these; new registry columns `canonical_source_id` and `duplicate_of` make the distinction explicit.

## 2. Metadata-conflict ledger (stable IDs)

Six discrepancies are tracked with stable IDs. MC01 is a duplicate; MC02–MC06 are metadata conflicts (MC02–MC04 resolved with provisional corrections, MC05–MC06 unresolved).

| conflict_id | source_id | category | field | issue | status |
|-------------|-----------|----------|-------|-------|--------|
| MC01 | SRC023 | Duplicate | record | Byte-identical duplicate listing (paper-overview items 6 & 7); single canonical row SRC023 | Resolved (de-duplicated; export artifact) |
| MC02 | SRC001 | Metadata (type) | source_type | References export labels "Book"; is ACM ICMI 2018 conference paper | Provisional correction |
| MC03 | SRC005 | Metadata (type) | source_type | References export labels "Book"; is ACM IUI 2021 companion conference paper | Provisional correction |
| MC04 | SRC026 | Metadata (type) | source_type | References export labels "Journal Article"; venue is arXiv → preprint, not peer-reviewed | Provisional correction |
| MC05 | SRC003 | Metadata (DOI/venue) | doi | DOI 10.1101/2024.04.27.24305829 is a medRxiv **preprint** prefix, yet venue given as Computers in Biology and Medicine vol.179 | **Unresolved** |
| MC06 | SRC010 | Metadata (venue) | venue | arXiv identifier only (2203.09663); no formal journal/conference venue confirmed | **Unresolved** |

**Conflict-count reconciliation across files:** 1 duplicate (MC01) + 5 metadata conflicts (MC02–MC06), of which **2 remain unresolved (MC05, MC06)**. RISK_REGISTER R07 is the umbrella metadata-conflict risk (references MC02–MC06); R19 tracks **only the unresolved subset (MC05, MC06)** and is explicitly a subset of R07, not additional. The registry flags exactly these five sources in `metadata_status` (SRC001, 003, 005, 010, 026). The pre-correction "3 conflicts logged" figure was an undercount and is corrected to **5 metadata conflicts + 1 duplicate**.

## 3. Manual Metadata Override Ledger

Every manually changed or proposed value, with provenance. No proposed correction is labelled "Verified" without an authoritative source; where only the Consensus/References export supports a value, status is "Provisional correction" and full-text/publisher verification remains pending.

| conflict_id | source_id | metadata_field | original_value | corrected_or_proposed_value | verification_source | verification_status | rationale | date_checked |
|-------------|-----------|----------------|----------------|-----------------------------|---------------------|---------------------|-----------|--------------|
| MC01 | SRC023 | duplicate_status | (listed twice in overview) | Single canonical record SRC023 | Byte comparison of overview items 6 & 7 (identical) + single CSV row | Verified from full text (of the export) | Duplication is an export artifact, not two works | 2026-07-25 |
| MC02 | SRC001 | source_type | Book | Conference paper (ACM ICMI 2018) | Consensus/References venue string ("Proceedings of the 20th ACM ICMI") | Provisional correction | Venue string is a proceedings; "Book" is a mislabel; ACM DL confirmation still pending | 2026-07-25 |
| MC02 | SRC001 | doi | (as exported) | 10.1145/3242969.3242985 | References export | Provisional correction | DOI consistent with ACM ICMI; confirm article no./pages from ACM DL | 2026-07-25 |
| MC03 | SRC005 | source_type | Book | Conference paper (ACM IUI 2021 companion) | Consensus/References venue string | Provisional correction | Venue is IUI companion proceedings; ACM DL confirmation pending | 2026-07-25 |
| MC04 | SRC026 | source_type | Journal Article | Preprint (arXiv 2507.07589) | Venue field = ArXiv | Provisional correction | arXiv is a preprint server, not peer-reviewed; treat as non-peer-reviewed | 2026-07-25 |
| MC05 | SRC003 | doi/publication_status | 10.1101/2024.04.27.24305829 (presented as final) | Preprint DOI; final Comput. Biol. Med. DOI to be located | medRxiv prefix 10.1101 identifies preprint | Unresolved | Preprint DOI attached to what is presented as a journal article; must locate final Elsevier DOI before citing | 2026-07-25 |
| MC06 | SRC010 | venue/publication_status | arXiv 2203.09663 only | Formal conference/journal venue to be confirmed | arXiv identifier | Unresolved | No formal venue; classified "Pending verification — do NOT cite" | 2026-07-25 |

Permitted verification statuses used: Verified from official publisher / Verified from formal proceedings / Verified from full text / Supported only by Consensus / Provisional correction / Unresolved. **No override is marked "Verified from official publisher" this phase** — no independent publisher check was performed; all type corrections are "Provisional correction" pending ACM DL / publisher confirmation.

## 4. Full-text vs abstract-only access

| Evidence level | Meaning | Sources | Count |
|---|---|---|---|
| A — full text inspected | full_text_available_locally = yes AND full_text_actually_inspected = yes | SRC008, SRC041 | 2 |
| B — official publisher metadata verified | none (no independent publisher check this phase) | — | 0 |
| C — Consensus metadata/abstract only | all other registry rows | 39 | 39 |

**Attachment-claim trap (explicitly guarded):** nine sources (SRC002, 003, 004, 013, 021, 025, 026, 027, 032) carry a Consensus/References "Attachment: PDF" flag. **None of these PDFs is held or inspected locally**; they remain level C. Registry column `metadata_claims_attachment` records the claim; `full_text_available_locally` and `full_text_actually_inspected` both read "no". A "PDF" attachment claim in an export is **not** treated as proof of local availability or inspection.

## 5. Scope conflicts (not metadata conflicts)

- **SRC020, SRC024** — emotion recognition, not stress → **Excluded** (scope), see EXCLUDED_SOURCES.csv. Stress kept distinct from emotion per constitution.
- **SRC022** — cognitive-task identification, not stress → context only.
- **SRC013, SRC016, SRC037, SRC039, SRC040** — cognitive stress / multiclass / EEG-multilevel → context only; do not present multiclass results as binary.
- **SRC026** — preprint; context only.
- Deep-learning-heavy studies (SRC029 CNN, SRC030 GAN, SRC034 multimodal DL) — limited relevance to a plain-KNN thesis → context only unless a specific KNN comparison is needed.

## 6. Sources requiring higher-authority follow-up (before citation)
1. **SRC003 (MC05)** — obtain final Computers in Biology and Medicine DOI; resolve preprint/final conflict.
2. **SRC010 (MC06)** — confirm whether a formal published version exists; do not cite until resolved.
3. **SRC001 (MC02)** — confirm article number / pages / official type from ACM Digital Library; needed before any WESAD methodological claim (it is metadata-only, so must not anchor detailed methodology yet).
4. **SRC041** — close-read to confirm dataset source, class definition (binary?), k value, validation scheme; official DOI/venue not yet located.
5. **SRC008** — extract per-classifier metric table to isolate the KNN result.
6. All C-level anchors — verify metadata against publisher of record before freezing the IEEE reference order.

## 7. Unresolved
- Final DOI for SRC003 (MC05).
- Formal venue for SRC010 (MC06).
- Official DOI/venue for SRC041.
- Independent (non-Consensus) publisher metadata verification for all C-level sources (deferred; no level-B sources exist yet).

---

## Phase 2.2 addendum (2026-07-26) — proposal evidence hygiene + extractor source-authority

**Auditor:** execution agent. **Scope:** proposal/ledger level-C cleanup and one methodological
source-disagreement, per Phase 2.2 §12 and the constitution SOURCE-AUTHORITY / EVIDENCE rules.

### A. Level-C claims removed from the proposal (not retained on Consensus authority)
Per Phase 2.2 §12, unverified level-C (Consensus abstract-only) claims are removed when independent
publisher/full-text verification is not locally available. None of SRC027, SRC021, SRC032 has a full text or
official publisher page in `01_SOURCE_MATERIALS/` (only the Consensus exports); no web verification was
performed this session. They were therefore **removed from the proposal and the claim ledger** rather than
cited from Consensus:

| Source | Was used for | Ledger rows removed | Action |
|--------|--------------|---------------------|--------|
| SRC027 (Gedam & Paul 2021, review) | §1 background (stress→wellbeing; wearable monitoring) | PL01, PL02 | claim reworded as general framing, no citation |
| SRC021 (Halder et al. 2024) | §6 KNN-is-simple motivation | PL06 | stated as textbook algorithmic rationale, no citation |
| SRC032 (Canul-Chacon et al. 2025) | §6/§7/§10 metric & gap claims | PL07, PL08, PL13 | metric rationale kept as author's own; §7 gap replaced (see C) |

### B. SRC015 miscitation removed
SRC015 (Sagbas et al. 2023) concerns **smartphone-typing** behavioural sensing, not wearable physiological
sensing. It was attached to a wearable-physiological-sensing sentence in §1 — an invalid support. Removed from
that claim; ledger row **PL03 removed**.

### C. Other ledger rows removed as unused/unsupported
- **PL10 (SRC001, "~93% WESAD accuracy")** — the 93% figure never appears in the proposal body; the naked
  abstract-only SRC001 token in §9 was replaced by attribution via **SRC042** (official documentation, level B,
  which records the Schmidt et al. ICMI-2018 citation). Row removed.
- **PL12 (SRC041, EEG-KNN precedent)** — the claim does not appear in the proposal body (§8 does not cite it).
  Row removed.
- **§7 research gap** replaced with the narrow pre-registered statement supported by the only level-A source:
  "At least one reviewed comparison study does not establish participant-independent evaluation clearly
  [SRC008, A]; this thesis therefore adopts an explicitly subject-independent and leakage-audited protocol."

**Resulting ledger:** 4 rows — PL04 (SRC042/B), PL05 (SRC008/A), PL09 (SRC042/B), PL11 (SRC044/B). Every
external factual statement remaining in the proposal maps to one of these independently inspected rows. No
blocked source (SRC003/SRC010), scope-excluded source (SRC020/SRC024), or Consensus is cited.

### D. Methodological source disagreement — recorded, not silently resolved
The **prior frozen extractor spec** (Phase 2.1 `FEATURE_SPECIFICATION.csv` / `PREPROCESSING_SPECIFICATION.md`)
specified transfer-function Butterworth filtering (`butter` + `filtfilt`, `padtype='odd'`) and a **≥20**-R-peak
HRV gate. The **Phase 2.2 directive** (current supervisor instruction) specifies **SOS** filtering
(`butter(..., output="sos")` + `sosfiltfilt`) and a **≥21-R-peak + ≥20-RR** gate, with TEMP slope on the
smoothed series and inclusive RESP bounds.

- **Higher authority:** the Phase 2.2 directive (explicit, current, and it instructs "align the exact
  extractor … ECG and RESP use SOS filtering" and "update FEATURE_SPECIFICATION.csv to exactly match the
  executed code"). The prior spec is **superseded**; the specs and `04_CODE/FEATURE_QC.ipynb` were updated to
  SOS and re-frozen. Logged in `DECISION_LOG.md` (Phase 2.2).
- **Open item (flagged, not resolved):** the `find_peaks` **height** rule (0.35·mean of the integrated
  signal) is present in the prior pre-registration but **not restated** in the Phase 2.2 §4 extractor. It was
  **retained** as a carried-forward pre-registered constant and marked for **supervisor confirmation**; it was
  not silently added or removed.
- **Verification status:** the SOS extractor's on-signal behaviour is **VERIFICATION-PENDING / BLOCKED** — it
  could not be executed offline (SciPy uninstallable; see `04_CODE/PYTHON_ENVIRONMENT_AUDIT.md`, R24). The
  filter change is therefore **not yet certified**; it must be validated by the Colab run before Gate 7 PASS.
