"""
Tag jobs with presence of key skills.
Reads data/processed/jobs_clean.csv
Outputs data/processed/jobs_skills.csv
"""

import pandas as pd
import re
from .utils import export_csv, PROC_DIR


# Define skill 
SKILLS = {
    "python": r"\bpython\b",
    "sql": r"\bsql\b",
    "r_lang": r"\br[\s\+]*\b",   # rough match for R
    "excel": r"\bexcel\b",
    "tableau": r"\btableau\b",
    "powerbi": r"\bpower\s*bi\b",
    "sap": r"\bsap\b",
    "jira": r"\bjira\b",
    "confluence": r"\bconfluence\b",
    "aws": r"\baws\b",
    "azure": r"\bazure\b",
    "git": r"\bgit\b",
}

def tag_skills(text: str) -> dict:
    """Return dict of skill->1/0 flags based on regex matches in text."""
    text = str(text).lower()
    return {skill: int(bool(re.search(pattern, text))) for skill, pattern in SKILLS.items()}

def main():
    fp = PROC_DIR / "jobs_clean.csv"
    df = pd.read_csv(fp)

    # Apply skill tagging on job_title + description
    tags = df["job_title"].fillna("").str.lower() + " " + df["description"].fillna("").str.lower()
    skill_flags = tags.map(tag_skills).apply(pd.Series)

    out = pd.concat([df, skill_flags], axis=1)

    export_csv(out, "jobs_skills.csv")

if __name__ == "__main__":
    main()
