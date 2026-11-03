"""Summarize raw retained analysis data for Reviewer 1's descriptive-statistics request.

This reads the same cleaned analysis sets as codebase/revised_data.py. It does not
fit or load models, preprocess/impute values, or alter the corrected_v1 run.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
JSON_OUT = ROOT / "revision_2026-11-01" / "descriptive_stats.json"
TEX_OUT = ROOT / "paper" / "revision_data_summary.tex"
EXPECTED_COUNTS = {"slope": 507, "rock": 3976, "settlement": 500}

VARIABLES = {
    "slope": [
        ("Unit weight", "kN m$^{-3}$"),
        ("Cohesion", "kPa"),
        ("Friction angle", "$^\\circ$"),
        ("Slope angle", "$^\\circ$"),
        ("Slope height", "m"),
        ("Pore-pressure ratio", "dimensionless"),
    ],
    "rock": [
        ("Dry density $\\rho_d$", "g cm$^{-3}$"),
        ("Porosity $n$", "\\%"),
        ("P-wave velocity $V_p$", "km s$^{-1}$"),
        ("Point-load index $I_{s(50)}$", "MPa"),
        ("Young's modulus $E$", "GPa$^a$"),
    ],
    "settlement": [
        ("Depth", "m"),
        ("Moisture content", "\\%"),
        ("SPT $N$-value", "dimensionless"),
        ("Foundation width $B$", "m"),
        ("Applied load $q$", "kPa"),
        ("Elastic modulus $E$", "MPa"),
        ("Influence factor $I_s$", "dimensionless"),
    ],
}

TARGETS = {
    "rock": ("Uniaxial compressive strength $\\sigma_c$", "MPa"),
    "settlement": ("Settlement $S$", "mm"),
}


def number(value: float) -> float | None:
    return float(value) if math.isfinite(float(value)) else None


def summarize(values: np.ndarray) -> dict:
    values = np.asarray(values, dtype=float)
    values = values[np.isfinite(values)]
    if not len(values):
        raise ValueError("Cannot summarize a variable with no finite observations")
    q1, median, q3 = np.percentile(values, [25, 50, 75], method="linear")
    return {
        "n_nonmissing": int(len(values)),
        "median": number(median),
        "q1": number(q1),
        "q3": number(q3),
        "iqr": number(q3 - q1),
        "min": number(np.min(values)),
        "max": number(np.max(values)),
    }


def collect() -> dict:
    # Reuse the exact row exclusions, headers, and Vp unit conversion used by
    # corrected_v1. Suppress bytecode so the script creates only its two outputs.
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(ROOT / "codebase"))
    from revised_data import load_raw

    tasks = load_raw()
    corrected_manifest = json.loads(
        (ROOT / "evaluation" / "runs" / "corrected_v1" / "prepared" / "splits.json")
        .read_text(encoding="utf-8")
    )
    result = {
        "description": (
            "Descriptive statistics on raw, retained analysis rows before imputation "
            "or standardization. n is variable-specific finite count; IQR is Q3 minus Q1 "
            "using linear-interpolated empirical percentiles."
        ),
        "retained_analysis_counts": {},
        "tasks": {},
    }
    for name, task in tasks.items():
        n_rows = int(len(task.target))
        if n_rows != EXPECTED_COUNTS[name]:
            raise ValueError(f"{name}: expected {EXPECTED_COUNTS[name]} retained rows, got {n_rows}")
        recorded = corrected_manifest["tasks"][name]
        if recorded["n"] != n_rows or recorded["sha256"] != task.extras["sha256"]:
            raise ValueError(f"{name}: source hash or retained count differs from corrected_v1 record")
        if not np.isfinite(task.target).all():
            raise ValueError(f"{name}: retained target contains missing or non-finite values")
        result["retained_analysis_counts"][name] = n_rows
        variables = {}
        for index, (label, unit) in enumerate(VARIABLES[name]):
            variables[task.columns[index]] = {
                "label": label,
                "unit": unit,
                **summarize(task.raw[:, index]),
            }
        entry = {
            "n_rows": n_rows,
            "source": task.source,
            "source_sha256": task.extras["sha256"],
            "predictors": variables,
        }
        if name in TARGETS:
            label, unit = TARGETS[name]
            entry["target"] = {"label": label, "unit": unit, **summarize(task.target)}
        elif name == "slope":
            stable = int(np.count_nonzero(task.target == 1))
            failure = int(np.count_nonzero(task.target == 0))
            if stable + failure != n_rows:
                raise ValueError("Unexpected slope class encoding")
            entry["target_class_counts"] = {"Stable": stable, "Failure": failure}
            unit_weights = np.asarray(task.raw[:, 0], dtype=float)
            heights = np.asarray(task.raw[:, 4], dtype=float)
            unusual_weights = sorted(float(v) for v in unit_weights[np.isin(unit_weights, [200, 220])])
            outlier_summary = {
                "unit_weights_200_or_220_count": int(len(unusual_weights)),
                "unit_weights_200_or_220_values": unusual_weights,
                "heights_above_1000_count": int(np.count_nonzero(heights > 1000)),
                "maximum_height": float(np.nanmax(heights)),
            }
            if (outlier_summary["unit_weights_200_or_220_count"] != 2
                    or outlier_summary["unit_weights_200_or_220_values"] != [200.0, 220.0]
                    or outlier_summary["heights_above_1000_count"] != 29
                    or outlier_summary["maximum_height"] != 5650):
                raise ValueError(f"Unexpected retained slope outlier summary: {outlier_summary}")
            entry["outlier_summary"] = outlier_summary
        if name == "settlement":
            counts: dict[str, int] = {}
            for soil_type in task.extras["soil_type"]:
                counts[soil_type] = counts.get(soil_type, 0) + 1
            entry["soil_type_counts"] = dict(sorted(counts.items()))
        result["tasks"][name] = entry
    result["unit_notes"] = {
        "rock_vp": (
            "The workbook stores Vp numerically in m/s; values were divided by 1000 "
            "to report km/s, matching the unit stated for the accompanying database paper."
        ),
        "rock_modulus": (
            "The accompanying database paper reports E in GPa. E enters the rock model "
            "only after training-fitted standardization and is not used in the rock prior."
        ),
    }
    return result


def tex_escape(text: str) -> str:
    return text.replace("&", r"\&").replace("%", r"\%").replace("_", r"\_")


def tex_num(value: float) -> str:
    return f"{value:.3f}"


def render_tex(data: dict) -> str:
    lines = [
        "% Generated by evaluation/revision_descriptive_stats.py from retained raw analysis rows.",
        "% Values are not imputed or standardized; n is the finite count for each variable.",
        r"\subsection{Predictor and target distributions}",
        r"\label{sec:descriptive_distributions}",
        (
            "Tables~\\ref{tab:descriptive_slope}--\\ref{tab:descriptive_settlement} "
            "summarize the retained analysis rows before imputation or standardization. "
            "For each numeric variable, $n$ is the number of finite observations and IQR is "
            "$Q_3-Q_1$, calculated from linear-interpolated empirical quartiles. Slope classes and settlement "
            "soil categories are reported as counts. The analysis sets contain 507 slope, "
            "3976 rock, and 500 settlement records, following the exclusions described "
            "in Section~\\ref{sec:data_sources}."
        ),
    ]

    for name in ("slope", "rock", "settlement"):
        task = data["tasks"][name]
        lines.extend(
            [
                r"\begin{table}[htbp]",
                r"\centering\footnotesize", r"\ifrevisionmarks\color{blue}\fi",
                rf"\caption{{Numeric predictor{' and target' if name in TARGETS else ''} distributions for {name.title()} (retained analysis rows).\label{{tab:descriptive_{name}}}}}",
                r"\begin{tabularx}{\textwidth}{Xlrrrrr}",
                r"\toprule",
                r"Variable & Unit & $n$ & Median & IQR & Minimum & Maximum \\",
                r"\midrule",
            ]
        )
        for variable in task["predictors"].values():
            lines.append(
                f"{variable['label']} & {variable['unit']} & "
                f"{variable['n_nonmissing']} & {tex_num(variable['median'])} & "
                f"{tex_num(variable['iqr'])} & "
                f"{tex_num(variable['min'])} & {tex_num(variable['max'])} " + r"\\"
            )
        if "target" in task:
            target = task["target"]
            lines.extend(
                [
                    r"\midrule",
                    f"{target['label']} & {target['unit']} & {target['n_nonmissing']} & "
                    f"{tex_num(target['median'])} & {tex_num(target['iqr'])} & "
                    f"{tex_num(target['min'])} & "
                    f"{tex_num(target['max'])} " + r"\\",
                ]
            )
        lines.extend([r"\bottomrule", r"\end{tabularx}"])
        if name == "rock":
            lines.append(
                r"\par\vspace{3pt}\raggedright\scriptsize\textit{Notes:} "
                r"$V_p$ was divided by 1000 from the workbook's m/s values to report km/s, "
                r"matching the unit stated in the accompanying database paper. $^a$ The "
                r"accompanying database paper reports $E$ in GPa; it enters the rock model "
                r"only after training-fitted standardization and is not used in the rock prior."
            )
        lines.extend([r"\end{table}", ""])

        if name == "slope":
            counts = task["target_class_counts"]
            lines.append(
                f"The slope target comprises {counts['Stable']} Stable and "
                f"{counts['Failure']} Failure cases (total $n={task['n_rows']}$)."
            )
            outliers = task["outlier_summary"]
            lines.append(
                f"Two CSV records report unit weights of 200 and 220~kN\\,m$^{{-3}}$, "
                f"whereas Jiang et al.'s supplementary table reports 20 and 22~kN\\,m$^{{-3}}$ "
                f"for the corresponding cases \\citep{{jiang2026}}. "
                f"{outliers['heights_above_1000_count']} CSV records report heights above "
                f"1000~m (maximum {outliers['maximum_height']:.0f}~m); the source table gives "
                f"565~m for the maximum-height case. The reported experiments retain the "
                f"supplied CSV values, which enter both standardized neural inputs and the "
                f"$\\gamma H$ term of the infinite-slope prior. The slope results therefore "
                f"apply to the supplied benchmark."
            )
        elif name == "settlement":
            category_counts = "; ".join(
                f"{tex_escape(category)} ($n={count}$)"
                for category, count in task["soil_type_counts"].items()
            )
            lines.append("Settlement soil-type counts are: " + category_counts + ".")
        lines.append("")

    return "\n".join(lines).rstrip("\n")


def main() -> None:
    data = collect()
    JSON_OUT.parent.mkdir(parents=True, exist_ok=True)
    TEX_OUT.parent.mkdir(parents=True, exist_ok=True)
    JSON_OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    TEX_OUT.write_text(render_tex(data) + "\n", encoding="utf-8")
    print(f"Wrote {JSON_OUT.relative_to(ROOT)} and {TEX_OUT.relative_to(ROOT)}")
    print(f"Retained counts: {data['retained_analysis_counts']}")


if __name__ == "__main__":
    main()
