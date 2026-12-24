# IPL Win Predictor: Sprint 1 Report

**Team Phoenix:** Charan Kumar, Shishir, Dhanush, Janesh  
**Sprint:** 14 to 19 December 2026 (status updated 24 December 2026)

## Introduction
The IPL Win Predictor estimates the chasing team's chance of winning from the current match situation. This project rebuilds an earlier project, [shishir-20/IPL-WIN-PREDICTOR](https://github.com/shishir-20/IPL-WIN-PREDICTOR).

## Objectives
Sprint 1 aimed to produce a clean dataset, the first features, the team repository, and a starting web page and API.

## Data
The data covers IPL seasons 2008 to 2019.

### Raw data

| File | Rows | Columns |
|---|---|---|
| matches.csv | 756 | 18 |
| deliveries.csv | 179,078 | 21 |

The raw `matches.csv` has 7 missing cities and 4 missing winners. `ml/clean.py` fills missing cities with Dubai, drops the 4 matches without a winner (leaving 752 matches), and standardises team and city names (for example, Delhi Daredevils to Delhi Capitals and Bangalore to Bengaluru). It writes `data/matches_clean.csv` and `data/deliveries_clean.csv`, which are on main and locally.

## Charts
![Win rate by team](win_rate_team.png)
![Win rate by city](win_rate_city.png)

## Features
| Feature | Meaning |
|---|---|
| target | First innings total + 1 |
| runs_left | Target minus current score |
| balls_left | 120 minus legal balls bowled |
| wickets_left | 10 minus wickets fallen |
| result | 1 if the batting team won, else 0 |

`ml/features.py` leaves out ties and rain-affected matches. The current `features.csv` has 83,632 rows and was built from the raw data.

## Web page and API
The page (`frontend/index.html`, `frontend/app.js`) has a match input form with team and city dropdowns.

The Flask API (`backend/app.py`) has two routes:

- `/` confirms that the server is running.
- `/cities` returns the sorted list of cities. It uses the cleaned file when available, otherwise the raw file.

### Endpoint checks
On 24 December 2026, the local Flask development server returned HTTP 200 for both routes. The home route returned the running message; /cities returned a sorted JSON list including Bengaluru.

![Home endpoint response](sprint1_home.png)
![Cities endpoint response](sprint1_cities.png)

## Progress
| Work | Status |
|---|---|
| Repository and dataset | Done |
| Web page and dropdowns | Done |
| Feature script | Done on raw data; rerun on cleaned data pending |
| Flask API and report | Routes tested locally; report updated locally; review and merge pending |
| Data cleaning | Script and cleaned CSVs present locally and on main |
| Charts | Script and PNGs present locally and on main; included above |
| README | Pending |

## Next sprint
- Regenerate and validate the features on cleaned data.
- Complete the README.
- Obtain the trained model and compatible scikit-learn version, then validate the prediction route.
- Validate the Predict button end to end.
