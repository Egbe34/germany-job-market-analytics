"""
Clean/normalize ingested jobs into a curated table.
- Drop duplicates
- Basic text cleanup
- Split location if possible
"""
import pandas as pd
import re
from .utils import export_csv, PROC_DIR

def clean_text(s: str) -> str:
    s = re.sub(r"\s+", " ", str(s)).strip()
    return s

def main():
    fp = PROC_DIR / "jobs_ingested.csv"
    df = pd.read_csv(fp)
    # drop exact dupes on job_title + company + description (if present)
    subset = [c for c in ["job_title", "company", "description"] if c in df.columns]
    if subset:
        df = df.drop_duplicates(subset=subset)
    # clean basic text columns
    for col in ["job_title", "company", "location", "description"]:
        if col in df.columns:
            df[col] = df[col].map(clean_text)
    # parse simple city,state if location like "Berlin, DE" or "Munich, Bavaria"
    if "location" in df.columns:
        parts = df["location"].str.split(",", n=1, expand=True)
        if parts.shape[1] == 2:
            df["city"] = parts[0].str.strip()
            df["region"] = parts[1].str.strip()
    export_csv(df, "jobs_clean.csv")

if __name__ == "__main__":
    main()
