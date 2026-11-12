"""Settlement-data provenance checks for the third-round revision.

1. Withdrawn table: tests whether recorded settlement equals the elastic formula
   q*B*Is*(1-nu^2)/E computed from the table's own columns.
2. Replacement table (Shahin 2003, Appendix A): checks the transcription against
   published summary statistics of the 189-case database and record values
   reproduced in later studies.

Writes evaluation/analysis/settlement_provenance.json. No model is fitted.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "codebase" / "dataset"
OLD = DATA / "geotechnical_settlement_dataset" / "geotechnical_settlement_dataset.csv"
NEW = DATA / "shahin_spt_settlement" / "shahin2003_appendixA_189cases.csv"
OUT = ROOT / "evaluation" / "analysis" / "settlement_provenance.json"

# Published statistics of the 189-case database (mean, SD; Ngo and Tran 2024,
# Table 2, and Shahin 2003 counts by original source).
PUBLISHED = {"B_m": (8.77, 10.16), "q_kPa": (187.09, 123.25), "N": (24.57, 13.53), "S_mm": (20.44, 26.60)}
SOURCE_COUNTS = {"Burland and Burbidge (1985)": 125, "Burbidge (1982)": 22, "Wahls (1997)": 30,
                 "Bazaraa (1967)": 5, "Briaud and Gibbens (1999)": 4,
                 "Picornell and del Monte (1988)": 1, "Maugeri et al. (1998)": 2}
# Records reproduced as a data snapshot in a later study (B, q, N, L/B, Df/B, S).
SNAPSHOT = {11: (2.5, 284, 60, 3.8, 1.2, 1), 139: (2.1, 697, 50, 1, 0.71, 2.3),
            26: (60, 385, 47, 1, 0.09, 40), 149: (14, 18.32, 15, 1.61, 0.18, 4.2),
            15: (0.8, 78, 15, 1, 0, 7)}


def withdrawn_table() -> dict:
    d = pd.read_csv(OLD)
    formula = (d["Applied Load q (kPa)"] * d["Foundation Width B (m)"] * d["Influence Factor Is"]
               * (1 - d["Poisson Ratio ν"] ** 2) / d["Elastic Modulus E (MPa)"])
    ratio = d["Settlement S (mm)"] / formula
    log_s, log_f = np.log(d["Settlement S (mm)"]), np.log(formula)
    residual = log_s - log_f
    return {"file": str(OLD.relative_to(ROOT)), "n": int(len(d)),
            "formula": "q*B*Is*(1-nu^2)/E (kPa, m, MPa -> mm)",
            "ratio_median": float(ratio.median()),
            "ratio_q05_q95": [float(ratio.quantile(.05)), float(ratio.quantile(.95))],
            "log_variance_explained": float(1 - np.var(residual - residual.mean()) / np.var(log_s)),
            "conclusion": "Targets reproduce the elastic formula computed from the table's own columns; withdrawn."}


def replacement_table() -> dict:
    d = pd.read_csv(NEW)
    length = d.length_L_m.fillna(d.width_B_m)
    values = {"B_m": d.width_B_m, "q_kPa": d.net_pressure_q_kPa, "N": d.spt_N_avg, "S_mm": d.measured_settlement_mm}
    stats = {k: {"transcribed_mean": round(float(v.mean()), 3), "transcribed_sd": round(float(v.std(ddof=1)), 3),
                 "published_mean": PUBLISHED[k][0], "published_sd": PUBLISHED[k][1],
                 "agrees_to_0.01": bool(abs(v.mean() - PUBLISHED[k][0]) < .011 and abs(v.std(ddof=1) - PUBLISHED[k][1]) < .011)}
             for k, v in values.items()}
    snapshot = {}
    for case, (b, q, n, lb, dfb, s) in SNAPSHOT.items():
        r = d.loc[d.case_no == case].iloc[0]
        got = (r.width_B_m, r.net_pressure_q_kPa, r.spt_N_avg, length[r.name] / r.width_B_m, r.embedment_Df_m / r.width_B_m, r.measured_settlement_mm)
        snapshot[str(case)] = bool(np.allclose(got, (b, q, n, lb, dfb, s), atol=0.051))
    counts = d.reference.value_counts().to_dict()
    return {"file": str(NEW.relative_to(ROOT)), "n": int(len(d)),
            "source": "Shahin (2003) PhD thesis, University of Adelaide, Appendix A; https://hdl.handle.net/2440/21900",
            "source_counts_match": counts == SOURCE_COUNTS, "source_counts": counts,
            "summary_statistics": stats, "snapshot_records_match": snapshot,
            "target": "field-measured settlement (mm)"}


def main() -> None:
    result = {"withdrawn": withdrawn_table() if OLD.exists() else None, "replacement": replacement_table()}
    rep = result["replacement"]
    if not (rep["source_counts_match"] and all(rep["snapshot_records_match"].values())
            and all(v["agrees_to_0.01"] for v in rep["summary_statistics"].values())):
        raise ValueError("Settlement transcription check failed")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
