# Supermarket sample

[Source CSV in Plotly datasets](https://github.com/plotly/datasets/blob/master/supermarket_Sales.csv) · Git blob ea89c6186ef627720bdf0cceb011eb46e10089bc.

The working extract keeps all 1,000 rows in source order. Nine fields are retained. Dates use month/day/year. The sample covers January 1 through March 30, 2019. Its collection method, currency and representativeness are unverified. Treat it as a teaching example. No rights over the original data are claimed.

| Local field | Original column | Interpretation |
|---|---|---|
| invoice | Invoice ID | Unique transaction key |
| branch | Branch | A, B or C |
| category | Product line | Recorded category |
| unit_price | Unit price | Price before tax |
| quantity | Quantity | Units in invoice |
| tax | Tax 5% | Tax amount |
| total | Total | Amount including tax |
| day | Date | Transaction date |
| reported_income | Gross income | Audited only, excluded from profit analysis |

The extract omits demographics, customer type, rating, payment details, time and unused financial fields. Monetary values retain four-decimal precision.
