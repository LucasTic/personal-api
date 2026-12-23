import json
import urllib.request
from whoop_token import get_access_token

token = get_access_token()

request = urllib.request.Request(
    "https://api.prod.whoop.com/developer/v2/activity/workout?limit=5",
    headers={"Authorization": "Bearer " + token, "User-Agent": "personal-api/1.0"}
)
workouts = json.load(urllib.request.urlopen(request))
print("Workout records:", len(workouts["records"]))
print("Record keys:", list(workouts["records"][0].keys()))
print("Score keys:", list(workouts["records"][0]["score"].keys()))


import sqlite3

db = sqlite3.connect("personal.db")
cursor = db.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS workouts (workout_id TEXT UNIQUE, start TEXT, end TEXT, sport TEXT, strain REAL, avg_hr REAL, max_hr REAL)")

for record in workouts["records"]:
    if record["score_state"] == "SCORED":
        score = record["score"]
        cursor.execute("INSERT OR IGNORE INTO workouts VALUES (?,?,?,?,?,?,?)",
                       (record["id"], record["start"], record["end"], record["sport_name"], 
                        score["strain"], score["average_heart_rate"], score["max_heart_rate"]))

db.commit()