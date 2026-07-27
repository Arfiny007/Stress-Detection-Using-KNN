# Source Gaps for Author — AIUB Supervisor Review Draft

**Updated:** 2026-07-26 (certification-repair pass)
**Purpose:** Records the literature/evidence deficiencies that keep the reference list short in the
supervisor-review draft, so the author can close them before the final thesis. No source is cited in the thesis
body unless it has been independently inspected at the level the claim requires.

## 1. The three sources cited in the release (Release V2)

Under the A/B evidence policy, the release cites only independently inspected level-A/B sources:

- **[1] SRC042 — WESAD official dataset documentation** (level B, inspected) — used for all WESAD dataset
  attribution and factual dataset claims (archive, structure, licence).
- **[2] SRC008 — Zainudin et al. 2021** (level A, full text inspected).
- **[3] SRC044 — DriveDB / PhysioNet documentation** (level B, inspected) — cited only as the conditional fallback.

**Removed under the A/B policy: SRC001 — Schmidt et al., "Introducing WESAD…," ACM ICMI 2018.** This is the
dataset's origin paper, but it is evidence level C (full text not independently inspected). It was therefore
**not** cited in the V2 release; the inspected official documentation (SRC042) carries the dataset attribution
instead. To cite the paper in the final thesis, inspect the ACM full text and confirm article/page numbers from
the ACM Digital Library, then add it as a level-A/B reference.

Every other candidate in the source registry is currently **abstract-only (level C, Consensus-derived)** or is
**blocked/excluded**, and the project's academic-integrity rules forbid citing an abstract-only source for a
methodological claim or citing Consensus as an authority. This is why Chapter 2 is a preliminary framework and
the reference list is deliberately short rather than padded.

## 2. Rahman et al. 2015 (SRC041) — inspected but removed from the draft

The local PDF (`01_SOURCE_MATERIALS/ORIGINAL_PAPERS/40.pdf`) was inspected. Verified from the title page:
authors (Tatiur Rahman, Apu Kumer Ghosh, Md. Maruf Hossain Shuvo, Md. Mostafizur Rahman), title ("Mental Stress
Recognition using K-Nearest Neighbor (KNN) Classifier on EEG Signals"), venue (Proc. Int. Conf. on Materials,
Electronics & Information Engineering, ICMEIE-2015, 05–06 June 2015, Faculty of Engineering, University of
Rajshahi, Bangladesh; ISBN 978-984-33-8940-4), and year (2015). **However, page numbers for the paper itself
could not be verified from the PDF.** Per the certification-repair rule (retain only if authors, title, venue,
year, AND page information are all verifiable), the citation was **removed from the supervisor draft** rather
than shown with an incomplete/"pending" field. To use it in the final thesis, obtain the proceedings page range
(or confirm the conference uses an ISBN-only citation without page numbers, which is acceptable in IEEE style).

## 3. Background claims stated as general framing (need an inspected source before final)

These Chapter 1 / Chapter 2 statements are written as cautious general framing and carry **no citation** because
no inspected physiology/review source is yet attached:

- Autonomic stress-response context; ECG/HRV, EDA, respiration, and skin-temperature stress correlates.
- Characterisation of wearable stress monitoring as an active research area.
- KNN algorithmic properties (non-parametric; sensitivity to scaling and class imbalance) — needs a machine-learning textbook/reference.
- Prior KNN-on-physiological-signals precedent (formerly supported by SRC041; see §2).

## 4. Sources that must NOT be cited until resolved

- **SRC003** (Abd Al-Alim 2024) — BLOCKED: preprint-vs-final DOI conflict unresolved (MC05).
- **SRC010** — BLOCKED: arXiv-only; no formal venue confirmed (MC06).
- **SRC020, SRC024** — EXCLUDED: emotion recognition, out of scope.
- **Consensus exports** — discovery/screening tool only; never a citable authority.

## 5. Verification still required on the cited sources

- **SRC008** — extract the per-classifier metric table to isolate the KNN result before any number is quoted.
- **SRC042 / SRC044** — confirm final bibliographic fields against the publisher/host of record before freezing.

## 6. Themes needing at least one inspected source before Chapter 2 is finalised

Wearable stress-detection reviews; additional WESAD binary/LOSO studies; KNN methodology reference;
imbalanced-classification metrics reference; subject-independent evaluation precedents. Candidate abstract-only
anchors exist (see `02_EVIDENCE/ANCHOR_SET.md`) but must be inspected at full text before use.

## 7. Action for the author

Obtain and inspect full texts (or official publisher pages) for the themes above, recover the Rahman page range,
resolve SRC003/SRC010, then expand Chapter 2 and freeze the IEEE reference numbering. Until then the short
four-source reference list is the honest state.
