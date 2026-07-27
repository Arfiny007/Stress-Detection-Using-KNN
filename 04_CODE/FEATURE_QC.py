#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WESAD FEATURE_QC — exact frozen extractor, ALL-15-subject QC artifact generator (Phase 2.2).

This is the headless twin of 04_CODE/FEATURE_QC.ipynb (identical scientific method). It exists because
SciPy cannot be installed in the offline audit sandbox (pip egress blocked; see PYTHON_ENVIRONMENT_AUDIT.md
and R24). Run it in ANY SciPy+pandas environment (Google Colab, or the student's Windows Python once
`pandas` is installed):

    python FEATURE_QC.py --root "A:/Thesis"
    # or set WESAD_ZIP / WINDOW_INDEX / OUT_DIR explicitly; in Colab pass --root /content/Thesis

It DOES NOT train any classifier and produces NO classification metric (Phase 2.2 §6 prohibition).
It fails loudly on a missing archive, a schema mismatch, a wrong window-index row count, or an
out-of-range window, and writes every required artifact automatically:

    FEATURE_QC_RESULTS.csv          (exactly 535 per-window rows)
    FEATURE_QC_SUBJECT_SUMMARY.csv  (exactly 15 rows)
    FEATURE_QC_FAILURES.csv         (one row per failed modality/window; header-only if none)
    FEATURE_QC_RUN_METADATA.json    (run/env metadata + pre-registered fixed values)

Extractor is aligned line-for-line with FEATURE_SPECIFICATION.csv / PREPROCESSING_SPECIFICATION.md
(Phase 2.2 freeze): SOS zero-phase filters (butter output='sos' + sosfiltfilt), Pan-Tompkins-lite
R-peak detection, physiological RR bounds, 21-peak/20-RR HRV quality gate, EDA/TEMP/RESP statistics.
"""

import os, re, sys, json, time, pickle, zipfile, argparse, platform, hashlib
from datetime import datetime, timezone

import numpy as np
import pandas as pd
from scipy.signal import butter, sosfiltfilt, find_peaks, periodogram
import scipy

# --------------------------------------------------------------------------------------
# FIXED CONSTANTS (set a priori, label-independent) — Phase 2.2 §4 frozen extractor
# --------------------------------------------------------------------------------------
FS = 700.0                       # chest RespiBAN sampling rate (Hz), verified from archive
W_SAMPLES = int(60 * FS)         # 42000 samples = 60 s window
HRV_FAILURE_THRESHOLD_PCT = 30   # pre-registered accuracy-independent HRV fallback threshold
MIN_R_PEAKS = 21                 # >=21 accepted R-peaks required for a valid HRV window
MIN_RR = 20                      # >=20 accepted RR intervals required
HR_LOW, HR_HIGH = 40.0, 180.0    # strict physiological mean-HR bounds (bpm)
RR_LOW_MS, RR_HIGH_MS = 300.0, 2000.0
RPEAK_HEIGHT_FACTOR = 0.35       # find_peaks height = 0.35*mean(MWI); carried from the pre-registered
                                 # spec (Phase 2.2 §4 did not restate it) — flagged for supervisor confirm.
CORE_FEATURE_IDS = ["F01", "F02", "F03", "F04", "F05", "F06", "F07", "F09", "F10", "F11", "F12"]
HRV_FEATURE_IDS = ["F01", "F02", "F03", "F04"]
EDA_FEATURE_IDS = ["F05", "F06", "F07"]
TEMP_FEATURE_IDS = ["F09", "F10"]
RESP_FEATURE_IDS = ["F11", "F12"]

WESAD_SHA256_EXPECTED = "5e15d2606adf16d819ba535c1786d92e94bae5ff5392f7ae01fb63f9938fd71c"
SUBJECTS_EXPECTED = 15
WINDOW_INDEX_ROWS = 535
DIAG_SUBJECTS = ["S2", "S9", "S17"]   # detailed diagnostics printed for these


# --------------------------------------------------------------------------------------
# EXACT frozen extractor (SOS zero-phase filters; per-window; fixed constants only)
# --------------------------------------------------------------------------------------
def sos_bandpass(x, lo, hi, order=3):
    sos = butter(order, [lo, hi], btype="bandpass", fs=FS, output="sos")
    return sosfiltfilt(sos, x)


def detect_rpeaks(ecg):
    f = sos_bandpass(ecg, 5.0, 15.0, 3)
    d = np.diff(f, prepend=f[0])
    sq = d * d
    win = int(0.150 * FS)                                   # 150 ms MWI = 105 samples
    mwi = np.convolve(sq, np.ones(win) / win, mode="same")
    height = RPEAK_HEIGHT_FACTOR * np.mean(mwi)
    peaks, _ = find_peaks(mwi, distance=int(0.40 * FS), height=height)   # 0.40 s = 280 samples
    return peaks


def hrv_features(ecg):
    """Returns (feats_or_None, diag). None => HRV invalid => F01-F04 NaN (window retained)."""
    peaks = detect_rpeaks(ecg)
    n_peaks = int(len(peaks))
    diag = {"accepted_r_peaks": n_peaks, "accepted_rr_intervals": 0, "rejected_rr_intervals": 0}
    if n_peaks < 2:
        return None, diag
    rr = np.diff(peaks) / FS * 1000.0                       # ms
    keep = (rr >= RR_LOW_MS) & (rr <= RR_HIGH_MS)
    diag["rejected_rr_intervals"] = int((~keep).sum())
    rr = rr[keep]
    diag["accepted_rr_intervals"] = int(len(rr))
    # Group-level ECG/HRV quality gate (Phase 2.2 §4): >=21 peaks AND >=20 RR AND 40<HR<180
    if n_peaks < MIN_R_PEAKS or len(rr) < MIN_RR:
        return None, diag
    mean_hr = 60000.0 / np.mean(rr)
    if not (HR_LOW < mean_hr < HR_HIGH):
        return None, diag
    dif = np.diff(rr)
    feats = {
        "mean_hr_bpm": float(mean_hr),
        "sdnn_ms": float(np.std(rr, ddof=1)),                       # ddof=1
        "rmssd_ms": float(np.sqrt(np.mean(dif ** 2))),
        "pnn50_percent": float(100.0 * np.sum(np.abs(dif) > 50.0) / len(dif)),  # denom = len(diff(rr))
    }
    return feats, diag


def eda_features(eda):
    std = float(np.std(eda))                                # ddof=0
    if std <= 1e-6:
        return None
    t = np.arange(len(eda)) / FS
    return {"eda_mean": float(np.mean(eda)), "eda_std": std, "eda_slope": float(np.polyfit(t, eda, 1)[0])}


def temp_features(temp):
    k = int(1.0 * FS)                                       # 700-sample moving average
    sm = np.convolve(temp, np.ones(k) / k, mode="valid")    # shortened 'valid' series
    tmean = float(np.mean(sm))
    if not (20.0 < tmean < 45.0):
        return None
    t = np.arange(len(sm)) / FS                             # time axis matches the 'valid' array
    return {"temp_mean": tmean, "temp_slope": float(np.polyfit(t, sm, 1)[0])}   # mean & slope on SAME smoothed series


def resp_features(resp):
    f = sos_bandpass(resp, 0.10, 0.50, 3)
    std = float(np.std(f))                                  # ddof=0, on the filtered signal
    if std <= 1e-6:
        return None
    fr, pxx = periodogram(f, fs=FS)
    band = (fr >= 0.10) & (fr <= 0.50)
    if not band.any():
        return None
    rate = float(fr[band][np.argmax(pxx[band])] * 60.0)
    if not (6.0 <= rate <= 30.0):                           # inclusive (Phase 2.2 §4)
        return None
    return {"resp_rate_bpm": rate, "resp_std": std}


# --------------------------------------------------------------------------------------
# Paths / archive helpers (fail loudly)
# --------------------------------------------------------------------------------------
def resolve_paths():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.environ.get("THESIS_ROOT", ""))
    ap.add_argument("--wesad-zip", default=os.environ.get("WESAD_ZIP", ""))
    ap.add_argument("--window-index", default=os.environ.get("WINDOW_INDEX", ""))
    ap.add_argument("--out-dir", default=os.environ.get("OUT_DIR", ""))
    ap.add_argument("--skip-hash", action="store_true",
                    help="skip the (slow) SHA-256 recompute; the expected value is still recorded")
    a, _ = ap.parse_known_args()

    root = a.root
    if not root:
        for cand in (r"A:\Thesis", "/content/Thesis", os.getcwd(),
                     os.path.dirname(os.path.dirname(os.path.abspath(__file__)))):
            if os.path.isdir(os.path.join(cand, "01_SOURCE_MATERIALS")):
                root = cand
                break
    wesad_zip = a.wesad_zip or os.path.join(root, "01_SOURCE_MATERIALS", "WESAD_ARCHIVE", "WESAD.zip")
    window_index = a.window_index or os.path.join(root, "03_RESEARCH_DESIGN", "WESAD_WINDOW_INDEX.csv")
    out_dir = a.out_dir or os.path.join(root, "04_CODE")
    return root, wesad_zip, window_index, out_dir, a.skip_hash


def sha256_of(path, skip=False):
    if skip:
        return None
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


# --------------------------------------------------------------------------------------
# Main QC
# --------------------------------------------------------------------------------------
def main():
    root, wesad_zip, window_index, out_dir, skip_hash = resolve_paths()
    run_start_iso = datetime.now(timezone.utc).isoformat()
    print("python", sys.version.split()[0], "| numpy", np.__version__,
          "| pandas", pd.__version__, "| scipy", scipy.__version__)
    print("root       :", root)
    print("wesad_zip  :", wesad_zip)
    print("window_idx :", window_index)
    print("out_dir    :", out_dir)

    # ---- fail-loud preconditions -----------------------------------------------------
    if not os.path.isfile(wesad_zip):
        raise FileNotFoundError(f"WESAD archive not found: {wesad_zip}")
    if not os.path.isfile(window_index):
        raise FileNotFoundError(f"Window index not found: {window_index}")
    os.makedirs(out_dir, exist_ok=True)

    idx = pd.read_csv(window_index)
    idx = idx[idx["accepted"].astype(str).str.lower() == "true"].reset_index(drop=True)
    if len(idx) != WINDOW_INDEX_ROWS:
        raise ValueError(f"Window index has {len(idx)} accepted rows; expected {WINDOW_INDEX_ROWS}.")
    subjects = sorted(idx["subject_id"].unique(), key=lambda s: int(s[1:]))
    if len(subjects) != SUBJECTS_EXPECTED:
        raise ValueError(f"Found {len(subjects)} subjects; expected {SUBJECTS_EXPECTED}: {subjects}")

    wesad_sha256 = sha256_of(wesad_zip, skip_hash)
    if wesad_sha256 is not None and wesad_sha256 != WESAD_SHA256_EXPECTED:
        raise ValueError(f"WESAD.zip SHA-256 mismatch:\n got     {wesad_sha256}\n expected {WESAD_SHA256_EXPECTED}")

    zf = zipfile.ZipFile(wesad_zip)
    pkl_map = {re.search(r"/S(\d+)/S\d+\.pkl$", n).group(1): n
               for n in zf.namelist() if re.search(r"/S\d+/S\d+\.pkl$", n)}

    results_rows, failure_rows, subject_rows = [], [], []

    for subj in subjects:
        sid = subj[1:]
        if sid not in pkl_map:
            raise KeyError(f"No pickle for subject {subj} in archive.")
        d = pickle.load(zf.open(pkl_map[sid]), encoding="latin1")
        chest = d["signal"]["chest"]
        for ch in ("ECG", "EDA", "Temp", "Resp"):
            if ch not in chest:
                raise KeyError(f"{subj}: chest channel '{ch}' missing (schema mismatch).")
        ecg = np.asarray(chest["ECG"]).reshape(-1)
        eda = np.asarray(chest["EDA"]).reshape(-1)
        temp = np.asarray(chest["Temp"]).reshape(-1)
        resp = np.asarray(chest["Resp"]).reshape(-1)
        n = len(ecg)

        srows = idx[idx["subject_id"] == subj]
        s_runtime = 0.0
        for _, r in srows.iterrows():
            s0, s1 = int(r["start_sample"]), int(r["end_sample_exclusive"])
            if s1 > n or s0 < 0 or s1 <= s0:
                raise ValueError(f"{subj} window {r['window_id']} out of range [{s0},{s1}) vs signal len {n}.")
            if (s1 - s0) != W_SAMPLES:
                raise ValueError(f"{subj} window {r['window_id']} length {(s1 - s0)} != {W_SAMPLES}.")
            t0 = time.time()
            h, diag = hrv_features(ecg[s0:s1])
            e = eda_features(eda[s0:s1])
            tp = temp_features(temp[s0:s1])
            rp = resp_features(resp[s0:s1])
            dt = time.time() - t0
            s_runtime += dt

            hrv_valid = h is not None
            eda_fail, temp_fail, resp_fail = e is None, tp is None, rp is None
            row = {
                "window_id": int(r["window_id"]), "subject_id": subj,
                "original_label": int(r["original_label"]), "binary_label": r["binary_label"],
                "hrv_valid": bool(hrv_valid),
                "accepted_r_peaks": diag["accepted_r_peaks"],
                "accepted_rr_intervals": diag["accepted_rr_intervals"],
                "rejected_rr_intervals": diag["rejected_rr_intervals"],
                "mean_hr_bpm": h["mean_hr_bpm"] if hrv_valid else np.nan,
                "sdnn_ms": h["sdnn_ms"] if hrv_valid else np.nan,
                "rmssd_ms": h["rmssd_ms"] if hrv_valid else np.nan,
                "pnn50_percent": h["pnn50_percent"] if hrv_valid else np.nan,
                "eda_mean": e["eda_mean"] if not eda_fail else np.nan,
                "eda_std": e["eda_std"] if not eda_fail else np.nan,
                "eda_slope": e["eda_slope"] if not eda_fail else np.nan,
                "temp_mean": tp["temp_mean"] if not temp_fail else np.nan,
                "temp_slope": tp["temp_slope"] if not temp_fail else np.nan,
                "resp_rate_bpm": rp["resp_rate_bpm"] if not resp_fail else np.nan,
                "resp_std": rp["resp_std"] if not resp_fail else np.nan,
                "eda_failure": bool(eda_fail), "temp_failure": bool(temp_fail), "resp_failure": bool(resp_fail),
                "window_runtime_seconds": round(dt, 6),
            }
            results_rows.append(row)

            wid = int(r["window_id"])
            if not hrv_valid:
                reason = ("fewer than 2 R-peaks" if diag["accepted_r_peaks"] < 2 else
                          f"peaks<{MIN_R_PEAKS} or RR<{MIN_RR} or mean_HR outside ({HR_LOW},{HR_HIGH})")
                failure_rows.append({"window_id": wid, "subject_id": subj, "modality": "ECG_HRV",
                                     "failure_reason": reason, "affected_feature_ids": "|".join(HRV_FEATURE_IDS),
                                     "full_window_retained": True})
            if eda_fail:
                failure_rows.append({"window_id": wid, "subject_id": subj, "modality": "EDA",
                                     "failure_reason": "flat EDA (std<=1e-6)",
                                     "affected_feature_ids": "|".join(EDA_FEATURE_IDS), "full_window_retained": True})
            if temp_fail:
                failure_rows.append({"window_id": wid, "subject_id": subj, "modality": "TEMP",
                                     "failure_reason": "smoothed temp_mean outside (20,45) degC",
                                     "affected_feature_ids": "|".join(TEMP_FEATURE_IDS), "full_window_retained": True})
            if resp_fail:
                failure_rows.append({"window_id": wid, "subject_id": subj, "modality": "RESP",
                                     "failure_reason": "flat filtered RESP or rate outside [6,30] bpm",
                                     "affected_feature_ids": "|".join(RESP_FEATURE_IDS), "full_window_retained": True})

        sdf = pd.DataFrame([r for r in results_rows if r["subject_id"] == subj])
        n_win = len(sdf)
        hrv_ok = int(sdf["hrv_valid"].sum())
        hr_ok = sdf.loc[sdf["hrv_valid"], "mean_hr_bpm"]
        subject_rows.append({
            "subject_id": subj, "accepted_windows": n_win,
            "hrv_success_windows": hrv_ok, "hrv_failed_windows": n_win - hrv_ok,
            "hrv_missing_percent": round(100.0 * (n_win - hrv_ok) / n_win, 2) if n_win else np.nan,
            "median_hr_bpm": round(float(hr_ok.median()), 2) if len(hr_ok) else np.nan,
            "minimum_hr_bpm": round(float(hr_ok.min()), 2) if len(hr_ok) else np.nan,
            "maximum_hr_bpm": round(float(hr_ok.max()), 2) if len(hr_ok) else np.nan,
            "rejected_rr_intervals": int(sdf["rejected_rr_intervals"].sum()),
            "windows_below_peak_threshold": int((sdf["accepted_r_peaks"] < MIN_R_PEAKS).sum()),
            "eda_failures": int(sdf["eda_failure"].sum()),
            "temperature_failures": int(sdf["temp_failure"].sum()),
            "respiration_failures": int(sdf["resp_failure"].sum()),
            "runtime_seconds": round(s_runtime, 3),
        })
        print(f"  {subj}: windows={n_win} hrv_ok={hrv_ok} "
              f"hrv_missing%={subject_rows[-1]['hrv_missing_percent']} runtime_s={subject_rows[-1]['runtime_seconds']}")

    # ---- assemble & save -------------------------------------------------------------
    results = pd.DataFrame(results_rows)
    summary = pd.DataFrame(subject_rows)
    failures = pd.DataFrame(failure_rows, columns=["window_id", "subject_id", "modality",
                                                   "failure_reason", "affected_feature_ids", "full_window_retained"])
    if len(results) != WINDOW_INDEX_ROWS:
        raise ValueError(f"Results has {len(results)} rows; expected {WINDOW_INDEX_ROWS}.")
    if len(summary) != SUBJECTS_EXPECTED:
        raise ValueError(f"Subject summary has {len(summary)} rows; expected {SUBJECTS_EXPECTED}.")

    results.to_csv(os.path.join(out_dir, "FEATURE_QC_RESULTS.csv"), index=False)
    summary.to_csv(os.path.join(out_dir, "FEATURE_QC_SUBJECT_SUMMARY.csv"), index=False)
    failures.to_csv(os.path.join(out_dir, "FEATURE_QC_FAILURES.csv"), index=False)  # header-only if empty

    # ---- pre-registered HRV gate (extraction-quality only; never labels/accuracy) ----
    worst_pct = float(summary["hrv_missing_percent"].max())
    worst_subj = str(summary.loc[summary["hrv_missing_percent"].idxmax(), "subject_id"])
    fallback = worst_pct > HRV_FAILURE_THRESHOLD_PCT
    final_features = ([f for f in CORE_FEATURE_IDS if f not in HRV_FEATURE_IDS] if fallback else list(CORE_FEATURE_IDS))

    meta = {
        "wesad_path": wesad_zip,
        "wesad_sha256": wesad_sha256 if wesad_sha256 is not None else WESAD_SHA256_EXPECTED,
        "wesad_sha256_expected": WESAD_SHA256_EXPECTED,
        "wesad_sha256_verified_this_run": bool(wesad_sha256 == WESAD_SHA256_EXPECTED) if wesad_sha256 else False,
        "window_index_path": window_index,
        "window_index_rows": int(len(idx)),
        "subjects_expected": SUBJECTS_EXPECTED,
        "subjects_processed": int(len(summary)),
        "python_executable": sys.executable,
        "python_version": sys.version.split()[0],
        "platform": platform.platform(),
        "numpy_version": np.__version__,
        "pandas_version": pd.__version__,
        "scipy_version": scipy.__version__,
        "notebook_run_timestamp": run_start_iso,
        "run_finished_timestamp": datetime.now(timezone.utc).isoformat(),
        "core_feature_ids": CORE_FEATURE_IDS,
        "hrv_failure_threshold_percent": HRV_FAILURE_THRESHOLD_PCT,
        "maximum_subject_hrv_missing_percent": round(worst_pct, 2),
        "maximum_failure_subject": worst_subj,
        "hrv_fallback_triggered": bool(fallback),
        "final_included_feature_ids": final_features,
        "rpeak_height_factor": RPEAK_HEIGHT_FACTOR,
        "classifier_trained": False,
        "model_metrics_generated": False,
    }
    with open(os.path.join(out_dir, "FEATURE_QC_RUN_METADATA.json"), "w") as f:
        json.dump(meta, f, indent=2)

    # ---- detailed S2/S9/S17 diagnostics ----------------------------------------------
    print("\n=== Detailed diagnostics: S2 / S9 / S17 ===")
    with pd.option_context("display.max_columns", None, "display.width", 200):
        print(summary[summary["subject_id"].isin(DIAG_SUBJECTS)].to_string(index=False))
        for s in DIAG_SUBJECTS:
            sub = results[results["subject_id"] == s]
            print(f"\n-- {s}: first 5 windows --")
            print(sub.head(5).to_string(index=False))

    print("\n=== HRV gate ===")
    print(f"max subject HRV-missing: {worst_pct:.2f}% at {worst_subj} "
          f"(threshold {HRV_FAILURE_THRESHOLD_PCT}%)")
    print("DECISION:", "DROP F01-F04 for ALL subjects (fallback)" if fallback
          else "KEEP full 11-feature core F01-F07,F09-F12")
    print("final_included_feature_ids:", final_features)
    print("\nArtifacts written to:", out_dir)
    print("classifier_trained = False ; model_metrics_generated = False")


if __name__ == "__main__":
    main()
