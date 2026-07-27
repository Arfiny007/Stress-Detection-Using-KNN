# WESAD Archive Audit — Phase 2, Gate B1

**Status: BLOCKED — official archive could NOT be obtained in this execution environment.**
**Date/time (UTC):** 2026-07-25T01:41:08Z (≈ 2026-07-25 07:41 Asia/Dhaka, +06).
**Auditor:** Claude (execution agent).
**Result:** Gate B1 FAILED to complete. Per the Phase 2 constitution ("If the official archive cannot be downloaded or extracted, stop and return BLOCKED. Do not silently substitute an unofficial copy."), no unofficial/derived copy was substituted, and no archive contents, checksums, subject structure, or label integers have been asserted or fabricated. Gates B2–B9 and Gate C (proposal methodology) are therefore **not** treated as settled.

---

## 1. What was attempted

Retrieval was attempted **only** from official / authoritative WESAD hosts. No Kaggle or undocumented processed derivative was attempted or used.

| # | URL attempted (official) | HTTP result | Proxy verdict |
|---|--------------------------|-------------|---------------|
| 1 | `https://uni-siegen.sciebo.de/s/HGdUkoNlW6Ub0Gp/download` (canonical author sciebo share) | 403 Forbidden | `X-Proxy-Error: blocked-by-allowlist` |
| 2 | `https://uni-siegen.sciebo.de/s/HGdUkoNlW1Ub0Gx/download` (share ID as transcribed in `WESAD_official_documentation.md`) | 403 Forbidden | `X-Proxy-Error: blocked-by-allowlist` |
| 3 | `https://archive.ics.uci.edu/static/public/465/wesad+wearable+stress+and+affect+detection.zip` (UCI ML Repository mirror) | 403 Forbidden | `X-Proxy-Error: blocked-by-allowlist` |
| 4 | `https://ubi29.informatik.uni-siegen.de/usi/data_wesad.html` (author dataset landing page) | 403 Forbidden | `X-Proxy-Error: blocked-by-allowlist` |

Additional connectivity probes (`archive.ics.uci.edu`, `physionet.org`, `github.com`, `raw.githubusercontent.com`) all returned the same `blocked-by-allowlist` verdict.

**Root cause:** the execution sandbox has an **egress allowlist** that does not include the WESAD host domains. This is an environment/network limitation, not a problem with the dataset link itself. `wget`, `curl`, and `python3` are all available in the sandbox, but every official host is refused at the proxy before any bytes transfer.

## 2. Local-copy check (no substitution)

A filesystem search of all mounted folders (`A:\Thesis`, uploads) was performed for any pre-existing WESAD archive or per-subject pickle:

- Searched for `*wesad*`, `*.pkl`, `S<n>.pkl`, and any `.zip`/`.7z`/`.tar*`/`.pkl` over 5 MB anywhere under the mounts.
- **Result:** none found. The only WESAD-named file present is the Phase 1 documentation note `01_SOURCE_MATERIALS/DATASET_DOCUMENTATION/WESAD_official_documentation.md` (a text capture of the host page, **not** the data).

No unofficial or derived copy exists locally and none was introduced.

## 3. Required Gate B1 record fields — status

| Required field | Value / status |
|----------------|----------------|
| Exact source | Official author sciebo share (uni-siegen) / UCI mirror — **unreachable (allowlist)** |
| Download timestamp | Attempted 2026-07-25T01:41:08Z — **no successful download** |
| Archive filename | **Not obtained** (do not assert) |
| File size | **Not obtained** (host page reports "2.5 GB zipped" — unverified against a real file) |
| SHA-256 checksum | **Not obtained** — cannot be computed without the archive |
| Disk before/after extraction | Extraction target had ≈9.3 GB free (`/sessions`); **no extraction performed** |
| Extraction path | **None** |
| Archive manifest | **Not obtained** |
| README filename | **Not obtained** |
| License / disclaimer | Per host page (Phase 1): "scientific, non-commercial, with credit" — from the landing page, **not** from an in-archive file |
| Dataset-paper citation | Schmidt, Reiss, Duerichen, Marberger, Van Laerhoven, "Introducing WESAD, a multimodal dataset for Wearable Stress and Affect Detection," ICMI 2018, DOI 10.1145/3242969.3242985 (bibliographic only) |

## 4. Open discrepancy carried forward (unresolved)

The two candidate sciebo share IDs — `HGdUkoNlW6Ub0Gp` (canonical) vs `HGdUkoNlW1Ub0Gx` (as transcribed into the Phase 1 documentation) — **could not be disambiguated** because neither is reachable from this environment. This must be resolved by whoever downloads the archive (the working link is the one that returns the 2.5 GB zip in a browser).

## 5. Consequence for downstream gates

Because the real archive was never opened:

- **B2 (file structure), B3 (label integers / binary policy), B4 (feature feasibility), B5 (window counts)** depend on inspecting real data and **cannot be completed honestly**. They remain **NOT DONE**.
- **B6–B9** (preprocessing, nested LOSO protocol, metrics/statistics, leakage threat model) are data-independent *design* documents; they were **not** drafted in this session to avoid presenting a methodology as settled while the dataset it targets is unverified (constitution: "do not draft the proposal methodology as settled" when archive access cannot be verified). They can be drafted as clearly-marked contingent drafts on request.
- **Gate C (proposal)** is **not** produced: its dataset and methodology sections cannot be written as settled.

## 6. Exact unblock path

To lift this block, the archive must be placed where this environment can read it. Any one of:

1. **Preferred:** On the user's own computer, download the official WESAD zip in a browser from the author page (`https://ubi29.informatik.uni-siegen.de/usi/data_wesad.html` → the "ICMI'18 dataset (2.5 GB zipped)" link) or the UCI ML Repository entry (dataset 465), then copy the zip into the connected workspace folder `A:\Thesis\01_SOURCE_MATERIALS\WESAD_ARCHIVE\`. Re-run Gate B1 to checksum, extract, and inspect.
2. Alternatively, extract it locally and copy the per-subject `S*/S*.pkl` files and READMEs into that folder.

Once the real files are present, this audit is to be **replaced** with the verified record (checksum, manifest, subject list, label integers) and Gates B2–C may proceed.
