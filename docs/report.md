# IPL Win Predictor: Sprint 1 Report

**Team Phoenix:** Charan Kumar, Shishir, Dhanush, Janesh  
**Sprint:** 14 to 19 December 2026 (status as of 21 December 2026)

## Introduction
The IPL Win Predictor estimates the chasing team's chance of winning from the current match situation. This project rebuilds an earlier project, [shishir-20/IPL-WIN-PREDICTOR](https://github.com/shishir-20/IPL-WIN-PREDICTOR).

## Objectives
Sprint 1 aimed to produce a clean dataset, the first features, the team repository, and a starting web page and API.

## Data
The data covers IPL seasons 2008 to 2019.

| File | Rows | Columns |
|---|---|---|
| matches.csv | 756 | 18 |
| deliveries.csv | 179,078 | 21 |

`matches.csv` has 7 missing cities and 4 missing winners. The planned cleaning step fills the cities, drops matches without a winner and standardises team and city names.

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

## Progress
| Work | Status |
|---|---|
| Repository and dataset | Done |
| Web page and dropdowns | Done |
| Feature script | Done on raw data; rerun on cleaned data pending |
| Flask API and report | Written; to be merged |
| Data cleaning (`ml/clean.py`) | Pending |
| Charts (`ml/charts.py`) | Pending |
| README | Pending |

## Next sprint
- Finish data cleaning and charts, then regenerate the features.
- Complete the README.
- Train a first model and add a prediction route to the API.
- Connect the Predict button to that route.
