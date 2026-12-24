from whoop_token import fetch_all

records = fetch_all("activity/workout")
print("Workout records:", len(records))
import sqlite3

db = sqlite3.connect("personal.db")
cursor = db.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS workouts (workout_id TEXT UNIQUE, start TEXT, end TEXT, sport TEXT, strain REAL, avg_hr REAL, max_hr REAL)")

for record in records:
    if record["score_state"] == "SCORED" and record["score"]:
        score = record["score"]
        cursor.execute("INSERT OR IGNORE INTO workouts VALUES (?,?,?,?,?,?,?)",
                       (record["id"], record["start"], record["end"], record["sport_name"], 
                        score["strain"], score["average_heart_rate"], score["max_heart_rate"]))

db.commit()