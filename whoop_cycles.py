from whoop_token import fetch_all

records = fetch_all("cycle")
print("Cycle records:", len(records))
import sqlite3

db = sqlite3.connect("personal.db")
cursor = db.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS cycles (cycle_id INTEGER UNIQUE, start TEXT, end TEXT, strain REAL, kilojoule REAL, avg_hr REAL, max_hr REAL)")

for record in records:
    if record["score_state"] == "SCORED":
        score = record["score"]
        cursor.execute("INSERT OR IGNORE INTO cycles VALUES (?,?,?,?,?,?,?)",
                       (record["id"], record["start"], record.get("end"), 
                        score["strain"], score["kilojoule"], 
                        score["average_heart_rate"], score["max_heart_rate"]))

db.commit()


