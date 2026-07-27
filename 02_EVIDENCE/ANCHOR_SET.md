# Preliminary Anchor Set — Phase 0

**Updated:** 2026-07-25 (Phase 1 Task 0 correction). **Provisional** recommendation. The set lists 11 candidate sources, but **SRC003 is a Candidate anchor — blocked pending verification** while MC05 is unresolved, so the **active provisional anchor count is 10** (unless official publisher verification of SRC003 is completed). Target 8–12. Pending supervisor certification and full-text verification. Selection is **not** based on high reported accuracy.

| # | source_id | Source (short) | Why needed | Likely thesis section | Full text? | Metadata verified? | Must NOT be used to claim |
|---|-----------|----------------|-----------|----------------------|-----------|--------------------|---------------------------|
| 1 | SRC001 | WESAD dataset (Schmidt 2018) | Original public-dataset documentation; leading candidate dataset | Ch.3 Dataset/Methodology | No (metadata) | Type corrected; confirm article no. | Do not state exact modalities/subjects until confirmed from ACM full text |
| 2 | SRC027 | Gedam & Paul 2021 review (IEEE Access) | Credible review of wearable stress detection | Ch.1–2 Intro/Related work | No (abstract) | C (Consensus) | No specific numeric results from a review abstract |
| 3 | SRC032 | Canul Chacon 2025 SLR | Recent systematic review; positions KNN (SVM>RF>KNN) | Ch.2 Related work; research gap | No (abstract) | C | Do not cite individual-study numbers via the review |
| 4 | SRC041 | Tatiur Rahman 2015, EEG+KNN | **Direct KNN stress-detection study** (full text, student-supplied) | Ch.2 Related work; Ch.3 method precedent | **Yes** | Verify DOI/venue | EEG not wearable-multimodal; confirm class definition before comparing |
| 5 | SRC008 | Zainudin 2021, ML incl. KNN | Comparison study; full text; student-supplied | Ch.2/Ch.4 comparison | **Yes** | Verified from full text | Do not quote a KNN figure until per-classifier table extracted |
| 6 | SRC021 | Halder 2024, KNN review (J. Big Data) | KNN methodology/theory | Ch.3 Methodology (KNN theory) | No (abstract) | C | Not a stress result; algorithmic background only |
| 7 | SRC023 | Birkenmaier 2026, WESAD LOSO + KNN | Subject-independent (LOSO) evaluation; recent | Ch.2 Related work; Ch.4 eval design | No (abstract) | C; de-duplicated | Hybrid deep features — not a plain-KNN result |
| 8 | SRC003 | Abd Al-Alim 2024, SWEET free-living | **Candidate anchor — BLOCKED pending verification (MC05).** Comparison; free-living generalizability; KNN best w/ SMOTE | Ch.2 Related work; limitations | No (abstract) | **DOI conflict unresolved** | Not an active anchor; do not cite until preprint/final DOI resolved |
| 9 | SRC015 | Sagbas 2023, GA + kNN | Direct KNN + feature selection | Ch.2/Ch.3 | No (abstract) | C | Behavioral (smartphone) data, not physiological wearable |
| 10 | SRC009 | Bobade 2020, WESAD binary/3-class | Comparison; binary stress-vs-nonstress baseline | Ch.2/Ch.4 | No (abstract) | C | Isolate KNN figure from full text before attributing |
| 11 | SRC005 | Garg 2021, WESAD, RF>k-NN | Comparison + realistic F1; counter to high-accuracy hype | Ch.2/Ch.4; limitations | No (abstract) | Type corrected (conf. paper) | Useful caution that KNN may trail RF; verify from full text |

## Coverage check (required themes)
- Original dataset documentation → SRC001 ✔
- Credible review → SRC027, SRC032 ✔
- Direct KNN stress study → SRC041, SRC015, SRC008 ✔
- KNN methodology/theory → SRC021 ✔
- Subject-independent evaluation → SRC023 (LOSO), SRC003 (free-living) ✔
- Physiological-feature extraction → SRC041 (EEG features), SRC008 (GSR/ECG) ✔
- At least one comparison study → SRC005, SRC009, SRC003 ✔
- Recent developments → SRC023 (2026), SRC032 (2025) ✔
- Limitations / generalizability → SRC005, SRC003 ✔
- Two student-supplied papers → SRC008, SRC041 ✔

## Standing cautions
- 9 of 11 anchors are **abstract-only (level C)**; verify at full text before any methodological claim or before freezing the IEEE reference list.
- SRC003 and SRC010-class metadata issues must be resolved first (see SOURCE_AUDIT.md).
- Do not present any single high-accuracy figure as credible until leakage/subject-independence is audited (Phase 4).

## Corrective note (2026-07-25)
- **SRC001 (WESAD) is metadata-only (level C).** It may anchor *that a public WESAD dataset exists* and *its citation*, but must **NOT** anchor detailed methodological claims (exact subject count, modalities, benchmark pipeline) until the ACM full text is obtained and inspected (MC02). See EVIDENCE_MATRIX CLM002/CLM003/CLM016.
- **SRC003 is BLOCKED as an anchor** until MC05 (preprint-vs-final DOI) is resolved — do not cite.
- 9 of 11 anchors remain abstract-only (level C); full-text verification is required before any methodological claim or before freezing the IEEE reference order.
- No anchor source appears in EXCLUDED_SOURCES.csv (checked: no Anchor∩Excluded overlap).
