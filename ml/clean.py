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

# Sprint 2: keep only the 8 teams that appear on the web page
CURRENT_TEAMS = ["Chennai Super Kings", "Delhi Capitals", "Kings XI Punjab",
                 "Kolkata Knight Riders", "Mumbai Indians", "Rajasthan Royals",
                 "Royal Challengers Bangalore", "Sunrisers Hyderabad"]
matches = matches[matches["team1"].isin(CURRENT_TEAMS) & matches["team2"].isin(CURRENT_TEAMS)]
deliveries = deliveries[deliveries["match_id"].isin(matches["id"])]
matches.to_csv("data/matches_clean.csv", index=False)
deliveries.to_csv("data/deliveries_clean.csv", index=False)
print(matches[["city", "winner"]].isnull().sum())
print("matches:", len(matches), "| deliveries:", len(deliveries))
print("teams:", sorted(set(matches["team1"]) | set(matches["team2"])))
print("missing city/winner:", matches["city"].isnull().sum(), matches["winner"].isnull().sum())