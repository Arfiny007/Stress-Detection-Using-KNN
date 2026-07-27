# WESAD Data Dictionary (Phase 2, Gate B2) — VERIFIED from the real archive

**Status: FROZEN.** All facts below are read from the actual `WESAD.zip`
(SHA-256 `5e15d2606adf16d819ba535c1786d92e94bae5ff5392f7ae01fb63f9938fd71c`) — the dataset-level
`wesad_readme.pdf`, the per-subject files, and a programmatic structure audit of all 15 subjects
(`WESAD_RAW_AUDIT.jsonl`, `WESAD_SUBJECT_AUDIT.csv`). Nothing here is asserted from memory.

## 1. Archive layout
```
WESAD/
  wesad_readme.pdf                     # dataset-level documentation
  S<ID>/                               # one folder per usable subject
    S<ID>.pkl                          # synchronised raw signals + labels (USED by this thesis)
    S<ID>_respiban.txt                 # raw chest RespiBAN text (not used; .pkl is synchronised)
    S<ID>_E4_Data.zip                  # raw wrist Empatica E4 (not used directly)
    S<ID>_quest.csv                    # protocol schedule + self-report questionnaires (ground-truth aids)
    S<ID>_readme.txt                   # subject demographics + data-quality notes
```

## 2. Usable subjects (verified)
15 subjects present: **S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S13, S14, S15, S16, S17.**
**S1 and S12 are absent** — the `wesad_readme.pdf` states their data was discarded due to sensor
malfunction. No other subject numbers exist in the archive. (Numbering therefore skips 1 and 12.)

## 3. `SX.pkl` structure (verified for all 15 subjects)
A Python pickle (load with `encoding="latin1"`) holding a dictionary:

| Key | Type | Contents |
|-----|------|----------|
| `subject` | str | e.g. `"S2"` |
| `signal` | dict | two sub-dicts: `chest`, `wrist` |
| `label` | int array, shape `(N,)` | study-protocol condition per sample, at 700 Hz |

### 3.1 Chest (RespiBAN) — all sampled at 700 Hz, length `N` (== label length)
| Channel (pkl key) | Array shape | dtype | Unit (after WESAD conversion) | Observed range (S2/S9/S17) |
|-------------------|-------------|-------|-------------------------------|-----------------------------|
| `ACC` | (N, 3) | float64 | g | ≈ −1.8 … 2.0 |
| `ECG` | (N, 1) | float64 | mV | ≈ −1.5 … 1.5 |
| `EMG` | (N, 1) | float64 | mV | ≈ −0.9 … 1.1 |
| `EDA` | (N, 1) | float64 | µS | ≈ 0.26 … 8.2 |
| `Temp` | (N, 1) | float32 | °C | ≈ 28 … 35 |
| `Resp` | (N, 1) | float64 | % | ≈ −46 … 33 |

*(Note the exact key capitalisation: `Temp` and `Resp`, but `ACC`, `ECG`, `EMG`, `EDA` uppercase.)*

### 3.2 Wrist (Empatica E4) — mixed rates (verified from array-length ratios)
| Channel | Array shape | dtype | Rate | Unit |
|---------|-------------|-------|------|------|
| `ACC` | (M₃₂, 3) | float64 | 32 Hz | 1/64 g |
| `BVP` | (M₆₄, 1) | float64 | 64 Hz | PPG (a.u.) |
| `EDA` | (M₄, 1) | float64 | 4 Hz | µS |
| `TEMP` | (M₄, 1) | float64 | 4 Hz | °C |

Sample-count ratios confirm the documented rates (e.g. S2: chest 4,255,300 @700 Hz; wrist BVP 389,056 @64 Hz;
ACC 194,528 @32 Hz; EDA/TEMP 24,316 @4 Hz).

## 4. Label channel (verified integers — from `wesad_readme.pdf`, Section II.3)
| Integer | Meaning | Use in this thesis |
|---------|---------|--------------------|
| 0 | not defined / transient | **excluded** |
| 1 | baseline | non-stress (researcher-defined pooling) |
| 2 | stress (TSST) | **stress (positive class)** |
| 3 | amusement | non-stress (researcher-defined pooling) |
| 4 | meditation | **excluded** |
| 5 / 6 / 7 | "should be ignored in this dataset" | **excluded** |

All integers 0–7 are observed across the cohort (S2 lacks 5; every other subject shows 5, 6, 7).
Every subject contains labels 1, 2, 3, and 4. See `WESAD_LABEL_AUDIT.csv` for per-subject counts and durations.

## 5. Data-quality findings (programmatic audit of all 15 subjects)
- **Alignment:** for every subject, chest signal length == label length exactly (see `WESAD_SUBJECT_AUDIT.csv`).
- **No NaN, no Inf, no flat (zero-variance) channels** detected in any chest or wrist channel of any subject.
- **Per-subject readme caveats (qualitative):** S2 notes the RespiBAN temperature sensor was not fully
  attached throughout (chest `Temp` for S2 should be treated cautiously; the thesis does not rely on chest
  TEMP alone). Other read notes are contextual (e.g. S6 reported feeling relaxed during the protocol).
- Ground truth: study-protocol condition intervals are in `SX_quest.csv` (lines 2–4). The synchronised
  `label` channel in `SX.pkl` is used directly; questionnaire scores are **not** used as predictors.

## 6. Provenance
Structure audit script: `04_CODE/wesad_structure_audit.py`; raw per-subject records: `WESAD_RAW_AUDIT.jsonl`.
Reproducible with numpy only; no model was trained and no result was generated.
