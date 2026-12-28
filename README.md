# Sourcing Link Generator

Automated **LinkedIn X-Ray sourcing link generator** built for the **Raspberries** US IT recruiting team. It reads your role and account configurations, generates clickable Google X-Ray search URLs targeting **H4 EAD, GC EAD, GC, and USC** candidates, and exports them to a clean CSV via GitHub Actions.

---

## Repository Structure

```text
sourcing-link-generator/
├── .github/
│   └── workflows/
│       └── daily_run.yml       # Scheduled & manual GitHub Actions workflow
├── generate_links.py           # LinkedIn X-Ray URL generator script
├── roles.json                  # Team, account, role, skills, visa, and location config
├── linkedin_links.csv          # Output file generated for Google Sheets / daily use
└── README.md
```

---

## Setup

### 1. Local Setup (Optional)

No third-party packages are required—`generate_links.py` uses only the Python standard library (`csv`, `json`, `pathlib`, `urllib.parse`).

* **Requirement:** Python 3.10+
* Run locally:

  ```bash
  python generate_links.py
  ```
* Output is written to `linkedin_links.csv` (UTF-8, ready to upload or import into Google Sheets).

### 2. GitHub Repository Permissions

To allow `daily_run.yml` to commit and push the updated CSV back to the repository:

1. Go to **Settings → Actions → General** in your GitHub repository.
2. Scroll to **Workflow permissions**.
3. Select **Read and write permissions**.
4. Click **Save**.

---

## Team & Role Configuration

All team assignments, accounts, skills, visa statuses, and locations are managed in **`roles.json`** (or directly inside `generate_links.py` if you maintain the mapping in-script).

### Current Account & Team Notes

* **Pallavi** is active in place of **Srujana**.
* **Ramavath Shanthi** and **Kolanti Jasmin** are grouped under the same account entry.

### Example `roles.json` Entry

```json
[
  {
    "role": "Java Full Stack Developer",
    "skills": ["Java", "Spring Boot", "Microservices", "React"],
    "visa_tags": ["H4 EAD", "GC EAD", "GC", "USC"],
    "locations": ["Charlotte", "Dallas", "New Jersey"]
  },
  {
    "role": "Data Engineer",
    "skills": ["PySpark", "Python", "SQL", "AWS"],
    "visa_tags": ["H4 EAD", "GC EAD", "GC"],
    "locations": ["Atlanta", "Raleigh", "Remote"]
  }
]
```

**To update roles or team members:**

1. Open the file in GitHub and click the **pencil icon (Edit this file)**.
2. Update the relevant role, skills, visa tags, locations, or team member names.
3. Click **Commit changes…** to save.

---

## Running `daily_run.yml`

The workflow in `.github/workflows/daily_run.yml` runs automatically on a daily schedule and supports manual triggers.

### Automatic Schedule

* Runs every morning at **8:00 AM IST (`02:30 UTC`)** via cron: `'30 2 * * *'`.
* Commits and pushes the updated output CSV only when changes are detected.

### Manual Run

1. Open the **Actions** tab in your GitHub repository.
2. Select the **Generate X-Ray Links** workflow from the left sidebar.
3. Click **Run workflow** → confirm the branch (`main`) → click **Run workflow**.
4. Wait for the status icon to turn green, then refresh the repository root to view the updated CSV.

---

## Importing into Google Sheets

* **Manual import:** Download the generated CSV and go to **File → Import → Upload** in Google Sheets.
* **Auto-sync (public repos):** Paste this formula into cell `A1` of your Sheet:

  ```excel
  =IMPORTDATA("https://raw.githubusercontent.com/<your-username>/sourcing-link-generator/main/linkedin_links.csv")
  ```
