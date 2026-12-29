if __package__:
    from .app import app
else:
    from app import app


client = app.test_client()

GOOD = {"batting_team": "Mumbai Indians", "bowling_team": "Chennai Super Kings",
        "city": "Mumbai", "target": 180, "score": 100, "overs": 12.3, "wickets": 3}


def test_home():
    assert client.get("/").status_code == 200


def test_cities():
    res = client.get("/cities")
    assert res.status_code == 200
    assert "Mumbai" in res.get_json()


def test_predict_ok():
    res = client.post("/predict", json=GOOD)
    body = res.get_json()
    assert res.status_code == 200, body
    assert body["balls_left"] == 45
    assert body["wickets_left"] == 7
    assert body["runs_left"] == 80
    assert body["batting_team"] == GOOD["batting_team"]
    assert body["bowling_team"] == GOOD["bowling_team"]
    assert 0 <= body["batting_win"] <= 100
    assert 0 <= body["bowling_win"] <= 100
    assert abs(body["batting_win"] + body["bowling_win"] - 100) < 0.2


def test_easy_and_hard_cases():
    easy = client.post("/predict", json={**GOOD, "score": 170, "overs": 17.0, "wickets": 2})
    hard = client.post("/predict", json={**GOOD, "score": 60, "overs": 16.0, "wickets": 8})
    assert easy.status_code == 200 and hard.status_code == 200
    assert easy.get_json()["batting_win"] > 60 > 40 > hard.get_json()["batting_win"]


def test_bad_inputs():
    changes = [{"score": 180}, {"wickets": 11}, {"overs": 20.1}, {"overs": 12.6},
               {"bowling_team": "Mumbai Indians"}, {"city": "Atlantis"}, {"target": "abc"},
               {"target": 0}, {"score": -1}, {"score": 100.5}, {"wickets": 3.2},
               {"overs": 12.34}, {"overs": -0.1}, {"overs": "nan"}, {"wickets": True}]
    for change in changes:
        assert client.post("/predict", json={**GOOD, **change}).status_code == 400, change
    assert client.post("/predict", json={}).status_code == 400
    assert client.post("/predict", json=[GOOD]).status_code == 400
    assert client.post("/predict", data="invalid JSON", content_type="application/json").status_code == 400
