import sqlite3
from whoop_token import fetch_all

records = fetch_all("recovery")
print("recovery records:", len(records))

db = sqlite3.connect("personal.db")
cursor = db.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS recovery (cycle_id INTEGER UNIQUE, created_at TEXT, recovery_score REAL, resting_heart_rate REAL, hrv REAL)")

for record in records:
    if record["score_state"] == "SCORED" and record["score"]:
        score = record["score"]
        cursor.execute("INSERT OR IGNORE INTO recovery VALUES (?,?,?,?,?)",
                       (record["cycle_id"], record["created_at"], score["recovery_score"], 
                        score["resting_heart_rate"], score["hrv_rmssd_milli"]))

db.commit()