# Khamidullo Omonullaev | Retail analytics

Two questions for a retail operations team. Each notebook includes the underlying data, runnable code, saved results and a decision with its limits.

## [01 · Why did the branch with fewer transactions sell more?](01-sales-audit/analysis.ipynb)

**SQL · pandas · data quality · bootstrap**

Branch C processed 12 fewer receipts than A and still recorded 4.1% higher sales. The largest positive category difference was food and beverages. The largest offset came from home and lifestyle. A field labeled gross income exactly matched tax on all 1,000 invoices, so the analysis stops short of ranking profitability.

[Decision memo](01-sales-audit/README.md) · [SQL query](01-sales-audit/categories.sql) · [Data](01-sales-audit/data/README.md)

![Sales differences for six categories](01-sales-audit/results/categories.png)

## [02 · Can a simple adjustment beat last year’s sales forecast?](02-demand-planning/analysis.ipynb)

**Python · time series · rolling backtest · forecast bias**

A growth-adjusted seasonal rule cut WAPE from 5.46% to 3.97% across 288 out-of-sample observations. Two regions worsened. The notebook examines the largest miss and explains why the aggregate result alone is insufficient for a rollout.

[Decision memo](02-demand-planning/README.md) · [288 forecasts](02-demand-planning/results/forecasts.csv) · [Data](02-demand-planning/data/README.md)

![Regional improvement over the seasonal forecast](02-demand-planning/results/regions.png)

## Reproduce

Use Python 3.12. Run these commands from the repository root in a clean environment.

~~~bash
python -m pip install -r requirements.txt
python check_results.py
python -m jupyterlab
~~~

Open either analysis.ipynb and run all cells in order. Keep each project next to its data and plotting helper. The calculations run offline after installation. The results directory contains generated files. Re-running overwrites those files. The verification script independently checks the saved results using the standard library.

## Scope

Independent, AI-assisted portfolio studies on public teaching and statistical datasets. No client relationships or realized financial benefits are implied. Attribution and transformations are documented with each dataset.
