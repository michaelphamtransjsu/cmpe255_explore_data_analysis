# CMPE 255 exploratory data analysis

## Submitted notebooks

| Part | Executed notebook | Question |
| --- | --- | --- |
| 1 · Tabular | [NYC taxi trips](part1_taxi_eda_automl.ipynb) | How long will a ride take using information available at pickup? |
| 1 · Time series | [Retail sales forecasting](part1_retail_forecasting.ipynb) | How much sales revenue will the file record tomorrow? |
| 2 · Agentic EDA | [Databricks Genie Code export](part2_evidence/agent_notebook.ipynb) | What stands out in these retail transactions, and what should an analyst check before interpreting their sales patterns? |

All three notebooks have saved outputs. The Part 1 notebooks were executed in WSL. The Part 2 export contains the cells executed by Genie Code in Databricks. You can inspect them before downloading data or logging into Databricks. [Assignment](ASSIGNMENT.md) · [Approved plan](PLAN.md) · [Requirement checklist](SUBMISSION_CHECKLIST.md)

## Results

All MAEs are measured on the final holdout. The selected model in each row was chosen on an earlier validation period.

| Dataset | Holdout | Baseline MAE | LinearSVR MAE | Random Forest MAE | Validation choice |
| --- | --- | ---: | ---: | ---: | --- |
| Taxi | 234,314 June 2016 rides | 10.081 min | 9.636 min | 9.405 min | Random Forest |
| Retail | 47 daily forecasts, 2023-11-16 to 2024-01-01 | 1,129.6 units | 800.6 units | 789.1 units | LinearSVR |

In Part 2, pandas agreed with 17 of 19 Genie Code checks. The full file records 456,000 sales units, including 1,530 from January 1, 2024. The 2023-only total is 454,470. The 21 unlisted dates have no transaction rows, so the file gives no observed sales total for those dates. [Claim comparison](part2_evidence/claim_comparison.csv)

## Get the data

Run from the repository root, the folder containing this README. Both raw folders are ignored by Git.

1. **NYC taxi.** Sign in to Kaggle with your own account and accept the competition rules for access. Download `train.zip` from the competition Data tab. If you used **Download All**, find `train.zip` inside that bundle. Extract the labeled `train.csv` and place it at `data/raw/tabular/NYC.csv`. The CSV is 200,589,097 bytes (191.3 MiB), above GitHub's 100 MiB regular-file limit. Kaggle's competition rules limit access and restrict redistribution. Keep the raw CSV and archive local and obtain them directly from Kaggle. [Competition data](https://www.kaggle.com/competitions/nyc-taxi-trip-duration/data) · [Kaggle rules, section 7](https://www.kaggle.com/competitions/nyc-taxi-trip-duration/rules) · [GitHub file limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)
2. **Retail.** Download Mohammad Talib's Retail Sales Dataset archive and extract `retail_sales_dataset.csv` to `data/raw/timeseries/retail_sales_dataset.csv`. The 51,673-byte CSV contains synthetic transactions. Kaggle lists it as CC0. [Dataset card](https://www.kaggle.com/datasets/mohammadtalib786/retail-sales-dataset) · [Download archive](https://www.kaggle.com/api/v1/datasets/download/mohammadtalib786/retail-sales-dataset) · [Publisher metadata](https://api.kaggle.com/v1/datasets/view/mohammadtalib786/retail-sales-dataset)

Create the two folders if needed and use the checksums to confirm the files match the copies used in the runs.

```bash
mkdir -p data/raw/tabular data/raw/timeseries

sha256sum -c <<'SHA256'
fc8c777a4ab99a362d8b6b6f2038ff8a2c4625b9593248a47352d0d26fa99927  data/raw/tabular/NYC.csv
924860cb2e8571373d1a29d658c6da212e8d158663f722416d5008f525c39b00  data/raw/timeseries/retail_sales_dataset.csv
SHA256
```

For an alternate data location, export `CMPE255_DATA_ROOT` as the absolute path to the directory containing `tabular/` and `timeseries/` before starting Jupyter or the pandas verifier. The default paths above apply to the checksum command.

## Rerun in WSL

From the repository root, use Python 3.12 with `venv`. This setup was tested on Ubuntu 24.04 WSL2 with Python 3.12.3. The [pinned requirements](requirements-part1.txt) include Auto_ViML 0.2.2, scikit-learn 1.5.2 and IPython 7.34.0.

```bash
cmpe255_part1_venv="$HOME/.venvs/cmpe255-part1"
/usr/bin/python3.12 -m venv "$cmpe255_part1_venv"
"$cmpe255_part1_venv/bin/python" -m pip --disable-pip-version-check install -r requirements-part1.txt
"$cmpe255_part1_venv/bin/python" -m pip check
"$cmpe255_part1_venv/bin/python" -m ipykernel install --sys-prefix \
  --name cmpe255-part1 --display-name 'CMPE 255 Part 1 (Python 3.12)'
```

Run either command from the same directory and shell. Each starts a fresh kernel and saves the figures, tables, and notes in the notebook. Allow a few minutes per notebook for the forest search. Taxi fitting uses a seeded 10,000-ride sample. Retail keeps the full eligible daily training block.

```bash
"$cmpe255_part1_venv/bin/jupyter-nbconvert" --to notebook --execute --inplace \
  --ExecutePreprocessor.kernel_name=cmpe255-part1 --ExecutePreprocessor.timeout=900 \
  part1_taxi_eda_automl.ipynb

"$cmpe255_part1_venv/bin/jupyter-nbconvert" --to notebook --execute --inplace \
  --ExecutePreprocessor.kernel_name=cmpe255-part1 --ExecutePreprocessor.timeout=900 \
  part1_retail_forecasting.ipynb
```

## Open in Colab with the WSL runtime

Start the local Jupyter server from the assignment directory after the WSL setup. Open the notebook in Colab, select **Connect to local runtime**, and paste the local URL printed by Jupyter. With the runtime connected, use **Runtime → Run all**. [Colab local runtime instructions](https://research.google.com/colaboratory/local-runtimes.html)

```bash
"$cmpe255_part1_venv/bin/jupyter-notebook" --no-browser \
  --ServerApp.ip=127.0.0.1 --ServerApp.port=8888 --ServerApp.port_retries=0 \
  --ServerApp.allow_origin=https://colab.research.google.com \
  --ServerApp.allow_credentials=True
```

## Part 2 · Agent-led retail EDA

[Run record and discrepancies](part2_evidence/agent_run.md) · [Actual monthly chart](part2_evidence/genie_monthly_chart.png) · [Reusable starter](part2_databricks_agent_eda.ipynb)

Genie Code ran the analysis on December 1, 2026 against `workspace.default.retail_sales_dataset`. The export preserves the three generated analysis cells and their outputs. The run record explains the original date-table display issue and the correction in the starter. [Course slide naming the tool](https://docs.google.com/presentation/d/12V4wXjPd0ymc4tcFSsQdpeQFYdtKwzQglG81nXYEO0k/edit#slide=id.h6feac13f30564201_0_522) · [Live prompt](part2_evidence/question.txt) · [Original answer and tool excerpts](part2_evidence/genie_response.md)

### Replay the analysis in Colab or Jupyter

The executed replay runs the recorded Python calls against the original retail CSV and shows the profile, category totals, monthly chart, and pandas checks. Use the Databricks steps below for a live Genie Code session. [Executed replay notebook](part2_colab_replay.ipynb)

In Colab, choose **File → Upload notebook** and then **Runtime → Run all**. The notebook can download the public Kaggle archive. If that fails, upload `retail_sales_dataset.csv` to the runtime and rerun. [Colab notebook import instructions](https://research.google.com/colaboratory/faq.html)

To rerun in WSL, use Python 3.12 from the repository root.

```bash
cmpe255_part2_venv="$HOME/.venvs/cmpe255-part2"
python3.12 -m venv "$cmpe255_part2_venv"
"$cmpe255_part2_venv/bin/python" -m pip install \
  'pandas==2.2.3' 'matplotlib==3.9.4' 'ipykernel==7.4.0' 'nbconvert==7.17.2'
"$cmpe255_part2_venv/bin/jupyter-nbconvert" --to notebook --execute --inplace part2_colab_replay.ipynb
```

### Run and capture the live demo

1. Sign in to Databricks and use the uploaded retail table. To load it in a new workspace, open **New → Add or upload data → Create or modify a table**. Upload `data/raw/timeseries/retail_sales_dataset.csv` with the first row as the header and record the full Unity Catalog table name. [Upload a CSV as a table](https://docs.databricks.com/aws/en/ingestion/create-or-modify-table)
2. In **Workspace**, import the starter and attach Python compute. Run the first setup cell, enter the full table name in the `retail_table` widget, then run the load and operation-definition cells. Genie Code can use these operations or add its own. [Import notebooks](https://docs.databricks.com/aws/en/notebooks/notebook-export-import)
3. Open a new **Genie Code** chat in the notebook. Select **Agent** if your interface shows a mode selector. Use **@** to attach the table, then paste the question from section 3 of the notebook. When prompted, allow the notebook actions you want recorded and keep the chat open until it answers. [Genie Code for data science](https://docs.databricks.com/aws/en/notebooks/ds-agent)
4. Review the executed cells and native chat actions. Run the starter's last cell to display its operation ledger. Capture the prompt, actions, outputs and exact answer. Use **File → Export → IPython Notebook** with **Include outputs** and save your replay as a separate file. [Export notebooks with outputs](https://docs.databricks.com/aws/en/notebooks/notebook-export-import#export-notebooks)

The notebook uses your signed-in workspace session. For optional CLI or API access from WSL, set `DATABRICKS_HOST` and `DATABRICKS_TOKEN` in your shell environment, or set `DATABRICKS_CONFIG_PROFILE` to an existing authenticated profile. Run the live question from the Genie Code pane. [Databricks authentication environment variables](https://docs.databricks.com/aws/en/dev-tools/auth/env-vars)

### Check the agent's numbers in WSL

Use the WSL Python environment above. Run this from the assignment directory to regenerate the independent reference, chart, and comparison of the saved answer.

```bash
"$cmpe255_part1_venv/bin/python" verify_part2.py --claims part2_evidence/claims.json
```

The saved `claims.json` contains claims from the live answer. For a fresh run, save at least two distinct claims as a JSON array at `replay/claims.json`. Each object needs `metric` (a key from `pandas_reference.csv`), `value` (the reported number in JSON), and `quote` (the exact sentence from the answer). Use matching scopes. For example, `missing_dates` counts unlisted days between the first and last observed dates, while `observed_zero_sales_dates` counts days with recorded transactions and an explicitly observed total of zero. [Saved claims](part2_evidence/claims.json) · [Reference metrics](part2_evidence/pandas_reference.csv)

```bash
"$cmpe255_part1_venv/bin/python" verify_part2.py --claims replay/claims.json --output-dir replay
```

The command saves `claim_comparison.csv` with the original quote, the reported value, the pandas value, their difference, and the pandas counting rule. If a value differs, keep the original answer and add an explanation to `agent_run.md` based on the agent's actual code or output.

## YouTube walkthroughs

| Required video | YouTube URL placeholder |
| --- | --- |
| Part 1 · Taxi and retail EDA, preparation, and AutoML | `PASTE_PART_1_YOUTUBE_URL_HERE` |
| Part 2 · Databricks Genie Code EDA and independent verification | `PASTE_PART_2_YOUTUBE_URL_HERE` |

Replace both placeholders with the published YouTube links. [Recording outlines for both videos](VIDEO_OUTLINES.md)
