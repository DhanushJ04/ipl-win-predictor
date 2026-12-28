import pandas as pd

f = pd.read_csv("data/features.csv")

print("Rows:", len(f), "| Matches:", f["match_id"].nunique())
print("\nMissing values:\n", f.isnull().sum())
print("\nDuplicate rows:", f.duplicated().sum())
print("\nBalance (share of rows where the batting team won):", round(f["result"].mean(), 3))
print("\nRanges:\n", f[["target", "runs_left", "balls_left", "wickets_left"]].agg(["min", "max"]))
print("\nRows per batting team:\n", f["batting_team"].value_counts())
print("\nMatches per city:\n", f.groupby("city")["match_id"].nunique().sort_values())

# Rules that must hold
assert f["runs_left"].between(0, f["target"]).all()
assert f["balls_left"].between(0, 120).all()
assert f["wickets_left"].between(0, 10).all()
assert (f["batting_team"] != f["bowling_team"]).all()

print("\nAll checks passed")