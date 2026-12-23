# Promotion experiment data lineage

The [Starbucks promotion exercise mirror](https://github.com/evertonbin/starbucks-promotion-optimization) supplies [training.csv](https://github.com/evertonbin/starbucks-promotion-optimization/blob/main/training.csv) and [Test.csv](https://github.com/evertonbin/starbucks-promotion-optimization/blob/main/Test.csv). The case uses an illustrative price of $10 and $0.15 per send. No affiliation with the brand is implied.

The [working table](experiment.csv) collapses 126,184 assignments into 1,024 count cells. It retains everything used in the analysis. The ID and continuous V2 and V3 values were excluded. Discrete features are anonymous and cannot support demographic claims.

| Column | Meaning |
|---|---|
| split | discovery for training, confirmation for the evaluation file |
| arm | Yes for offer, No for control |
| V1, V4, V5, V6, V7 | Original coded levels of five categorical variables |
| customers | Total people in this cell |
| buyers | People with purchase = 1 in this cell |

To rebuild the extract, save both files beside prepare.py and run **python prepare.py training.csv Test.csv**. This replaces the bundled CSV. The script verifies IDs do not overlap. Counts are sufficient for the two-proportion interval used here. The split name does not imply preregistration.
