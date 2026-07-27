# Dataset Access Test — Phase 1

**Date/time:** 2026-07-25, ~07:00–07:15 (+06, Asia/Dhaka), during Phase 1.
**Tester:** Claude (execution agent).
**Method:** Non-destructive. Official host pages and small manifest/header files fetched via the sanctioned web-fetch tool. **No bulk dataset was downloaded; no model was trained.** Large archives were deliberately NOT pulled — a manifest/header partial-access test establishes feasibility (per constitution).

## Dataset hard gates (reference — applied in DATASET_CANDIDATE_MATRIX.csv)
A candidate is eligible ONLY if all 10 pass:
1. Publicly downloadable now via an official/authoritative host.
2. License / research-use conditions identifiable.
3. Stress labels clearly documented.
4. Binary stress-vs-non-stress mapping defensible.
5. Participant/subject identifiers retained.
6. Participant-independent evaluation technically possible.
7. Processable in Google Colab under the emergency deadline.
8. Data format and required preprocessing documented.
9. No original ethics approval / participant recruitment required (public/secondary data).
10. Dataset provenance citable from an official source.

Reject any processed CSV / Kaggle derivative that removes subject IDs, obscures label provenance, or cannot be linked to the original dataset.

---

## Test A — WESAD (candidate A) — top-2 finalist

**Actions:**
- Fetched author dataset host page: `https://ubi29.informatik.uni-siegen.de/usi/data_wesad.html` → **200 OK**, full description captured (see `01_SOURCE_MATERIALS/DATASET_DOCUMENTATION/WESAD_official_documentation.md`).
- Attempted UCI entry `https://archive.ics.uci.edu/dataset/465/...` → **fetch timed out (180 s)** — UCI's current site is JavaScript-rendered; not captured. Not a blocker: WESAD is also officially hosted at UCI and the author page is authoritative.

**Observed:**
- Official download link present and named: **ICMI'18 dataset, 2.5 GB zipped**, hosted on `uni-siegen.sciebo.de/s/HGdUkoNlW1Ub0Gx`. (Direct browser download; sciebo public share.)
- Structure documented: original chest + wrist physiological recordings + self-report data of 15 subjects.
- Modalities documented: ECG, EDA, EMG, RESP, TEMP, ACC (chest); BVP, EDA, TEMP, ACC (wrist).
- Labels: three affective states (neutral, stress, amusement); binary stress-vs-non-stress explicitly supported by the dataset authors.
- License: "scientific, non-commercial, with credit" (host disclaimer).

**Not yet directly verified (must confirm on unzip, NOT asserted from memory):**
- Exact per-subject filenames (S2–S17) and the label-channel integer encoding — documented in the included per-subject readme; to be opened on first unzip in Phase 2/3.

**Blockers:** None for immediate use. Size (2.5 GB) is Colab-feasible (fits Colab disk; load one subject pickle at a time to bound RAM).

**Result:** PASS (access route verified; internals to confirm on unzip).

---

## Test B — DriveDB / Stress Recognition in Automobile Drivers (candidate C) — top-2 finalist

**Actions:**
- Fetched PhysioNet record page `https://physionet.org/content/drivedb/1.0.0/` → **200 OK**, abstract + file table + license + DOI captured.
- Fetched `https://physionet.org/content/drivedb/1.0.0/RECORDS` → **200 OK**, 18-record manifest retrieved.
- Fetched `https://physionet.org/content/drivedb/1.0.0/drive05.hea` → **200 OK**, WFDB header retrieved.

**Observed:**
- RECORDS: drive01–drive16, drive17a, drive17b (18 records ⇒ ~17 drivers; 17a/b = two parts of one subject).
- drive05.hea confirms 7 channels: **ECG, EMG, foot GSR, hand GSR, HR, marker, RESP**. A **marker** channel is present (aids protocol-segment location).
- Format: WFDB `.dat`/`.hea` (needs `wfdb` Python package).
- License: **Open Data Commons Attribution License v1.0** (attribution only — most permissive of the three).
- Size: **108.7 MB** uncompressed (trivially Colab-feasible). Anonymous download via ZIP / `wget` / AWS S3 (`s3://physionet-open/drivedb/1.0.0/`) — **no login required**.
- DOI: 10.13026/C2SG6B.

**Key limitation observed directly:** PhysioNet states **"The stress ratings from the study are not available."** Binary labels must therefore be derived from the driving-protocol segmentation (rest = low/non-stress vs city = high stress), using the marker channel + Healey thesis timing — documented as a limitation. ~10 of 17 records are complete.

**Blockers:** None for access. Label-provenance requires protocol reconstruction (a scientific caveat, not an access blocker).

**Result:** PASS (fully open, immediately downloadable, subject IDs + signals verified from actual files; label derivation is the one caveat).

---

## Test C — SWELL-KW (candidate B) — NOT access-tested (not a finalist)
Official project page fetched and documented (`SWELL_KW_official_documentation.md`). Access is via the DANS repository (persistent ID urn:nbn:nl:ui:13-kwrv-3e), which typically involves registration/request friction, and the physiological signal set is thin (HR/HRV + skin conductance only). Deprioritized below WESAD and DriveDB; no destructive test performed.

## Summary
Two genuine access tests completed (WESAD route + DriveDB files). Both finalists PASS access. WESAD is the stronger scientific fit (rich multimodal physiology, clean binary stress labels, 15 subjects, LOSO-ready). DriveDB is the leaner, most-permissively-licensed fallback with a documented label-derivation caveat.
