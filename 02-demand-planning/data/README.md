# Australian clothing retail turnover

Source: Australian Bureau of Statistics, Retail Trade, Australia, catalogue 8501.0, table 11. [ABS conditions](https://www.abs.gov.au/website-privacy-copyright-and-disclaimer) · [tsibbledata documentation](https://tsibbledata.tidyverts.org/reference/aus_retail.html) · [Rdatasets mirror](https://github.com/vincentarelbundock/Rdatasets/blob/master/csv/tsibbledata/aus_retail.csv).

Mirror blob d6c73b95b795922387fcec78f19643072d4f8191. Extracted all 3,456 rows for Clothing retailing, dropped the mirror row number and renamed columns. The analysis and charts are adaptations. No endorsement by ABS is implied.

| Field | Definition |
|---|---|
| region | State or territory |
| industry | Clothing retailing |
| series | ABS series identifier |
| month | Calendar year and abbreviated English month |
| turnover | Monthly retail turnover, AUD millions |

The first observation varies by region. The notebook uses a balanced panel from January 1990 to December 2018. Only historical observations available in the extract are used. Series values may reflect revisions that were unavailable at the original forecasting date.
