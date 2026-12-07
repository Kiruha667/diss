"""Post hoc check (after the results, no protocol): (M+S) − M within task with task fixed effects, on the paper's
population.

Why: the paper quoted the reviewer's (M+S) − M within task with task fixed effects (review/REVIEW.md, С2; kit key
rev.ms_m.fe), computed on all 7 864 submitted runs, i.e. with the 132 empty patches; the paper's population is the
7 732 runs without them (P_ne, E15 §1.1).

Model as the reviewer's fe_scores (review/scripts/01_leaderboard.py): logistic regression (C=1, max_iter=5000) on
one-hot combo (M), standardised S (scaler on the training fold) and one-hot task (encoders on the training fold), with
an intercept; the test runs are scored with the M and S coefficients only (the test tasks are not in training).
Within-task AUROC pooled over tasks (pairs of the same task, ties 1/2). Cluster bootstrap over tasks, 1000 draws of
default_rng(42), as the reviewer's script: the difference of the pooled ratios on the same draws, percentile 95% CI.

Variants:
  a  P_ne 7 732, E7 folds restricted to P_ne (as src/paper_population.py) — the paper's value;
  b  P_ne 7 732, reviewer's folds (GroupKFold(5, shuffle, 42) by task recomputed on P_ne, as his script on P_ne);
  c  P_all 7 864, reviewer's folds — must reproduce review/results/01_leaderboard.json (−0.0076 [−0.0217; +0.0056]),
     otherwise STOP;
  d  P_all 7 864, E7 folds.

Reads data/demo/runs.parquet, outputs/e13_patch_features.csv.gz (empty patches), outputs/paper_population_oof.csv.gz
(check of the restricted folds) and review/results/01_leaderboard.json (check of c). Downloads nothing, calls no API,
writes only outputs/posthoc_within_task_fe.json.

  python -m src.posthoc_within_task_fe
"""
from __future__ import annotations

import json
import time
import warnings

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src import e7_sources as e7
from src.common import OUTPUTS, ROOT, SEED, get_logger

from demo_lib.features import FEATURES  # noqa: E402  (src.e7_sources puts ROOT on sys.path)

log = get_logger("posthoc_within_task_fe")
OUT = OUTPUTS / "posthoc_within_task_fe.json"
N_EMPTY, N_BOOT = 132, 1000
REVIEW_JSON = ROOT / "review" / "results" / "01_leaderboard.json"


def population() -> tuple[pd.DataFrame, np.ndarray]:
    """P_all as E7 and the reviewer (submitted == 1, sorted by run_id) and the empty-patch flag (E13 patch features)."""
    runs = pd.read_parquet(ROOT / "data" / "demo" / "runs.parquet")
    p = runs[runs.submitted == 1].sort_values("run_id").reset_index(drop=True)
    p["combo"] = p.model + " | " + p.agent_version
    pf = pd.read_csv(OUTPUTS / "e13_patch_features.csv.gz")
    pf = pf[pf.corpus == "leaderboard"].set_index("run_id")
    empty = pf.loc[p.run_id, "p_empty"].to_numpy().astype(bool)
    if len(p) != 7864 or int(empty.sum()) != N_EMPTY:
        raise SystemExit(f"STOP: {len(p)} runs, {int(empty.sum())} empty patches; expected 7864 and {N_EMPTY}")
    return p, empty


def reviewer_folds(groups: np.ndarray) -> np.ndarray:
    """review/scripts/01_leaderboard.py: folds()."""
    f = np.full(len(groups), -1)
    for k, (_, te) in enumerate(GroupKFold(n_splits=5, shuffle=True, random_state=SEED).split(groups, groups=groups)):
        f[te] = k
    return f


def onehot(col: np.ndarray, tr: np.ndarray) -> np.ndarray:
    enc = OneHotEncoder(handle_unknown="ignore", sparse_output=False).fit(col[tr].reshape(-1, 1))
    return enc.transform(col.reshape(-1, 1))


def fe_scores(p: pd.DataFrame, y: np.ndarray, fold: np.ndarray, use_s: bool) -> tuple[np.ndarray, int]:
    """The reviewer's fe_scores: task fixed effects in training, test scored with the M (and S) coefficients."""
    out, n_warn = np.zeros(len(p)), 0
    for k in np.unique(fold):
        tr, te = fold != k, fold == k
        assert not set(p.task_id[tr]) & set(p.task_id[te])
        xm = onehot(p.combo.to_numpy(), tr)
        xs = StandardScaler().fit(p.loc[tr, FEATURES].to_numpy(float)).transform(p[FEATURES].to_numpy(float))
        xt = onehot(p.task_id.to_numpy(), tr)
        parts = [xm] + ([xs] if use_s else [])
        x = np.hstack(parts + [xt])
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            m = LogisticRegression(C=1.0, max_iter=5000).fit(x[tr], y[tr])
            n_warn += sum("converge" in str(i.message).lower() for i in w)
        coef = m.coef_[0][: sum(a.shape[1] for a in parts)]
        out[te] = np.hstack(parts)[te] @ coef
    return out, n_warn


def per_task_counts(y: np.ndarray, s: np.ndarray, idx: list[np.ndarray]) -> tuple[np.ndarray, np.ndarray]:
    """Concordant (unresolved, resolved) pairs of every task (ties 1/2) and the number of pairs."""
    c, n = np.zeros(len(idx)), np.zeros(len(idx))
    for i, ix in enumerate(idx):
        u, v = s[ix][y[ix] == 1], s[ix][y[ix] == 0]
        if len(u) and len(v):
            dd = u[:, None] - v[None, :]
            c[i], n[i] = (dd > 0).sum() + 0.5 * (dd == 0).sum(), dd.size
    return c, n


def variant(p: pd.DataFrame, fold: np.ndarray, name: str, population: str, folds: str) -> dict:
    t0 = time.time()
    y = (1 - p.resolved).to_numpy()
    g = p.task_id.to_numpy()
    sm, wm = fe_scores(p, y, fold, use_s=False)
    sms, wms = fe_scores(p, y, fold, use_s=True)
    idx = pd.Series(np.arange(len(y))).groupby(g).apply(np.array).tolist()
    cnt = {"M": per_task_counts(y, sm, idx), "M+S": per_task_counts(y, sms, idx)}
    rng = np.random.default_rng(SEED)
    draws = [rng.integers(0, len(idx), len(idx)) for _ in range(N_BOOT)]
    bt = {k: np.array([c[d].sum() / n[d].sum() for d in draws]) for k, (c, n) in cnt.items()}
    pt = {k: float(c.sum() / n.sum()) for k, (c, n) in cnt.items()}
    lo, hi = np.percentile(bt["M+S"] - bt["M"], [2.5, 97.5])
    res = {"variant": name, "population": population, "folds": folds, "runs": len(p), "tasks": len(idx),
           "tasks_with_pairs": int((cnt["M"][1] > 0).sum()), "pairs": int(cnt["M"][1].sum()),
           "unresolved_share": float(y.mean()),
           "within_M_fe": [pt["M"], *np.percentile(bt["M"], [2.5, 97.5]).tolist()],
           "within_MS_fe": [pt["M+S"], *np.percentile(bt["M+S"], [2.5, 97.5]).tolist()],
           "diff_MS_M_fe": [pt["M+S"] - pt["M"], float(lo), float(hi)],
           "convergence_warnings": wm + wms, "seconds": round(time.time() - t0, 1)}
    log.info("%s: M %.4f, M+S %.4f, diff %+.4f [%+.4f; %+.4f]", name, pt["M"], pt["M+S"], *res["diff_MS_M_fe"])
    return res


def main() -> None:
    p_all, empty = population()
    y_all = (1 - p_all.resolved).to_numpy()
    f_e7_all = e7.folds_of(p_all, y_all)
    f_rev_all = reviewer_folds(p_all.task_id.to_numpy())
    p_ne = p_all[~empty].reset_index(drop=True)
    f_e7_ne = f_e7_all[~empty]
    f_rev_ne = reviewer_folds(p_ne.task_id.to_numpy())
    # check: the restricted E7 folds are the folds of the paper's population (src.paper_population, part e7)
    oof = pd.read_csv(OUTPUTS / "paper_population_oof.csv.gz", usecols=["run_id", "fold"])
    if not ((oof.run_id.to_numpy() == p_ne.run_id.to_numpy()).all() and (oof.fold.to_numpy() == f_e7_ne).all()):
        raise SystemExit("STOP: E7 folds restricted to P_ne differ from outputs/paper_population_oof.csv.gz")
    folds_note = {"P_all: E7 folds == reviewer's folds": bool((f_e7_all == f_rev_all).all()),
                  "P_ne: restricted E7 folds == reviewer's folds recomputed on P_ne": bool((f_e7_ne == f_rev_ne).all()),
                  "P_ne: share of runs in the same fold": float((f_e7_ne == f_rev_ne).mean())}
    log.info("folds: %s", folds_note)

    res = {}
    res["c"] = variant(p_all, f_rev_all, "c", "P_all 7 864", "reviewer")
    ref = json.loads(REVIEW_JSON.read_text(encoding="utf-8"))["within_task_fixed_effects"]
    want = ref["M+S (task FE) - M (task FE)"]
    got = [round(v, 4) for v in res["c"]["diff_MS_M_fe"]]
    if got != want or round(res["c"]["within_M_fe"][0], 4) != ref["M (task FE)"] \
            or round(res["c"]["within_MS_fe"][0], 4) != ref["M+S (task FE)"]:
        raise SystemExit(f"STOP: variant c {got} does not reproduce the reviewer's {want}")
    res["a"] = variant(p_ne, f_e7_ne, "a", "P_ne 7 732", "E7, restricted to P_ne")
    res["b"] = variant(p_ne, f_rev_ne, "b", "P_ne 7 732", "reviewer (recomputed on P_ne)")
    res["d"] = variant(p_all, f_e7_all, "d", "P_all 7 864", "E7")
    summary = {"what": "post hoc, no protocol: (M+S) - M within task with task fixed effects (reviewer's fe_scores)",
               "model": "LogisticRegression(C=1.0, max_iter=5000); one-hot combo, standardised S (21 columns), one-hot "
                        "task in training; test scored with the M and S coefficients only",
               "bootstrap": f"over tasks, {N_BOOT} draws, default_rng({SEED}), percentile 95% CI",
               "check_c_vs_review": {"review/results/01_leaderboard.json": want, "here": got},
               "folds": folds_note,
               "variants": {k: res[k] for k in ("a", "b", "c", "d")}}
    OUT.write_text(json.dumps(summary, indent=1, ensure_ascii=False, default=float), encoding="utf-8")
    log.info("written %s", OUT)


if __name__ == "__main__":
    main()
