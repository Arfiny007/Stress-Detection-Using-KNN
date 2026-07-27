# Source Audit — Phase 0

**Updated:** 2026-07-25
**Auditor:** Claude (execution agent), pending external supervisor certification
**Scope:** Consensus CSV export, paper-overview export, reference-metadata export, two supplied full-text PDFs. Consensus is treated as a discovery/screening tool only, **not** a citable authority.

## Source universe

- Consensus search CSV (`Consensus_Search_Stress_KNN_Wearable.csv`): **40 rows** → SRC001–SRC040.
- Paper-overview export: 18 numbered entries (17 unique + 1 duplicate).
- Reference-metadata export: 17 entries (a curated subset).
- Supplied full-text PDFs: Zainudin 2021 (= SRC008) and the student EEG-KNN paper (= **SRC041**, not present in any Consensus export).
- **Total unique sources: 41.** Full text held for 2 (SRC008, SRC041); the remaining 39 are Consensus abstract/metadata only.

## Confirmed issues

### 1. Duplicate record — Hybrid Feature Learning (SRC023)
"Hybrid Feature Learning for Wearable Stress Detection…" (Birkenmaier et al., 2026, Sensors, DOI 10.3390/s26113451) appears **twice** in the paper-overview export (items 6 and 7, byte-for-byte identical). It appears **once** in the CSV (row 23). → Canonical record: **SRC023, unique.** The duplication is an export artifact of the overview file, not two real works.

### 2. DOI conflict — Free-living SWEET study (SRC003)
"A machine-learning Approach for Stress Detection Using Wearable Sensors in Free-living Environments" (Abd Al-Alim et al., 2024). Registry/Consensus DOI is **10.1101/2024.04.27.24305829**, which is a **medRxiv preprint** prefix (10.1101). Yet the venue is listed as **Computers in Biology and Medicine, vol. 179**. The preprint DOI has been attached to what is presented as the final journal article. **Action:** the final Elsevier/CBM DOI (10.1016/j.compbiomed.20xx…) must be located and substituted before this source is cited. Higher-authority source = the CBM publisher record. **Unresolved.**

### 3. Venue/identifier conflict — Subject-independent model (SRC010)
"An Improved Subject-Independent Stress Detection Model Applied to Consumer-grade Wearable Devices" (2022). Listed with **arXiv identifier only** (10.48550/arxiv.2203.09663) and no journal/conference venue. A formal conference publication is suspected to exist. **Action:** confirm the formal venue before any citation. Until then classified **Pending verification — do NOT cite.** Higher-authority source = the formal proceedings record if found.

### 4. Type conflict — conference papers labeled "Book"
- **SRC001 (WESAD, Schmidt et al. 2018):** References export lists Type = "Book". It is an **ACM ICMI 2018 conference paper** (Proceedings of the 20th ACM Int. Conf. on Multimodal Interaction). Corrected in registry.
- **SRC005 (Garg et al. 2021):** References export lists Type = "Book". It is an **ACM IUI 2021 companion conference paper**. Corrected in registry.

### 5. Type conflict — arXiv preprint labeled "Journal Article"
- **SRC026 (Sinhal et al. 2025, "Stress Monitoring in Healthcare…"):** References export lists Type = "Journal Article"; venue is **ArXiv (abs/2507.07589)** — a **preprint, not peer-reviewed**. Corrected to "Preprint" in registry; treat as non-peer-reviewed.

### 6. Scope conflicts — off-topic or off-scope sources
- **SRC024 (Kumar & Kumar 2025) and SRC020 (multimodal emotion classification 2024):** address **emotion recognition**, not stress. → **Excluded** (see EXCLUDED_SOURCES.csv).
- **SRC022 (Posada-Quintero & Bolkhovsky 2019):** **cognitive-task identification**, not stress classification. → Context only (useful KNN+LOSO example, not a stress result).
- **SRC013 (Salam et al. 2026) and several EEG/ECG "cognitive load / multilevel" studies (e.g. SRC016, SRC037, SRC039, SRC040):** **cognitive stress / multiclass**; the thesis is provisionally **binary stress vs non-stress**. → Context only; do not present multiclass results as if binary.
- Several deep-learning-heavy studies (e.g. SRC029 CNN, SRC030 GAN, SRC034 multimodal DL) have **limited relevance to a plain-KNN thesis** → Context only unless a specific KNN comparison is needed.

## Full-text vs abstract-only

| Evidence level | Meaning | Count |
|---|---|---|
| A — full text inspected | SRC008, SRC041 | 2 |
| C — Consensus metadata/abstract only | all other registry rows | 39 |
| B — official publisher metadata verified | none yet (no independent metadata check performed this phase) | 0 |

No detailed methodological claim has been written from an abstract alone. Abstract-derived results in the evidence matrix are marked "Reported only in abstract" and flagged not-safe / caution.

## Sources requiring manual verification (higher-authority follow-up)
1. **SRC003** — obtain final Computers in Biology and Medicine DOI (resolve preprint/final conflict).
2. **SRC010** — confirm whether a formal conference version exists; do not cite until resolved.
3. **SRC001** — confirm article number / pages / official type from ACM Digital Library.
4. **SRC041** — close-read to confirm dataset source, class definition (binary?), k value, and validation scheme; DOI/venue identifier not yet located.
5. **SRC008** — extract per-classifier metric table to isolate the KNN result.
6. All C-level anchors — verify metadata against publisher of record before freezing IEEE reference order.

## Corrected canonical metadata (this phase)
- SRC001: source_type → Conference paper (ACM ICMI 2018), DOI 10.1145/3242969.3242985.
- SRC005: source_type → Conference paper (ACM IUI companion 2021), DOI 10.1145/3397482.3450732.
- SRC026: source_type → Preprint (arXiv 2507.07589), not peer-reviewed.
- SRC008: full text; vol. 1997, art. 012019, DOI 10.1088/1742-6596/1997/1/012019.

## Unresolved
- Final DOI for SRC003.
- Formal venue for SRC010.
- Official DOI/venue for SRC041.
- Independent (non-Consensus) metadata verification for all C-level sources (deferred to a later phase).
