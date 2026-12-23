# Branch sales audit

[Open the notebook](analysis.ipynb) · [Input data](data/transactions.csv) · [Definitions](data/README.md)

## What would change the manager’s decision?

Branch C recorded 110,568.71 against A’s 106,200.37. With A’s average ticket, C’s lower receipt count would have reduced sales by 3,748.25. C’s larger ticket added 8,116.58 at its observed volume. The exact net difference rounds to 4,368.34. Components are rounded separately.

![Category gap](results/categories.png)

| Signal | What to check next |
|---|---|
| C sold 6,603.75 more food and beverages | Compare assortment, promotions and stockouts on matched days. |
| A sold 8,521.64 more home and lifestyle products | Ask whether C stocked the same products before proposing a pricing change. |
| Recorded income equals tax on every row | Request independent purchase costs before discussing margins. |

The average ticket difference is +24.75. Its receipt-level bootstrap interval spans −12.29 to +61.89. Transaction variability alone makes a permanent pricing change hard to justify.

[Branch totals](results/branch_summary.csv) · [Category breakdown](results/categories.csv) · [SQL](categories.sql)

See the [setup instructions](../README.md#reproduce). The notebook creates an in-memory SQLite database, so no database server is required.
