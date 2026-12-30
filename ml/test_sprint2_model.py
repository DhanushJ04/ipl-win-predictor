import pickle
import pandas as pd

with open("ml/pipe.pkl", "rb") as f:
    pipe = pickle.load(f)

def win_chance(batting, bowling, city, target, runs_left, balls_left, wickets_left):
    row = pd.DataFrame([{"batting_team": batting, "bowling_team": bowling, "city": city,
                         "target": target, "runs_left": runs_left,
                         "balls_left": balls_left, "wickets_left": wickets_left}])
    return round(pipe.predict_proba(row)[0, 1] * 100, 1)

MI, CSK = "Mumbai Indians", "Chennai Super Kings"
cases = [
    ("Needs 5 off 12 balls, 8 wickets left", win_chance(MI, CSK, "Mumbai", 180, 5, 12, 8), "high"),
    ("Needs 80 off 60 balls, 7 wickets left", win_chance(MI, CSK, "Mumbai", 180, 80, 60, 7), "above 50"),
    ("Needs 100 off 30 balls, 3 wickets left", win_chance(MI, CSK, "Mumbai", 180, 100, 30, 3), "low"),
    ("Needs 60 off 24 balls, 1 wicket left", win_chance(MI, CSK, "Mumbai", 180, 60, 24, 1), "low"),
]
for name, chance, expected in cases:
    print(f"{name}: {chance}% (expected {expected})")

# The chance must fall when more runs are needed, and rise when more wickets are left
assert win_chance(MI, CSK, "Mumbai", 180, 40, 60, 6) > win_chance(MI, CSK, "Mumbai", 180, 90, 60, 6)
assert win_chance(MI, CSK, "Mumbai", 180, 60, 60, 8) > win_chance(MI, CSK, "Mumbai", 180, 60, 60, 2)
print("Direction checks passed")