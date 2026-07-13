# Power Query transformations

The PBIX contains three CSV-based queries. Local Windows paths have been replaced below with `<LOCAL_FOLDER>`.

## Marketing Campaign Data

```powerquery
let
    Source = Folder.Files("<LOCAL_FOLDER>"),
    #"<LOCAL_FOLDER>\_marketing campaign details csv" = Source{[#"Folder Path"="<LOCAL_FOLDER>\",Name="marketing campaign details.csv"]}[Content],
    #"Imported CSV" = Csv.Document(#"<LOCAL_FOLDER>\_marketing campaign details csv",[Delimiter=",", Columns=5, Encoding=1252, QuoteStyle=QuoteStyle.None]),
    #"Promoted Headers" = Table.PromoteHeaders(#"Imported CSV", [PromoteAllScalars=true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",{{"CampaignName", type text}, {"Type", type text}, {"AverageSpend", type number}, {"AverageROI", type number}, {"TotalCampaigns", Int64.Type}}),
    #"Renamed Columns" = Table.RenameColumns(#"Changed Type",{{"CampaignName", "Campaign Name"}, {"AverageSpend", "Average Spend"}, {"AverageROI", "Average ROI"}, {"TotalCampaigns", "Total Campaigns"}}),
    #"Changed Type1" = Table.TransformColumnTypes(#"Renamed Columns",{{"Campaign Name", type text}, {"Type", type text}, {"Average Spend", type number}, {"Average ROI", type number}, {"Total Campaigns", Int64.Type}})
in
    #"Changed Type1"
```

## Marketing Campaign Performence

```powerquery
let
    Source = Folder.Files("<LOCAL_FOLDER>"),
    #"<LOCAL_FOLDER>\_marketing campaign performance csv" = Source{[#"Folder Path"="<LOCAL_FOLDER>\",Name="marketing campaign performance.csv"]}[Content],
    #"Imported CSV" = Csv.Document(#"<LOCAL_FOLDER>\_marketing campaign performance csv",[Delimiter=",", Columns=10, Encoding=1252, QuoteStyle=QuoteStyle.None]),
    #"Promoted Headers" = Table.PromoteHeaders(#"Imported CSV", [PromoteAllScalars=true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",{{"CampaignID", Int64.Type}, {"CampaignName", type text}, {"Region", type text}, {"Industry", type text}, {"Spend", type number}, {"Impressions", Int64.Type}, {"Clicks", Int64.Type}, {"Conversions", Int64.Type}, {"Revenue", type number}, {"ROI", type number}}),
    #"Renamed Columns" = Table.RenameColumns(#"Changed Type",{{"CampaignID", "Campaign ID"}, {"CampaignName", "Campaign Name"}})
in
    #"Renamed Columns"
```

## Region Performance

```powerquery
let
    Source = Folder.Files("<LOCAL_FOLDER>"),
    #"<LOCAL_FOLDER>\_region performance csv" = Source{[#"Folder Path"="<LOCAL_FOLDER>\",Name="region performance.csv"]}[Content],
    #"Imported CSV" = Csv.Document(#"<LOCAL_FOLDER>\_region performance csv",[Delimiter=",", Columns=4, Encoding=1252, QuoteStyle=QuoteStyle.None]),
    #"Promoted Headers" = Table.PromoteHeaders(#"Imported CSV", [PromoteAllScalars=true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",{{"Region", type text}, {"TotalSpend", type number}, {"TotalRevenue", type number}, {"AverageROI", type number}}),
    #"Renamed Columns" = Table.RenameColumns(#"Changed Type",{{"TotalSpend", "Total Spend"}, {"TotalRevenue", "Total Revenue"}, {"AverageROI", "Average ROI"}})
in
    #"Renamed Columns"
```
