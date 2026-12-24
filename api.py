import sqlite3
import os
from flask import Flask, jsonify

app= Flask(__name__)

DB = os.getenv("DB_PATH", "personal.db")


@app.route("/")
def home():
    return "Personal API is running"


@app.route("/recovery")
def recovery():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    rows = db.execute("SELECT * FROM recovery ORDER BY created_at DESC").fetchall()
    return jsonify([dict(row) for row in rows])


@app.route("/sleep")
def sleep():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    rows = db.execute("SELECT * FROM sleep ORDER BY start DESC").fetchall()
    return jsonify([dict(row) for row in rows])

@app.route("/cycles")
def cycles():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    rows = db.execute("SELECT * FROM cycles ORDER BY start DESC").fetchall()
    return jsonify([dict(row) for row in rows])

@app.route("/workouts")
def workouts():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    rows = db.execute("SELECT * FROM workouts ORDER BY start DESC").fetchall()
    return jsonify([dict(row) for row in rows])

app.run(port=5001)