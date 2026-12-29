# IPL Win Predictor: API Contract

**Sprint 2 | Team Phoenix | Janesh (Backend)**

Status: proposed format from the Sprint 2 Task Guide; confirm with Dhanush (frontend) and Shishir (model).

Base URL: `http://localhost:5000`

## Routes

| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Backend health message |
| GET | `/cities` | Sorted unique cities from `data/matches_clean.csv` |
| POST | `/predict` | Predict the batting and bowling teams' win probabilities |

Browser requests are allowed from `http://localhost:8000` and `http://127.0.0.1:8000`.

## POST /predict

Content-Type: `application/json`

Example request:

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

| Field | Meaning | Rule |
|---|---|---|
| batting_team | Chasing team | One of the eight supported teams |
| bowling_team | Defending team | Supported team, different from batting team |
| city | Match city | Must be in `/cities` |
| target | Score required to win | Whole number, at least 1 |
| score | Current chasing score | Whole number, 0 to target - 1 |
| overs | Overs completed | 0 to 20; ball digit 0 to 5; 20.0 allowed |
| wickets | Wickets lost | Whole number from 0 to 10 |

`12.3` means 12 overs plus 3 legal balls, not 12.3 decimal overs.

### Successful response (HTTP 200)

Illustrative probabilities only; actual values come from the trained model.

```json
{
  "batting_team": "Mumbai Indians",
  "bowling_team": "Chennai Super Kings",
  "batting_win": 63.4,
  "bowling_win": 36.6,
  "runs_left": 80,
  "balls_left": 45,
  "wickets_left": 7
}
```

### Input error (HTTP 400)

```json
{"error": "Score must be 0 or more and below the target"}
```

If a required model or cleaned data file is unavailable, the backend responds with HTTP 503 and an explanatory `error` field.

## Conversions and model columns

- `runs_left = target - score`
- `balls_left = 120 - (whole_overs * 6 + ball_digit)`
- `wickets_left = 10 - wickets`
- `batting_win + bowling_win = 100` (one decimal place)

The prediction row contains exactly `batting_team`, `bowling_team`, `city`, `target`, `runs_left`, `balls_left`, and `wickets_left`.

## Supported teams

- Chennai Super Kings
- Delhi Capitals
- Kings XI Punjab
- Kolkata Knight Riders
- Mumbai Indians
- Rajasthan Royals
- Royal Challengers Bangalore
- Sunrisers Hyderabad

Sprint 2 aims to connect the frontend to the real POST /predict API. The frontend displays both probabilities returned by the backend without recalculating them.
