from whoop_token import fetch_all

records = fetch_all("activity/sleep")
print("Sleep records:", len(records))

import sqlite3

db = sqlite3.connect("personal.db")
cursor = db.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS sleep (sleep_id TEXT UNIQUE, start TEXT, end TEXT, nap INTEGER, performance REAL, efficiency REAL, respirartory_rate REAL)")

for record in records:
    if record["score_state"] == "SCORED":
        score = record["score"]
        cursor.execute("INSERT OR IGNORE INTO sleep VALUES (?,?,?,?,?,?,?)",
                       (record["id"], record["start"], record["end"], int(record["nap"]),
                        score["sleep_performance_percentage"], score["sleep_efficiency_percentage"], 
                        score["respiratory_rate"]))


db.commit()
