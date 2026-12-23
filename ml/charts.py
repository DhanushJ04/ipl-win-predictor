import pandas as pd
import matplotlib.pyplot as plt

m = pd.read_csv("data/matches_clean.csv")

played = pd.concat([m["team1"], m["team2"]]).value_counts()
rate = (m["winner"].value_counts() / played * 100).dropna().sort_values()
rate.plot.barh(title="Win rate by team (%)")
plt.tight_layout()
plt.savefig("docs/win_rate_team.png")
plt.close()

# City chart: how often the chasing team wins
m["chase_won"] = m["win_by_wickets"] > 0
big = m.groupby("city").filter(lambda x: len(x) >= 10)
(big.groupby("city")["chase_won"].mean() * 100).sort_values().plot.barh(
    title="Chasing team win rate by city (%)", figsize=(8, 8))
plt.tight_layout()
plt.savefig("docs/win_rate_city.png")