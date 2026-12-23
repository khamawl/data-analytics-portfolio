# CDNOW data lineage

Peter Fader and Bruce Hardie describe the [CDNOW master sample](https://brucehardie.com/notes/026/). The cohort consists of first-time buyers from January–March 1997, followed through June 1998. The transaction source was the [lifetimes mirror](https://github.com/CamDavidsonPilon/lifetimes/blob/master/lifetimes/datasets/CDNOW_master.txt), blob 6308e9b5d656a3fac6749bc49038bbb8e728edfb.

[customers.csv](customers.csv) includes every buyer once. Identifiers are removed. Identical summaries may represent different people. Do not deduplicate. Same-day orders count as one shopping day and all their dollars count toward revenue.

| Field | Definition |
|---|---|
| cohort | Acquisition month, 01 to 03 in 1997 |
| days_since | 90 minus the last shopping day index in days 0–89 |
| shopping_days | Unique shopping dates in days 0–89 |
| first90_cents | Total cents in days 0–89 |
| next90_cents | Total cents in days 90–179 |
| year_cents | Total cents in days 0–364 |

The notebook needs only the bundled CSV. To reconstruct it from source, run **python prepare.py CDNOW_master.txt** inside the project directory with the linked input saved locally. The script replaces the derived CSV.
