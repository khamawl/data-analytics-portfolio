# Promotion economics

[Read the analysis](analysis.ipynb) · [Experiment data](data/README.md) · [Evaluation table](results/evaluation.csv) · [Cost scenarios](results/scenarios.csv)

## Would you pay 15 cents to send this offer?

**No, given the observed average response.** The evaluation sample had 339 purchases among 20,748 recipients and 141 among 20,902 controls. The estimated uplift amounts to about 96 additional purchases per 10,000 messages. That is about $959 in revenue for $1,500 in contact costs, even before product costs.

![Lift and uncertainty relative to the break-even threshold](results/break-even.png)

| Audience | Lift | Approximate 95% interval | Net sales after contact cost per 10,000 sends |
|---|---:|---:|---:|
| All | 0.96 pp | 0.75–1.16 pp | −$541 |
| V4 = 2 | 1.42 pp | 1.15–1.70 pp | −$77 |

The anonymous subgroup was selected from 16 overlapping rules by its lower confidence bound in the training file. Its interval straddles break-even. The subgroup is exploratory and needs a prospective test. The hypothetical $10 sale and $0.15 cost are scenario inputs. No contribution margin or long-term sales data are available.

[Candidate screening](results/screen.csv) · [Environment and execution](../README.md#reproduce)
