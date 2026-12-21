# Campus Computer Lab Help Desk (CS-117 Open-Ended Lab)

A small help desk for a university computer lab. All data is fictional.

## Files
| File | Purpose |
|---|---|
| `index.html`, `style.css`, `images/logo.svg` | Help desk web page (Task 1) |
| `devices_raw.csv` / `devices_clean.csv` | Starter data and cleaned data (Task 2) |
| `devices.db` | SQLite database with table `devices` |
| `queries.sql` | Three queries for lab staff |
| `backup_estimator.py` | Backup size/time estimator (Task 3) |
| `report.md` | Report with design, tests, cloud plan |

## How to run
```bash
python -m http.server 8000      # then open http://localhost:8000
python backup_estimator.py      # backup estimator
sqlite3 devices.db < queries.sql
```
Needs Python 3 only (no extra packages).
