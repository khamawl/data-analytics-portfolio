# Clothing turnover forecast

[Open the notebook](analysis.ipynb) · [Input data](data/clothing.csv) · [Definitions](data/README.md)

## Which rule should a planning team try?

Use last year’s corresponding month scaled by growth over the last two complete 12-month windows. Keep the unchanged seasonal forecast as the benchmark. Selection used 2011–2015. The test covered January 2016 through December 2018.

| One-month-ahead rule | Validation WAPE | Test WAPE | Test bias |
|---|---:|---:|---:|
| Last month | 15.26% | 15.26% | −0.38% |
| Same month last year | 7.96% | 5.46% | −3.92% |
| Growth adjusted | 7.23% | 3.97% | +0.21% |

![Regional change in WAPE](results/regions.png)

**Where it failed.** In New South Wales in December 2017, the model forecast AUD 844.0 million against AUD 791.2 million observed. A seasonal forecast of AUD 809.2 million was closer. Review holiday months and regional residuals separately. Avoid adding a special December correction based on one observation.

WAPE is the sum of absolute errors divided by total turnover. Bias is the sum of signed forecast errors divided by total turnover. Both metrics weight larger markets more heavily. This exercise tests historical turnover, not current unit demand.

[Forecasts](results/forecasts.csv) · [Regional errors](results/regions.csv) · [Test scores](results/test_scores.csv) · [Setup](../README.md#reproduce)
