# Current Phase

**Phase:** Phase 2.1 — Phase 2 Certification Repair
**Status:** Awaiting external certification
**Previous phase:** Phase 2 (complete; this repair supersedes its stale items)
**Updated:** 2026-07-25

## Status summary
Phase 2.1 executed the targeted certification-repair audit. Completed this session:
- **Checksum provenance closed:** SHA-256 `5e15d260…8fd71c` recomputed **directly from the mounted original
  `WESAD.zip`** (2,249,444,501 B) with a resumable checkpointing hasher; 0 mismatch vs the prior value. No
  staging copy relied upon (`WESAD_ARCHIVE_AUDIT.md` §1a).
- **Definitive window index** built by scanning contiguous label runs (`WESAD_WINDOW_INDEX.csv`):
  **160 stress / 375 non-stress = 535 windows**, every window purity = 1.0. Supersedes 160/377/537 (the two
  removed non-stress windows were cross-block flooring artifacts on S5 and S13).
- **Governance synchronized:** DATASET_CANDIDATE_MATRIX (WESAD all-gates PASS; score 93→**98**; DriveDB stays
  CONDITIONAL FALLBACK), DECISION_LOG intro + Phase 2.1 decisions, PROJECT_CHARTER (binary target / KNN /
  Dummy+LogReg / nested LOSO / no-deployment reframed as Phase-2 frozen decisions awaiting certification).
- **Exact 11-feature core frozen** (`FEATURE_SPECIFICATION.csv`, machine-auditable 15-column schema): HRV
  mean-HR/SDNN/RMSSD/pNN50; EDA mean/std/slope; TEMP mean/slope; RESP rate/std. **ACC removed from the core**
  (context/QC only); **EDA SCR count removed** (no fixed, source-backed threshold). No "optional" core feature.
- **Preprocessing harmonized:** per-window zero-phase filters with order/cutoffs/padding/failure actions;
  **respiration contradiction resolved** (0.10–0.50 Hz passband ↔ 6–30 bpm acceptance). Per-modality NaN;
  a whole window is never dropped for a single-signal failure.
- **Protocol & statistics finalized** (already Step-9-compliant; feature matrix pinned to the 11-core).
- **Proposal audited & corrected:** removed the scope-excluded emotion source **SRC024** from §6; updated
  feature list and window counts; no invented result, no KNN-superiority, no Consensus citation, no diagnostic
  claim, no blocked source (SRC003/SRC010) cited.

## Certification status
**Eligible for Phase 2.1 external certification with ONE pending item:** the three-subject feature-QC
(S2/S9/S17) of the *exact* SciPy extractor is **VERIFICATION-PENDING** — SciPy is not installable in this
offline sandbox, so the exact code is delivered as `04_CODE/FEATURE_QC.ipynb` to run in Colab. No substitute
detector was used to claim the final method passed.

## Active blockers
- **R24 (new):** Feature-QC of the exact extractor pending Colab execution (SciPy unavailable offline).
- Carried: L04/L05 scikit-learn fold-locality tests execute at implementation (sklearn not installable
  offline); MC05 (SRC003 DOI) / MC06 (SRC010 venue) unresolved — neither is cited; deadline dates provisional
  (R01); deployment requirement unconfirmed (R12).

## Do NOT proceed to model training or results until external supervisor certification of this Phase 2.1 package.
