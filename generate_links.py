import urllib.parse
import csv
from datetime import datetime

TECH_STACKS = {
    "Java": '("Java" OR "Spring Boot" OR "Microservices")',
    "Data Engineer": '("Data Engineer" OR "PySpark" OR "Snowflake" OR "Databricks")',
    "AI/ML & Gen AI": '("AI/ML" OR "Gen AI" OR "LLM" OR "Python" OR "PyTorch")',
    "DevOps / AWS": '("DevOps" OR "AWS" OR "Kubernetes" OR "Terraform")',
    ".NET": '(".NET" OR "C#" OR "ASP.NET" OR "Azure")',
    "QA / Selenium": '("QA Automation" OR "Selenium" OR "Playwright" OR "SDET")',
    "Python": '("Python" OR "Django" OR "FastAPI" OR "Flask")',
}

LOCATIONS = [
    "Dallas",
    "Charlotte",
    "Reston",
    "Chicago",
    "Atlanta",
    "United States",
]

ASSIGNED_TO = {
    "Java": "Srujana",
    "Data Engineer": "Pranathi",
    "AI/ML & Gen AI": "Divya",
    "DevOps / AWS": "Yaswanth",
    ".NET": "Nandhini",
    "QA / Selenium": "Pallavi / Shanthi / Jasmine",
    "Python": "Divya",
}

VISA_MODES = {
    "Explicit Visa (GC / GC EAD / H4 EAD)": '("GC EAD" OR "Green Card" OR "Permanent Resident" OR "H4 EAD" OR "H4-EAD" OR "H-4 EAD")',
    "No Sponsorship Signal": '("no sponsorship" OR "without sponsorship" OR "do not require sponsorship" OR "authorized to work in the US")',
    "Career Break / Returnship": '("career break" OR "returnship" OR "return to work" OR "sabbatical")',
}

EXCLUSIONS = '-recruiter -staffing -"talent acquisition" -hiring -bench'


def build_xray_url(tech_query: str, location: str, visa_query: str) -> str:
    loc_clause = f'"{location}"' if location else '"United States"'
    query = f"site:linkedin.com/in/ {visa_query} {tech_query} {loc_clause} {EXCLUSIONS}"
    return "https://www.google.com/search?q=" + urllib.parse.quote(query)


today = datetime.now().strftime("%Y-%m-%d")
output_csv = f"xray_sourcing_links_{today}.csv"

rows = []
for tech, tech_q in TECH_STACKS.items():
    owner = ASSIGNED_TO.get(tech, "Unassigned")
    for mode_label, visa_q in VISA_MODES.items():
        for loc in LOCATIONS:
            url = build_xray_url(tech_q, loc, visa_q)
            rows.append([tech, owner, mode_label, loc, url, "", ""])

with open(output_csv, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "Technology",
        "Assigned Recruiter",
        "Search Mode",
        "Location",
        "Google X-Ray URL",
        "Date Worked",
        "Notes / Profiles Found",
    ])
    writer.writerows(rows)

print(f"Saved {len(rows)} X-Ray links to: {output_csv}")
