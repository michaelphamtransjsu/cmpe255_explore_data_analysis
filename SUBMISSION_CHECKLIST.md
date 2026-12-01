# Submission checklist

Part 1 numbers are the saved Jupyter execution numbers. Part 2 cells are numbered in export order. [Assignment](ASSIGNMENT.md) · [Taxi notebook](part1_taxi_eda_automl.ipynb) · [Retail forecasting notebook](part1_retail_forecasting.ipynb) · [Databricks export](part2_evidence/agent_notebook.ipynb)

## Part 1

| Requirement | Notebook evidence | Grader finding |
| --- | --- | --- |
| One mixed-type tabular Kaggle dataset | Taxi opening and §1 [2] | 1,458,644 taxi trips and 11 fields, including timestamps, categories, coordinates and counts. Predict trip duration at pickup. |
| One time series with the same analysis steps | Retail opening, §1 [2–5], and §2 [6] | 1,000 Kaggle receipts across 345 observed dates form a daily series of 366 calendar days from January 1, 2023 to January 1, 2024. Forecast the next day's recorded sales. |
| Original work and clear manual reasoning | Taxi §1 [3–5] and §7 [14]. Retail §4 [8] and §8 [16]. | The written interpretations use the outputs shown. The taxi analysis studies pickup density and errors by actual duration. Retail tests feature availability at forecast origins and compares two gap policies. Both notebooks cite their data source and the Auto_ViML reference. |
| Detailed raw EDA and visualizations before cleaning | Taxi §1 [2–5]. Retail §1 [2–5]. | Both profiled the raw schema, nulls, duplicates, distributions and relationships before the cleaning section. Taxi plots duration and passengers, weekday/weekend patterns and pickup density. Retail plots daily coverage, category sales and weekday and lag patterns. |
| Detailed preprocessing and cleaning | Taxi §2 [6]. Retail §2 [6]. | Taxi reconciles 1,458,644 raw rides to 1,458,602 clean rides with an audit by rule and pickup month. Retail reconciles all 1,000 clean receipts and 456,000 sales units to the daily calendar. |
| Detect and handle anomalies | Taxi §2 [6] and §3 [7]. Retail §3 [7], §7 [14] and §8 [16]. | Taxi removes seven repeated payloads and 35 out-of-scope pickups, keeping four rides above 24 hours that pass the label and pickup tests. Retail retains all valid receipts and tests excluding nine flagged training-day targets. The comparison holds the 47 test days fixed. |
| Imputation | Taxi §5 [10]. Retail §§2 and 4 [6, 8] and §8 [16]. | Taxi fills unknown passenger and vendor values with training statistics and adds indicators. Retail compares a zero recorded-sales definition with an unknown-day policy using past medians for missing lag inputs. |
| Meaningful clustering | Taxi §4 [8]. Retail §5 [9]. | Both pick two clusters by silhouette among candidate counts and interpret group profiles. Taxi clusters pickup offsets (silhouette 0.812). Retail clusters scaled histories available at training origins (0.421). |
| Feature processing, selection and leakage control | Taxi §§3 and 5 [7, 9–10]. Retail §§3–4 and 6 [7–8, 10–12]. | Taxi uses pickup-time variables, excludes completed-trip fields and freezes eight selected predictors. Retail uses calendar, shifted lags and trailing windows, runs a future-value perturbation check and freezes six selected features. The sample, rankings and fitted transforms use training data. |
| Various models fitted with Auto_ViML | Taxi §§6–7 [11–14]. Retail §§6 and 8 [12–13, 15–16]. | Both fit and predict with the returned LinearSVR and RandomForestRegressor. Both show the estimator, preset, feature list and holdout scores. The forest's optional ensemble emits an error in the fit log. The returned forest predictions pass the shape and finite-value checks. |
| Baselines, held-out comparisons and clear results | Taxi §7 [13–14]. Retail §8 [15–16]. | The May-selected taxi forest scores 9.405 minutes MAE against a 10.081-minute median baseline on the same 234,314 June rides. Retail's selected LinearSVR scores 800.6 against a 1,129.6 same-weekday baseline on the same 47 days. Taxi shows daily prediction medians and cohort errors. Retail shows individual date forecasts and their origins. |
| Chronological splits and model choice | Taxi §3 [7] and §6 [12]. Retail §§3–4 [7–8], §6 [13] and §8 [15]. | Taxi trains in January–April 2016, validates in May and tests in June, respecting label completion cutoffs. Retail trains January–September 2023, validates October 1–November 15 and tests November 16–January 1. The notebooks explain Auto_ViML's random internal validation and choose models on separate chronological blocks. |
| Colab or standalone execution and saved artifacts | Both notebook openings and saved outputs. [Setup and run commands](README.md#rerun-in-wsl) · [Colab local runtime instructions](README.md#open-in-colab-with-the-wsl-runtime) | Fresh WSL kernels ran both notebooks from a separate root. The submitted Colab-compatible files retain 14 executed code cells and five figures for taxi, and 16 executed code cells and five figures for retail. |

## Part 2

| Requirement | Notebook or saved evidence | Grader finding |
| --- | --- | --- |
| Use an agentic analysis tool named in the course slides | [Course slide](https://docs.google.com/presentation/d/12V4wXjPd0ymc4tcFSsQdpeQFYdtKwzQglG81nXYEO0k/edit#slide=id.h6feac13f30564201_0_522) · [Live run record](part2_evidence/agent_run.md) | Databricks Genie Code ran on the retail dataset in the Databricks workspace. |
| Give the agent a data source, a question and useful operations | Export Cell 1. [Recorded prompt](part2_evidence/question.txt) · [Starter notebook](part2_databricks_agent_eda.ipynb) | The setup loads the retail table and exposes profiling, missingness, grouping and charting. The prompt asks it to find patterns and identify data-quality caveats. |
| Agent chooses and runs the EDA and returns an answer | Export Cells 2–4. [Tool trace](part2_evidence/genie_tool_trace.jsonl) · [Native action cards](part2_evidence/genie_tool_actions.png) · [Answer and native tool excerpts](part2_evidence/genie_response.md) | The recorded calls profile the data, check missingness and consistency, group sales by category and plot the monthly trend. The executed export has eight displayed tables and a chart. The evidence preserves the date comparison error, retry and a separate date-table formatting issue. |
| Save a chart and check the answer independently | Export Cell 4. [Chart](part2_evidence/genie_monthly_chart.png) · [Pandas verifier](verify_part2.py) · [Claim comparison](part2_evidence/claim_comparison.csv) | Pandas independently checked 19 claims, agreeing with 17. It found 454,470 in calendar-year 2023 sales and 21 unlisted dates with unknown actual sales. Both discrepancies are documented beside the original answer. |

## Submission folder checks

All three notebooks rendered as HTML with visible tables and figures. The README scores match the exported tables, both CSVs match their documented checksums, and the regenerated pandas comparison matches the saved evidence. Relative links and anchors resolve from the submission files. The README and the table above use the course slide link with the Canvas copy text removed.

## Submission steps

| Requirement | Status |
| --- | --- |
| Put the executed artifacts on GitHub and share the repository URL | **Pending publication.** This folder currently has no Git metadata. Place the files below in the submission repository, commit and publish them, then submit the repository URL and confirm the grader can open it. |
| Record two detailed YouTube walkthroughs of code and user journeys and link them in the GitHub README | **Pending recording.** Record Part 1 and Part 2 separately, publish both videos, and replace the two labeled placeholders in the README. Check playback with the access you will give the grader. [Recording outlines](VIDEO_OUTLINES.md) · [README video section](README.md#youtube-walkthroughs) |

### Files to commit

Run these from the root of your submission repository after placing the assignment files there.

```bash
git add -- .gitignore ASSIGNMENT.md PLAN.md README.md SUBMISSION_CHECKLIST.md VIDEO_OUTLINES.md \
  requirements-part1.txt part1_taxi_eda_automl.ipynb part1_retail_forecasting.ipynb \
  part2_databricks_agent_eda.ipynb verify_part2.py part2_evidence/
git diff --cached --name-only
```

Keep both raw CSVs, downloaded ZIPs and the virtual environment local. The taxi CSV is 191.3 MiB and access is subject to Kaggle's competition rules. The retail CSV is 50.5 KiB and CC0. The README gives graders both official download paths and exact checksums. [Data instructions](README.md#get-the-data)
