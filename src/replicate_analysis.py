"""Reproduce and audit Ghana's potential GDP/output-gap calculations.

Run from the repository root with: python src/replicate_analysis.py
The HP-filter calculations are independently reproducible from the 1991-2023
real-GDP vector transcribed from the supplied R script. The Cobb-Douglas
potential-GDP series is retained as reported because the supplied R file
references input objects that are not defined in the source.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.filters.hp_filter import hpfilter

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "data" / "reference" / "thesis_reference_results.csv"
RAW_XLSX = ROOT / "data" / "raw" / "PROJECT_DATA_3.xlsx"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def main():
    ref = pd.read_csv(REF).sort_values("year").reset_index(drop=True)
    real_gdp = ref["real_gdp_ghs"].astype(float)
    hp_cycle, hp_trend = hpfilter(real_gdp, lamb=100)
    ref["python_hp_potential_gdp_ghs"] = hp_trend
    ref["hp_potential_difference_ghs"] = hp_trend - ref["reported_hp_potential_gdp_ghs"]
    ref["reconciled_hp_output_gap_pct"] = 100 * (real_gdp - ref["reported_hp_potential_gdp_ghs"]) / ref["reported_hp_potential_gdp_ghs"]
    ref["reconciled_cobb_douglas_output_gap_pct"] = 100 * (real_gdp - ref["reported_cobb_douglas_potential_gdp_ghs"]) / ref["reported_cobb_douglas_potential_gdp_ghs"]
    ref["original_hp_label_vs_reconciled_hp_pp"] = ref["reported_hp_output_gap_pct"] - ref["reconciled_hp_output_gap_pct"]
    ref["original_cobb_label_vs_reconciled_cobb_pp"] = ref["reported_cobb_douglas_output_gap_pct"] - ref["reconciled_cobb_douglas_output_gap_pct"]
    ref["original_hp_vector_vs_reconciled_cobb_pp"] = ref["reported_hp_output_gap_pct"] - ref["reconciled_cobb_douglas_output_gap_pct"]
    ref["original_cobb_vector_vs_reconciled_hp_pp"] = ref["reported_cobb_douglas_output_gap_pct"] - ref["reconciled_hp_output_gap_pct"]
    ref.to_csv(OUT / "reconciled_output_gap_results.csv", index=False)

    xls = pd.read_excel(RAW_XLSX)
    xls.columns = [str(c).strip().lower().replace(" ", "_") for c in xls.columns]
    audit = pd.DataFrame({"variable": xls.columns, "non_missing": [xls[c].notna().sum() for c in xls.columns], "missing": [xls[c].isna().sum() for c in xls.columns], "dtype": [str(xls[c].dtype) for c in xls.columns]})
    audit.to_csv(OUT / "uploaded_workbook_audit.csv", index=False)
    overlap = ref.merge(xls[["years", "constant_gdp"]], left_on="year", right_on="years", how="inner")
    overlap["excel_minus_r_gdp_ghs"] = overlap["constant_gdp"] - overlap["real_gdp_ghs"]
    overlap["excel_minus_r_pct"] = 100 * overlap["excel_minus_r_gdp_ghs"] / overlap["real_gdp_ghs"]
    overlap.to_csv(OUT / "workbook_vs_r_gdp_overlap.csv", index=False)

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(ref.year, real_gdp / 1e9, label="Real GDP (R-script reference)")
    ax.plot(ref.year, ref.reported_hp_potential_gdp_ghs / 1e9, label="HP potential GDP (reported)")
    ax.plot(ref.year, hp_trend / 1e9, linestyle="--", label="HP potential GDP (Python recomputation)")
    ax.set(title="Ghana: Real GDP and HP-filter potential GDP, 1991–2023", xlabel="Year", ylabel="GHS billion")
    ax.legend(); ax.grid(alpha=.25); fig.tight_layout()
    fig.savefig(OUT / "gdp_hp_comparison.png", dpi=180); plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.axhline(0, color="black", linewidth=.8)
    ax.plot(ref.year, ref.reconciled_hp_output_gap_pct, label="HP-filter output gap")
    ax.plot(ref.year, ref.reconciled_cobb_douglas_output_gap_pct, label="Cobb-Douglas output gap")
    ax.set(title="Ghana: Reconciled output gaps, 1991–2023", xlabel="Year", ylabel="Output gap (%)")
    ax.legend(); ax.grid(alpha=.25); fig.tight_layout()
    fig.savefig(OUT / "reconciled_output_gaps.png", dpi=180); plt.close(fig)

    metrics = {
        "years": f"{ref.year.min()}-{ref.year.max()}", "n_years": len(ref),
        "max_abs_hp_potential_difference_ghs": float(ref.hp_potential_difference_ghs.abs().max()),
        "max_abs_python_hp_gap_vs_reconciled_hp_pp": float((ref.reconciled_hp_output_gap_pct - 100 * (real_gdp - hp_trend) / hp_trend).abs().max()),
        "max_abs_original_hp_label_vs_correct_hp_pp": float(ref.original_hp_label_vs_reconciled_hp_pp.abs().max()),
        "max_abs_original_cobb_label_vs_correct_cobb_pp": float(ref.original_cobb_label_vs_reconciled_cobb_pp.abs().max()),
        "max_abs_original_hp_vector_vs_correct_cobb_pp": float(ref.original_hp_vector_vs_reconciled_cobb_pp.abs().max()),
        "max_abs_original_cobb_vector_vs_correct_hp_pp": float(ref.original_cobb_vector_vs_reconciled_hp_pp.abs().max()),
        "workbook_years": f"{xls.years.min()}-{xls.years.max()}", "workbook_rows": len(xls),
        "overlap_years": len(overlap), "max_abs_workbook_vs_r_gdp_pct": float(overlap.excel_minus_r_pct.abs().max()),
    }
    pd.Series(metrics, name="value").to_csv(OUT / "reconciliation_metrics.csv", header=True)
    print(pd.Series(metrics).to_string())
    print(f"\nOutputs written to: {OUT}")

if __name__ == "__main__":
    main()
