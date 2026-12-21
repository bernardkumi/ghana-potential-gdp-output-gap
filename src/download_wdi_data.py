"""Download Ghana macroeconomic series from the World Bank WDI API."""
from pathlib import Path
import sys
import pandas as pd
import requests

COUNTRY, START_YEAR, END_YEAR = "GHA", 1991, 2023
OUT_DIR = Path(__file__).resolve().parent
INDICATORS = {
    "real_gdp_constant_lcu": "NY.GDP.MKTP.KN",
    "real_gross_capital_formation_constant_lcu": "NE.GDI.TOTL.KN",
    "total_labor_force": "SL.TLF.TOTL.IN",
    "unemployment_rate_pct": "SL.UEM.TOTL.ZS",
}
BASE_URL = "https://api.worldbank.org/v2/country/{country}/indicator/{indicator}"

def fetch_indicator(session, name, code):
    response = session.get(BASE_URL.format(country=COUNTRY, indicator=code),
        params={"date": f"{START_YEAR}:{END_YEAR}", "format": "json", "per_page": 2000}, timeout=60)
    response.raise_for_status()
    payload = response.json()
    if not isinstance(payload, list) or len(payload) < 2 or payload[1] is None:
        raise RuntimeError(f"Unexpected World Bank response for {name} ({code}): {payload}")
    return pd.DataFrame([{"year": int(x["date"]), name: x["value"]} for x in payload[1]])

def main():
    session = requests.Session()
    session.headers.update({"User-Agent": "Ghana-Potential-GDP-Research/1.0"})
    data = pd.DataFrame({"year": range(START_YEAR, END_YEAR + 1)})
    for name, code in INDICATORS.items():
        print(f"Downloading {name} ({code}) ...")
        data = data.merge(fetch_indicator(session, name, code), on="year", how="left")
    data["effective_employed_labor_force"] = data["total_labor_force"] * (1 - data["unemployment_rate_pct"] / 100)
    data = data.sort_values("year").reset_index(drop=True)
    data.to_csv(OUT_DIR / "ghana_gdp_wdi_raw_1991_2023.csv", index=False)
    with pd.ExcelWriter(OUT_DIR / "ghana_gdp_analysis_1991_2023.xlsx", engine="openpyxl") as writer:
        data.to_excel(writer, sheet_name="WDI_Data", index=False)
        pd.DataFrame([{"variable": k, "indicator_code": v, "source": "World Bank WDI"} for k,v in INDICATORS.items()]).to_excel(writer, sheet_name="Sources", index=False)
        pd.DataFrame({"variable": data.columns[1:], "non_missing_observations": [data[c].notna().sum() for c in data.columns[1:]], "missing_observations": [data[c].isna().sum() for c in data.columns[1:]]}).to_excel(writer, sheet_name="Coverage_Check", index=False)
    print("Download complete. Review missing observations and reconcile with the thesis dataset.")

if __name__ == "__main__":
    try: main()
    except requests.RequestException as exc:
        print(f"World Bank API request failed: {exc}", file=sys.stderr); sys.exit(1)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr); sys.exit(1)
