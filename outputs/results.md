# Results — Driver-Based Budget Model (Contribution per Unit)

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Segments compared:** 6
- **Weighted-average Contribution per unit (AED):** 48.9078
- **Best segment:** Product B
- **Highest Contribution per unit (AED):** 62.835
- **Weakest segment:** Product C
- **Lowest Contribution per unit (AED):** 22.4222
- **Contribution per unit (AED) range:** 40.4128
- **Segments above weighted average:** 3
- **Total contribution_aed:** 19635077.74
- **Total units_sold:** 401470.94

## Interpretation

- Product B leads at 62.83 vs a weighted average of 48.91; Product C trails at 22.42.
- Weighted average (totals ratio) is used instead of a simple mean so large segments carry their proper weight.
- Next step in practice: split the gap into price/rate, volume/mix and cost effects before setting targets.

Full detail: `outputs/summary.csv`.
