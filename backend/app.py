from pathlib import Path

import pandas as pd
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
DATA = Path(__file__).resolve().parent.parent / "data"


@app.route("/")
def home():
    return "IPL Win Predictor backend is running"


@app.route("/cities")
def cities():
    file = DATA / "matches_clean.csv"
    if not file.exists():  # use the raw data until ml/clean.py has been run
        file = DATA / "matches.csv"
    names = pd.read_csv(file)["city"].dropna().unique()
    return jsonify(sorted(names))


if __name__ == "__main__":
    app.run(port=5000, debug=True)