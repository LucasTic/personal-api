import json
import urllib.request

username = input("Enter your GitHub username: ")
print(f"Hello, {username}! Let's sync your GitHub repositories.")
url = f"https://api.github.com/users/{username}/events/public"
print(url)

response = urllib.request.urlopen(url)
events = json.load(response)
print("Events founds:", len(events))

for event in events:
    if event["type"] == "PushEvent":
        print(event["created_at"], event["repo"]["name"])
