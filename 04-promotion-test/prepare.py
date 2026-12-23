"""Rebuild aggregated data from training.csv and Test.csv in that order."""
from pathlib import Path
import sys
import pandas as pd

parts = []
for split, filename in zip(["discovery", "confirmation"], sys.argv[1:], strict=True):
    frame = pd.read_csv(filename)
    assert set(frame.purchase) == {0,1}
    frame["split"] = split
    parts.append(frame)
people = pd.concat(parts, ignore_index=True).rename(columns={"Promotion":"arm"})
assert len(people) == 126184 and people.ID.is_unique
keys = ["split", "arm", "V1", "V4", "V5", "V6", "V7"]
assert not people[keys].isna().any().any()
cells = people.groupby(keys).agg(customers=("ID","size"), buyers=("purchase","sum"))
cells.to_csv(Path(__file__).parent / "data" / "experiment.csv")
