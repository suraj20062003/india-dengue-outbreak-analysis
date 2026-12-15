# Dengue Outbreak Trends in India

A reproducible Python data-analysis project exploring reported state/UT-wise dengue cases and deaths in India.

## Project scope
- Geographic comparison of reported cases and deaths
- Annual trend analysis (2021–2025)
- Top state/UT comparisons for the latest year available in this dataset
- Descriptive case-fatality ratio calculation
- Export of cleaned data and charts

**This is not a monthly/seasonality analysis.** The source table is annual. Monthly outbreak timing cannot be inferred from annual totals.

## Data source
National Center for Vector Borne Diseases Control (NCVBDC), Ministry of Health and Family Welfare:
https://ncvbdc.mohfw.gov.in/index4.php?lang=1&level=0&lid=3715&linkid=431

The source page was accessed on 14 December 2026. The dataset in this repository transcribes the 2021–2025 state/UT case and death columns shown on that page. 2025 figures are marked provisional/subject to revision by the source. 2026 year-to-date figures are excluded.

## Important data notes
- Blank values mean not reported in the source; they are not zero.
- National totals calculated in this project are sums of available state/UT rows. They may differ from the source's separately published national total because of missing or differently reported entries.
- Absolute case counts are not population-adjusted incidence rates.
- Case fatality ratio is calculated as reported deaths / reported cases × 100. It is descriptive and affected by testing and reporting completeness.
- The data is observational and does not establish causes of outbreaks.

## Repository structure
```text
data/
  raw/          Original transcribed source table
  processed/    Cleaned data and derived annual summary
notebooks/      Exploratory analysis notebook
src/            Reusable analysis script
reports/figures Generated charts
dashboard/      Reserved for a future Power BI dashboard
```

## Run locally (Windows PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src/analysis.py
```

Open `notebooks/01_dengue_outbreak_analysis.ipynb` in VS Code and select the `.venv` Python kernel.

## Reproduce charts
Running `python src/analysis.py` regenerates the cleaned CSV files and figures in `reports/figures/`.

## Suggested GitHub publishing steps
```powershell
git init
git add .
git commit -m "Build India dengue outbreak analysis"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```
Create an empty GitHub repository first. Replace the remote URL with your own repository URL.

## License and attribution
The analysis code is provided for learning and portfolio use. Attribute the NCVBDC as the source of the underlying reported surveillance figures. Check the source page for its latest revisions before reusing the figures.
\n## Preview charts\n\n![annual_cases_trend.png](reports/figures/annual_cases_trend.png)\n\n![top_states_2025.png](reports/figures/top_states_2025.png)\n\n![annual_deaths_trend.png](reports/figures/annual_deaths_trend.png)\n\n