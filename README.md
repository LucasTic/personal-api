# Personal API

A Python script that pulls a GitHub user's recent push events using the GitHub API and prints the total events count, plus the time and repo of each push. 

Planned: add WHOOP data and other personal data trackers, then serve it all through my own API

How to Run: Run `python3 github_sync.py`, then when prompted enter a GitHub username

Saves each push to a local SQLite database and skips events it has already registered

## Privacy
All WHOOP data stays on my computer and is never shared