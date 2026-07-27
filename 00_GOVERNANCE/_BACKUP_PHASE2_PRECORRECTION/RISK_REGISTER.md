# Risk Register

**Updated:** 2026-07-25 (Phase 0 Corrective). Severity = Likelihood × Impact (qualitative).

| risk_id | description | likelihood | impact | severity | mitigation | owner | status | phase_due |
|---------|-------------|-----------|--------|----------|------------|-------|--------|-----------|
| R01 | Emergency submission deadline. **Provisional working dates** (derived from student's relative-date intake; explicit confirmation pending): proposal/progress 2026-07-26, final thesis 2026-07-28, defense 2026-08-01 | High | High | Critical | Confirm the three provisional dates with supervisor at Phase 0 certification; prioritize mandatory AIUB requirements | Student | Open | Phase 0/1 |
| R02 | Final dataset not yet selected | High | High | Critical | **RESOLVED in Phase 1: primary = WESAD (93/100, all gates PASS), fallback = DriveDB (80/100). Pending supervisor certification.** | Student+Claude | Mitigated (selected; awaiting certification) | Phase 1 |
| R20 | WESAD license is scientific/non-commercial with credit — thesis use is permitted but commercial reuse/redistribution is not | Low | Low | Low | Use for academic thesis only; cite authors; do not redistribute raw data | Claude | Mitigated (policy set) | Phase 1–6 |
| R21 | DriveDB (fallback) has NO explicit stress ratings in the PhysioNet release; binary labels are protocol-derived (rest vs city) | Medium | Medium | Medium | Only relevant if fallback is used; derive labels from marker channel + Healey thesis timing; document as an explicit limitation; use only ~complete records | Claude | Open (fallback only) | Phase 1/4 |
| R22 | SWELL-KW license not stated on project page; DANS access may require registration/request | Low | Low | Low | Verify DANS license + live download before any use (second-fallback only) | Claude | Open (contingency) | Phase 1 |
| R03 | Raw physiological-signal processing complexity | Medium | High | High | Prefer a dataset with documented features/benchmark (e.g. WESAD); scope preprocessing tightly | Claude | Open | Phase 1–3 |
| R04 | Limited ML experience of author | Medium | Medium | Medium | Use scikit-learn Pipeline templates; agent-guided reproducibility checklist | Student | Open | Phase 3–4 |
| R05 | Participant (subject) leakage across train/test | Medium | High | High | Inspect subject IDs; group-aware splits; subject-independent eval where possible | Claude | Open | Phase 4 |
| R06 | Repeated-window leakage from one participant | Medium | High | High | Group by subject; no window overlap across folds | Claude | Open | Phase 4 |
| R07 | Incorrect source metadata (DOI/venue/type) — umbrella | High | Medium | High | **5 metadata conflicts logged: MC02 (SRC001 type), MC03 (SRC005 type), MC04 (SRC026 type), MC05 (SRC003 DOI), MC06 (SRC010 venue)**; plus 1 duplicate MC01 (SRC023) tracked separately. MC02–MC04 provisionally corrected; verify against publisher before freezing references | Claude | Open (5 metadata conflicts + 1 duplicate; 2 unresolved → see R19) | Phase 0/6 |
| R08 | Over-reliance on abstract-only evidence | High | Medium | High | Evidence levels enforced; no methodological claim from abstract alone | Claude | Mitigated (controls in place) | Ongoing |
| R09 | Over-reliance on accuracy metric | Medium | High | High | Mandate precision/recall/F1/confusion matrix + imbalance-aware metric | Claude | Open | Phase 4 |
| R10 | Model-selection bias (touching test set during tuning) | Medium | High | High | Hold-out test untouched; tune on training via CV only | Claude | Open | Phase 4 |
| R11 | Small participant counts inflate/deflate estimates | Medium | Medium | Medium | Report CIs/variance; cautious language; note in limitations | Claude | Open | Phase 4–5 |
| R12 | Unclear deployment/real-time requirement | Medium | Medium | Medium | Clarify with supervisor before scoping | Student | Open | Phase 1 |
| R13 | Unverified page-length/formatting requirement | Low | Low | Low | AIUB template content-read this session: **no page-count rule exists**; structure (6 chapters, abstract 300–500 words, keywords ≤10, References+Appendix) recorded in charter | Claude | Mitigated (template verified) | Phase 1 |
| R14 | Incomplete supervisor feedback between phases | Medium | High | High | Phase-gated certification; do not advance uncertified | Student | Open | Ongoing |
| R15 | Citation inconsistency / premature IEEE numbering | Medium | Medium | Medium | Keep SRC IDs until reference order frozen; no fake citation numbers | Claude | Mitigated | Phase 6 |
| R16 | AI-generated prose risk / integrity | Medium | High | High | Disclose AI use; no StealthWriter; no close paraphrase/fake quotes | Student+Claude | Mitigated (policy set) | Ongoing |
| R17 | Confusing stress with workload/emotion/anxiety | Medium | Medium | Medium | Explicit definitions; exclude emotion-only sources (SRC020/024); flag cognitive-load studies | Claude | Mitigated | Ongoing |
| R18 | Overclaiming clinical/diagnostic significance | Low | High | Medium | Describe as experimental classification, not diagnosis | Claude | Mitigated (policy set) | Ongoing |
| R19 | Unresolved subset of R07: preprint/final DOI mismatch **MC05 (SRC003)** and arXiv-only venue **MC06 (SRC010)** | High | Medium | High | Do not cite either until resolved; logged in SOURCE_AUDIT.md. **This is the unresolved subset of R07, NOT additional conflicts** (no double-count) | Claude | Open (2 unresolved) | Phase 6 |
