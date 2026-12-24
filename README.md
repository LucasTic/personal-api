# Personal API

A personal data API. Python scripts pull my GitHub activity and WHOOP health data (recovery, sleep, cycles, workouts) into a local SQLite database, and a Flask API serves it all as JSON.


## How it works

- `github_sync.py` saves GitHub push events
- `whoop_auth.py` handles the one-time WHOOP login (OAuth 2.0)
- `whoop_recovery.py`, `whoop_sleep.py`, `whoop_cycles.py`, `whoop_workouts.py` pull full history, with automatic token refresh and pagination
- `api.py` serves the data

Re-running any script is safe. Duplicate records are skipped.

## Privacy
All WHOOP data stays on my computer and is never shared

## Try it with sample data

No WHOOP account needed. Install Flask, generate fake data, and start the API:

```
pip3 install flask
python3 make_sample.py
DB_PATH=sample.db python3 api.py
```

Then open `http://127.0.0.1:5001/recovery`.

To use your own data, run the WHOOP scripts and start the API with `python3 api.py`.


## API Endpoints

Run `python3 api.py`, then open `http://127.0.0.1:5001`.

| Endpoint | Returns |
|----------|---------|
| `/recovery` | Daily recovery score, resting heart rate, HRV |
| `/sleep` | Sleep performance, efficiency, respiratory rate |
| `/cycles` | Daily strain, calories (kJ), heart rate |
| `/workouts` | Workouts with sport, strain, heart rate |

All endpoints return JSON, newest first.