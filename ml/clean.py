import pandas as pd

matches = pd.read_csv("data/matches.csv")
deliveries = pd.read_csv("data/deliveries.csv")
print(matches.shape, deliveries.shape)
print(matches.isnull().sum())

# Missing cities are matches at the Dubai stadium
matches.loc[matches["city"].isnull(), "city"] = "Dubai"
# Matches without a winner can't be used for training
matches = matches.dropna(subset=["winner"])

# Standardise names
names = {"Delhi Daredevils": "Delhi Capitals",
         "Rising Pune Supergiants": "Rising Pune Supergiant"}
matches = matches.replace({c: names for c in ["team1", "team2", "winner", "toss_winner"]})
deliveries = deliveries.replace({c: names for c in ["batting_team", "bowling_team"]})
matches["city"] = matches["city"].replace({"Bangalore": "Bengaluru"})

matches.to_csv("data/matches_clean.csv", index=False)
deliveries.to_csv("data/deliveries_clean.csv", index=False)
print(matches[["city", "winner"]].isnull().sum())