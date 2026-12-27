# Data notes: Sprint 2 (Charan)

## What changed in cleaning
- `ml/clean.py` keeps only the 8 teams that appear on the web page.
- Missing cities are set to Dubai; matches without a winner are dropped.
- Team and city names are standardised (Delhi Daredevils to Delhi Capitals, Rising Pune Supergiants to Rising Pune Supergiant, Bangalore to Bengaluru).
- Result: 568 matches and 8 teams. `ml/clean.py` prints `missing city/winner: 0 0`.

## Why 568 becomes 545
The cleaned match table has 568 matches from the 8 current teams. The feature table keeps only matches with a normal result that were not affected by the DLS method. That filter removes 23 matches, leaving 545 for training. The check printed `568 545 23`.

## Findings from the training-table check
1. The batting team wins about 53% of rows (balance 0.532). The majority-guess baseline is about 53%.
2. Some cities have very few matches: Kimberley 1, Bloemfontein 2, East London 2, Cuttack 3, Cape Town 3. The model cannot learn much about them.
3. Rows from the same match look alike, so the data must be split by match, not by row.

## Chart patterns
1. Chase success falls as runs left rise (`docs/chase_vs_runs_left.png`): 83.3% with 0 to 19 runs left, 53.2% with 80 to 99, and 0.0% with 220 to 239.
2. Chase success rises as wickets left rise (`docs/chase_vs_wickets_left.png`): 0.0% with no wickets left, 31.0% with 5, and 67.3% with 10.

## Sample tests on the model (`ml/test_model.py`)
| Case | Predicted % | Expected |
|---|---|---|
| Needs 5 off 12 balls, 8 wickets left | 97.6 | high |
| Needs 80 off 60 balls, 7 wickets left | 72.1 | above 50 |
| Needs 100 off 30 balls, 3 wickets left | 0.8 | low |
| Needs 60 off 24 balls, 1 wicket left | 2.2 | low |

Direction checks: passed.

Real rows from `features.csv` (`ml/sample_rows.py`):
| Row (batting v bowling, runs left, balls left, wickets left) | Predicted % | Actual result | Hit? |
|---|---|---|---|
| RCB v KXIP, 76 / 40 / 8 | 47.8 | 1 | No (just below 50) |
| CSK v MI, 64 / 52 / 8 | 86.9 | 1 | Yes |
| RCB v KXIP, 47 / 30 / 7 | 64.1 | 1 | Yes |