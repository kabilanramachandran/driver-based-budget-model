# Driver-Based Budget Model (Contribution per Unit)

**Contribution-per-unit economics by product line — the driver layer a real budget should be built on.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: FP&A & Forecasting · Tools: Python, pandas

![Driver-Based Budget Model (Contribution per Unit) — dashboard summary from sample data](outputs/dashboard.png)
*Dashboard computed from this project's synthetic sample data by running the code — KPI cards, chart and detail view. Not real company results.*

![Driver-Based Budget Model (Contribution per Unit) — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Key numbers from the sample run

| Metric | Sample value |
|---|---:|
| Segments compared | 6 |
| Weighted-average Contribution per unit (AED) | 48.9078 |
| Best segment | Product B |
| Highest Contribution per unit (AED) | 62.835 |
| Weakest segment | Product C |
| Lowest Contribution per unit (AED) | 22.4222 |

> **Insight:** Product B leads at 62.83 vs a weighted average of 48.91; Product C trails at 22.42.

## The problem it solves
Budgets built as last year plus a percentage cannot explain which operational drivers create profit.

## Approach
1. Compute the headline ratio from two auditable totals — numerator and denominator are both in `outputs/summary.csv`.
2. Rank segments and compare with the weighted average.
3. Quantify the highest-to-lowest gap for follow-up.

## Skills on show — hire me for
This project demonstrates budgeting and sensitivity analysis — and capex appraisals with a clear decision rule. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

Available for freelance/consulting engagements in this area: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python driver_based_budget_model.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (6 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `driver_based_budget_model.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
FP&A, Forecasting, Scenario analysis, Management reporting · Python, pandas

## Limitations
Rules and rates here are documented sample inputs, not your company's policy. Nothing in this repo is tax, audit or investment advice.

---
Related projects: [rolling-forecast-13-week-cashflow](https://github.com/kabilanramachandran/rolling-forecast-13-week-cashflow) · [scenario-planning-revenue-sensitivity](https://github.com/kabilanramachandran/scenario-planning-revenue-sensitivity)
