#!/usr/bin/env python3
"""Driver-Based Budget Model (Contribution per Unit)

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python driver_based_budget_model.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Driver-Based Budget Model (Contribution per Unit)", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_driver_based_budget_model():
    df = load_data()

    df["contribution_per_unit_aed"] = df["contribution_aed"] / df["units_sold"] * 1
    if "fixed_cost_aed" in df.columns:
        df["fixed_cost_per_unit_aed"] = df["fixed_cost_aed"] / df["units_sold"]
    df = df.sort_values("contribution_per_unit_aed", ascending=False)
    weighted = df["contribution_aed"].sum() / df["units_sold"].sum() * 1
    best, worst = df.iloc[0], df.iloc[-1]
    metrics = {
        "Segments compared": int(len(df)),
        "Weighted-average Contribution per unit (AED)": round(float(weighted), 4),
        "Best segment": str(best["product_line"]),
        "Highest Contribution per unit (AED)": round(float(best["contribution_per_unit_aed"]), 4),
        "Weakest segment": str(worst["product_line"]),
        "Lowest Contribution per unit (AED)": round(float(worst["contribution_per_unit_aed"]), 4),
        "Contribution per unit (AED) range": round(float(best["contribution_per_unit_aed"] - worst["contribution_per_unit_aed"]), 4),
        "Segments above weighted average": int((df["contribution_per_unit_aed"] > weighted).sum()),
        "Total contribution_aed": round(float(df["contribution_aed"].sum()), 2),
        "Total units_sold": round(float(df["units_sold"].sum()), 2),
    }
    cols = ["product_line", "contribution_aed", "units_sold", "contribution_per_unit_aed"] + (["fixed_cost_per_unit_aed"] if "fixed_cost_per_unit_aed" in df.columns else [])
    summary = df[cols].round(4)
    notes = [
        f"{best['product_line']} leads at {best['contribution_per_unit_aed']:.2f} vs a weighted average of {weighted:.2f}; {worst['product_line']} trails at {worst['contribution_per_unit_aed']:.2f}.",
        "Weighted average (totals ratio) is used instead of a simple mean so large segments carry their proper weight.",
        "Next step in practice: split the gap into price/rate, volume/mix and cost effects before setting targets.",
    ]

    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_driver_based_budget_model()
    write_outputs(_metrics, _summary, _notes)
