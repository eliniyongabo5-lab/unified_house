"""Audit saved monotone-revision predictions and render its compact paper tables."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from sklearn.metrics import balanced_accuracy_score, mean_squared_error, roc_auc_score

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "evaluation" / "runs"
MONO = RUNS / "monotone_v2"
CONTROL = RUNS / "corrected_v2" / "E_shared_prior_gate"
OUT = ROOT / "paper" / "monotone_results_table.tex"
MODELS = ["E_control", "F_control", "G_monotone_shared", "H_monotone_independent"]
TASKS = ["slope", "rock", "settlement"]
SEEDS = [1, 2, 3, 4, 5]


def load_npz(path):
    with np.load(path, allow_pickle=False) as z:
        return {k: z[k].copy() for k in z.files}


def rmse(y, p):
    return float(np.sqrt(mean_squared_error(y, p)))


def mean_sd(values):
    return float(np.mean(values)), float(np.std(values, ddof=1))


def fmt(values, digits=3):
    m, s = mean_sd(values)
    return f"{m:.{digits}f} $\\pm$ {s:.{digits}f}"


def main():
    summary = json.loads((MONO / "summary.json").read_text())
    protocol = json.loads((MONO / "protocol.json").read_text())
    assert protocol["split_seed"] == 42 and protocol["seeds"] == SEEDS
    rows = {}
    checked = 0
    e_maxdiff = {t: 0.0 for t in TASKS}
    for model in MODELS:
        rows[model] = {t: [] for t in TASKS}
        for seed in SEEDS:
            for task in TASKS:
                path = MONO / model / f"seed_{seed}" / f"predictions_{task}.npz"
                d = load_npz(path)
                assert set(("row_id", "truth", "prediction")) <= d.keys(), path
                if model == "E_control":
                    old = load_npz(CONTROL / f"seed_{seed}" / f"predictions_{task}.npz")
                    assert np.array_equal(d["row_id"], old["row_id"]), (seed, task, "E row IDs")
                    assert np.array_equal(d["truth"], old["truth"]), (seed, task, "E truth")
                    delta = float(np.max(np.abs(d["prediction"] - old["prediction"])))
                    e_maxdiff[task] = max(e_maxdiff[task], delta)
                    assert delta <= 1e-6, (seed, task, delta)
                # Cross-model test row IDs and truths must be identical within task/seed.
                # Recomputed scalar metrics from immutable prediction arrays.
                y, p = d["truth"], d["prediction"]
                if task == "slope":
                    metrics = {"accuracy": float(np.mean((p >= .5) == y)),
                               "balanced_accuracy": float(balanced_accuracy_score(y, p >= .5)),
                               "auc": float(roc_auc_score(y, p))}
                else:
                    metrics = {"rmse": rmse(y, p)}
                rows[model][task].append((d, metrics))
                checked += 1

    # Verify split identity/truth against E and independently summarize metrics.
    cross_model = 0
    recomputed = {}
    for model in MODELS:
        recomputed[model] = {}
        for task in TASKS:
            entries = rows[model][task]
            recomputed[model][task] = {}
            for metric in entries[0][1]:
                vals = [e[1][metric] for e in entries]
                mean, sd = mean_sd(vals)
                recomputed[model][task][metric] = {"mean": mean, "sd": sd}
                smetric = "roc_auc" if metric == "auc" else metric
                saved = summary["metrics"][model][task][smetric]
                assert np.isclose(mean, saved["mean"], rtol=0, atol=1e-12)
                assert np.isclose(sd, saved["sd"], rtol=0, atol=1e-12)
            for seedix, (d, _) in enumerate(entries):
                ed = rows["E_control"][task][seedix][0]
                assert np.array_equal(d["row_id"], ed["row_id"])
                assert np.array_equal(d["truth"], ed["truth"])
                cross_model += 1

    # Verify paired differences directly from the five seedwise predictions.
    paired_checks = {}
    contrasts = [("G_monotone_shared", "E_control"),
                 ("H_monotone_independent", "F_control"),
                 ("G_monotone_shared", "H_monotone_independent")]
    for left, right in contrasts:
        label = left + "-" + right
        paired_checks[label] = {}
        for task, metric in [("slope", "balanced_accuracy"), ("rock", "rmse"), ("settlement", "rmse")]:
            diffs = [a[1][metric] - b[1][metric]
                     for a, b in zip(rows[left][task], rows[right][task])]
            mean, sd = mean_sd(diffs)
            saved = summary["paired_differences"][label][task]
            assert np.isclose(mean, saved["mean"], rtol=0, atol=1e-12)
            assert np.isclose(sd, saved["sd"], rtol=0, atol=1e-12)
            paired_checks[label][task] = {"mean": mean, "sd": sd}

    grid = summary["grids"]
    assert len(grid) == 10
    grid_totals = {}
    for variant in ("G_monotone_shared", "H_monotone_independent"):
        items = [v for k, v in grid.items() if k.startswith(variant + "/")]
        assert len(items) == 5
        grid_totals[variant] = {}
        for mode in ("prior_disabled", "observed_prior_mask"):
            counts = {"context_seed_cases": sum(v[mode]["contexts"] for v in items),
                      "grid_points_per_context": items[0][mode]["grid_points_per_context"],
                      "total_grid_points": sum(v[mode]["contexts"] * v[mode]["grid_points_per_context"] for v in items),
                      "cohesion_comparisons": sum(v[mode]["cohesion_comparisons"] for v in items),
                      "cohesion_violations": sum(v[mode]["cohesion_violations"] for v in items),
                      "friction_comparisons": sum(v[mode]["friction_comparisons"] for v in items),
                      "friction_violations": sum(v[mode]["friction_violations"] for v in items)}
            assert counts["cohesion_violations"] == counts["friction_violations"] == 0
            assert all(v["neural_partial_derivatives"]["negative_derivatives"] == 0
                       for v in items)
            grid_totals[variant][mode] = counts

    diagnostic_counts = {}
    for model in MODELS:
        diagnostic_counts[model] = {}
        for feature in ("cohesion_kPa", "friction_angle_deg"):
            v = 0
            n = 0
            for seed in SEEDS:
                test = json.loads((MONO / model / f"seed_{seed}" / "test_metrics.json").read_text())
                diag = test["tasks"]["slope"]["diagnostics"][feature]
                v += diag["violations"]
                n += diag["n"]
            diagnostic_counts[model][feature] = (v, n)
        if model.startswith(("G_", "H_")):
            assert all(v == 0 for v, _ in diagnostic_counts[model].values())

    # Two compact tables: classification/directional checks and regression errors.
    labels = {"E_control": "E", "F_control": "F", "G_monotone_shared": "G", "H_monotone_independent": "H"}
    tex = [
        "% Generated by evaluation/render_monotone_results.py from saved predictions.",
        "\\begin{table}[htbp]", "\\centering\\footnotesize", "\\ifrevisionmarks\\color{blue}\\fi",
        "\\caption{Slope stability results on the fixed source-held-out test split. Entries are mean $\\pm$ sample SD across five seeds; violations are pooled counts across five evaluations per eligible case. E and F are matched controls for the monotone variants G and H. Checkpoints use minimum aggregate validation loss (min-$\\Delta=10^{-4}$, patience 40, maximum 400 epochs); all fits and checkpoint choices preceded test scoring. \\label{tab:monotone-slope}}",
        "\\begin{tabular}{lcccc}", "\\toprule",
        "Model & Accuracy & AUC & $c$ violations/$n$ & $\\phi$ violations/$n$ " + r"\\", "\\midrule",
    ]
    for model in MODELS:
        cv, cn = diagnostic_counts[model]["cohesion_kPa"]
        pv, pn = diagnostic_counts[model]["friction_angle_deg"]
        tex.append(f"{labels[model]} & {fmt([r[1]['accuracy'] for r in rows[model]['slope']])} & {fmt([r[1]['auc'] for r in rows[model]['slope']])} & {cv}/{cn} & {pv}/{pn} \\\\")
    tex += ["\\bottomrule", "\\end{tabular}", "\\end{table}", "",
        "\\begin{table}[htbp]", "\\centering\\footnotesize", "\\ifrevisionmarks\\color{blue}\\fi",
        "\\caption{Held-out regression errors for rock UCS (MPa) and settlement (mm), mean $\\pm$ sample SD across five seeds. Model selection and test-scoring order are as stated in Table~\\ref{tab:monotone-slope}. \\label{tab:monotone-regression}}",
        "\\begin{tabular}{lcc}", "\\toprule", "Model & Rock RMSE (MPa) & Settlement RMSE (mm) " + r"\\", "\\midrule"]
    for model in MODELS:
        tex.append(f"{labels[model]} & {fmt([r[1]['rmse'] for r in rows[model]['rock']])} & {fmt([r[1]['rmse'] for r in rows[model]['settlement']])} \\\\")
    tex += ["\\bottomrule", "\\end{tabular}", "\\end{table}", ""]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(tex))

    audit = {"predictions_files_recomputed": checked, "cross_model_truth_and_ids_checks": cross_model,
             "E_vs_corrected_v2_max_abs_prediction_difference": e_maxdiff,
             "metrics_recomputed_from_npz": recomputed, "paired_differences_recomputed": paired_checks,
             "directional_perturbation_counts": diagnostic_counts, "grid_checks": grid_totals,
             "table": str(OUT.relative_to(ROOT)), "labels": ["tab:monotone-slope", "tab:monotone-regression"]}
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
