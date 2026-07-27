# Next Action

**Updated:** 2026-07-25

## Immediate next step (one concrete action)
**Provide the official WESAD archive to the workspace so Gate B1 can be completed.** On a machine with normal internet access, download the official WESAD dataset — from the author page `https://ubi29.informatik.uni-siegen.de/usi/data_wesad.html` ("ICMI'18 dataset, 2.5 GB zipped") or the UCI ML Repository entry (dataset 465) — and copy the downloaded zip (or the extracted per-subject `S*/S*.pkl` files + READMEs) into a new folder `A:\Thesis\01_SOURCE_MATERIALS\WESAD_ARCHIVE\`. Then re-run Phase 2 Gate B1 to compute the SHA-256 checksum, extract, and inspect the real file structure and label integers.

## Why this is the blocker
The execution sandbox cannot reach any official WESAD host (network allowlist returns `403 blocked-by-allowlist` for sciebo, UCI, and the author landing page). No archive exists locally. Without the real archive, Gates B2–B9 (data-structure, label, feature, windowing audits) and Gate C (proposal methodology) cannot be completed without fabricating data — which is prohibited. See `03_RESEARCH_DESIGN/WESAD_ARCHIVE_AUDIT.md`.

## What is already done (this session)
Gate A certification corrections applied (DATASET_CANDIDATE_MATRIX.csv, SCOPE_SPECIFICATION.md, PROPOSAL_BLUEPRINT.md); Gate B1 access attempt documented; governance updated to Phase 2 BLOCKED; and the data-independent design gates **B6–B9 drafted as CONTINGENT drafts** (preprocessing, nested-LOSO protocol, metrics/statistics, leakage threat model) — not certified, no data fabricated.

## Owner
Student author (downloads and places the WESAD archive into the workspace).

## Not authorized / not attempted yet
Model training, results, and the proposal methodology draft — out of scope until Gate B1 is unblocked and B2–B9 pass. The data-independent design specs (B6 preprocessing, B7 nested-LOSO protocol, B8 metrics/statistics, B9 leakage threat model) may be drafted as clearly-marked *contingent* drafts on request, but only the archive can settle B2–B5.
