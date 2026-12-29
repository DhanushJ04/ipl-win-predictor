import pickle
from decimal import Decimal, InvalidOperation
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "ml" / "pipe.pkl"
DATA_PATH = ROOT / "data" / "matches_clean.csv"

TEAMS = ["Chennai Super Kings", "Delhi Capitals", "Kings XI Punjab",
         "Kolkata Knight Riders", "Mumbai Indians", "Rajasthan Royals",
         "Royal Challengers Bangalore", "Sunrisers Hyderabad"]


class DependencyUnavailable(Exception):
    """A cleaned dataset or trained model has not been provided."""


# Load Shishir's trusted pipeline once per server process.
# Keep the API running if the model has not arrived or cannot be loaded.
model = None
model_error = "Model unavailable. Place Shishir's pipe.pkl in ml/ and restart the backend."
if MODEL_PATH.is_file():
    try:
        with MODEL_PATH.open("rb") as f:
            model = pickle.load(f)
    except Exception as exc:
        model_error = "Model failed to load. Check pipe.pkl and the scikit-learn version."
        print(f"{model_error} ({type(exc).__name__}: {exc})")


def get_cities():
    try:
        names = pd.read_csv(DATA_PATH, usecols=["city"])["city"].dropna().unique()
    except (OSError, ValueError) as exc:
        raise DependencyUnavailable("Cleaned city data unavailable. Add data/matches_clean.csv.") from exc
    return sorted(names.tolist())


def as_decimal(value):
    if isinstance(value, bool):
        raise ValueError("Boolean is not a number")
    number = Decimal(str(value))
    if not number.is_finite():
        raise ValueError("Number must be finite")
    return number


def as_integer(value):
    number = as_decimal(value)
    if number != number.to_integral_value():
        raise ValueError("Expected a whole number")
    return int(number)


def overs_to_balls(value):
    # Cricket notation: 12.3 means 12 complete overs plus 3 legal balls.
    overs = as_decimal(value)
    tenths = overs * 10
    if overs < 0 or overs > 20 or tenths != tenths.to_integral_value():
        raise ValueError("Invalid overs")
    whole, balls = divmod(int(tenths), 10)
    if balls > 5:
        raise ValueError("Invalid ball digit")
    return whole * 6 + balls


def validate(data):
    """Return an error message, or None if the input is valid."""
    if not isinstance(data, dict):
        return "Request body must be a JSON object"

    needed = ["batting_team", "bowling_team", "city", "target", "score", "overs", "wickets"]
    missing = [k for k in needed if data.get(k) is None or data[k] == ""]
    if missing:
        return "Missing: " + ", ".join(missing)
    if data["batting_team"] not in TEAMS or data["bowling_team"] not in TEAMS:
        return "Unknown team"
    if data["batting_team"] == data["bowling_team"]:
        return "Batting and bowling team must be different"

    try:
        target = as_integer(data["target"])
        score = as_integer(data["score"])
        wickets = as_integer(data["wickets"])
    except (TypeError, ValueError, InvalidOperation, OverflowError):
        return "Target, score and wickets must be whole numbers"
    if target < 1:
        return "Target must be at least 1"
    if score < 0 or score >= target:
        return "Score must be 0 or more and below the target"
    if not 0 <= wickets <= 10:
        return "Wickets must be between 0 and 10"
    try:
        overs_to_balls(data["overs"])
    except (TypeError, ValueError, InvalidOperation, OverflowError):
        return "Overs must be between 0 and 20, for example 12.3 (the digit after the dot is 0 to 5)"
    if data["city"] not in get_cities():
        return "Unknown city"
    return None


def predict(data):
    if model is None:
        raise DependencyUnavailable(model_error)

    target = as_integer(data["target"])
    runs_left = target - as_integer(data["score"])
    balls_left = 120 - overs_to_balls(data["overs"])
    wickets_left = 10 - as_integer(data["wickets"])

    row = pd.DataFrame([{
        "batting_team": data["batting_team"],
        "bowling_team": data["bowling_team"],
        "city": data["city"],
        "target": target,
        "runs_left": runs_left,
        "balls_left": balls_left,
        "wickets_left": wickets_left,
    }])

    batting = round(float(model.predict_proba(row)[0, 1]) * 100, 1)
    return {
        "batting_team": data["batting_team"],
        "bowling_team": data["bowling_team"],
        "batting_win": batting,
        "bowling_win": round(100 - batting, 1),
        "runs_left": runs_left,
        "balls_left": balls_left,
        "wickets_left": wickets_left,
    }
