# Suggested DAX improvements

```DAX
Weighted ROI =
DIVIDE(
    [Total Revenue of All] - [Total Spend],
    [Total Spend]
)
```

```DAX
ROAS =
DIVIDE(
    [Total Revenue of All],
    [Total Spend]
)
```

```DAX
Best Campaign by Average ROI =
VAR TopCampaign =
    TOPN(
        1,
        SUMMARIZE(
            'Marketing Campaign Performance',
            'Marketing Campaign Performance'[Campaign Name],
            "CampaignROI", AVERAGE('Marketing Campaign Performance'[ROI])
        ),
        [CampaignROI], DESC,
        'Marketing Campaign Performance'[Campaign Name], ASC
    )
RETURN
    MAXX(TopCampaign, 'Marketing Campaign Performance'[Campaign Name])
```
