import sqlite3
import random
from datetime import date, timedelta

db = sqlite3.connect("sample.db")
cursor = db.cursor()
cursor.execute("DROP TABLE IF EXISTS recovery")
cursor.execute("CREATE TABLE recovery (cycle_id INTEGER UNIQUE, created_at TEXT, recovery_score REAL, resting_heart_rate REAL, hrv REAL)")


for i in range(60):
    day = date.today() - timedelta(days=i)
    cursor.execute("INSERT INTO recovery VALUES (?,?,?,?,?)", 
                   (i, day.isoformat(), random.randint(20,99), random.randint(48,62), random.randint(40,110)))

cursor.execute("DROP TABLE IF EXISTS sleep")
cursor.execute("CREATE TABLE sleep (sleep_id TEXT UNIQUE, start TEXT, end TEXT, nap INTEGER, performance REAL, efficiency REAL, respiratory_rate REAL)")


for i in range(60):
    day = date.today() - timedelta(days=i)
    cursor.execute("INSERT INTO sleep VALUES (?,?,?,?,?,?,?)",
                                      ("sample-" + str(i), (day - timedelta(days=1)).isoformat() + "T23:00:00Z", day.isoformat() + "T07:00:00Z", 0,
                    random.randint(60, 100), random.randint(80, 98), round(random.uniform(13, 17), 1)))

    
cursor.execute("DROP TABLE IF EXISTS cycles")
cursor.execute("CREATE TABLE cycles (cycle_id INTEGER UNIQUE, start TEXT, end TEXT, strain REAL, kilojoule REAL, avg_hr REAL, max_hr REAL)")

    
for i in range(60):
    day = date.today() - timedelta(days=i)
    cursor.execute("INSERT INTO cycles VALUES (?,?,?,?,?,?,?)",
                   (i, day.isoformat() + "T00:00:00Z", day.isoformat() + "T23:59:00Z",
                    round(random.uniform(5,19), 1), random.randint(6000, 15000), 
                    random.randint(60,80), random.randint(140,185)))


cursor.execute("DROP TABLE IF EXISTS workouts")
cursor.execute("CREATE TABLE workouts (workout_id TEXT UNIQUE, start TEXT, end TEXT, sport TEXT, strain REAl, avg_hr REAL, max_hr REAL)")

for i in range(60):
    day = date.today() - timedelta(days=i)
    cursor.execute("INSERT INTO workouts VALUES (?,?,?,?,?,?,?)",
                   ("sample-" + str(i), day.isoformat() + "T17:00:00Z", day.isoformat() + "T18:00:00Z",
                    random.choice(["running", "weightlifting", "football", "cycling"]), 
                    round(random.uniform(5,18), 1), random.randint(110, 150), random.randint(160, 195)))
    

db.commit()
print("Created sample.db with 60 days of fake data")