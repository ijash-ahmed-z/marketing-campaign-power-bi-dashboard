# DAX measures

Extracted from the submitted Power BI model.

## Total Impressions

```DAX
sum('Marketing Campaign Performence'[Impressions])
```

## Total Clicks

```DAX
sum('Marketing Campaign Performence'[Clicks])
```

## Total Conversions

```DAX
sum('Marketing Campaign Performence'[Conversions])
```

## Total Revenue of All

```DAX
sum('Marketing Campaign Performence'[Revenue])
```

## Total Spend

```DAX
sum('Marketing Campaign Performence'[Spend])
```

## Total ROI

```DAX
sum('Marketing Campaign Performence'[ROI])
```

## Average of ROI

```DAX
AVERAGE('Marketing Campaign Performence'[ROI])
```

## Best Campaign

```DAX
CALCULATE(
    MAX('Marketing Campaign Performence'[Campaign Name]),
    'Marketing Campaign Performence'[ROI]=MAX('Marketing Campaign Performence'[ROI])
)
```
