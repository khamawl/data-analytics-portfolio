# Khamidullo Omonullaev | Retail and marketing analytics

I use SQL, Python and Power BI to investigate sales, customer behavior and marketing decisions. The notebooks include their inputs, calculations and saved outputs.

**Start with the [campaign decision](04-promotion-test/analysis.ipynb)** for a short example of why a higher purchase rate can still cost money. For BI work, open the [forecast review](05-executive-report/README.md).

| Business question | Finding | Methods |
|---|---|---|
| [Should an offer run again?](04-promotion-test/README.md) | A 0.96 percentage point lift fell short of the 1.50 points needed to cover contact costs. | A/B testing, uncertainty, cost sensitivity |
| [Which buyers drive repeat sales?](03-customer-value/README.md) | 7.9% of buyers generated 40.0% of sales in the next 90 days. | RFM, cohorts, observed customer value |
| [Where does the forecast fail?](05-executive-report/README.md) | In 2017 the adjusted rule trailed the baseline in five of eight markets. | Power BI, DAX, Power Query |
| [Can a simple forecast beat last year?](02-demand-planning/analysis.ipynb) | Across three years, weighted error fell from 5.46% to 3.97%. | Time series, rolling evaluation |
| [Why did a branch with fewer receipts sell more?](01-sales-audit/analysis.ipynb) | A larger average ticket offset 12 fewer sales. A profit field matched tax on every row. | SQLite, reconciliation, bootstrap |

## Campaign economics

The estimated sales from 10,000 extra contacts came to about $959, against $1,500 in sending costs. The smaller audience remains an experiment candidate because its interval spans break-even.

[Read the notebook](04-promotion-test/analysis.ipynb) · [Inspect the data](04-promotion-test/data/README.md) · [Review the cost scenarios](04-promotion-test/results/scenarios.csv)

![Conversion lift with the economic break-even line](04-promotion-test/results/break-even.png)

## Retail planning

A forecast that wins overall can still lose in individual markets and years. This report uses the same 288 out-of-sample predictions as the forecasting notebook.

[Power BI source and setup](05-executive-report/README.md) · [DAX](05-executive-report/measures.dax) · [Forecast ledger](02-demand-planning/results/forecasts.csv)

![Static preview of regional turnover and forecast errors](05-executive-report/preview.png)

## Reproduce

Use Python 3.12 in a clean environment from the repository root.

~~~bash
python -m pip install -r requirements.txt
python check_results.py
python 05-executive-report/verify.py
python -m jupyterlab
~~~

Open any analysis.ipynb and run the cells in order. Keep each notebook beside its data and plotting helper. Internet access is unnecessary after installation. Re-running regenerates the analytical outputs. Power BI Desktop is only required to interact with the PBIP project. Each project directory contains its own decision memo.

## Scope

Independent portfolio studies using public educational and statistical datasets. Source attribution, cleaning steps, and feature transformations are documented in each project.
