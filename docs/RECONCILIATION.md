# Reconciliation of the thesis output-gap discrepancies

## Main finding: the two output-gap vectors are assigned to the wrong labels

The supplied R script contains two 1991-2023 potential-GDP vectors: `HP_Potential_GDP` and `Cobb_Douglas_Potential_GDP`. Recalculating the gap from the matching GDP and potential-GDP series gives:

\[
\text{Output gap}_t=100\times\frac{Y_t-Y_t^*}{Y_t^*}.
\]

The embedded vector labelled `Output_Gap_Cobb` actually matches the HP-filter potential-GDP series, while `Output_Gap_HP` matches the Cobb-Douglas potential-GDP series. The labels are therefore reversed in the supplied R-script output-gap vectors.

- HP-filter output gap: actual real GDP compared with `HP_Potential_GDP`; numerically the vector originally labelled `Output_Gap_Cobb`.
- Cobb-Douglas output gap: actual real GDP compared with `Cobb_Douglas_Potential_GDP`; numerically the vector originally labelled `Output_Gap_HP`.

## Independent Python check

The annual HP filter was recomputed from the 1991-2023 real-GDP series using statsmodels and lambda = 100. The Python HP trend agrees with the supplied HP potential-GDP series to within floating-point precision (maximum absolute difference below one Ghana cedi).

## Remaining limitation: production-function model

The supplied R file references `NEW_DATA22`, `TIMEVARIABLE`, `POTELABHP`, `POTECAPHP`, and `POTEGDPGP` without constructing them in the supplied script. Therefore, the regression estimates, filtered labour and capital inputs, and production-function potential GDP cannot yet be independently rebuilt from the supplied R file and workbook alone.

The workbook covers 2006-2023 and contains total labour force, not employed labour, and no unemployment-rate column. The labour adjustment described in the thesis cannot be reconstructed from that workbook alone.

Gross capital formation is a flow, not a capital stock. Its use as a capital proxy should be disclosed as a limitation.

## Outputs

- `outputs/reconciled_output_gap_results.csv`: original vectors and recomputed gaps.
- `outputs/reconciliation_metrics.csv`: numerical checks.
- `outputs/reconciled_output_gaps.png` and `outputs/gdp_hp_comparison.png`: figures.
- `outputs/workbook_vs_r_gdp_overlap.csv`: workbook/R GDP comparison.
