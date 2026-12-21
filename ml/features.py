import pandas as pd

m = pd.read_csv("data/matches.csv")
d = pd.read_csv("data/deliveries.csv")

# Leave out ties and rain-affected matches
m = m[(m["result"] == "normal") & (m["dl_applied"] == 0)]

# Target = first innings total + 1
target = d[d["inning"] == 1].groupby("match_id")["total_runs"].sum() + 1
target = target.rename("target").reset_index()

chase = d[d["inning"] == 2].merge(
    m[["id", "city", "winner"]], left_on="match_id", right_on="id")
chase = chase.merge(target, on="match_id")
chase = chase.sort_values(["match_id", "over", "ball"])
match = chase["match_id"]

chase["runs_left"] = chase["target"] - chase.groupby(match)["total_runs"].cumsum()

legal = ((chase["wide_runs"] == 0) & (chase["noball_runs"] == 0)).astype(int)
chase["balls_left"] = 120 - legal.groupby(match).cumsum()

out = chase["player_dismissed"].notnull().astype(int)
chase["wickets_left"] = 10 - out.groupby(match).cumsum()

chase["result"] = (chase["batting_team"] == chase["winner"]).astype(int)

# Drop the few inconsistent rows in the raw data
chase = chase[(chase["runs_left"] >= 0) & (chase["balls_left"] >= 0)]

cols = ["match_id", "batting_team", "bowling_team", "city", "target",
        "runs_left", "balls_left", "wickets_left", "result"]
chase[cols].to_csv("data/features.csv", index=False)