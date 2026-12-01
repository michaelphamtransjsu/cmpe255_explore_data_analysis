# Exploratory data analysis assignment plan

## Feasibility

I profiled both local CSVs in full. The assignment folder contains two raw files, both uncompressed. The submission README includes the data sources and reproduction steps. [Assignment](ASSIGNMENT.md) · [Submission README](README.md)

### Tabular data · `data/raw/tabular/NYC.csv`

**200,589,097 bytes (191.3 MiB), 1,458,644 rows × 11 columns.** One row is a completed 2016 NYC yellow taxi trip. The schema and row count match the Kaggle training file. [Kaggle data dictionary](https://www.kaggle.com/competitions/nyc-taxi-trip-duration/data)

| Columns | Type |
| --- | --- |
| `id`, `store_and_fwd_flag` | Text. Trip identifier and `Y`/`N` transmission flag. |
| `vendor_id`, `passenger_count`, `trip_duration` | `int64`. Vendor is a category, passenger count is a count, and duration is in seconds. |
| `pickup_datetime`, `dropoff_datetime` | Text parsed to `datetime64[ns]`. The file supplies no timezone offset. |
| `pickup_longitude`, `pickup_latitude`, `dropoff_longitude`, `dropoff_latitude` | `float64`. Longitude and latitude in degrees. |

- **Quality.** Zero nulls, failed timestamp parses, duplicate rows or repeated trip IDs. Seven records repeat an otherwise identical payload under a different ID. Trips are unordered. There are 60 zero-passenger records, 5,897 coincident pickup and drop-off coordinate pairs, geographically implausible endpoints, and durations from 1 to 3,526,282 seconds, including four above 24 hours. Review flags before setting exclusion rules.
- **Target and inputs.** Predict `trip_duration` in seconds at meter-on. Use pickup time, pickup coordinates, `vendor_id` and `passenger_count` when the latter two have been recorded at pickup. Keep `id` as a record key. Exclude `dropoff_datetime`, actual drop-off coordinates, `store_and_fwd_flag` and their derivatives from predictors. Subtracting pickup time from drop-off time reconstructs the label on all 1,458,644 rows. The coordinates describe the recorded endpoint.
- **Split.** Use pickup dates in January–April 2016 for training, May for validation, and June for test. The raw counts are 975,841 / 248,487 / 234,316. Require labels to be complete before each fit or selection cutoff. Profile all rows. Start with a fixed-seed sample of 10,000 rides across eligible training dates and cap expansion at 50,000 based on CPU timing. Use matching training samples and score all eligible holdout rides for model comparisons.

### Time series · `data/raw/timeseries/retail_sales_dataset.csv`

**51,673 bytes (50.5 KiB), 1,000 rows × 9 columns.** One row is one synthetic retail transaction. The local CSV matches the publisher's download byte for byte. [Kaggle data card](https://www.kaggle.com/datasets/mohammadtalib786/retail-sales-dataset) · [Publisher metadata](https://api.kaggle.com/v1/datasets/view/mohammadtalib786/retail-sales-dataset)

| Columns | Type |
| --- | --- |
| `Transaction ID`, `Age`, `Quantity`, `Price per Unit`, `Total Amount` | `int64`. Transaction ID is a key. Amounts use the file's monetary units. |
| `Customer ID`, `Gender`, `Product Category` | Text. Customer key and categories. |
| `Date` | Text parsed to `datetime64[ns]` at daily precision. |

- **Quality and frequency.** The source is an unordered, irregular transaction log. It spans 2023-01-01 through 2024-01-01 with 345 observed dates across 366 calendar days. There are 21 dates with no recorded transaction and 278 dates with multiple transactions. The CSV has zero nulls, invalid dates or duplicate rows, every customer appears once, and `Total Amount == Quantity × Price per Unit` on every row. The file supports an instructional daily backtest after aggregation. Synthetic data, one year of observations and uncertain coverage limit any claims about real demand or annual seasonality.
- **Target and inputs.** Sum `Total Amount` by date and forecast the next calendar day's **recorded sales** at the prior day's close. Use the forecast date's calendar features and lagged sales or transaction counts available by that close. Exclude forecast-day transaction fields, customer details, counts, quantities, prices and amounts. Quantity times price reveals the transaction-level total. Use zero for unlisted days to define recorded sales and test sensitivity with those dates treated as unknown. In the sensitivity run, mask unknown targets and impute lag inputs from training history using missingness flags.
- **Split.** Use expanding chronological validation within the development data where needed and evaluate one day ahead as each preceding day closes. The fixed target-date blocks below precede lag warm-up and masking.

  | Use | Inclusive dates | Calendar / observed days |
  | --- | --- | ---: |
  | Train | 2023-01-01 to 2023-09-30 | 273 / 255 |
  | Validation | 2023-10-01 to 2023-11-15 | 46 / 44 |
  | Test | 2023-11-16 to 2024-01-01 | 47 / 46 |

### Part 2 tool

Use **Databricks Agent Mode (Genie Code)**. The exact slide linked in the assignment names Databricks and illustrates a prompt, agent plan, executed code, charts, and a notebook. Use the retail CSV as a Unity Catalog table so the agent's findings can be checked against Part 1. The live run used a workspace with Genie Code enabled. [Course slide](https://docs.google.com/presentation/d/12V4wXjPd0ymc4tcFSsQdpeQFYdtKwzQglG81nXYEO0k/edit#slide=id.h6feac13f30564201_0_522) · [Course demo](https://www.youtube.com/watch?v=E-TC-rj7t0Q) · [Genie Code documentation](https://docs.databricks.com/aws/en/notebooks/ds-agent) · [Executed run record](part2_evidence/agent_run.md)

## Requirement map

Part 1 uses `part1_taxi_eda_automl.ipynb` and `part1_retail_forecasting.ipynb` with the verified WSL Python stack. Part 2 uses `part2_databricks_agent_eda.ipynb` as a starter and saves the live export with outputs in `part2_evidence/agent_notebook.ipynb`. [Colab local runtime](https://research.google.com/colaboratory/local-runtimes.html) · [Databricks notebook export](https://docs.databricks.com/aws/en/notebooks/notebook-export-import)

| Assignment requirement | Notebook section | Expected output | Verification |
| --- | --- | --- | --- |
| One mixed-type Kaggle table and one time series | Both Part 1 notebooks · Data and prediction question | Source, row grain, schema, target and feature availability | Reconcile source, input hashes, column types and raw counts with this review. |
| Detailed EDA and visualizations before preprocessing, with manual interpretation and original work | Both · Raw EDA | Taxi pickup map, time and duration distributions. Retail date coverage, daily totals, categories and weekday patterns. Findings and limitations in the author's words. | Confirm EDA precedes cleaning, charts agree with source counts, and the notebooks cite ideas drawn from course examples. |
| Cleaning, processing and imputation | Both · Data preparation | Before/after audit. Taxi types, duplicate payload review, and train-fitted imputation for invalid feature values. Retail date parsing, daily reconstruction, and zero/unknown gap comparison. | Check row reconciliation, dates, missingness and aggregation totals. Confirm imputation uses training or previously observed data. |
| Clustering and anomaly elimination | Both · Clusters and anomalies | K-means profiles of taxi pickup patterns and retail days using past sales features. Anomaly audit, exclusions for confirmed errors, and train-only exclusion sensitivity for unusual retail days. | Show cluster counts, scaling and criteria, samples of flagged rows, and reasons for exclusions. Preserve valid extremes and held-out targets. |
| Feature processing and selection | Both · Features and splits | Pickup calendar and location features, and retail calendar, shifted lag and trailing-window features. Feature list, train-only selection or validation ablation, and date cutoff table. | Check split ordering, disjoint rows, label completion, input allowlists and lag timestamps. Confirm fitted transforms see only eligible past data. |
| Various models with Auto_ViML | Both · Baselines and AutoML | Taxi median baseline and retail prior-week baseline. Compare Auto_ViML `LinearSVR` and `RandomForestRegressor` using MAE and RMSE, with held-out residual or forecast charts. | Call `.predict` on the returned estimators and compare identical holdout rows. Use chronological validation for model selection and the latest block for final scoring. Treat Auto_ViML's internal repeated K-fold scores as training diagnostics. |
| Agent-led EDA | Part 2 · Prompt, execution and review | Initial prompt and follow-ups, agent plan and executed code, charts, findings, and verification notes. Ask the agent to profile the retail data, inspect date coverage and visualize sales by date and category. | Check the agent ran the EDA. Reconcile 1,000 transactions, 345 observed dates, 21 missing dates, and the 456,000 total against the source. Review any disagreement with Part 1. |
| Executed artifacts for both parts and GitHub repository URL | Each notebook · Reproduce and results, plus `README.md` | Saved notebook outputs, dependency and data acquisition steps, results links and submission repository URL. | Rerun from a clean kernel and inspect saved outputs and relative links. Keep raw data local and verify the artifact list. The taxi file exceeds GitHub's regular-file limit. [GitHub size limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) |
| Detailed YouTube walkthroughs of code and user journeys | Both parts · Walkthrough checkpoints, plus `README.md` | One Part 1 video covering both datasets from EDA to evaluation, and one Part 2 video from data and prompt through agent outputs and verification. | Open both links from the README and confirm they play. Check that each video shows representative code and the full user journey. |

The assignment folder has no Git metadata. The submission repository URL remains pending.

## WSL and Auto_ViML

Ubuntu 24.04.4 LTS on WSL2 supplies `/usr/bin/python3.12` (Python 3.12.3, pip 24.0) and `venv`. Eleven venvs in neighboring projects also use 3.12.3. The checks found no additional WSL distro, Conda, pyenv or uv on PATH. The smoke environment lives outside the assignment folder.

**Verified.** `autoviml==0.2.2` imported in Python and a Jupyter kernel. The standalone smoke test fit `LinearSVR` and `RandomForestRegressor` on 96 synthetic rows and made eight finite, nonconstant held-out predictions each. The respective MAEs were 0.004355 and 0.981501 on the synthetic test. `pip check` passed. [Pinned notebook environment](requirements-part1.txt)

Auto_ViML's legacy IPython `display` import failed with IPython 9.19.1 and passed with 7.34.0. Its CPU XGBoost preset failed during tree search, and the forest emitted an error from its built-in ensemble while returning a working forest. The plan uses the two tested estimators directly. The install pins below record the modeling stack. The run also resolved Jupyter 1.1.1, ipykernel 7.4.0, Numba 0.68.1 and llvmlite 0.50.0. [Auto_ViML release](https://pypi.org/project/autoviml/0.2.2/)

### Reproduce the smoke test

```bash
smoke_dir=$(mktemp -d /tmp/cmpe255-autoviml.XXXXXX)
cd "$smoke_dir"
/usr/bin/python3.12 -m venv .venv
.venv/bin/python -m pip --disable-pip-version-check install \
  'autoviml==0.2.2' 'numpy==1.26.4' 'pandas==2.2.3' 'scipy==1.11.4' \
  'scikit-learn==1.5.2' 'imbalanced-learn==0.12.4' 'xgboost==1.7.6' \
  'catboost==1.2.8' 'lightgbm==4.6.0' 'shap==0.46.0' 'matplotlib==3.9.4' \
  'seaborn==0.13.2' 'pandas-dq==1.29'
.venv/bin/python -m pip --disable-pip-version-check install \
  'ipython==7.34.0' 'setuptools==80.9.0'
.venv/bin/python --version
.venv/bin/python -m pip check
.venv/bin/python -m pip freeze --all > versions.txt

cat > smoke-final.py <<'PY'
from importlib.metadata import version

import numpy as np
import pandas as pd
from autoviml.Auto_ViML import Auto_ViML

rng = np.random.default_rng(42)
frame = pd.DataFrame(rng.normal(size=(104, 3)), columns=['x1', 'x2', 'x3'])
frame['target'] = 5 + 2 * frame.x1 - 1.5 * frame.x2 + 0.4 * frame.x3
train = frame.iloc[:96].copy()
test = frame.iloc[96:].drop(columns='target').copy()
for boosting in (None, False):
    model, features, _, prepared = Auto_ViML(
        train, 'target', test, hyper_param='RS', feature_reduction=False,
        scoring_parameter='rmse', Boosting_Flag=boosting, verbose=0,
    )
    predictions = np.asarray(model.predict(prepared[features]))
    assert predictions.shape == (len(test),) and np.isfinite(predictions).all()
    assert predictions.std() > 0
    mae = np.abs(predictions - frame['target'].iloc[96:].to_numpy()).mean()
    print(f'PASS autoviml={version("autoviml")} {type(model).__name__} '
          f'train={len(train)} predictions={len(predictions)} MAE={mae:.6f}', flush=True)
PY

MPLBACKEND=Agg OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  NUMEXPR_NUM_THREADS=1 LOKY_MAX_CPU_COUNT=2 \
  .venv/bin/python smoke-final.py > smoke-final.log 2>&1 && rg '^PASS' smoke-final.log
```
