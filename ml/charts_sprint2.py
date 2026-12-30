import pandas as pd
import matplotlib.pyplot as plt

f = pd.read_csv("data/features.csv")

# Chart 1: chase success against runs left (bands of 20 runs)
f["runs_band"] = pd.cut(f["runs_left"], bins=range(0, 260, 20), right=False)
(f.groupby("runs_band", observed=True)["result"].mean() * 100).plot.bar(
    title="Chase success (%) by runs left", xlabel="Runs left",
    ylabel="Batting team won (%)")
plt.tight_layout()
plt.savefig("docs/chase_vs_runs_left.png")
plt.close()

# Chart 2: chase success against wickets left
(f.groupby("wickets_left")["result"].mean() * 100).plot.bar(
    title="Chase success (%) by wickets left", xlabel="Wickets left",
    ylabel="Batting team won (%)")
plt.tight_layout()
plt.savefig("docs/chase_vs_wickets_left.png")
plt.close()

print("charts saved")