"""
Ingest raw job market files from data/raw/ and unify into a single CSV.
Place your raw CSV/JSON files in data/raw/ before running this script.
"""
import pandas as pd
from pathlib import Path
from .utils import RAW_DIR, export_csv

def load_all_raw() -> pd.DataFrame:
    files = list(RAW_DIR.glob("*.csv")) + list(RAW_DIR.glob("*.json"))
    frames = []
    for fp in files:
        if fp.suffix == ".csv":
            df = pd.read_csv(fp)
        elif fp.suffix == ".json":
            df = pd.read_json(fp, lines=True)
        else:
            continue
        df["source_file"] = fp.name
        frames.append(df)
    if not frames:
        raise SystemExit("No raw files found in data/raw/. Add data and rerun.")
    return pd.concat(frames, ignore_index=True)

def main():
    df = load_all_raw()
    # minimal standardization example
    rename_map = {
        "title": "job_title",
        "job_title": "job_title",
        "company": "company",
        "company_name": "company",
        "location": "location",
        "city": "location",
        "state": "state",
        "country": "country",
        "description": "description",
        "job_description": "description",
        "salary": "salary_text",
        "posted": "posted_date",
        "date": "posted_date"
    }
    # normalize columns: map what exists
    cols = {c: rename_map.get(c, c) for c in df.columns}
    df = df.rename(columns=cols)
    export_csv(df, "jobs_ingested.csv")

if __name__ == "__main__":
    main()
