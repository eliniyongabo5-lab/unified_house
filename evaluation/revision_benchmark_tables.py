#!/usr/bin/env python3
"""Rebuild reviewer-revision benchmark tables from saved benchmark_v4 outputs.

This script does not train models or alter benchmark_v4. It writes only the
revision table and its source/hash evidence record.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "evaluation" / "runs" / "benchmark_v4"
sys.path.insert(0, str(ROOT / "evaluation"))
from report_benchmarks import recompute  # noqa: E402

OUT_TEX = ROOT / "paper" / "revision_benchmark_tables.tex"
OUT_JSON = ROOT / "revision_2026-11-01" / "benchmark_evidence.json"

TASKS = {
    "slope": {"primary": "balanced_accuracy", "label": "Balanced accuracy"},
    "rock": {"primary": "rmse", "label": "RMSE (MPa)"},
    "settlement": {"primary": "rmse", "label": "RMSE (mm)"},
}
MODELS = (
    "E_shared_prior_gate", "F_independent_prior_gate", "D_shared_prior",
    "D_shared_weight_0.1", "D_shared_weight_0.5", "D_shared_weight_0.75",
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load_prediction(path: Path) -> dict[str, np.ndarray]:
    with np.load(path, allow_pickle=False) as data:
        return {name: np.asarray(data[name]) for name in data.files}


def summarize(values: list[float]) -> dict[str, float | int | None]:
    array = np.asarray(values, dtype=float)
    return {
        "mean": float(array.mean()),
        "sample_sd": float(array.std(ddof=1)) if len(array) > 1 else None,
        "n": len(array),
    }


def fmt(summary: dict[str, float | int | None], digits: int) -> str:
    def tex_number(value: float) -> str:
        formatted = f"{abs(value):.{digits}f}"
        return f"$-$" + formatted if value < 0 else formatted

    return f"{tex_number(summary['mean'])} ({tex_number(summary['sample_sd'])})"


def resolve_saved_path(raw_path: str) -> Path:
    """Resolve an absolute path recorded on another machine by its run suffix."""
    old_path = Path(raw_path)
    parts = old_path.parts
    marker = ("evaluation", "runs", "benchmark_v4")
    for index in range(len(parts) - len(marker) + 1):
        if tuple(parts[index:index + len(marker)]) == marker:
            candidate = ROOT.joinpath(*parts[index:]).resolve()
            if candidate.is_relative_to(RUN.resolve()) and candidate.is_file():
                return candidate
    raise FileNotFoundError(f"Cannot resolve saved prediction path: {raw_path}")


def main() -> None:
    OUT_TEX.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    evaluations_path = RUN / "evaluations.json"
    records = json.loads(evaluations_path.read_text(encoding="utf-8"))
    selected = [
        record for record in records
        if record["split_seed"] == 42
        and record["selection"] == "aggregate"
        and record["seed"] in (1, 2, 3, 4, 5)
        and record["model"] in MODELS
    ]
    by_key = {(r["model"], r["task"], r["seed"]): r for r in selected}
    expected = len(MODELS) * len(TASKS) * 5
    if len(by_key) != expected:
        raise ValueError(f"Expected {expected} aggregate records; found {len(by_key)}")

    sources: dict[str, dict[str, object]] = {}
    for key, record in by_key.items():
        path = resolve_saved_path(record["prediction_path"])
        arrays = load_prediction(path)
        metrics = recompute(record["task"], arrays["truth"], arrays["prediction"])
        for name, value in metrics.items():
            if abs(value - record["metrics"][name]) > 1e-6:
                raise ValueError(f"Metric mismatch for {key}, {name}")
        sources[str(path.relative_to(ROOT))] = {
            "sha256": sha256(path), "task": record["task"], "model": record["model"],
            "seed": record["seed"], "metrics_recomputed": metrics,
        }

    # Ensure comparisons use identical held-out rows and targets.
    for task in TASKS:
        baseline = load_prediction(resolve_saved_path(by_key[("E_shared_prior_gate", task, 1)]["prediction_path"]))
        for model in MODELS:
            for seed in range(1, 6):
                arrays = load_prediction(resolve_saved_path(by_key[(model, task, seed)]["prediction_path"]))
                if not np.array_equal(arrays["row_id"], baseline["row_id"]):
                    raise ValueError(f"Test row mismatch for {model}/{task}/{seed}")
                if not np.array_equal(arrays["truth"], baseline["truth"]):
                    raise ValueError(f"Test truth mismatch for {model}/{task}/{seed}")

    comparison: dict[str, dict[str, object]] = {}
    for task, meta in TASKS.items():
        metric = meta["primary"]
        e_values = [sources[str(resolve_saved_path(by_key[("E_shared_prior_gate", task, seed)]["prediction_path"]).relative_to(ROOT))]["metrics_recomputed"][metric] for seed in range(1, 6)]
        f_values = [sources[str(resolve_saved_path(by_key[("F_independent_prior_gate", task, seed)]["prediction_path"]).relative_to(ROOT))]["metrics_recomputed"][metric] for seed in range(1, 6)]
        comparison[task] = {
            "metric": metric,
            "E": summarize(e_values),
            "F": summarize(f_values),
            "paired_E_minus_F": summarize([e - f for e, f in zip(e_values, f_values)]),
        }

    weights = {
        "0.10": "D_shared_weight_0.1", "0.25": "D_shared_prior",
        "0.50": "D_shared_weight_0.5", "0.75": "D_shared_weight_0.75",
    }
    sensitivity: dict[str, object] = {}
    for weight, model in weights.items():
        metrics = {}
        for task, meta in TASKS.items():
            name = meta["primary"]
            values = [sources[str(resolve_saved_path(by_key[(model, task, seed)]["prediction_path"]).relative_to(ROOT))]["metrics_recomputed"][name] for seed in range(1, 6)]
            metrics[task] = {"metric": name, **summarize(values)}
        sensitivity[weight] = {"model": model, "metrics": metrics}

    calibration_path = RUN / "split_42" / "settlement_prior_calibration.json"
    calibration = json.loads(calibration_path.read_text(encoding="utf-8"))
    calibrated_path = RUN / "split_42" / "predictions" / "Calibrated_settlement_prior" / "settlement_train_only.npz"
    calibrated = load_prediction(calibrated_path)
    calibrated_metrics = recompute("settlement", calibrated["truth"], calibrated["prediction"])
    reference = load_prediction(resolve_saved_path(by_key[("E_shared_prior_gate", "settlement", 1)]["prediction_path"]))
    if not np.array_equal(calibrated["row_id"], reference["row_id"]):
        raise ValueError("Calibrated-prior settlement row IDs differ from E's held-out records")
    if not np.array_equal(calibrated["truth"], reference["truth"]):
        raise ValueError("Calibrated-prior settlement truth differs from E's held-out records")
    expected_calibrated = recompute("settlement", calibrated["truth"], calibrated["prediction"])
    saved_calibrated_record = next(
        r for r in records if r["split_seed"] == 42 and r["task"] == "settlement"
        and r["model"] == "Calibrated_settlement_prior" and r["selection"] == "train_only"
    )
    if saved_calibrated_record["n_test"] != len(calibrated["truth"]):
        raise ValueError("Calibrated-prior n_test disagrees with saved prediction length")
    for name, value in expected_calibrated.items():
        if abs(value - saved_calibrated_record["metrics"][name]) > 1e-6:
            raise ValueError(f"Calibrated-prior saved metric mismatch: {name}")
    sources[str(calibrated_path.relative_to(ROOT))] = {
        "sha256": sha256(calibrated_path), "model": "Calibrated_settlement_prior",
        "selection": "train_only", "n": len(calibrated["truth"]),
        "prior_valid_n": int(calibrated["prior_valid"].sum()),
        "metrics_recomputed": calibrated_metrics,
    }

    lines = [
        r"\begin{table}[htbp]", r"\centering", r"\ifrevisionmarks\color{blue}\fi",
        r"\caption{Independent gated-model control on split seed 42. Entries are mean (sample SD) across five paired initialization seeds. E and F use aggregate-validation checkpoints. RMSE differences are E minus F; lower is better.}",
        r"\label{tab:revision-benchmark-e-f-weight}", r"\footnotesize",
        r"\begin{tabularx}{\textwidth}{lXrrr}", r"\toprule",
        "Task & Metric & E & F & Paired E$-$F " + r"\\",
        r"\midrule",
    ]
    for task, meta in TASKS.items():
        item = comparison[task]
        digits = 4 if task == "slope" else 3
        lines.append(
            f"{task.title()} & {meta['label']} & {fmt(item['E'], digits)} & "
            f"{fmt(item['F'], digits)} & {fmt(item['paired_E_minus_F'], digits)} " + r"\\"
        )
    lines += [r"\bottomrule", r"\end{tabularx}", r"\end{table}", ""]
    lines += [
        r"\begin{table}[htbp]", r"\centering", r"\ifrevisionmarks\color{blue}\fi",
        r"\caption{Fixed prior-weight sensitivity for ungated shared model D on split seed 42. Entries are mean (sample SD) across five initialization seeds. Slope entries are balanced accuracy (higher is better); rock and settlement entries are RMSE in MPa and mm (lower is better). Weights were predeclared; no weight is selected from test performance.}",
        r"\label{tab:revision-weight}", r"\footnotesize",
        r"\begin{tabularx}{\textwidth}{lXXXX}", r"\toprule",
        "Task & $\\lambda=0.10$ & $\\lambda=0.25$ & $\\lambda=0.50$ & $\\lambda=0.75$ " + r"\\",
        r"\midrule",
    ]
    for task, meta in TASKS.items():
        items = [sensitivity[w]["metrics"][task] for w in weights]
        digits = 4 if task == "slope" else 3
        cells = " & ".join(fmt(item, digits) for item in items)
        lines.append(f"{task.title()} & {cells} " + r"\\")
    lines += [
        r"\bottomrule", r"\end{tabularx}", r"\end{table}",
    ]
    OUT_TEX.write_text("\n".join(lines) + "\n", encoding="utf-8")

    protocol_path = RUN / "protocol.json"
    benchmark_protocol_path = ROOT / "evaluation" / "runs" / "BENCHMARK_PROTOCOL.md"
    evidence = {
        "run": "evaluation/runs/benchmark_v4", "split_seed": 42,
        "selection": "aggregate", "seeds": [1, 2, 3, 4, 5],
        "metric_source": "Metrics independently recomputed from saved NPZ test truth/prediction arrays using evaluation/report_benchmarks.py::recompute; all agree with evaluations.json within 1e-6.",
        "checkpoint_protocol": "Aggregate-validation checkpoint: one saved aggregate snapshot per model and seed. E and F share the protocol except shared versus independent trunk. Fixed-weight sensitivity is the ungated D model at fixed prior weights 0.10, 0.25, 0.50, and 0.75.",
        "E_vs_F": comparison, "fixed_prior_weight_sensitivity": sensitivity,
        "sources": sources,
        "sha256": {
            "evaluations.json": sha256(evaluations_path), "protocol.json": sha256(protocol_path),
            "evaluation/runs/BENCHMARK_PROTOCOL.md": sha256(benchmark_protocol_path),
            "source_snapshot/benchmark_neural.py": sha256(RUN / "source_snapshot" / "benchmark_neural.py"),
            "source_snapshot/run_benchmarks.py": sha256(RUN / "source_snapshot" / "run_benchmarks.py"),
            "split_42/settlement_prior_calibration.json": sha256(calibration_path),
        },
        "limitations": [
            "Test results are exploratory because the data were previously inspected.",
            "Only split seed 42 is summarized here; no significance tests are performed.",
            "The prior calibration is train-only, but this held-out assessment does not establish external validity or target provenance.",
        ],
        "calibrated_prior_table_context": {
            "train_only_fit": calibration, "heldout_metrics_recomputed": calibrated_metrics,
            "heldout_n": len(calibrated["truth"]),
            "row_ids_and_truth_match_E_settlement": True,
        },
        "tables": ["tab:revision-benchmark-e-f-weight", "tab:revision-weight"],
    }
    OUT_JSON.write_text(json.dumps(evidence, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
