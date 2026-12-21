import json
import urllib.request
import sqlite3

username = input("Enter your GitHub username: ")
print(f"Hello, {username}! Let's sync your GitHub repositories.")
url = f"https://api.github.com/users/{username}/events/public"
print(url)

response = urllib.request.urlopen(url)
events = json.load(response)
print("Events found:", len(events))

db = sqlite3.connect("personal.db")

cursor = db.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS pushes (created_at TEXT, repo TEXT, UNIQUE(created_at, repo))")

for event in events:
    if event["type"] == "PushEvent":
        print(event["created_at"], event["repo"]["name"])
        cursor.execute("INSERT OR IGNORE INTO pushes VALUES (?,?)",(event["created_at"], event["repo"]["name"]))

db.commit()



