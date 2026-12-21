# Data and Method Audit

## Materials inspected

1. `PROJECT_DATA_3.xlsx`: one worksheet, 18 observations from 2006 through 2023, with year, constant GDP, constant gross capital formation, and total labour force.
2. `ITISWELL2.R`: original R script, including embedded 1991-2023 real-GDP, potential-GDP and output-gap vectors.

## Reconciled findings

- The embedded HP-potential-GDP vector is independently reproduced by the Python HP filter using annual lambda = 100; maximum absolute difference is approximately 0.50 GHS.
- The output-gap vectors embedded in the R script have their labels reversed relative to the two potential-GDP series.
- The Excel workbook's 2006-2023 constant-GDP values are close to the R-script real-GDP vector. Maximum absolute percentage difference in the overlap is about 0.3852%. The exact cause is unknown because the workbook does not record source vintage or indicator code.

## Blocking issues for full Cobb-Douglas replication

The R file refers to `NEW_DATA22`, `TIMEVARIABLE`, `POTELABHP`, `POTECAPHP`, and `POTEGDPGP` without defining them in the supplied file. The exact regression, residual diagnostics, filtered labour/capital inputs and production-function potential-GDP calculations cannot be rebuilt from the supplied R file and workbook alone.

The code uses fixed exponents 0.97 for labour and 0.03 for capital in its TFP calculation. The supplied file does not show the estimation output supporting these values. Treat them as reported settings, not independently verified estimates.

## Methodological cautions

- Gross capital formation is a flow, not a measured capital stock.
- An HP filter is sensitive to endpoints; the 2023 trend estimate may change when later observations are added.
- Potential output is model-dependent. HP-filter and production-function estimates should be presented as alternative estimates.
- The script's multi-stage differencing and regression workflow should be checked against the thesis methodology before being described as definitive.
