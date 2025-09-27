"""
Extract skills/keywords from job titles & descriptions.
This uses simple keyword matching as a starter; you can later upgrade to spaCy or embeddings.
"""
import pandas as pd
import re
from .utils import PROC_DIR, export_csv

SKILL_DICT = {
    "python": ["python"],
    "sql": ["sql"],
    "power_bi": ["power bi", "powerbi"],
    "tableau": ["tableau"],
    "excel": ["excel"],
    "jira": ["jira"],
    "confluence": ["confluence"],
    "sap_isu": ["sap is-u", "sap isu", "is-u"],
    "sap_s4hana": ["s/4hana", "s4hana", "sap s/4hana", "sap s4hana"],
    "aws": ["aws", "amazon web services"],
    "azure": ["azure"],
    "gcp": ["gcp", "google cloud"],
}

def has_kw(text: str, kws) -> bool:
    t = str(text).lower()
    return any(k in t for k in kws)

def main():
    df = pd.read_csv(PROC_DIR / "jobs_clean.csv")
    for skill, kws in SKILL_DICT.items():
        df[f"skill_{skill}"] = df[["job_title","description"]].astype(str).agg(" ".join, axis=1).map(lambda s: int(has_kw(s, kws)))
    # simple role family
    df["role_family"] = "other"
    if "job_title" in df.columns:
        jt = df["job_title"].str.lower()
        df.loc[jt.str.contains("data|analyst|analytics"), "role_family"] = "data_analytics"
        df.loc[jt.str.contains("bi|business intelligence|power bi|tableau"), "role_family"] = "bi_reporting"
        df.loc[jt.str.contains("sap|s/4hana|is-u"), "role_family"] = "sap"
    export_csv(df, "jobs_skills.csv")

if __name__ == "__main__":
    main()
