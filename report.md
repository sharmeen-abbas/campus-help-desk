# CS-117 Open-Ended Lab Report: Campus Computer Lab Help Desk

**Student:** Sharmeen Abbas  **Class:** 2K26-CS16
**GitHub repository:** https://github.com/sharmeen-abbas/campus-help-desk

---

## 1. Design and why I chose it

The lab needs three small things: a place to report problems, tidy device records, and a way to estimate backup time. The assignment says a simple solution that works is better than a large one that does not, so I kept each part as small as possible.

| Part | What I built | Why I chose it |
|---|---|---|
| Help desk page | One `index.html` with a separate `style.css` and a logo image | Plain HTML needs no framework and runs with `python -m http.server`. The steps to report a problem are a numbered list, so students can follow them quickly. Keeping the style in its own file keeps the page tidy. |
| Device records | `devices_clean.csv` loaded into a SQLite database (`devices.db`) with one table, `devices` | CSV is easy to read and edit. SQLite stores everything in one file with no server to set up, and SQL lets staff ask questions such as "which devices need repair?". |
| Backup estimator | `backup_estimator.py`, one function (`ask_number`) that checks every input, and a `main()` function | Writing the validation once and reusing it means zero, negative and non-numeric values are rejected in the same way everywhere. The program uses a loop, `if` statements and the required formulas. |
| Own feature | Multiple backup copies and a low-space warning on `main`. On a branch: total size in GB and time in hours | Staff often need more than one copy, and the warning gives early notice before the storage fills up. GB and hours are easier to read for large backups. |
| Git workflow | `main` for stable work, a feature branch for new work, a Pull Request to merge | The branch keeps unfinished work away from working code, and the PR lets a classmate review before merging. |

---

## 2. Screenshots of the 200 and 404 requests

Browser Network panel (page loaded from `http://localhost:8000`):

![Network panel showing 200 and 404 requests](images/network-200-404.png)

- `localhost` (the page), `style.css` and `logo.svg` returned **200**.
- `missing-theme.css` returned **404**. I linked this file on purpose and never created it.
- `favicon.ico` also returned 404. The browser asks for it automatically, and I did not create one.

Python server log for the same reload:

![Server log showing GET requests with 200 and 404](images/server-log.png)

**Why a 404 does not mean the server is down:** a 404 is a response from the server. The server received my request, understood it, and replied "I'm running, but I have no file at that address." The same server returned 200 for the other files in the same reload. If the server were down, the browser would show a connection error ("This site can't be reached") and there would be no status code at all.

---

## 3. Data cleaning decisions and query results

**Cleaning decisions**

| Problem in `devices_raw.csv` | Decision | Reason |
|---|---|---|
| `" desktop "` has extra spaces | Trimmed the spaces | `" desktop "` will not match `"Desktop"` in SQL. |
| `LAPTOP`, `printer`, `active` use mixed capitals | Used one style, with the first letter capital (`Laptop`, `Printer`, `Active`) | Grouping and filtering only work if the same value is written the same way. |
| D203 appears twice | Kept one D203 row and deleted the other | A device ID must be unique. |
| One D203 row has a missing status | Kept the row that says `Repair` and deleted the blank one | The duplicate row already gave the status, so I did not have to guess. |

Result: `devices_clean.csv` has 6 rows, one for each device (D201 to D206), imported into table `devices` in `devices.db`.

**Queries** (saved in `queries.sql`)

**Q1. Which devices need repair?**
```sql
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair';
```
Result: D203 (Printer, Lab A) and D206 (Desktop, Bilal).

![Query 1 result](images/query1-repair.png)

**Q2. How many devices of each type do we have?**
```sql
SELECT device_type, COUNT(*) AS total
FROM devices
GROUP BY device_type;
```
Result: Desktop 2, Laptop 2, Printer 1, Router 1.

![Query 2 result](images/query2-count.png)

**Q3. Which devices are Active, and who uses them?**
```sql
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Active';
```
Result: D201 Laptop (Ali), D202 Desktop (Sara), D204 Laptop (Hina).

![Query 3 result](images/query3-active.png)

---

## 4. Program test cases: input, predicted result, actual result

| Test | Input | Predicted result | Actual result |
|---|---|---|---|
| Normal case | 3 files (500, 1500, 1000 MB), 2 copies, 10 GB storage, 100 Mbps | Total = 3000 × 2 = 6000 MB. Time = 6000 × 8 ÷ 100 = 480 s (8 min). 6000 < 10 × 1024 = 10240, so it fits. | 6000.00 MB, 480.0 seconds (8.00 minutes), backup fits |
| Invalid input | File 2 size `-9` | The program prints an error and asks for file 2 again. | "Value must be greater than zero. Try again." and the program asked for file 2 again |
| Own feature (branch) | Same as the normal case | Total GB = 6000 ÷ 1024 = 5.86 GB. Hours = 480 ÷ 3600 = 0.13 hours. | Total size : 3000.00 MB x 2 copy/copies = 6000.00 MB
Est. time  : 480.0 seconds (8.00 minutes)
Total GB   : 5.86 GB
Est. hours : 0.13 hours
Result     : The backup FITS in the available storage. |

Normal case:

![Normal test output](images/test-normal.png)

Invalid input:

![Invalid input test output](images/test-invalid.png)

Own feature added on the branch (`feature/time-in-hours`):

![Code for the new GB and hours lines](images/new-feature-code.png)

---

## 5. Cloud and virtual machine plan with the risk table

**What goes where**

| Where | What | Why |
|---|---|---|
| **Local** (lab computer) | The working `devices.db` and CSV files, plus the help desk page while it is being used | Fast, works offline, and staff edit it daily |
| **Cloud** | A backup copy of the CSV and database, and the GitHub repository | Protects against a failed disk, theft or deletion. It is reachable from anywhere. |
| **Virtual machine** | A Linux (Ubuntu) practice environment | Staff and students can try commands safely, and a mistake can be reset without harming the real lab computers |

**Service models**

| Service | Model | Why |
|---|---|---|
| Google Drive (backup storage) | SaaS | A finished app. We only upload files. |
| GitHub (code hosting) | SaaS | A finished website used through the browser. |
| Cloud Linux VM (practice machine) | IaaS | We get a raw machine and manage the OS and software ourselves. |

**View-only sharing test:** I shared a fictional file ("Sample devices") with a classmate and set the permission to **Viewer**, so they could read it but not edit it. Then I removed their access.

Access granted (Viewer):

![Sharing with Viewer permission](images/share-viewer.png)

Access removed (only the owner remains, general access Restricted):

![Access removed](images/share-removed.png)

**Risk table**

| Risk | How to reduce it |
|---|---|
| Account is hacked because of a weak or reused password | Use a strong password and turn on two-factor login |
| File is shared with the wrong person, or left shared by mistake | Share view-only, check the sharing list regularly and remove access when finished |
| Data is lost (disk fails, file deleted or overwritten) | Keep a backup in the cloud *and* a local copy, and test restoring from it |

---

## 6. One problem I faced, how I solved it, and what I would improve

**Problem:** when I ran `git init` in my project folder, Git said *"Reinitialized existing Git repository"*. The folder already contained a hidden `.git` folder with commits that I had not made myself.

**Solution:** I deleted the old `.git` folder and started a new repository with `git init`. I then made my own commits and developed the new feature on a separate branch.

![My own commit history](images/git-log.png)

I pushed the branch `feature/time-in-hours`, opened Pull Request #1 and received comments from two classmates before merging:

![Pull request comments from classmates](images/pr-comments.png)

![Git graph showing the merged pull request](images/git-graph-merge.png)

**What I would improve:** a classmate pointed out that for short backups the hours line prints `0.00`, which is not helpful. I would show hours only when the backup takes more than an hour, and show minutes or seconds otherwise. I would also store help desk reports in the database through a form, instead of using email only.
