"""
Clean/normalize ingested jobs into a curated table.
- Standardize column names
- Drop duplicates
- Basic text cleanup
- Parse location/country when possible
"""
import pandas as pd
import re
import json
from .utils import export_csv, PROC_DIR

TITLE_COL      = "Job Opening Title"
COMPANY_COL    = "Website Domain"    # proxy for company
LOCATION_COL   = "Location"
LOCATION_DATA  = "Location Data"     # sometimes JSON-like
DESC_COL       = "Description"
POSTED_COL     = "First Seen At"     # or "Job Last Processed At"

def clean_text(s: str) -> str:
    return re.sub(r"\s+", " ", str(s)).strip()

def parse_location_row(row) -> dict:
    """Try to get city/region/country using 'Location Data' if present, else split Location."""
    loc = str(row.get(LOCATION_COL, "") or "").strip()
    loc_data = row.get(LOCATION_DATA, None)

    out = {"city": None, "region": None, "country": None}

    # Try JSON-ish Location Data first
    if pd.notna(loc_data):
        try:
            d = loc_data if isinstance(loc_data, dict) else json.loads(str(loc_data))
            out["city"]    = (d.get("city") or None)
            out["region"]  = (d.get("state") or d.get("region") or None)
            out["country"] = (d.get("country") or None)
            # Normalize text
            for k in out:
                if out[k]:
                    out[k] = clean_text(out[k])
        except Exception:
            pass

    # Fallback: split "City, Region/Country"
    if not out["country"] and loc:
        parts = [p.strip() for p in loc.split(",")]
        if len(parts) == 1:
            out["city"] = parts[0] or out["city"]
        elif len(parts) == 2:
            out["city"] = out["city"] or parts[0]
            out["country"] = out["country"] or parts[1]
        elif len(parts) >= 3:
            out["city"]   = out["city"] or parts[0]
            out["region"] = out["region"] or parts[1]
            out["country"]= out["country"] or parts[-1]

    return out

def main():
    fp = PROC_DIR / "jobs_ingested.csv"
    df = pd.read_csv(fp)

    # Build curated table with standardized names
    curated = pd.DataFrame()
    curated["job_title"]  = df.get(TITLE_COL, "").map(clean_text)
    curated["company"]    = df.get(COMPANY_COL, "").map(clean_text)
    curated["location"]   = df.get(LOCATION_COL, "").map(clean_text)
    curated["description"]= df.get(DESC_COL, "").map(clean_text)
    curated["posted_date"]= df.get(POSTED_COL, "")

    # Parse location details
    loc_parts = df.apply(parse_location_row, axis=1, result_type="expand")
    curated[["city","region","country"]] = loc_parts[["city","region","country"]]

    # Drop obvious duplicates
    curated = curated.drop_duplicates(subset=[c for c in ["job_title","company","description"] if c in curated.columns])

    # Final tidy
    for col in ["job_title","company","location","city","region","country","description"]:
        if col in curated.columns:
            curated[col] = curated[col].fillna("").map(clean_text)

    export_csv(curated, "jobs_clean.csv")

if __name__ == "__main__":
    main()
