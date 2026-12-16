const teams = ["Chennai Super Kings", "Delhi Capitals", "Kings XI Punjab",
  "Kolkata Knight Riders", "Mumbai Indians", "Rajasthan Royals",
  "Royal Challengers Bangalore", "Sunrisers Hyderabad"];

function fill(id, items) {
  const select = document.getElementById(id);
  items.forEach(item => select.add(new Option(item, item)));
}

fill("batting_team", teams);
fill("bowling_team", teams);

fetch("http://localhost:5000/cities")
  .then(res => res.json())
  .then(cities => fill("city", cities))
  .catch(() => alert("Start the Flask server to load cities"));
