"""EXP-E analysis (35-strategy-study-protocol §5): cost-model verdicts (§5.1-3), exploratory
behavior (§5.4), robustness (§5.5). Reads results/exp-e/<cond>/run-*/{metrics.json,export.csv.gz}.

Cost-model nuance (measured in the pilot): individual makes 1 API call per ALIVE agent per due
step; agents exit, so the run-total is sum_over_due_steps(alive) — the constant-N product
N x D(T) is an UPPER BOUND. We therefore validate the N x F / A x F structure PER DUE STEP
(consultations == live population for individual, == A for archetype) and report the attrition.
"""
from __future__ import annotations
import gzip, io, json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from harness.expe_budget import run_cost, PRICE, MODEL  # noqa: E402

OUT = REPO / "results" / "exp-e"
N_AGENTS = 100
EXIT_STEP_SECONDS = 0.3  # removal step -> egress seconds (SFPE protocol tick scale)


def load_export(cond: str, seed: int) -> pd.DataFrame:
    p = OUT / cond / f"run-{seed}" / "export.csv.gz"
    with gzip.open(p, "rb") as f:
        return pd.read_csv(io.BytesIO(f.read()), low_memory=False)


def alive_per_step(df: pd.DataFrame) -> dict[int, int]:
    ag = df[df["type"] == "agent"] if "type" in df.columns else df
    return ag.groupby("step").size().to_dict()


def alive_leaders_per_step(df: pd.DataFrame) -> dict[int, int]:
    ag = df[(df["type"] == "agent") & (df.get("uid") == "leader")] if "uid" in df.columns else df.iloc[0:0]
    return ag.groupby("step").size().to_dict() if len(ag) else {}


def due_consultation_check(df: pd.DataFrame, T: int, A: int, mode: str) -> dict:
    """Sum of expected consultations across due steps vs the constant-N product.
    mode: 'individual' (1/alive agent), 'archetype' (A/due), 'hybrid' (alive leaders + 1)."""
    alive = alive_per_step(df)
    due = [s for s in range(0, T + 1) if s % 5 == 0]
    if mode == "individual":
        expected = sum(alive.get(s, 0) for s in due)
        naive = N_AGENTS * (T // 5)
    elif mode == "hybrid":
        lead = alive_leaders_per_step(df)
        expected = sum(lead.get(s, 0) + 1 for s in due)  # alive leaders + 1 member archetype
        naive = 11 * (T // 5)
    else:  # archetype
        expected = A * len(due)
        naive = A * (T // 5)
    return {"due_steps": len(due), "expected_attrition_corrected": int(expected),
            "naive_constant_pop": int(naive)}


def egress_times(df: pd.DataFrame) -> list[float]:
    """Per-agent egress = last recorded step + 1 (removal) x seconds. Agents still present at the
    final step count as censored at T (kept, flagged)."""
    ag = df[df["type"] == "agent"] if "type" in df.columns else df
    idcol = next((c for c in ("reference_id", "id", "agent_id") if c in ag.columns), None)
    if idcol is None:
        return []
    last = ag.groupby(idcol)["step"].max()
    return [(int(s) + 1) * EXIT_STEP_SECONDS for s in last]


def summarize_condition(cond: str, A: int, mode: str) -> dict:
    individual = (mode == "individual")
    price_model = "gpt-4o" if cond == "archetype_full" else MODEL
    runs = sorted((OUT / cond).glob("run-*/metrics.json"))
    recs = [json.loads(p.read_text(encoding="utf-8")) for p in runs]
    if not recs:
        return {"condition": cond, "runs": 0}
    calls = [r.get("api_calls_total") or 0 for r in recs]
    Ts = [r["steps"] for r in recs]
    def _price_tokens(mpath, r):
        # metrics.json's prompt/completion carry the simulation_decision purpose only
        # (full control's movement/property purposes are missing from them, though
        # total_tokens is complete), so price from the engine's run.json
        # token_usage.total when present. 2026-08-16 fix: the old path under-priced
        # archetype_full at $0.116/run vs $0.227 at list (confirmed by the OpenAI
        # billing cross-check in REPORT.md).
        rj = mpath.parent / "run.json"
        if rj.exists():
            tot = (json.loads(rj.read_text(encoding="utf-8")).get("token_usage") or {}).get("total") or {}
            if tot.get("prompt_tokens") is not None:
                return tot.get("prompt_tokens") or 0, tot.get("completion_tokens") or 0
        return r.get("prompt_tokens") or 0, r.get("completion_tokens") or 0
    costs = [run_cost(*_price_tokens(p, r), price_model) for p, r in zip(runs, recs)]
    tot_tok = [r.get("total_tokens") or 0 for r in recs]
    durs = [(r.get("active_duration_ms") or 0) / 1000 for r in recs]
    # per-run due-consultation check + egress
    checks, egress_all, labels = [], [], {}
    for r in recs:
        try:
            df = load_export(cond, r["seed"])
        except FileNotFoundError:
            continue
        checks.append(due_consultation_check(df, r["steps"], A, mode))
        egress_all.extend(egress_times(df))
        for k, v in (r.get("label_counts") or {}).items():
            labels[k] = labels.get(k, 0) + v
    exp_corr = [c["expected_attrition_corrected"] for c in checks]
    return {
        "condition": cond, "runs": len(recs), "A": A, "individual": individual,
        "T_mean": float(np.mean(Ts)), "T_all": Ts,
        "api_calls_mean": float(np.mean(calls)), "api_calls_all": calls,
        "consult_expected_attrition_mean": float(np.mean(exp_corr)) if exp_corr else None,
        "consult_naive_meanNxD": float(np.mean([c["naive_constant_pop"] for c in checks])) if checks else None,
        "consult_ratio_measured_over_expected": (float(np.mean(calls)) / float(np.mean(exp_corr)))
            if exp_corr and np.mean(exp_corr) else None,
        "total_tokens_mean": float(np.mean(tot_tok)),
        "cost_mean_usd": float(np.mean(costs)), "cost_total_usd": float(np.sum(costs)),
        "active_s_mean": float(np.mean(durs)),
        "egress_mean_s": float(np.mean(egress_all)) if egress_all else None,
        "egress_sd_s": float(np.std(egress_all, ddof=1)) if len(egress_all) > 1 else None,
        "label_distribution": labels,
    }


def main() -> int:
    conds = [("none", 1, "archetype"), ("archetype_decision", 1, "archetype"),
             ("archetype_decision-A2", 2, "archetype"), ("individual_decision", 100, "individual"),
             ("hybrid", 11, "hybrid"), ("archetype_full", 1, "archetype")]
    summ = {c: summarize_condition(c, A, m) for c, A, m in conds if (OUT / c).exists()}

    a1 = summ["archetype_decision"]; ind = summ["individual_decision"]; a2 = summ["archetype_decision-A2"]
    verdicts = {}
    # Criterion 1: measured logical consultations within +-10% of the attrition-corrected prediction, per LLM condition
    c1 = {}
    for cond, d in summ.items():
        if cond == "none" or not d.get("runs"):
            continue
        r = d.get("consult_ratio_measured_over_expected")
        c1[cond] = {"measured_mean": d["api_calls_mean"],
                    "expected_attrition_mean": d.get("consult_expected_attrition_mean"),
                    "ratio": r, "within_10pct": bool(r and abs(r - 1.0) <= 0.10)}
    verdicts["C1_consultations_vs_prediction"] = c1
    # Criterion 2: archetype A=1 consultations ~ 1/N of individual (per due step, attrition-corrected)
    if a1.get("api_calls_mean") and ind.get("api_calls_mean"):
        # normalize by due steps to compare per-due-step scaling (T differs across arms)
        a1_perdue = a1["api_calls_mean"] / max(1, a1["T_mean"] // 5)
        ind_perdue = ind["api_calls_mean"] / max(1, ind["T_mean"] // 5)
        ratio = a1_perdue / ind_perdue if ind_perdue else None
        verdicts["C2_archetype_over_individual_perdue"] = {
            "a1_calls_per_due": a1_perdue, "individual_calls_per_due": ind_perdue,
            "ratio": ratio, "target": "~1/mean_pop", "note": "individual per-due = live population, not fixed N"}
    # Criterion 3: A2 ~ 2x A1 per due step
    if a1.get("api_calls_mean") and a2.get("api_calls_mean"):
        a1_pd = a1["api_calls_mean"] / max(1, a1["T_mean"] // 5)
        a2_pd = a2["api_calls_mean"] / max(1, a2["T_mean"] // 5)
        r = a2_pd / a1_pd if a1_pd else None
        verdicts["C3_A2_over_A1_perdue"] = {"a1_per_due": a1_pd, "a2_per_due": a2_pd,
                                            "ratio": r, "target": 2.0,
                                            "pass": bool(r and abs(r - 2.0) <= 0.4)}
    out = {"pricing_per_1M": PRICE, "model": MODEL, "conditions": summ, "verdicts": verdicts,
           "total_study_cost_usd": round(sum(s.get("cost_total_usd", 0) for s in summ.values()), 4)}
    (OUT / "stats.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
