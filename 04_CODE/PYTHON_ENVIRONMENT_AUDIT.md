# Python / Notebook Environment Audit (Phase 2.2)

**Purpose.** Discover a usable interpreter/kernel able to execute the *exact* SciPy feature-QC extractor
(`butter(..., output="sos")` + `sosfiltfilt`, `find_peaks`, `periodogram`) and generate the required QC
artifacts. Records every interpreter, kernel, and package source tested, and the selection outcome.
**No feature values, HRV percentages, or model metrics are produced here** (that requires SciPy, which is
unavailable — see Outcome).

**Audited:** 2026-07-26 · **Auditor:** execution agent (Phase 2.2) · **Constitution §2 / §13.1–13.2**

---

## 1. Execution context (important)

This session's shell is an **isolated Linux sandbox** (Ubuntu 22.04, `x86_64`). The project folder
`A:\Thesis` is **mounted** into that sandbox at `/sessions/.../mnt/Thesis/`, but the sandbox is a **separate
virtual machine from the student's Windows computer**. Consequently:

- The Windows **VS Code interpreter** that actually ran the notebook (`c:\users\khana\appdata\roaming\python\python314`,
  Python 3.14.0 — see §3) is **not reachable for process execution from the sandbox**. Only the mounted
  *files* are visible; no Windows process can be launched from here.
- There is no `.vscode/settings.json`, `.venv/`, `venv/`, `env/`, Conda environment, or Jupyter kernelspec
  present inside the mounted project (searched — none found).

## 2. Interpreters / kernels searched

| Location searched | Result |
|---|---|
| `which python` / `python3` (sandbox) | `/usr/bin/python`, `/usr/bin/python3` → **Python 3.10.12** |
| `.vscode/settings.json` | **absent** |
| `.venv/ venv/ env/ .conda/ site-packages` under `A:\Thesis` | **none found** |
| Conda / mamba / micromamba (`conda env list`) | **not installed** |
| Jupyter kernelspecs (`jupyter --paths`, `kernel.json`) | **jupyter not installed** in sandbox; none in project |
| Windows VS Code interpreter (from notebook metadata / run output) | Python **3.14.0**, numpy 2.5.1, scipy 1.18.0 — **on the Windows host, not executable from sandbox** |
| Cached wheels / existing `scipy*` on filesystem | none (only `sympy/…/scipy_nodes.py`, `pandas/…/scipy_sparse.py` — unrelated) |

## 3. Candidate interpreter tests

### Candidate 1 — sandbox CPython (the only *executable* interpreter here)
| Field | Value |
|---|---|
| `interpreter_path` | `/usr/bin/python3` |
| `python_version` | 3.10.12 |
| `numpy_version` | 2.2.6 (import OK) |
| `pandas_version` | 2.3.3 (import OK) |
| `scipy_version` | **MISSING** (`ModuleNotFoundError: No module named 'scipy'`) |
| `sklearn` | MISSING |
| `jupyter_available` | **No** (`nbclient`, `nbconvert`, `jupyter_core` all missing) |
| `selected_for_qc` | **No** — lacks SciPy (and Jupyter) required by the frozen extractor |
| `selection_reason` | Cannot run `sosfiltfilt` / `find_peaks` / `periodogram`; installing SciPy is blocked (§4) |

### Candidate 2 — Windows VS Code kernel (the one that "ran" the notebook)
| Field | Value |
|---|---|
| `interpreter_path` | `c:\users\khana\appdata\roaming\python\python314` (from the notebook's captured cell output) |
| `python_version` | 3.14.0 |
| `numpy_version` | 2.5.1 |
| `scipy_version` | 1.18.0 (present) |
| `pandas` | **MISSING** — the notebook crashed at `import pandas` (`ModuleNotFoundError`), which is why no output/DataFrame and **no files** were produced |
| `jupyter_available` | Ran via VS Code's Jupyter extension on the host |
| `selected_for_qc` | **Not usable from this session** — the Windows host cannot be driven for process execution from the isolated Linux sandbox |
| `selection_reason` | Only the mounted files are visible from the sandbox; no mechanism exists here to launch a process on the Windows interpreter |

## 4. Package-installation paths attempted (all blocked)

The sandbox has **allowlisted-only egress** through a proxy at `localhost:3128`; all package repositories are
refused:

| Method | Command | Result |
|---|---|---|
| pip (PyPI) | `pip install --break-system-packages scipy …` | `ProxyError … Tunnel connection failed: 403 Forbidden`; `No matching distribution found` |
| apt | `apt-get download python3-scipy` (candidate 1.8.0) | `403 Forbidden [IP: 127.0.0.1 3128]` |
| apt (root) | `sudo apt-get install python3-scipy` | no root (`no new privileges`); cannot elevate |
| conda | — | not installed |
| direct hosts | `curl` to pypi.org, files.pythonhosted.org, github.com, raw.githubusercontent.com, anaconda.org, deb.debian.org | all `000` (proxy refuses) |
| local wheel cache | filesystem search for `*.whl` (scipy/scikit) | none present |

This matches the pre-existing project record in `04_CODE/requirements.txt`
("scipy is NOT installable in the offline audit sandbox (pip egress blocked)") and **R24**.

## 5. Selected environment & outcome

- **`selected_for_qc`: NONE available in this session.** No executable interpreter reachable from the sandbox
  has SciPy, and SciPy cannot be installed (egress blocked, no root, no cached wheel). The one interpreter
  that has SciPy (the Windows VS Code Python 3.14) is on a separate machine and cannot be driven for process
  execution from here.
- **Constitution-compliant consequence:** the frozen extractor **must not** be replaced with a NumPy-only
  method (§ML-rules / Phase 2.2 §2.4), and **results may only be written after they are generated by
  executable code** (§ML-rule 15). Therefore the QC-artifact generation (`FEATURE_QC_RESULTS.csv`,
  `FEATURE_QC_SUBJECT_SUMMARY.csv`, `FEATURE_QC_FAILURES.csv`, `FEATURE_QC_RUN_METADATA.json`,
  `executed_FEATURE_QC.ipynb`) is **BLOCKED in this environment** and is **not fabricated**.
- **What was delivered instead (no fabrication):** the notebook was **repaired** (`FEATURE_QC.ipynb`) and a
  headless twin (`FEATURE_QC.py`) was generated so that a single run in **any SciPy-equipped interpreter**
  (the designated Google Colab runtime, or the student's Windows Python 3.14 once `pandas` is present)
  produces **all** required artifacts automatically, fails loudly on any archive/schema/row-count mismatch,
  audits **all 15 subjects**, and writes run/environment metadata. See `FEATURE_QC.ipynb` cell 0 for the
  run recipe.

## 6. Machine-readable summary

```json
{
  "session_shell": "isolated Linux sandbox (Ubuntu 22.04, x86_64); A:\\Thesis mounted read/write",
  "candidates": [
    {"interpreter_path": "/usr/bin/python3", "python_version": "3.10.12",
     "numpy_version": "2.2.6", "pandas_version": "2.3.3", "scipy_version": null,
     "jupyter_available": false, "selected_for_qc": false,
     "selection_reason": "scipy missing and uninstallable (egress blocked); no jupyter"},
    {"interpreter_path": "c:\\users\\khana\\appdata\\roaming\\python\\python314",
     "python_version": "3.14.0", "numpy_version": "2.5.1", "scipy_version": "1.18.0",
     "pandas_version": null, "jupyter_available": true, "selected_for_qc": false,
     "selection_reason": "on the Windows host; not process-executable from the isolated sandbox; also missing pandas at last run"}
  ],
  "package_install_blocked": true,
  "selected_for_qc": null,
  "qc_execution_status": "BLOCKED (no SciPy-capable interpreter reachable); artifacts NOT fabricated",
  "remediation": "run repaired FEATURE_QC.ipynb / FEATURE_QC.py in a SciPy+pandas environment (Colab)"
}
```
