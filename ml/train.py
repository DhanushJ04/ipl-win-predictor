import json
import pickle

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss
from sklearn.model_selection import (
    GroupKFold,
    GroupShuffleSplit,
    cross_val_score
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# Load feature dataset
df = pd.read_csv("data/features.csv")

# Define categorical and numerical features
categories = ["batting_team", "bowling_team", "city"]

numbers = [
    "target",
    "runs_left",
    "balls_left",
    "wickets_left"
]

X = df[categories + numbers]
y = df["result"]


# Create preprocessing and ML pipeline
def make_pipeline():
    prep = ColumnTransformer([
        ("encode", OneHotEncoder(handle_unknown="ignore"), categories),
        ("scale", StandardScaler(), numbers)
    ])

    return Pipeline([
        ("prep", prep),
        ("model", LogisticRegression(max_iter=1000))
    ])


# Split dataset by match ID
splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.2,
    random_state=1
)

train_idx, test_idx = next(
    splitter.split(X, y, groups=df["match_id"])
)

# Training and testing data
X_train = X.iloc[train_idx]
X_test = X.iloc[test_idx]

y_train = y.iloc[train_idx]
y_test = y.iloc[test_idx]

# Verify no match appears in both sets
train_matches = set(df.iloc[train_idx]["match_id"])
test_matches = set(df.iloc[test_idx]["match_id"])

assert train_matches.isdisjoint(test_matches)

# Train model
pipe = make_pipeline()
pipe.fit(X_train, y_train)

# Generate predictions
predictions = pipe.predict(X_test)
probs = pipe.predict_proba(X_test)[:, 1]

# Model evaluation
print("Training matches:", len(train_matches))
print("Testing matches:", len(test_matches))
print("Training accuracy:", round(pipe.score(X_train, y_train), 3))
print("Testing accuracy:", round(accuracy_score(y_test, predictions), 3))
print("Test log loss:", round(log_loss(y_test, probs), 3))

# Majority-class baseline across the dataset
print("Majority class baseline:", round(max(y.mean(), 1 - y.mean()), 3))

# 5-fold cross-validation by match ID
scores = cross_val_score(
    make_pipeline(),
    X,
    y,
    groups=df["match_id"],
    cv=GroupKFold(5)
)

print("5-fold accuracy:", scores.round(3))
print("Mean cross-validation accuracy:", round(scores.mean(), 3))

# Train final deployment model using all available matches
final_model = make_pipeline()
final_model.fit(X, y)

# Save trained model
with open("ml/pipe.pkl", "wb") as f:
    pickle.dump(final_model, f)

# Save model input columns
with open("ml/model_columns.json", "w") as f:
    json.dump(categories + numbers, f, indent=4)

print("\nModel saved successfully: ml/pipe.pkl")
print("Model columns saved: ml/model_columns.json")