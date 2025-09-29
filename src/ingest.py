"""
Ingest raw job market files from data/raw/ and unify into a single CSV.
Place your raw CSV/JSON files in data/raw/ before running this script.
"""

import pandas as pd
from pathlib import Path
from .utils import RAW_DIR, export_csv

def read_csv_any(fp: Path) -> pd.DataFrame:
    """
    Try multiple encodings & separators.
    Handles Excel UTF-16 (tab) and odd bytes. Avoids low_memory with python engine.
    """
    trials = [
        ("utf-8", None, "c"),
        ("utf-8-sig", None, "c"),
        ("cp1252", None, "c"),
        ("latin1", None, "c"),
        ("utf-16", "\t", "python"),
        ("utf-16-le", "\t", "python"),
        ("utf-16-be", "\t", "python"),
        (None, None, "python"),   # final generic python inference
    ]

    last_err = None
    for enc, sep, eng in trials:
        try:
            kwargs = {
                "engine": eng,
                "on_bad_lines": "skip",
            }
            if enc is not None:
                kwargs["encoding"] = enc
            if sep is not None:
                kwargs["sep"] = sep
            # low_memory only valid for C engine
            if eng == "c":
                kwargs["low_memory"] = False
            # pandas>=2 uses encoding_errors; safe to ignore if missing
            kwargs["encoding_errors"] = "ignore"
            return pd.read_csv(fp, **kwargs)
        except Exception as e:
            last_err = e
            continue
    raise last_err


def read_json_any(fp: Path) -> pd.DataFrame:
    try:
        return pd.read_json(fp, lines=True)
    except ValueError:
        return pd.read_json(fp)


def load_all_raw() -> pd.DataFrame:
    files = list(RAW_DIR.glob("*.csv")) + list(RAW_DIR.glob("*.json"))
    if not files:
        raise SystemExit("No raw files found in data/raw/. Add data and rerun.")
    frames = []
    for fp in files:
        if fp.suffix.lower() == ".csv":
            df = read_csv_any(fp)
        elif fp.suffix.lower() == ".json":
            df = read_json_any(fp)
        else:
            continue
        df["source_file"] = fp.name
        frames.append(df)
    return pd.concat(frames, ignore_index=True)


def main():
    df = load_all_raw()
    # minimal standardization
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
        "date": "posted_date",
    }
    df = df.rename(columns={c: rename_map.get(c, c) for c in df.columns})
    export_csv(df, "jobs_ingested.csv")


if __name__ == "__main__":
    main()
