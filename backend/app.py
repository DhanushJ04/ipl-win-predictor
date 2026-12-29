from flask import Flask, jsonify, request
from flask_cors import CORS
import os
if __package__:
    from . import predictor
else:
    import predictor


app = Flask(__name__)
ALLOWED = os.environ.get(
    "ALLOWED_ORIGINS",
    "http://localhost:8000,http://127.0.0.1:8000"
)

CORS(app, origins=[o.strip() for o in ALLOWED.split(",")])


@app.route("/")
def home():
    return "IPL Win Predictor backend is running"


@app.route("/cities")
def cities():
    try:
        return jsonify(predictor.get_cities())
    except predictor.DependencyUnavailable as exc:
        return jsonify({"error": str(exc)}), 503


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True)
    try:
        error = predictor.validate(data)
        if error:
            return jsonify({"error": error}), 400
        return jsonify(predictor.predict(data))
    except predictor.DependencyUnavailable as exc:
        return jsonify({"error": str(exc)}), 503


if __name__ == "__main__":
    app.run(port=5000, debug=True)
