"""Verified datasets and frozen, train-only transforms for revision experiments.

The three corpora are separate. Returned row identifiers refer to source-file rows,
not to matched sites. Physics priors are evaluated only when their inputs were
originally observed. This module never reads historical model checkpoints.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import hashlib
import json

import numpy as np
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit, train_test_split


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "dataset"
SPLIT_SEED = 42
TASKS = ("slope", "rock", "settlement")
SLOPE_MAX_UNIT_WEIGHT = 30.0  # kN/m3
SLOPE_MAX_HEIGHT_M = 300.0


@dataclass
class TaskData:
    name: str
    columns: list[str]
    raw: np.ndarray
    target: np.ndarray
    row_id: np.ndarray
    groups: np.ndarray | None
    source: str
    extras: dict
    split: dict[str, np.ndarray] | None = None
    x: np.ndarray | None = None
    y_mean: float = 0.0
    y_std: float = 1.0
    feature_median: np.ndarray | None = None
    feature_mean: np.ndarray | None = None
    feature_std: np.ndarray | None = None
    prior: np.ndarray | None = None
    prior_valid: np.ndarray | None = None


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _numeric(df: pd.DataFrame, columns: list[str]) -> np.ndarray:
    return np.column_stack([pd.to_numeric(df[c], errors="coerce").to_numpy(dtype=float) for c in columns])


def load_raw() -> dict[str, TaskData]:
    slope_path = DATA / "slope_stability_dataset" / "slope_stability_684case_real_dataset.csv"
    rock_path = DATA / "Rock_slope_(Hoek_Brown)" / "ROCK_sc_10.xlsx"
    settlement_path = DATA / "shahin_spt_settlement" / "shahin2003_appendixA_189cases.csv"

    s = pd.read_csv(slope_path)
    # Two source-1 rows have identical available predictors but opposite labels.
    # Neither outcome can be adjudicated from the supplied table.
    s = s.loc[~s.case_no.isin([394, 438])].copy()
    # Physical-plausibility screen (third-round revision). Soil unit weights above
    # 30 kN/m3 and slope heights above 300 m are inconsistent with the soil-slope
    # case histories; spot checks against the source table show decimal-shift
    # errors (e.g. 220 vs 22 kN/m3, 5650 vs 565 m). Rows cannot be corrected
    # reliably from the CSV alone, so every flagged row is excluded, not edited.
    implausible = (pd.to_numeric(s.unit_weight_kNm3, errors="coerce") > SLOPE_MAX_UNIT_WEIGHT) | (
        pd.to_numeric(s.slope_height_m, errors="coerce") > SLOPE_MAX_HEIGHT_M)
    slope_excluded_case_no = s.loc[implausible, "case_no"].astype(int).tolist()
    s = s.loc[~implausible].copy()
    scols = ["unit_weight_kNm3", "cohesion_kPa", "friction_angle_deg", "slope_angle_deg", "slope_height_m", "pore_pressure_ratio"]
    if set(s.stability.unique()) != {"Stable", "Failure"}:
        raise ValueError("Unexpected slope labels")
    slope = TaskData("slope", scols, _numeric(s, scols), (s.stability == "Stable").to_numpy(dtype=float), s.case_no.to_numpy(), s.source_ref.to_numpy(), str(slope_path.relative_to(ROOT)), {"sha256": _sha(slope_path), "target_units": "class", "plausibility_excluded_case_no": slope_excluded_case_no})

    r = pd.read_excel(rock_path)
    # Use the actual workbook headers. The legacy position-based renaming is wrong.
    r = r[pd.to_numeric(r["σc"], errors="coerce").notna()].copy()
    # The first 18 columns are the populated source table; 21 rows duplicate
    # another record exactly, including the target. Keep the first occurrence.
    r = r.loc[~r.duplicated(subset=r.columns[:18])].copy()
    rcols = ["ρd", "n", "Vp", "Is (50)", "E"]
    rr = _numeric(r, rcols)
    # Vp is reported in m/s in the source workbook; km/s is easier to scale.
    rr[:, 2] /= 1000.0
    rock = TaskData("rock", ["rho_d_g_cm3", "porosity_percent", "Vp_km_s", "Is50_MPa", "E_source_units"], rr, pd.to_numeric(r["σc"]).to_numpy(dtype=float), r.index.to_numpy(dtype=int), r.Source.to_numpy(), str(rock_path.relative_to(ROOT)), {"sha256": _sha(rock_path), "target_units": "MPa", "E_units_note": "Workbook units are not independently confirmed; E is a predictor only, with no unit-sensitive physics calculation."})

    f = pd.read_csv(settlement_path)
    # Field-measured settlements of shallow foundations on cohesionless soils,
    # transcribed from Shahin (2003, Appendix A); 189 case records compiled from
    # Burland and Burbidge (1985), Burbidge (1982), Wahls (1997), Bazaraa (1967),
    # Briaud and Gibbens (1999), Picornell and del Monte (1988), Maugeri et al. (1998).
    if len(f) != 189 or not (f.case_no.to_numpy() == np.arange(1, 190)).all():
        raise ValueError("Unexpected settlement case list")
    width = pd.to_numeric(f.width_B_m).to_numpy(dtype=float)
    # Footings reported without a length (tanks and plate tests) are treated as
    # L = B, the convention used by later studies of this database.
    length = pd.to_numeric(f.length_L_m).fillna(f.width_B_m).to_numpy(dtype=float)
    # Water-table depth is used only where a single number is reported; ranges,
    # bounds and descriptors ("0-3", ">3", "deep", "dry", "small") are missing.
    water = pd.to_numeric(f.water_table_depth_m_raw, errors="coerce").to_numpy(dtype=float)
    fr = np.column_stack([width, length / width, pd.to_numeric(f.embedment_Df_m).to_numpy(dtype=float) / width,
                          pd.to_numeric(f.net_pressure_q_kPa).to_numpy(dtype=float),
                          pd.to_numeric(f.spt_N_avg).to_numpy(dtype=float), water])
    fcols = ["B_m", "L_over_B", "Df_over_B", "q_net_kPa", "SPT_N", "water_table_depth_m"]
    site_key = f[["reference", "structure", "soil_type", "soil_density", "water_table_depth_m_raw", "soil_layer_thickness_m_raw"]].fillna("").astype(str).agg("|".join, axis=1)
    # Consecutive records with identical source, structure, soil description and
    # site conditions are treated as one site so that splits keep them together.
    site = (site_key != site_key.shift()).cumsum().to_numpy()
    settlement = TaskData("settlement", fcols, fr, pd.to_numeric(f.measured_settlement_mm).to_numpy(dtype=float), f.case_no.to_numpy(), site, str(settlement_path.relative_to(ROOT)), {"sha256": _sha(settlement_path), "target_units": "mm", "n_sites": int(len(np.unique(site))), "reference": f.reference.astype(str).tolist()})
    out = {t.name: t for t in (slope, rock, settlement)}
    if [len(out[k].target) for k in TASKS] != [348, 3976, 189]:
        raise ValueError("Source counts changed; inspect before experiments")
    return out


def make_splits(data: dict[str, TaskData]) -> dict:
    s = data["slope"]
    # The second published source is held out. The first source supplies train/val.
    train_val = np.flatnonzero(s.groups == 1)
    test = np.flatnonzero(s.groups == 2)
    if not len(train_val) or not len(test):
        raise ValueError("Slope source groups changed")
    train, val = train_test_split(train_val, test_size=0.15, random_state=SPLIT_SEED, stratify=s.target[train_val])
    s.split = {"train": np.sort(train), "val": np.sort(val), "test": np.sort(test)}

    r = data["rock"]
    gss = GroupShuffleSplit(n_splits=1, test_size=0.15, random_state=SPLIT_SEED)
    train_val, test = next(gss.split(r.raw, r.target, r.groups))
    gss2 = GroupShuffleSplit(n_splits=1, test_size=0.1764705882, random_state=SPLIT_SEED + 1)
    it, iv = next(gss2.split(r.raw[train_val], r.target[train_val], r.groups[train_val]))
    r.split = {"train": np.sort(train_val[it]), "val": np.sort(train_val[iv]), "test": np.sort(test)}

    f = data["settlement"]
    # Site-grouped partitions: repeated footings at one site never straddle splits.
    gss = GroupShuffleSplit(n_splits=1, test_size=0.15, random_state=SPLIT_SEED)
    train_val, test = next(gss.split(f.raw, f.target, f.groups))
    gss2 = GroupShuffleSplit(n_splits=1, test_size=0.1764705882, random_state=SPLIT_SEED + 1)
    it, iv = next(gss2.split(f.raw[train_val], f.target[train_val], f.groups[train_val]))
    f.split = {"train": np.sort(train_val[it]), "val": np.sort(train_val[iv]), "test": np.sort(test)}
    manifest = {"split_seed": SPLIT_SEED, "method": {"slope": "source_ref=2 held out; stratified validation within source_ref=1", "rock": "source-group held-out validation and test", "settlement": "site-grouped held-out validation and test"}, "tasks": {}}
    for t in data.values():
        idx = t.split
        assert idx is not None
        if len(np.unique(np.concatenate(list(idx.values())))) != len(t.target):
            raise AssertionError(f"Overlapping or missing split in {t.name}")
        if t.groups is not None and t.name in ("rock", "settlement"):
            sets = [set(t.groups[v].tolist()) for v in idx.values()]
            if any(sets[a] & sets[b] for a in range(3) for b in range(a + 1, 3)):
                raise AssertionError(f"{t.name} group leakage")
        manifest["tasks"][t.name] = {"n": len(t.target), "source": t.source, **t.extras, "indices": {k: v.tolist() for k, v in idx.items()}, "row_ids": {k: t.row_id[v].tolist() for k, v in idx.items()}}
    return manifest


def _fos(x: np.ndarray) -> np.ndarray:
    gamma, cohesion, phi, beta, height, ru = x.T
    br = np.deg2rad(np.clip(beta, 1, 85))
    effective = np.maximum(gamma * height * (np.cos(br) ** 2 - ru), 1e-6)
    resisting = np.maximum(cohesion, 0) + effective * np.tan(np.deg2rad(np.clip(phi, 0, 60)))
    driving = np.maximum(gamma * height * np.sin(br) * np.cos(br), 1e-6)
    return np.clip(resisting / driving, 0.01, 50)


def fit_transforms(data: dict[str, TaskData]) -> dict:
    """Fit every estimated quantity on the train partition alone."""
    records = {}
    for t in data.values():
        tr = t.split["train"]
        raw_train = t.raw[tr]
        median = np.nanmedian(raw_train, axis=0)
        if not np.all(np.isfinite(median)):
            raise ValueError(f"All-missing feature in {t.name}")
        filled = np.where(np.isfinite(t.raw), t.raw, median)
        mean = filled[tr].mean(axis=0)
        std = filled[tr].std(axis=0)
        std[std < 1e-8] = 1.0
        z = (filled - mean) / std
        missing = (~np.isfinite(t.raw)).astype(float)
        xparts = [z, missing]
        vocab = []
        t.x = np.concatenate(xparts, axis=1).astype(np.float32)
        t.feature_median, t.feature_mean, t.feature_std = median, mean, std
        if t.name != "slope":
            t.y_mean = float(t.target[tr].mean())
            t.y_std = float(t.target[tr].std())
            if t.y_std <= 0:
                raise ValueError(f"Zero target variance in {t.name}")
        if t.name == "slope":
            # Complete raw variables are required for analytical FoS.
            valid = np.isfinite(t.raw).all(axis=1) & (filled[:, 0] > 0) & (filled[:, 4] > 0)
            t.prior = _fos(filled)
        elif t.name == "rock":
            valid = np.isfinite(t.raw[:, 3]) & (t.raw[:, 3] > 0)
            ratio = t.target[tr][valid[tr]] / t.raw[tr, 3][valid[tr]]
            ratio = ratio[np.isfinite(ratio) & (ratio > 0)]
            if len(ratio) < 30:
                raise ValueError("Too few measured Is50 values for rock prior")
            coefficient = float(np.median(ratio))
            t.prior = np.maximum(filled[:, 3] * coefficient, 0)
        else:
            # Elastic settlement S = q B (1 - nu^2) I_s / E with an SPT stiffness
            # correlation E = k N collapses to S = c q B / N. The single constant c
            # is the training-median ratio of measured settlement to qB/N.
            b, q, n_spt = (filled[:, j] for j in (0, 3, 4))
            valid = np.isfinite(t.raw[:, [0, 3, 4]]).all(axis=1) & (n_spt > 0)
            index = q * b / np.maximum(n_spt, 1e-6)
            ratio = t.target[tr][valid[tr]] / index[tr][valid[tr]]
            settlement_coefficient = float(np.median(ratio[np.isfinite(ratio) & (ratio > 0)]))
            t.prior = np.maximum(settlement_coefficient * index, 0)
        t.prior_valid = valid
        records[t.name] = {"columns": t.columns, "median": median.tolist(), "mean": mean.tolist(), "std": std.tolist(), "target_mean": t.y_mean, "target_std": t.y_std, "n_train": len(tr), "n_prior_train": int(valid[tr].sum()), "soil_type_vocab": vocab, "prior": {"slope": "simplified infinite-slope Mohr-Coulomb FoS", "rock": "train-median UCS/Is50 coefficient; empirical index estimate", "settlement": "c*q*B/N (elastic settlement with E proportional to SPT N); c = train-median S/(qB/N), mm"}[t.name]}
        if t.name == "rock":
            records[t.name]["point_load_coefficient"] = coefficient
        if t.name == "settlement":
            records[t.name]["settlement_coefficient"] = settlement_coefficient
        if t.name == "slope":
            # Logistic calibration uses only complete training data, never test labels.
            from sklearn.linear_model import LogisticRegression
            p = np.log(np.maximum(t.prior[tr][valid[tr]], 0.01)).reshape(-1, 1)
            model = LogisticRegression(max_iter=1000).fit(p, t.target[tr][valid[tr]])
            records[t.name]["fos_logit_coefficient"] = float(model.coef_[0, 0])
            records[t.name]["fos_logit_intercept"] = float(model.intercept_[0])
    return records


def save_prepared(data: dict[str, TaskData], split: dict, transforms: dict, output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    (output / "splits.json").write_text(json.dumps(split, indent=2) + "\n")
    (output / "transforms.json").write_text(json.dumps(transforms, indent=2) + "\n")
    for name, t in data.items():
        np.savez_compressed(output / f"{name}.npz", x=t.x, raw=t.raw, y=t.target, row_id=t.row_id, prior=t.prior, prior_valid=t.prior_valid)
