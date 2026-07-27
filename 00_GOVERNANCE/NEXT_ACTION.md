# Next Action

**Updated:** 2026-07-26

## Immediate next step (one concrete action)
**Run the repaired `04_CODE/FEATURE_QC.ipynb` (or `04_CODE/FEATURE_QC.py`) in a SciPy environment (Google
Colab, or the student's Windows Python once `pandas` is installed) to generate the four feature-QC artifacts.**
Upload `WESAD.zip`, set `THESIS_ROOT` in the config cell, Run All. The run auto-writes
`FEATURE_QC_RESULTS.csv` (535 rows), `FEATURE_QC_SUBJECT_SUMMARY.csv` (15 rows), `FEATURE_QC_FAILURES.csv`, and
`FEATURE_QC_RUN_METADATA.json`, prints the S2/S9/S17 diagnostics, and records the pre-registered 30 % HRV
fallback decision. To also produce the executed notebook:
`jupyter nbconvert --to notebook --execute --output executed_FEATURE_QC.ipynb FEATURE_QC.ipynb`.

## Then
Paste the S2/S9/S17 rows into `FEATURE_FEASIBILITY_AUDIT.md` §6, confirm the `final_included_feature_ids` from
`FEATURE_QC_RUN_METADATA.json`, close R24/R25 (and confirm the `find_peaks` height rule), then **submit the
fully closed Phase 2 package for external supervisor certification.**

## Not authorized yet (awaiting certification)
Model training, hyperparameter search, metrics, and any performance result — **do not begin Phase 3** until
the external supervisor certifies this Phase 2 package **and** the feature-QC artifacts exist.

## Owner
Student author (runs the Colab feature-QC; confirms the height rule; confirms provisional deadlines R01 and
deployment requirement R12); external thesis supervisor (certifies the closed Phase 2 package).
