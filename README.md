# Ghana's Potential GDP and Output Gap (1991–2023)

A reproducible Python replication and audit of the undergraduate research project **Estimating Ghana's Potential GDP and Output Gap**.

## Key result

The apparent discrepancy in the original output-gap results is explained by a label reversal: the R-script vector labelled `Output_Gap_Cobb` matches the HP-filter potential-GDP series, while the vector labelled `Output_Gap_HP` matches the Cobb-Douglas potential-GDP series. Once the labels are aligned with their corresponding potential-GDP estimates, the output-gap arithmetic is consistent. The Python HP filter independently reproduces the reported HP trend using annual lambda = 100.

See [`docs/RECONCILIATION.md`](docs/RECONCILIATION.md) for the full explanation and the remaining production-function replication limitation.

## Project contents

- `data/raw/PROJECT_DATA_3.xlsx`: supplied workbook (2006–2023).
- `data/raw/original_R_script.R`: supplied R script, preserved unchanged.
- `data/reference/thesis_reference_results.csv`: values transcribed from the R script for 1991–2023.
- `src/replicate_analysis.py`: Python HP-filter replication, gap reconciliation, workbook comparison, tables, metrics and plots.
- `src/download_wdi_data.py`: optional World Bank data downloader.
- `docs/`: data audit and reconciliation notes.
- `outputs/`: reproducible tables, metrics and figures.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/replicate_analysis.py
```

## Scope and limitations

The HP-filter analysis is independently reproduced. The Cobb-Douglas potential-GDP series is preserved as reported and checked arithmetically, but its full estimation cannot be independently reproduced from the supplied materials: the original R script references data and filtered-input objects that are not defined in the file. The Excel workbook also lacks an unemployment rate, so the thesis's employed-labour measure cannot be reconstructed from that workbook alone.

Gross capital formation is a flow, not a capital stock. Its use as a capital proxy in the production function should be described as a limitation.

## Data and attribution

This repository preserves the supplied project files for academic reproducibility. Confirm applicable university and data-source permissions before redistributing the raw workbook or thesis materials publicly.
