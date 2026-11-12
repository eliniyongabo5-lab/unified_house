# Unified House: code and data

Reproducibility repository for geotechnics-4647219, *Parameter Sharing and Prior Fusion for Slope Stability, Intact-Rock UCS, and Shallow-Foundation Settlement*.

This repository contains the actual input tables, preprocessing/training/evaluation code, saved checkpoints, predictions, split records, and analysis used in the revised manuscript. Dataset citations are in [DATA_SOURCES.md](DATA_SOURCES.md).

**Third-round revision (November 2026).** All experiments were rerun after two data corrections: slope records with unit weight above 30 kN/m³ or height above 300 m are excluded, and the settlement task now uses 189 field-measured settlements of shallow foundations (Shahin 2003, Appendix A) with site-grouped partitions. The previous settlement CSV was withdrawn because its targets reproduce the elastic formula used as the prior. Results from earlier versions remain available in the Git history only. The manuscript LaTeX and reviewer correspondence are supplied separately.

## Setup

Use Python 3.12:

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## Recompute the revision tables without training

```sh
.venv/bin/python evaluation/settlement_provenance_check.py
.venv/bin/python evaluation/revision_descriptive_stats.py
.venv/bin/python evaluation/revision_benchmark_tables.py
.venv/bin/python evaluation/render_monotone_results.py
```

These independently check the retained rows and saved predictions and write the three added LaTeX tables under `paper/`. Descriptive and benchmark evidence records are written under `revision_2026-11-01/`. Generated manuscript fragments are ignored by Git; the complete manuscript is provided in the separate LaTeX submission ZIP.

## Saved experiments

- `evaluation/runs/corrected_v2`: configurations A-E, five seeds and frozen split 42.
- `evaluation/runs/benchmark_v4`: extended independent gated comparison, fixed-prior sensitivity, calibrated-prior control, and proposal benchmark records. The historical and extended checkpoint policies are distinguished in the manuscript and [protocol](evaluation/runs/BENCHMARK_PROTOCOL.md).
- `evaluation/runs/monotone_v2`: 20 matched E/F control and G/H constrained-variant fits, five seeds, with all fitting finished before held-out scoring. Includes training histories, model states, predictions, perturbation checks, and grid/derivative diagnostics.

`codebase/monotone_revision.py` implements the added slope-direction constraints. It refuses to overwrite an existing `monotone_v2` folder. The saved results can be checked with the commands above without retraining. The original E predictions are checked against the historical run.

## Fresh training

Use a separate clone/workspace so the supplied saved records remain intact. The historical runner is `codebase/revised_experiments.py` (`--prepare`, then `--run --seeds 1 2 3 4 5`); these commands replace its output folder. The extended runner is `codebase/run_benchmarks.py --phase all`; see its protocol and resume safeguards. The constrained experiment is `codebase/monotone_revision.py` and requires its output folder to be absent.

Classical and neural controls are retained even where they outperform the proposed models. The settlement targets are field measurements compiled from published case histories; no new independent field-validation campaign is claimed.
