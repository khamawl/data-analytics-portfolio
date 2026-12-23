# Customer retention and revenue concentration

[Read the analysis](analysis.ipynb) · [Segment table](results/segments.csv) · [Cohorts](results/cohorts.csv) · [Data notes](data/README.md)

## A priority list for the retention team

A small group of recent, frequent buyers represents 7.9% of the audience but generates 40.0% of next-quarter revenue. Sending them a blanket discount risks subsidizing purchases they would have made anyway.

![Buyer mix compared with next-window sales](results/concentration.png)

| Action | Evidence | What would change the decision |
|---|---|---|
| Monitor the recent high-spend group | 1,873 buyers generated $125,267 in days 90–179 | Check margin and service issues before offering incentives. |
| Test a reminder for quiet repeat buyers | 4,490 buyers, 31.4% subsequent purchase rate | Compare incremental contribution against a randomized holdout. |
| Avoid treating all one-time buyers as lost | 11.3% of lower-spend one-day buyers returned | Check contact costs and organic repurchase first. |

Days 0–89 define customer segments. Days 90–179 measure later spending. Raising the cutoff from $35 to $75 still leaves at least 36% of subsequent revenue with the recent high-spend group. The data cover one historical acquisition quarter, so recalibrate the rule before using it elsewhere.

[Environment and execution](../README.md#reproduce)
