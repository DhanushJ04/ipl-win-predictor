## Data and QA (Charan)

### Data
The cleaned match table has 568 matches from the 8 teams on the web page. The feature table has 62,923 rows from 545 matches. The 23 matches removed between these two steps are those with a non-normal result or a DLS adjustment.

### Charts
Chase success against runs left: `chase_vs_runs_left.png`. Chase success against wickets left: `chase_vs_wickets_left.png`. Both show the pattern the model should learn: fewer runs left and more wickets in hand mean a higher chance of winning.

### Checks
- `ml/check_training.py`: All checks passed. Rows: 62,923. Matches: 545. Zero missing values. Zero duplicates. Balance: 0.532.
- `ml/test_model.py`: Direction checks passed.
- `ml/sample_rows.py`: 2 of 3 real rows predicted correctly.

### Why the baseline matters
Always guessing the majority result gives about 53%. The model's test accuracy of 73.9% and 5-fold mean of 76.5% are both well above that.