# Driver-Based Budget Model (Contribution per Unit)

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** FP&A & Forecasting · **Tools:** Python, pandas

## Problem
Budgets built as last year plus a percentage cannot explain which operational drivers create profit.

## What this project does
Contribution-per-unit economics by product line — the driver layer a real budget should be built on.

## Method
1. Define the KPI as a ratio of two auditable totals.
2. Rank segments and compare with the weighted average.
3. Quantify the best-to-weakest gap for follow-up.

## How to run
```bash
pip install -r requirements.txt
python driver_based_budget_model.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (6 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `driver_based_budget_model.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
FP&A, Forecasting, Scenario analysis, Management reporting · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Segments compared: 6
- Weighted-average KPI: 48.9078
- Best segment: Product B
- Best KPI: 62.835
- Weakest segment: Product C
- Weakest KPI: 22.4222

Full results: `outputs/results.md`.
