"""Recompute category totals and all 288 forecasts independently of pandas."""
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from datetime import datetime
from math import isclose

ROOT = Path(__file__).resolve().parent
def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

sales = ROOT / "01-sales-audit"
rows = read(sales / "data/transactions.csv")
assert len(rows) == len({r["invoice"] for r in rows}) == 1000
deltas = defaultdict(Decimal)
for r in rows:
    assert Decimal(r["tax"]) == Decimal(r["reported_income"])
    deltas[r["category"]] += Decimal(r["total"]) * {"A": -1, "B": 0, "C": 1}[r["branch"]]
assert deltas == {r["category"]: Decimal(r["gap"]) for r in read(sales / "results/categories.csv")}
assert sum(deltas.values()) == Decimal("4368.3360")
print("Sales reconciled across all six categories.")

project = ROOT / "02-demand-planning"
history = defaultdict(dict)
for r in read(project / "data/clothing.csv"):
    d = datetime.strptime(r["month"], "%Y %b")
    history[r["region"]][12*d.year + d.month] = float(r["turnover"])
ledger = read(project / "results/forecasts.csv")
assert len(ledger) == len({(r["month"], r["region"]) for r in ledger}) == 288
absolute = defaultdict(float)
total = 0
for r in ledger:
    d = datetime.fromisoformat(r["month"])
    t = 12*d.year + d.month
    h = history[r["region"]]
    rate = sum(h[j] for j in range(t-12, t)) / sum(h[j] for j in range(t-24, t-12))
    assert h[t] == float(r["Actual"])
    total += h[t]
    for rule, prediction in {"Last month": h[t-1], "Last year": h[t-12],
                             "Growth adjusted": h[t-12]*rate}.items():
        assert isclose(float(r[rule]), prediction, abs_tol=0.000001)
        absolute[rule] += abs(prediction - h[t])
for r in read(project / "results/test_scores.csv"):
    assert abs(absolute[r[""]] / total * 100 - float(r["WAPE %"])) < 0.00001
print("All 288 rows and three WAPE scores reconciled.")
