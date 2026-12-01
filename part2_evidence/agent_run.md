# Live Genie Code retail EDA

The December 1, 2026 run used Databricks Free Edition and the uploaded Unity Catalog table `workspace.default.retail_sales_dataset`. The workspace notebook `CMPE 255 Part 2 - Retail EDA` used the prepared loader and helpers in one setup cell. Genie Code chose and executed the analysis cells. [Exact question](question.txt) · [Original Genie Code response and native tool excerpts](genie_response.md) · [Databricks export with outputs](agent_notebook.ipynb)

## Observed actions

| Action | Observed result |
| --- | --- |
| Read Asset By Id | Read the prepared notebook and used its available helpers. |
| Execute Code | Profiled the transactions and checked column nulls and date coverage. [Native action cards](genie_tool_actions.png) |
| Execute Code | The first consistency check failed when it compared a Python `datetime.date` with a string. The retry succeeded. The saved consistency cell uses `pd.to_datetime` for the comparison. [Error and retry](genie_date_retry.png) |
| Edit Asset and Data Science Run Asset | Added three analysis cells. The first run request failed schema validation. Genie Code retried, and the workspace export contains all three results. [Native tool excerpts](genie_response.md) |

The [helper trace](genie_tool_trace.jsonl) contains the actual printed calls in the saved notebook. Its numbering starts at step 3 because the first two calls ran during the exploration phase.

| Notebook cell | Saved outputs |
| --- | --- |
| 2 · Data health checks | Transaction profile, field types, column null counts, date coverage, and the 21 unlisted dates. |
| 3 · Consistency and category checks | Arithmetic and customer-ID checks, plus transaction counts and sales by product category. |
| 4 · Monthly sales trend chart | Recorded sales across 13 observed calendar months. January 2024 contains one day of data. [Original chart from the Databricks export](genie_monthly_chart.png) |

## Independent pandas comparison

The verifier reads the original CSV. Seventeen of 19 checks agreed, including 1,000 transactions, 345 observed dates, 21 unlisted dates, and 456,000 in full-file sales. [All quoted claims and comparisons](claim_comparison.csv) · [Pandas reference](pandas_reference.csv)

| Original claim | Pandas result | Explanation |
| --- | ---: | --- |
| “totaling $456,000 across 2023” | 454,470 in 2023 | The category sums cover the entire file. Two transactions on January 1, 2024 add 1,530, bringing the full-file total to 456,000. |
| “21 days have zero sales” | 21 unlisted dates and 0 observed zero-sales dates | The 21 dates have no rows. The CSV cannot establish that sales were zero on those dates. The comparison tests the literal zero-sales statement separately from the correct unlisted-date count. |

A follow-up opened from the notebook's **Review** shortcut added two inline comments without editing the code. The export confirms the date-coverage display issue it identified. Mixing timestamps and counts in one value column rendered the four count rows as `1970-01-01`. The original export preserves that output. The reusable starter now gives the dates and counts separate columns. The other comment noted that date grouping drops any unparseable dates. All dates in this CSV parsed successfully.
