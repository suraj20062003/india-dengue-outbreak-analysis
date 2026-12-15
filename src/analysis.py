from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "raw" / "dengue_state_year_2021_2025.csv"
OUT = ROOT / "data" / "processed"
FIG = ROOT / "reports" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)

def load_and_clean(path=INPUT):
    data = pd.read_csv(path)
    data["year"] = pd.to_numeric(data["year"], errors="coerce").astype("Int64")
    for col in ["cases", "deaths"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")
    # Missing values are kept missing: a blank is not the same as zero.
    data["case_fatality_rate_pct"] = (
        data["deaths"].div(data["cases"]).mul(100).where(data["cases"] > 0)
    )
    return data

def run_analysis():
    df = load_and_clean()
    df.to_csv(OUT / "dengue_state_year_cleaned.csv", index=False)

    annual = df.groupby("year", as_index=False).agg(
        total_cases=("cases", "sum"), total_deaths=("deaths", "sum"),
        reporting_states=("cases", "count")
    )
    annual.to_csv(OUT / "annual_national_totals_from_state_rows.csv", index=False)

    plt.figure(figsize=(9, 5))
    plt.plot(annual["year"], annual["total_cases"], marker="o")
    plt.title("Reported dengue cases by year")
    plt.xlabel("Year"); plt.ylabel("Reported cases"); plt.grid(alpha=.25)
    plt.tight_layout(); plt.savefig(FIG / "annual_cases_trend.png", dpi=160); plt.close()

    plt.figure(figsize=(9, 5))
    plt.bar(annual["year"], annual["total_deaths"])
    plt.title("Reported dengue deaths by year")
    plt.xlabel("Year"); plt.ylabel("Reported deaths")
    plt.tight_layout(); plt.savefig(FIG / "annual_deaths_trend.png", dpi=160); plt.close()

    latest = df[df["year"] == df["year"].max()].dropna(subset=["cases"])
    top = latest.nlargest(10, "cases").sort_values("cases")
    plt.figure(figsize=(9, 6))
    plt.barh(top["state_ut"], top["cases"])
    plt.title(f"Top 10 state/UTs by reported dengue cases, {int(latest['year'].max())}")
    plt.xlabel("Reported cases"); plt.tight_layout()
    plt.savefig(FIG / "top_states_latest_year.png", dpi=160); plt.close()

    print("Analysis complete.")
    print("\\nAnnual totals (sum of available state/UT rows):")
    print(annual.to_string(index=False))
    print("\\nTop states in latest year:")
    print(top[["state_ut", "cases", "deaths"]].to_string(index=False))

if __name__ == "__main__":
    run_analysis()
