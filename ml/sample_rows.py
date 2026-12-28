import pickle
import pandas as pd

with open("ml/pipe.pkl", "rb") as f:
    pipe = pickle.load(f)

f = pd.read_csv("data/features.csv")
middle = f[f["balls_left"].between(30, 80) & f["runs_left"].between(20, 80)]
sample = middle.sample(3, random_state=7)

cols = ["batting_team", "bowling_team", "city", "target", "runs_left", "balls_left", "wickets_left"]
probs = pipe.predict_proba(sample[cols])[:, 1] * 100

for (_, row), p in zip(sample.iterrows(), probs):
    print(f"{row['batting_team']} v {row['bowling_team']} | runs left {row['runs_left']}, "
          f"balls left {row['balls_left']}, wickets left {row['wickets_left']} | "
          f"predicted {p:.1f}% | actual result {row['result']}")