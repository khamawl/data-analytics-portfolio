"""Rebuild from a local copy of CDNOW_master.txt. No network access required."""
from pathlib import Path
import sys
import pandas as pd

raw = pd.read_csv(sys.argv[1], sep=r"\s+", dtype={"customer_id": str})
assert len(raw) == 69659 and raw.customer_id.nunique() == 23570
raw["date"] = pd.to_datetime(raw.date.astype(str), format="%Y%m%d")
raw["start"] = raw.groupby("customer_id").date.transform("min")
raw["age"] = (raw.date - raw.start).dt.days
raw["cents"] = (raw.dollar_value * 100).round().astype(int)
assert raw.start.max() + pd.Timedelta(days=364) <= raw.date.max()
first = raw[raw.age < 90].groupby("customer_id")
summary = first.agg(days_since=("age","max"), shopping_days=("age","nunique"),
                    first90_cents=("cents","sum"))
summary.insert(0, "cohort", first.start.min().dt.strftime("%m"))
summary["days_since"] = 90 - summary.days_since
for field, lo, hi in [("next90_cents",90,180), ("year_cents",0,365)]:
    totals = raw[raw.age.between(lo,hi-1)].groupby("customer_id").cents.sum()
    summary[field] = totals.reindex(summary.index, fill_value=0)
lines = sorted(summary.to_csv(index=False, header=False).splitlines())
dest = Path(__file__).parent / "data" / "customers.csv"
dest.write_text(",".join(summary.columns) + "\n" + "\n".join(lines) + "\n", encoding="utf8")
