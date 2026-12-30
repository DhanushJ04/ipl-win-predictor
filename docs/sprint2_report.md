# IPL Win Predictor: Sprint 2 Report

**Team Phoenix:** Charan Kumar, Shishir, Dhanush, Janesh  
**Sprint:** 21–26 December 2026  
**Status updated:** 30 December 2026  
**Status:** All four team members' Sprint 2 contributions are merged. Backend tests and end-to-end frontend integration have passed. Final report review is pending.

## 1. Summary and objectives

The IPL Win Predictor estimates the chances of the batting and bowling teams winning an IPL match during the second innings. Team Phoenix is rebuilding the earlier [shishir-20/IPL-WIN-PREDICTOR](https://github.com/shishir-20/IPL-WIN-PREDICTOR) project in the [team repository](https://github.com/DhanushJ04/ipl-win-predictor).

Sprint 2 focused on correcting the training dataset and features, training and evaluating a machine learning model, providing a working Flask prediction API, and integrating the predictor with the web page.

## 2. Data and quality assurance (Charan)

The dataset covers IPL seasons from 2008 to 2019. Cleaning fills missing cities with Dubai, removes matches without a winner, standardises team and city names, and retains only the eight teams supported by the application.

| Dataset or check | Verified result |
|---|---:|
| Cleaned matches | 568 |
| Cleaned deliveries | 134,876 |
| Supported teams | 8 |
| Cities | 28 |
| Missing cities and winners | 0 |
| Matches used for modelling | 545 |
| Feature-table rows | 62,923 |
| Missing values in feature table | 0 |
| Duplicate feature rows | 0 |

The feature table keeps only matches with a normal result and no DLS adjustment. This removes 23 of the 568 cleaned matches, leaving 545 matches for training and evaluation.

### Data findings

- The batting team wins in 53.2% of the feature rows, giving a majority-class baseline of 53.2%.
- Some cities have few matches, including Kimberley (1), Bloemfontein (2), East London (2), Cuttack (3) and Cape Town (3). This limits the evidence available to learn city-specific effects.
- Delivery rows from the same match are related. Training and testing must therefore be separated by match to reduce data leakage.

### Chase success by runs left

![Chase success by runs left](chase_vs_runs_left.png)

The observed success rate declines as more runs remain: 83.3% for 0–19 runs left, 53.2% for 80–99, and 0.0% for 220–239.

### Chase success by wickets left

![Chase success by wickets left](chase_vs_wickets_left.png)

Success generally increases with wickets in hand: 0.0% with zero wickets left, 31.0% with five, and 67.3% with ten.

### Quality checks and sample predictions

Charan reported that `ml/check_training.py` and the model direction checks passed. Four sample model predictions were:

| Chase situation | Batting-team win probability |
|---|---:|
| Needs 5 runs from 12 balls, 8 wickets left | 97.6% |
| Needs 80 runs from 60 balls, 7 wickets left | 72.1% |
| Needs 100 runs from 30 balls, 3 wickets left | 0.8% |
| Needs 60 runs from 24 balls, 1 wicket left | 2.2% |

The model correctly classified two of three selected real delivery rows in a separate sample check. These three examples are not an independent accuracy estimate. Further details are in [Charan's data notes](data_notes_sprint2.md).

## 3. Features and model (Shishir)

The model uses the following seven input features, also recorded in `ml/model_columns.json`:

| Feature | Meaning |
|---|---|
| `batting_team` | Team chasing the target |
| `bowling_team` | Team defending the target |
| `city` | Match location |
| `target` | First innings total plus one |
| `runs_left` | Target minus current chasing score |
| `balls_left` | 120 minus legal balls bowled |
| `wickets_left` | 10 minus wickets lost |

The supervised binary classification model uses logistic regression in a scikit-learn pipeline. One-hot encoding represents categorical inputs, and standard scaling prepares the numerical inputs. The final pipeline is saved as `ml/pipe.pkl`.

The evaluation uses `GroupShuffleSplit` by match (436 training matches and 109 held-out matches) and five-fold `GroupKFold` cross-validation. Keeping all deliveries from each match within the same split prevents a model from being evaluated on other balls from a match it saw during training. Accuracy is measured at the delivery-row level on held-out matches, not as the proportion of entire matches predicted correctly.

| Evaluation metric | Reported result |
|---|---:|
| Grouped five-fold mean accuracy (primary result) | **76.5%** |
| Held-out match-split accuracy | 73.9% |
| Training accuracy | 81.8% |
| Majority-class baseline | 53.2% |
| Held-out test log loss | 0.518 |

These metrics are from [Shishir's model summary](model_summary.md); the backend verification below does not independently retrain the model. The saved model has been loaded successfully in Janesh's environment using scikit-learn 1.9.1.

## 4. Backend and API (Janesh)

The backend has been separated into Flask routes in `backend/app.py` and validation/model logic in `backend/predictor.py`. It loads the trusted saved pipeline once per server process, uses the cleaned match data for the city list, and returns a clear HTTP 503 error if a required model or dataset is unavailable.

| Method and endpoint | Purpose |
|---|---|
| `GET /` | Confirm backend availability |
| `GET /cities` | Return the sorted list of cities from `matches_clean.csv` |
| `POST /predict` | Validate match input and return both teams' predicted win probabilities |

CORS is configurable through `ALLOWED_ORIGINS`, with `http://localhost:8000` and `http://127.0.0.1:8000` allowed by default. The backend dependencies include Flask, Flask-CORS, pandas, pytest and the pinned scikit-learn version 1.9.1.

### API contract

The request and response structure are documented in [api_contract.md](api_contract.md). A prediction request contains the batting team, bowling team, city, target, score, overs completed and wickets lost. The server converts these to the model inputs.

Example request actually tested on 29 December:

```json
{
  "batting_team": "Mumbai Indians",
  "bowling_team": "Chennai Super Kings",
  "city": "Mumbai",
  "target": 180,
  "score": 100,
  "overs": 12.3,
  "wickets": 3
}
```

Cricket notation `12.3` represents 12 completed overs and three legal deliveries, or 75 balls bowled. The resulting model inputs are 80 runs left, 45 balls left and 7 wickets left.

Actual HTTP response:

```json
{
  "balls_left": 45,
  "batting_team": "Mumbai Indians",
  "batting_win": 51.4,
  "bowling_team": "Chennai Super Kings",
  "bowling_win": 48.6,
  "runs_left": 80,
  "wickets_left": 7
}
```

The two percentages sum to 100.0%. A direct check of Shishir's saved model with the same seven inputs produced the identical rounded probabilities (51.4% and 48.6%). The task guide's 63.4% / 36.6% example was illustrative, not the measured response of the final model.

![Successful live HTTP prediction](sprint2_predict.png)

### Automated tests

The five tests in `backend/test_api.py` were run against the actual saved model on 29 December 2026:

| Test | Result |
|---|---|
| Homepage | Passed |
| City list | Passed |
| Valid prediction and input conversions | Passed |
| Easy and difficult chase predictions | Passed |
| Invalid input and malformed JSON | Passed |

**Result: 5 passed in 2.18 seconds** (screenshot below). Invalid requests return HTTP 400 with an error message. Tests also cover inappropriate fractional inputs, invalid overs notation, out-of-range wickets, unknown cities and teams that are the same.

![All five API tests passed](sprint2_pytest.png)

## 5. Frontend (Dhanush)

The Sprint 2 frontend was merged through PR #11. It connects to the Flask API, validates match inputs and displays the actual model-generated win probabilities.

### End-to-end testing — 30 December 2026

All tests below were performed on the merged application.

| Test case | Actual result | Status |
|---|---|---|
| Normal chase | MI 51.4%, CSK 48.6% | Passed |
| Easy chase | MI 93.1%, CSK 6.9% | Passed |
| Difficult chase | MI 5.3%, CSK 94.7% | Passed |
| Invalid overs (12.6) | Validation error | Passed |
| Same batting and bowling teams | Validation error | Passed |
| Score equal to target | Validation error | Passed |

All five backend tests also passed on the merged main branch in 5.06 seconds.

![Successful frontend prediction](sprint2_frontend.png)

Further frontend validation details are documented in [validation_matrix.md](validation_matrix.md).

## 6. Sprint progress

| Workstream | Owner | Verified status as of 30 December |
|---|---|---|
| Data cleaning, charts and QA | Charan | Completed and merged in PR #9 |
| Features, model training and saved model | Shishir | Completed and merged in PR #8 |
| Flask API, contract and tests | Janesh | Completed and merged in PR #10 |
| Frontend and browser integration | Dhanush | Completed and merged in PR #11 |
| End-to-end integration testing | Team Phoenix | Passed |
| Combined Sprint 2 report | Team Phoenix | Updated; final review pending |

### Day-wise plan and actual handoff status

| Planned date | Sprint activity | Actual status |
|---|---|---|
| 21 Dec | Cleaning, feature rebuild and API contract | Completed |
| 22 Dec | Charts, encoding, input checks and backend setup | Completed |
| 23 Dec | Model artifact, training QA and prediction display | Completed |
| 24 Dec | Model evaluation and API testing | Completed |
| 25-26 Dec | Reviews, merges and sprint report | Development subsequently merged |
| 29 Dec | Backend integration with saved model | Verified |
| 30 Dec | Merged application and end-to-end testing | Passed |

## 7. What we changed after the analysis

- The training data was restricted to the eight supported teams, leaving 568 cleaned matches and 545 matches for modelling.
- Features correctly represent legal balls, remaining runs and wickets.
- Grouped match-based evaluation reduces data leakage.
- The Flask API uses the actual trained model and validates prediction requests.
- Cricket overs notation is correctly converted into legal deliveries.
- Real frontend and backend integration replaced fixed sample probabilities.
- End-to-end tests confirmed successful predictions and input validation.

## 8. Limitations and next steps

- The dataset ends in 2019 and does not include current player form, pitch conditions, toss information or line-ups.
- Sparse city samples and probability calibration remain model limitations.
- Conduct additional edge-case, responsive design and error-handling tests.
- Improve the application and model evaluation in Sprint 3.
- Complete team review and submission of the Sprint 2 report.

## Sources and evidence

- [Sprint 1 report](report.md)
- [Charan's Sprint 2 data notes](data_notes_sprint2.md)
- [Charan's data and QA section](charan_sprint2_section.md)
- [Shishir's model summary](model_summary.md)
- [API contract](api_contract.md)
- [API prediction screenshot](sprint2_predict.png)
- [Pytest screenshot](sprint2_pytest.png)
- [Frontend prediction screenshot](sprint2_frontend.png)
- [Frontend validation matrix](validation_matrix.md)