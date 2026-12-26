import pandas as pd

f = pd.read_csv("data/features.csv")

# Dataset information
print("Total rows:", len(f))
print("Total matches:", f["match_id"].nunique())

# Missing values
print("\nMissing values:")
print(f.isnull().sum())

# Feature ranges
print("\nFeature ranges:")
print(f[["target", "runs_left", "balls_left",
         "wickets_left"]].agg(["min", "max"]))

# Check feature validity
assert not f.isnull().any().any()
assert f["target"].ge(1).all()
assert f["runs_left"].between(0, f["target"]).all()
assert f["balls_left"].between(0, 120).all()
assert f["wickets_left"].between(0, 10).all()
assert (f["batting_team"] != f["bowling_team"]).all()
assert f["result"].isin([0, 1]).all()

# Verify counters do not increase within a match
for col in ["runs_left", "balls_left", "wickets_left"]:
    changes = f.groupby("match_id")[col].diff().dropna()
    assert (changes <= 0).all(), f"Invalid changes in {col}"

# Check class balance
print("\nClass distribution:")
print(f["result"].value_counts())

print("\nClass percentage:")
print(f["result"].value_counts(normalize=True) * 100)

print("\nAll feature validation checks passed!")