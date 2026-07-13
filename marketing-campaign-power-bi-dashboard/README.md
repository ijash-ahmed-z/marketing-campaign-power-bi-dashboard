# Marketing Campaign Performance Dashboard

[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=000)](dashboard/Marketing_Campaign_Analysis_Dashboard.pbix)
[![Python](https://img.shields.io/badge/Python-Model%20inspection-3776AB?logo=python&logoColor=fff)](scripts/export_model_summaries.py)

An interactive Power BI project evaluating campaign spend, revenue, ROI, reach, engagement and conversions across **1,000 campaign records**, eight campaign categories, six regions and six industries.

![Original Power BI dashboard screenshot](assets/dashboard-preview.png)

> Preview shown above is the original report screenshot from the completed Power BI dashboard. A recreated model-based preview is also preserved at `assets/dashboard-preview-recreated.png`.

## Business questions

- Which campaign categories generate the most revenue and the strongest ROI?
- How does performance vary by region and industry?
- What is the relationship between campaign spend and revenue?
- Which channels contribute the most campaigns, clicks and conversions?
- Which campaign produced the highest single-record ROI?

## Headline results

| Metric | Result |
|---|---:|
| Campaign records | 1,000 |
| Total spend | $25,694,414.24 |
| Total revenue | $42,540,575.52 |
| Overall ROAS | 1.66x |
| Average ROI | 67.6% |
| Weighted ROI | 65.6% |
| Total impressions | 503,257,971 |
| Total clicks | 10,255,241 |
| Total conversions | 1,044,279 |

## Key insights

- **Influencer Marketing** had the highest average campaign-category ROI at **109.9%**.
- **Africa** generated the highest total regional revenue at **$8,606,148.78**.
- **Finance** achieved the strongest industry ROAS at **1.75x**.
- The highest individual ROI record was **295.7%** for **Influencer Marketing**.
- The overall funnel produced a **2.04% click-through rate** and a **10.18% click-to-conversion rate**.

More detail is available in [docs/key_findings.md](docs/key_findings.md).

## Dashboard components

- Spend versus revenue by region
- Spend and ROI by campaign category
- ROI comparison by campaign category
- Campaign mix by digital and traditional type
- KPI cards for spend, revenue, average ROI and best campaign
- Region and industry slicers

## Tools and techniques

- **Power BI:** report design, interactive slicers and KPI reporting
- **Power Query:** CSV ingestion, header promotion, type conversion and column renaming
- **DAX:** totals, averages and campaign-level calculations
- **Data modelling:** relationships across campaign, performance and regional summary tables
- **Python:** PBIX model inspection, validation and aggregated output generation

## Repository structure

```text
assets/       Dashboard preview and report background
dashboard/    Power BI PBIX file
data/         Data availability and refresh notes
docs/         Data dictionary, DAX, findings and audit notes
outputs/      Aggregated campaign, region and industry summaries
scripts/      Python extraction script
```

## Open the dashboard

1. Download `dashboard/Marketing_Campaign_Analysis_Dashboard.pbix`.
2. Open it in Microsoft Power BI Desktop.
3. Review [docs/publication_checklist.md](docs/publication_checklist.md) before refreshing the model.
4. Update the local source folder through Power Query or replace it with a parameter.

## Model-quality notes

The submitted PBIX uses the table name `Marketing Campaign Performence`, sums individual ROI values in a `Total ROI` measure and compares total ROI with average ROI in a gauge. These points are documented rather than hidden, together with recommended DAX replacements in [docs/suggested_dax_improvements.md](docs/suggested_dax_improvements.md).

## Author

**Ijash Ahmed Z**  
[LinkedIn](https://www.linkedin.com/in/ijash-ahmed-z/) | [GitHub](https://github.com/ijash-ahmed-z) | [Portfolio](https://ijash-ahmed-z.netlify.app/)
