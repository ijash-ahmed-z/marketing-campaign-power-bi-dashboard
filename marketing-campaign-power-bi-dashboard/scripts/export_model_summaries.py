from pathlib import Path
import pandas as pd
from pbixray import PBIXRay

PBIX_PATH = Path("dashboard/Marketing_Campaign_Analysis_Dashboard.pbix")
OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

with PBIXRay(PBIX_PATH) as model:
    df = model.get_table("Marketing Campaign Performence")


def summarize(group_col: str) -> pd.DataFrame:
    result = df.groupby(group_col, dropna=False).agg(
        Campaigns=("Campaign ID", "count"),
        Spend=("Spend", "sum"),
        Revenue=("Revenue", "sum"),
        Impressions=("Impressions", "sum"),
        Clicks=("Clicks", "sum"),
        Conversions=("Conversions", "sum"),
        Average_ROI=("ROI", "mean"),
    ).reset_index()
    result["ROAS"] = result["Revenue"] / result["Spend"]
    result["CTR"] = result["Clicks"] / result["Impressions"]
    result["Click_to_Conversion_Rate"] = result["Conversions"] / result["Clicks"]
    return result

for column, filename in [
    ("Campaign Name", "performance_by_campaign.csv"),
    ("Region", "performance_by_region.csv"),
    ("Industry", "performance_by_industry.csv"),
]:
    summarize(column).to_csv(OUTPUT_DIR / filename, index=False)

print(f"Exported summaries from {len(df):,} campaign records.")
