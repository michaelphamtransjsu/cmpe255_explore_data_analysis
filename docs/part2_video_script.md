# Video 2 · Agent-led retail exploration in Databricks

**Estimated runtime** 9 minutes 18 seconds. Use the original Genie Code turn for the calls, their outputs, and the answer. If you send the prompt during the recording, label that as a replay and cut back to the saved run.

**Evidence note** Cell 3 prints the actual category call and its arguments. The saved action screenshot shows the earlier profiling and missingness calls. Four counts in Cell 2’s date-coverage table display as `1970-01-01` in the original export. Use the printed trace and dated rows when showing that part of the run. [Run record](../part2_evidence/agent_run.md)

## 0:00–0:58 · Load the retail table (58 seconds)

**Show on screen**

Open Databricks and show `workspace.default.retail_sales_dataset` in Catalog. Show the load cell and three-row preview. To demonstrate the load live, enter the full table name in the starter’s `retail_table` widget and run the load and helper cells in a replay notebook. Zoom in on the date, category, quantity, unit price, and total. [Executed export](../part2_evidence/agent_notebook.ipynb) · [Reusable starter](../part2_databricks_agent_eda.ipynb)

**Say**

> Hi, Professor. For Part Two I used Genie Code in Databricks to explore the retail receipts from the first video. I uploaded the C S V as this table in Catalog. Each row is still one transaction. In the notebook, Spark reads the table and this line brings it into pandas so the analysis functions can use it. I tidy the column names and check that the expected fields are there. Here are the first three rows. You can see the transaction date, product category, quantity, price, and total. I set up functions that the agent can use to profile those fields, group the transactions, and draw charts.

**Point to**

Executed Cell 1, **CMPE 255 Part 2: Retail EDA with Databricks Genie Code**, at `retail = spark.table(source).toPandas()`, the `expected` field set, and `display(retail.head(3))`. In the starter, the widget and load are in cells [1–2] under **1. Select the input**.

## 0:58–1:57 · Ask the question (59 seconds)

**Show on screen**

Open the Genie Code pane and show the attached table and original question. For a replay, use **@** to attach the table, then paste and send the recorded question. Switch to the saved response and the original plan and action cards before discussing results. [Exact prompt](../part2_evidence/question.txt) · [Saved action cards](../part2_evidence/genie_tool_actions.png)

**Say**

> I attach the table in the Genie Code chat and ask, “What stands out in these retail transactions, and what should an analyst check before interpreting the sales patterns?” It’s open-ended because there are several ways to look at the receipts. I do ask the agent to run a helper, leave its tables and a chart in the notebook, and support a couple of exact numbers with the output. Genie Code gets to decide which checks will answer the question. In the saved run, you can see it read the notebook, then start with a profile and a check of nulls and date coverage.

**Point to**

Starter **3. Ask Genie Code** for the prompt location. In the executed notebook, point to the `profile()` and `missingness()` calls in Cell 2 as you switch to the saved run.

## 1:57–3:12 · Read the profile and check date coverage (75 seconds)

**Show on screen**

Show steps 3 and 4 in Cell 2’s printed output and the corresponding profile and null tables. Point to the 345 distinct dates in the field profile. Show the dedicated list of unlisted dates. If the mixed date-coverage table is visible, point out the four count rows displayed as `1970-01-01`. [Recorded tool trace](../part2_evidence/genie_tool_trace.jsonl) · [Run record](../part2_evidence/agent_run.md)

**Say**

> I’ll start with what the agent saw about the data itself. The profile says there are a thousand transactions across nine fields, with zero duplicate rows. The missingness table reports zero nulls in each field. I also want to know whether every day is represented. The helper parses the dates, builds a calendar from the first through the last day, and checks which dates are absent. The file has 345 observed days out of 366, so 21 calendar days have no rows. There’s a display issue in this export. The date summary puts counts and timestamps in the same column, and four count rows appear as January first, 1970. I use the printed call and the separate list of missing dates to show the result.

**Point to**

Executed Cell 2, **Data health checks**, and Cell 1 at `profile()` and `missingness()`, especially `pd.date_range(...)` and `calendar.difference(observed)`.

## 3:12–4:10 · Follow the date error and retry (58 seconds)

**Show on screen**

Show the captured date-type error and the successful action below it. Then open the saved consistency table. Point to `rows_where_total_amount_ne_quantity_x_price`, `distinct_customers`, and `transactions_in_2024`. [Error and retry](../part2_evidence/genie_date_retry.png)

**Say**

> As the agent moved on to consistency checks, it hit an error when comparing the dates. The error says it tried to compare a Python date with text. This is the retried version in the notebook. It converts the date column with pandas before doing the comparison. The saved table also shows what came out of the other checks. Each amount agrees with quantity times unit price. There are a thousand distinct customer IDs for a thousand transactions, so the dataset gives me no repeat purchase history. And just two receipts fall in 2024. Keep that last number in mind when we get to the monthly chart.

**Point to**

Executed Cell 3, **Consistency and concentration checks**, at `pd.to_datetime(retail["date"])`, the amount comparison, and `retail["customer_id"].nunique()`.

## 4:10–5:30 · Follow the category call into the answer (80 seconds)

**Show on screen**

Zoom in on Cell 3’s `group_sales(by="product_category")` call and its printed step 6 with `"grain": null`. Show the function definition with the grouping key, count, and sum. Come back to the three-row table, and highlight the category summary in **What stands out**. [Recorded tool trace](../part2_evidence/genie_tool_trace.jsonl) · [Original answer](../part2_evidence/genie_response.md)

**Say**

> Here’s one call the agent made. It passed product category to my group sales helper. The time setting is blank because the groups are categories. In the helper I wrote, this line picks the grouping column, and these two lines count the rows in each group and add up their amounts. The group sales helper prints the arguments it received and displays the result. The output has three rows, one per category. Clothing has the most transactions at 351. Electronics has 342 transactions and the largest recorded sales total, 156,905. The two columns answer slightly different questions. Genie Code cited the totals for all three categories in its answer and described sales as fairly evenly split. These category totals cover the entire file, which matters when we check the wording of that answer.

**Point to**

Executed Cell 3, **Consistency and concentration checks**, at the `group_sales(by="product_category")` call and JSON output. In Cell 1, show how `sales_summary()` uses `key = retail[by]`, `sales.size()`, and `sales.sum(min_count=1)`. In `group_sales()`, point to `record_call("group_sales", ...)` and `display(summary)`.

## 5:30–6:42 · Show the chart and its partial month (72 seconds)

**Show on screen**

Show Cell 4’s call and printed step 7. Briefly point to the date-grouping code in Cell 1 and return to the chart. Keep the axis labels visible and highlight the last dot. On the saved answer, show **January 2024 is a stub**. [Monthly chart](../part2_evidence/genie_monthly_chart.png) · [Original answer](../part2_evidence/genie_response.md)

**Say**

> The agent also made this chart by calling plot sales with date as the grouping, month as the time step, and recorded sales as the measure. The grouping code gives each receipt a month based on its date, adds the amounts for that month, and plots the total. The trace says the chart came from thirteen groups. On the right, you can see January 2024 sits much lower than the months before it. The coverage check shows that the file ends on January first, and the consistency table counts two transactions in 2024. The agent used those checks to explain the chart. That last dot represents one day of receipts, so I’d need a complete January before comparing it with the earlier months.

**Point to**

Executed Cell 4, **Monthly sales trend**, at `plot_sales(by="date", grain="month", measure="recorded_sales")`. In Cell 1, show `dates.dt.to_period(period).dt.start_time` in `sales_summary()` and the `record_call("plot_sales", ...)` line.

## 6:42–7:28 · Inspect the saved answer and evidence (46 seconds)

**Show on screen**

Scroll through **What stands out**, **What an analyst should check before interpreting patterns**, and the final paragraph that names Cells 2, 3, and 4. Open the executed export with the tables and chart visible. [Original answer](../part2_evidence/genie_response.md) · [Executed export](../part2_evidence/agent_notebook.ipynb)

**Say**

> Here’s the full answer the agent gave me. It starts with the data checks and the category comparison. Then it points out what could change the interpretation, like the gaps in coverage and the partial January. At the bottom it tells me which notebook cells contain the evidence. I saved that answer together with the executed notebook, so I can go from a sentence back to the output it used. I want to check two of those sentences against the original C S V.

**Point to**

The last paragraph of `genie_response.md` and the three executed analysis cells it names.

## 7:28–8:33 · Check the 2023 claim independently (65 seconds)

**Show on screen**

Highlight “totaling $456,000 across 2023” in the original answer. Open the pandas verifier and run the README’s saved-claims command in WSL. Show the `sales_year:2023` comparison row, then the 2024 count of two receipts and total of 1,530 in the reference table. Point to the rightmost dot of the saved monthly chart. [README command](../README.md#check-the-agents-numbers-in-wsl) · [Verifier](../verify_part2.py) · [Claim comparison](../part2_evidence/claim_comparison.csv) · [Pandas reference](../part2_evidence/pandas_reference.csv) · [Monthly chart](../part2_evidence/genie_monthly_chart.png)

**Say**

> One sentence in the answer says the categories total 456,000 across 2023. To check it, I run this script on the original C S V in WSL. It parses the dates, takes the year from each date, and sums the receipt amounts by year. Here’s the comparison row. The agent said 456,000, and pandas gets 454,470 for 2023. The claim is 1,530 too high for that year. The reference table shows where the extra amount came from. Two receipts on January first, 2024 add up to 1,530. Those receipts are included in the category table, so 456,000 is right for the full file. The year in the sentence is what made the claim fail the check.

**Point to**

In `verify_part2.py`, show `retail_reference()` where `pd.read_csv(...)`, `pd.to_datetime(...)`, and `raw.groupby(dates.dt.year)` produce the yearly totals. Show `compare_claims()` at `difference = Decimal(value) - expected`.

## 8:33–9:18 · Check the wording about missing days (45 seconds)

**Show on screen**

Put the `missing_dates` and `observed_zero_sales_dates` rows next to each other. Show which comparison agrees, then return to the unlisted dates in Cell 2. [Claim comparison](../part2_evidence/claim_comparison.csv)

**Say**

> The last check is about the line that says 21 days had zero sales. Pandas agrees that 21 dates had no rows in the file. I also checked the days that had receipts. Zero of those days had a recorded total of zero. For the 21 missing dates, I’d report that sales are unknown. Out of the 19 comparisons, 17 agreed. The two that differed came down to the dates covered by a total and whether a missing day had an observed value.

**Point to**

In `retail_reference()`, show `calendar.difference(observed_dates)` and `by_date.eq(0).sum()`. Then point to executed Cell 2’s list of unlisted dates.
