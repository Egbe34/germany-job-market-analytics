from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
RAW_DIR = DATA_DIR / "raw"
PROC_DIR = DATA_DIR / "processed"
EXT_DIR = DATA_DIR / "external"

PROC_DIR.mkdir(parents=True, exist_ok=True)

def export_csv(df: pd.DataFrame, name: str) -> str:
    """Export a DataFrame to data/processed/<name>.csv (index=False) and return path."""
    out_path = PROC_DIR / name
    df.to_csv(out_path, index=False)
    print(f"[saved] {out_path}")
    return str(out_path)
