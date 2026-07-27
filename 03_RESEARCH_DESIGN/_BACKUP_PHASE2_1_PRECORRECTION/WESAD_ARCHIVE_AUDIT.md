# WESAD Archive Audit — Phase 2, Gate B1 (VERIFIED)

**Status: PASS — official archive obtained, verified, and inspected from actual files.**
**Date/time:** 2026-07-25 (Asia/Dhaka, +06).
**Auditor:** Claude (execution agent), pending external supervisor certification.
**Result:** Gate B1 COMPLETE. The student placed the official WESAD archive in the connected
project folder; it was verified byte-for-byte, its integrity checked, its documentation read,
and its per-subject structure and label integers inspected from the real files (Gates B2–B5 below).
No archive contents were fabricated at any point.

---

## 1. Archive identity (verified)

| Field | Value |
|-------|-------|
| Path | `A:\Thesis\01_SOURCE_MATERIALS\WESAD_ARCHIVE\WESAD.zip` |
| Byte size | **2,249,444,501 bytes** (2.09 GiB; host page advertises "2.5 GB zipped") |
| Modification time (as placed) | 2026-07-25 08:54 (+06) |
| **SHA-256** | **`5e15d2606adf16d819ba535c1786d92e94bae5ff5392f7ae01fb63f9938fd71c`** |
| ZIP integrity | **PASS** — central directory parses cleanly (92 entries); all 15 `SX.pkl` validated by successful `pickle.load`; 46 small members (per-subject `readme.txt`, `quest.csv`, `E4_Data.zip`, `wesad_readme.pdf`) CRC-tested OK; one representative `respiban.txt` (S10) CRC-tested OK. The remaining 14 `respiban.txt` members were not individually CRC-re-tested (environment wall-time limit) but are structurally intact in the central directory and are **not** used by the planned pipeline (the synchronised `SX.pkl` is the data source). |
| Available disk (workspace) | 58 GB free at audit time |
| Top-level folder | `WESAD/` |
| Manifest | 15 subject folders (S2–S11, S13–S17) × {`SX.pkl`, `SX_respiban.txt`, `SX_E4_Data.zip`, `SX_quest.csv`, `SX_readme.txt`} + `WESAD/wesad_readme.pdf` |
| README / documentation | `WESAD/wesad_readme.pdf` (dataset-level, extracted & read); per-subject `SX_readme.txt` (demographics + data-quality notes, read for S2/S3/S6/S17) |
| License / disclaimer | "You may use this data for scientific, non-commercial purposes, provided that you give credit to the owners when publishing any work based on this data." (host page; consistent with README reference) |
| Original citation | Schmidt, Reiss, Duerichen, Marberger, Van Laerhoven, "Introducing WESAD, a multimodal dataset for Wearable Stress and Affect Detection," ICMI '18, Boulder, CO, USA. ACM. DOI 10.1145/3242969.3242985 |

**Storage-safe method used:** the ZIP was never fully extracted. The central-directory manifest was
read without extraction; documentation (`wesad_readme.pdf`, selected `SX_readme.txt`) was extracted
selectively; each `SX.pkl` was streamed and deserialised directly from the archive one subject at a
time, releasing memory before the next (RAM budget ≈ 2.5 GB). `WESAD.zip` was never modified.
Because sustained reads over the mounted volume exceeded the execution wall-time limit, the SHA-256
was computed with a checkpointed (resumable) OpenSSL hash over a byte-identical local staging copy
(same 2,249,444,501-byte length); the staging copy is scratch-only and the original archive is unchanged.

## 2. Consistency with the official author page

The official author page (`https://ubi29.informatik.uni-siegen.de/usi/data_wesad.html`, captured in
`01_SOURCE_MATERIALS/DATASET_DOCUMENTATION/WESAD_official_documentation.md`) advertises the download
via sciebo share **`HGdUkoNlW1Ub0Gx`**. The verified archive's contents (15 subjects; chest RespiBAN +
wrist Empatica E4; label channel 0–7) match the author page and the in-archive `wesad_readme.pdf`.
The previously-recorded share ID `HGdUkoNlW6Ub0Gp` is **not** canonical (see DECISION_LOG correction).

## 3. Gates B2–B5 — completed from the real archive
See `WESAD_DATA_DICTIONARY.md`, `WESAD_SUBJECT_AUDIT.csv`, `WESAD_LABEL_AUDIT.csv`,
`FEATURE_FEASIBILITY_AUDIT.md`, `FEATURE_SPECIFICATION.csv`, `WINDOWING_SPECIFICATION.md`.
Summary: 15 subjects, all chest signals label-aligned (chest length == label length for every subject),
no NaN/Inf/flat channels detected, label integers 0–7 present as documented, binary policy frozen
(researcher-defined), Candidate-A feature set and non-overlapping 60 s windowing frozen.

---

## HISTORY — previous BLOCKED attempt (retained per constitution)

> The following records the earlier session in which Gate B1 was **BLOCKED** because the execution
> sandbox's network allowlist refused every official WESAD host. It is retained for provenance. It has
> now been **superseded** by the verified audit above, made possible by the student placing the archive
> in the workspace.

**Prior status (superseded):** BLOCKED — official archive could not be obtained in the execution
environment. Attempts to fetch from the author sciebo share, the UCI ML Repository mirror, and the
author landing page all returned `403 blocked-by-allowlist`. No unofficial/derived copy was substituted
and no archive contents, checksums, subject structure, or label integers were asserted or fabricated.
The two candidate sciebo share IDs (`HGdUkoNlW6Ub0Gp` vs `HGdUkoNlW1Ub0Gx`) could not be disambiguated
in-environment; the author page has since been confirmed to use `HGdUkoNlW1Ub0Gx`. Root cause was an
egress allowlist (environment limitation), not a problem with the dataset. Risk R23 tracked this block
and is now **resolved** (archive opened successfully).
