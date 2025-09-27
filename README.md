# Germany Job Market Analytics

**Goal:** Analyze the German job market with a focus on Data/BI/SAP roles. Deliver insights on skill demand, locations, and salary mentions; ship a clean dataset for dashboards (Power BI/Tableau).

## 🔗 Data Sources
- Primary: (Add final link here) e.g., Kaggle – Job Posting Data in Germany
- Complementary: LinkedIn Berlin Data Roles (optional), Job Applications in Germany (optional)

## 🧰 Tech Stack
Python • pandas • numpy • scikit-learn • nltk/spacy • matplotlib/plotly • SQLite/Postgres (optional) • Power BI/Tableau

## 📂 Repo Structure
```
germany-job-market-analytics/
├── data/
│   ├── raw/                  # original downloaded CSV/JSON
│   ├── processed/            # cleaned/curated CSV for dashboard
│   └── external/             # complementary datasets
├── notebooks/
│   ├── 01_data_ingest.ipynb
│   ├── 02_cleaning_eda.ipynb
│   ├── 03_skill_extraction.ipynb
│   └── 04_dashboard_prep.ipynb
├── src/
│   ├── ingest.py
│   ├── clean.py
│   ├── skills.py
│   └── utils.py
├── dashboard/
│   ├── germany_job_market.pbix   # Power BI (optional)
│   └── static_reports/
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Quickstart
1) Create & activate env
```bash
# Windows (Anaconda)
conda create -n jobmarket python=3.11 -y
conda activate jobmarket
pip install -r requirements.txt
```

2) Place raw data files in `data/raw/` (CSV/JSON).

3) Run the ingest/clean pipeline to create **processed CSVs** for dashboards:
```bash
python -m src.ingest
python -m src.clean
python -m src.skills
```
Processed files will appear in `data/processed/` and are ready for Power BI/Tableau.

## ✅ Deliverables
- Clean, documented repository
- Reproducible notebooks
- **Processed CSVs** for BI dashboards (don’t forget to export in each step)
- A short PDF/README summary of key insights

## 📝 Notes
- Always export curated CSVs in code (e.g., `df.to_csv('data/processed/jobs_curated.csv', index=False)`).
- If using Kaggle API, keep your API token in `~/.kaggle/kaggle.json` (do not commit).
