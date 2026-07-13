# Publication checklist

Before publishing or presenting this project, review the following items in Power BI Desktop:

1. **Replace local data paths.** The three Power Query sources point to a local Windows folder. Update them through **Transform data > Data source settings**, or replace the folder path with a parameter.
2. **Correct the model table name.** `Marketing Campaign Performence` should be renamed to `Marketing Campaign Performance`.
3. **Review the `Total ROI` measure.** Summing ROI values can be misleading. Prefer weighted ROI: `(Total Revenue - Total Spend) / Total Spend`, or ROAS: `Total Revenue / Total Spend`.
4. **Review the `Best Campaign` measure.** The current DAX filters rows to the maximum individual ROI and then applies `MAX` to campaign names. A `TOPN`-based measure is clearer and more deterministic.
5. **Review the gauge.** The report compares `Total ROI` with `Average ROI`, which are on different scales. Replace the gauge with weighted ROI against a defined target.
6. **Confirm data redistribution rights.** This repository package includes the PBIX and aggregated outputs, but not the original source CSV files.
7. **Export the original dashboard screenshot.** Replace `assets/dashboard-preview.png` with a direct Power BI export if you want the README to show the exact report styling.
