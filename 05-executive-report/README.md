# Forecast review for retail operations

[Power BI project](Plan.pbip) · [DAX measures](measures.dax) · [Model and Power Query](Plan.SemanticModel/model.bim) · [Expected results](reference.csv)

## Where should a planning team keep the seasonal benchmark?

The adjusted forecast won over the full three years. **2017 tells a different story.** In that year, it underperformed the same-month-last-year baseline in five of eight markets. Use the year filter to see where that reversal happened.

![Static analytical preview of forecast performance](preview.png)

The image above is an independent rendering of the data by [verify.py](verify.py). It is not a screenshot of Power BI Desktop.

## Open the report

1. Download or clone the repository. Keep Plan.pbip and both adjacent folders together.
2. Open Plan.pbip in Power BI Desktop with Power BI Projects and enhanced report format support. Refresh the model to load the embedded Power Query tables. No database credentials or machine-specific paths are used.
3. Compare the cards with the table below, then select 2017 and inspect the market detail.

| Selection | Actual AUD m | WAPE | Signed bias | Markets behind |
|---|---:|---:|---:|---:|
| All | 49,203.8 | 3.97% | +0.21% | 2 |
| 2016 | 16,070.3 | 3.35% | −0.82% | 2 |
| 2017 | 16,213.5 | 4.68% | +3.38% | 5 |
| 2018 | 16,920.0 | 3.89% | −1.83% | 2 |

## How the model works

The [forecast ledger](../02-demand-planning/results/forecasts.csv) supplies 288 market-month observations from the [Australian clothing retail case](../02-demand-planning/data/README.md). The model embeds a snapshot of those rows. Refreshing loads that snapshot. It does not fetch new statistics.

- **Sales** contains observed, adjusted and seasonal turnover in AUD millions.
- **Period** maps 36 month labels to calendar years. **Market** holds eight unique regions. Each dimension filters Sales through a one-to-many relationship.
- **WAPE** divides the sum of absolute market-month errors by total turnover. Taking the absolute value after adding all errors would cancel opposite misses.
- **Gain pp** subtracts adjusted WAPE from seasonal WAPE in percentage points. **Markets behind** counts regions with negative gain under the selected year filter.

## Checks

Run **python 05-executive-report/verify.py** from the repository root after installing the Python requirements. The script compares the embedded inputs with the CSV, checks relationship keys and visual bindings, calculates reference values and rebuilds the preview. It overwrites reference.csv and preview.png.

The PBIR files were checked against Microsoft JSON schemas. Desktop rendering, Power Query execution and DAX engine behavior remain unverified. The reference values above provide an acceptance test.
