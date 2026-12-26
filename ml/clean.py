import pandas as pd

# Load original datasets
matches = pd.read_csv("data/matches.csv")
deliveries = pd.read_csv("data/deliveries.csv")

# Handle missing values
matches.loc[matches["city"].isnull(), "city"] = "Dubai"
matches = matches.dropna(subset=["winner"])

# Standardise team names
names = {
    "Delhi Daredevils": "Delhi Capitals",
    "Rising Pune Supergiants": "Rising Pune Supergiant"
}

matches = matches.replace({
    c: names for c in ["team1", "team2", "winner", "toss_winner"]
})

deliveries = deliveries.replace({
    c: names for c in ["batting_team", "bowling_team"]
})

# Standardise city names
matches["city"] = matches["city"].replace({
    "Bangalore": "Bengaluru"
})

# Keep only the eight supported IPL teams
CURRENT_TEAMS = [
    "Chennai Super Kings",
    "Delhi Capitals",
    "Kings XI Punjab",
    "Kolkata Knight Riders",
    "Mumbai Indians",
    "Rajasthan Royals",
    "Royal Challengers Bangalore",
    "Sunrisers Hyderabad"
]

matches = matches[
    matches["team1"].isin(CURRENT_TEAMS) &
    matches["team2"].isin(CURRENT_TEAMS)
]

# Keep deliveries belonging to the selected matches
deliveries = deliveries[
    deliveries["match_id"].isin(matches["id"])
]

# Save cleaned datasets
matches.to_csv("data/matches_clean.csv", index=False)
deliveries.to_csv("data/deliveries_clean.csv", index=False)

# Verify cleaned datasets
print("Total matches:", len(matches))
print("Total deliveries:", len(deliveries))
print("Total teams:", len(set(matches["team1"]) | set(matches["team2"])))
print("Teams:", sorted(set(matches["team1"]) | set(matches["team2"])))
print("Missing cities:", matches["city"].isnull().sum())
print("Missing winners:", matches["winner"].isnull().sum())

print("Data cleaning completed successfully.")