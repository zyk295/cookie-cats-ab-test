# Cookie Cats A/B Test (guided practice)

A learning project: does moving the first gate in the mobile game Cookie Cats
from level 30 to level 40 change player retention?

This is a practice analysis of a widely used public dataset, not original research.

## Data

Kaggle, search for "Cookie Cats" / "Mobile Games A/B Testing".
Download `cookie_cats.csv` into `data/`. The data file is not committed to this repository.

| Column | Meaning |
|---|---|
| `userid` | Player ID |
| `version` | `gate_30` (control) or `gate_40` (treatment) |
| `sum_gamerounds` | Rounds played after install |
| `retention_1` | Came back 1 day after installing |
| `retention_7` | Came back 7 days after installing |

## Plan

- [ ] 1. Data checks and group-level metrics (SQL)
- [ ] 2. Hypothesis tests and confidence intervals
- [ ] 3. Sample ratio mismatch, power and sample size
- [ ] 4. Recommendation: ship or not, and why

## Results

To be filled in after the analysis.

## References

List every public analysis or code source consulted.
