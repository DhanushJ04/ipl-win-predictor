
const API_URL = "http://localhost:5000";

const TEAMS = [
    "Chennai Super Kings",
    "Delhi Capitals",
    "Kings XI Punjab",
    "Kolkata Knight Riders",
    "Mumbai Indians",
    "Rajasthan Royals",
    "Royal Challengers Bangalore",
    "Sunrisers Hyderabad"
];


// Populate dropdown options
function fill(id, items) {
    const select = document.getElementById(id);

    select.add(new Option("Choose", ""));

    items.forEach(item => {
        select.add(new Option(item, item));
    });
}


// Read user input
function readForm() {
    const get = id => document.getElementById(id).value;

    return {
        batting_team: get("batting_team"),
        bowling_team: get("bowling_team"),
        city: get("city"),
        target: parseInt(get("target"), 10),
        score: parseInt(get("score"), 10),
        overs: parseFloat(get("overs")),
        wickets: parseInt(get("wickets"), 10)
    };
}


// Validate input fields
function validate(v) {

    if (!v.batting_team || !v.bowling_team)
        return "Choose both teams";

    if (v.batting_team === v.bowling_team)
        return "Batting and bowling team must be different";

    if (!v.city)
        return "Choose a city";

    if (!Number.isInteger(v.target) || v.target < 1)
        return "Enter a target of 1 or more";

    if (!Number.isInteger(v.score) || v.score < 0)
        return "Enter a score of 0 or more";

    if (v.score >= v.target)
        return "Score must be below the target";

    if (Number.isNaN(v.overs))
        return "Enter overs completed, like 12.3";

    const tenths = Math.round(v.overs * 10);

    if (tenths < 0 || tenths > 200 || tenths % 10 > 5) {
        return "Overs must be between 0 and 20; the digit after the dot is 0 to 5";
    }

    if (!Number.isInteger(v.wickets) ||
        v.wickets < 0 || v.wickets > 10) {

        return "Wickets lost must be between 0 and 10";
    }

    return null;
}


// Display error message
function showError(message) {
    const box = document.getElementById("error");

    box.textContent = message;
    box.hidden = false;
}


// Clear error message
function clearError() {
    document.getElementById("error").hidden = true;
}


// Display prediction probabilities
function showProbability(
    battingTeam,
    bowlingTeam,
    battingPct,
    bowlingPct
) {

    document.getElementById("bat-name").textContent = battingTeam;

    document.getElementById("bowl-name").textContent = bowlingTeam;

    document.getElementById("bat-pct").textContent =
        battingPct.toFixed(1) + "%";

    document.getElementById("bowl-pct").textContent =
        bowlingPct.toFixed(1) + "%";

    document.getElementById("bat-fill").style.width =
        battingPct + "%";

    document.getElementById("bowl-fill").style.width =
        bowlingPct + "%";

    document.getElementById("result").hidden = false;
}


// Send prediction request to Flask backend
async function predict() {

    clearError();

    const v = readForm();

    const problem = validate(v);

    if (problem) {
        showError(problem);

        document.getElementById("result").hidden = true;

        return;
    }

    const button = document.getElementById("predict-btn");

    button.disabled = true;

    try {

        const res = await fetch(`${API_URL}/predict`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(v)

        });

        const body = await res.json();

        if (!res.ok) {

            showError(body.error || "Something went wrong");

            document.getElementById("result").hidden = true;

            return;
        }

        showProbability(
            body.batting_team,
            body.bowling_team,
            body.batting_win,
            body.bowling_win
        );

    } catch (err) {

        showError(
            "Cannot reach the prediction server. Is the backend running on port 5000?"
        );

    } finally {

        button.disabled = false;

    }
}


// Predict button event
document.getElementById("predict-btn")
    .addEventListener("click", predict);


// Load team dropdowns
fill("batting_team", TEAMS);

fill("bowling_team", TEAMS);


// Load cities from backend
fetch(`${API_URL}/cities`)
    .then(res => {
        if (!res.ok) {
            throw new Error("Failed to load cities");
        }

        return res.json();
    })
    .then(cities => fill("city", cities))
    .catch(() => {
        showError("Cannot load cities. Is the backend running?");
    });
