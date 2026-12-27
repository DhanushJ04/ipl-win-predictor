import pandas as pd

# Load cleaned datasets
m = pd.read_csv("data/matches_clean.csv")
d = pd.read_csv("data/deliveries_clean.csv")

# Exclude ties, abnormal results and DLS-affected matches
m = m[(m["result"] == "normal") & (m["dl_applied"] == 0)]

# Calculate target score
target = (
    d[d["inning"] == 1]
    .groupby("match_id")["total_runs"]
    .sum() + 1
)

target = target.rename("target").reset_index()

# Extract second innings
chase = d[d["inning"] == 2].merge(
    m[["id", "city", "winner"]],
    left_on="match_id",
    right_on="id"
)

chase = chase.merge(target, on="match_id")

# Arrange deliveries in order
chase = chase.sort_values(["match_id", "over", "ball"])

match = chase["match_id"]

# Calculate remaining runs
chase["runs_left"] = (
    chase["target"] -
    chase.groupby(match)["total_runs"].cumsum()
)

# Calculate remaining legal balls
legal = (
    (chase["wide_runs"] == 0) &
    (chase["noball_runs"] == 0)
).astype(int)

chase["balls_left"] = 120 - legal.groupby(match).cumsum()

# Calculate remaining wickets
out = chase["player_dismissed"].notnull().astype(int)

chase["wickets_left"] = 10 - out.groupby(match).cumsum()

# Target variable: 1 for batting team win, 0 otherwise
chase["result"] = (
    chase["batting_team"] == chase["winner"]
).astype(int)

# Remove inconsistent rows
chase = chase[
    (chase["runs_left"] >= 0) &
    (chase["balls_left"] >= 0)
]

# Select model features
cols = [
    "match_id",
    "batting_team",
    "bowling_team",
    "city",
    "target",
    "runs_left",
    "balls_left",
    "wickets_left",
    "result"
]

# Save feature dataset
chase[cols].to_csv("data/features.csv", index=False)

print("Total feature rows:", len(chase))
print("Total matches:", chase["match_id"].nunique())
print("Feature engineering completed successfully.")