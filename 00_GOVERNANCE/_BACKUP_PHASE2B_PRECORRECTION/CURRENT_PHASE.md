# Current Phase

**Phase:** Phase 2 — WESAD Data Audit, Experimental Protocol Lock, and Proposal Draft
**Status:** In progress — **BLOCKED at Gate B1 (dataset archive not obtainable in this environment)**
**Previous phase:** Phase 1 conditionally certified
**Updated:** 2026-07-25

## Status summary
Phase 2 opened with **Gate A (Phase 1 certification corrections) COMPLETED**: the dataset candidate matrix now carries auditable component scores and CONDITIONAL statuses (WESAD = CONDITIONAL PASS pending archive/label verification; DriveDB = CONDITIONAL FALLBACK with explicit-stress-ratings-unavailable recorded; SWELL unchanged at 74); SCOPE_SPECIFICATION RQ1 was replaced with the performance-characterisation wording and the baseline+amusement→non-stress pooling was marked provisional pending source verification; the PROPOSAL_BLUEPRINT leakage sentence was softened.

**Gate B1 (obtain and verify the official WESAD archive) is BLOCKED.** The execution sandbox's network allowlist refuses every official host (author sciebo share, UCI mirror, author landing page, and also PhysioNet/GitHub) with `403 blocked-by-allowlist`; no WESAD archive exists anywhere in the mounted folders. Per the constitution, **no unofficial or derived copy was substituted and no archive contents, checksums, subject structure, or label integers were fabricated.** Evidence recorded in `03_RESEARCH_DESIGN/WESAD_ARCHIVE_AUDIT.md`.

Because the real data was never opened, **Gates B2–B5 (file-structure, label-integer, feature-feasibility, and window-count audits) cannot be completed honestly and were not attempted**, and **Gate C (proposal draft) was not produced** — the constitution requires returning BLOCKED and not drafting the proposal methodology as settled when archive access cannot be verified.

**Data-independent design gates B6–B9 were subsequently drafted as CONTINGENT drafts at the user's request** ("specs now, then data"): `PREPROCESSING_SPECIFICATION.md`, `EXPERIMENT_PROTOCOL.md`, `METRICS_AND_STATISTICS_PLAN.md`, `LEAKAGE_THREAT_MODEL.md`. Each is headed NOT CERTIFIED / NOT FROZEN, fabricates no data, and leaves every data-dependent value as `[TBD]`/`[CONFIRM]`. They do not lift the block and are frozen only once B1 unblocks and B2–B5 pass.

## Certification status
**Not eligible for Phase 2 certification** until the archive is obtained and Gates B1–B9 pass. External supervisor certification is not requested for a BLOCKED package.

## Active blockers
- **B-01 (new, critical):** Official WESAD archive unreachable from this environment (network allowlist). See risk R23. Unblock: place the official WESAD zip / per-subject files into `A:\Thesis\01_SOURCE_MATERIALS\WESAD_ARCHIVE\`.
- Carried from Phase 1: MC05 (SRC003 DOI), MC06 (SRC010 venue) — do not cite either. Deadline dates provisional (R01); deployment requirement unconfirmed (R12).

## Do NOT proceed to model training or results. Do NOT draft the proposal methodology as settled until Gate B1 is unblocked and B2–B9 pass.
