import pickle
import pandas as pd

# Load saved model
with open("ml/pipe.pkl", "rb") as f:
    model = pickle.load(f)


def predict_win(runs_left, balls_left, wickets_left):
    data = pd.DataFrame([{
        "batting_team": "Mumbai Indians",
        "bowling_team": "Chennai Super Kings",
        "city": "Mumbai",
        "target": 180,
        "runs_left": runs_left,
        "balls_left": balls_left,
        "wickets_left": wickets_left
    }])

    probabilities = model.predict_proba(data)[0]

    results = dict(zip(model.classes_, probabilities))

    return round(results[1] * 100, 2), round(results[0] * 100, 2)


# Test different match situations
cases = [
    ("Easy chase", 5, 12, 8),
    ("Balanced chase", 80, 60, 7),
    ("Difficult chase", 100, 30, 3),
    ("Very difficult chase", 60, 24, 1)
]

for name, runs, balls, wickets in cases:
    win, lose = predict_win(runs, balls, wickets)

    print(f"\n{name}")
    print(f"Runs needed: {runs}")
    print(f"Balls remaining: {balls}")
    print(f"Wickets remaining: {wickets}")
    print(f"Mumbai Indians: {win}%")
    print(f"Chennai Super Kings: {lose}%")
    print(f"Total probability: {win + lose:.2f}%")

    assert abs(win + lose - 100) < 0.1

# Verify that predictions respond logically to changes
assert predict_win(40, 60, 6)[0] > predict_win(90, 60, 6)[0]
assert predict_win(60, 60, 8)[0] > predict_win(60, 60, 2)[0]

print("\nAll model tests passed!")