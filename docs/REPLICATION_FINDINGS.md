# Replication Findings (Reconciled)

The apparent HP output-gap discrepancy was caused by reversed labels in the two output-gap vectors embedded in the R script. The vector called `Output_Gap_Cobb` matches the HP-filter potential-GDP series; the vector called `Output_Gap_HP` matches the Cobb-Douglas potential-GDP series.

After matching each potential-GDP series to its correct output-gap vector:

- The Python HP-filter trend (annual lambda = 100) reproduces the reported HP-potential-GDP series to within 0.50 GHS.
- The Python HP output gap agrees with the corrected HP output-gap series to rounding precision.
- The original same-name labels differ from recalculated gaps by as much as 0.8871 percentage points; the crossed labels match to rounding precision.
- The supplied workbook covers 2006-2023; maximum absolute percentage difference in the GDP overlap is about 0.3852%.

The HP-filter component is reproducible. The Cobb-Douglas production-function estimation remains only partially reproducible because the supplied R script does not define the source data object and filtered labour/capital objects required to rebuild it. See `RECONCILIATION.md` and `DATA_AND_METHOD_AUDIT.md`.
