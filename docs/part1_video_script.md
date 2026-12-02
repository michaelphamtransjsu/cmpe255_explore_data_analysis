# Video 1 · Taxi trip duration and retail sales forecasting

**Estimated runtime** 9 minutes 35 seconds. Prepare the Python environment and downloads ahead of time. Cut the wait while each notebook fits, then continue with the saved outputs.

**Evidence note** The taxi notebook saves daily summaries of ride-level predictions, including June 1. An individual ride’s inputs and prediction are unavailable in the submission. The retail example uses the saved daily inputs and total for November 16.

## 0:00–0:55 · Open and run both notebooks (55 seconds)

**Show on screen**

Start on the GitHub README. Click **NYC taxi trips** and **Retail sales forecasting** in separate tabs. Return to **Get the data** and **Rerun in WSL**. In a WSL terminal at the repository root, show both documented `jupyter-nbconvert` commands being run in the prepared Python environment. Cut the fit waits and show each notebook’s first output with its data path. [README](../README.md)

**Say**

> Hi, Professor. I’ll start from my GitHub README. The first two links open the taxi and retail notebooks, with the plots and results already on the page. To rerun them, I download the Kaggle files to the paths shown here. The taxi training file goes in the tabular folder as NYC dot C S V, and the retail file goes in the time series folder. I follow the Python setup in the WSL section, then run these two commands from the folder with the README. This one runs taxi, and this one runs retail. Each starts a fresh kernel and saves its results back into the notebook.

**Point to**

**Rerun in WSL** in the README, then the `data_path` definition and printed path in cell [1] of each notebook. [Taxi notebook](../part1_taxi_eda_automl.ipynb) · [Retail notebook](../part1_retail_forecasting.ipynb)

## 0:55–1:47 · Explore the raw taxi trips (52 seconds)

**Show on screen**

Show the taxi question, the raw schema and the **Raw pickup density around New York City** map. Pause on the note beneath the map about coordinates beyond the zoom window. Keep the raw duration and passenger plots handy for the next segment.

**Say**

> For the taxi example, I’ll follow the rides picked up on June first, 2016. Each row in the raw file is one finished ride. My question is how long that ride will take when the meter starts, so the model makes one estimate per ride. The file has almost one and a half million rides. The raw profile shows zero blanks, and the passenger count plot still shows some rides coded as zero passengers. On the map you can see pickups cluster tightly around New York City. The note under it shows that the raw file also contains coordinates far outside this zoom. That’s what made me check distance from the center across the full file.

**Point to**

Taxi **1. Inspect the raw rides**, cell [2] at `pd.read_csv(data_path)`, the passenger count plot in cell [3], and cell [5] at `ax.hexbin(..., mincnt=5)`.

## 1:47–2:44 · Clean the taxi data (57 seconds)

**Show on screen**

Show the taxi removal audit and retained flags. Highlight the `100` in the pickup-distance rule and the training fill table. Use the duration plot and the audit to show what happened to the longest rides.

**Say**

> I set the service area to within a hundred kilometers of the center of New York City. The pickup check removed 35 records, and the duplicate check removed seven rides with identical details under different IDs. I also used the pickup and drop-off times to check each recorded duration. All four rides longer than a day passed the label and pickup checks, so I kept them. Those 60 zero-passenger entries get a different treatment. This line marks them as unknown. Then the model input code fills them with the training median of one passenger. I reuse that same fill value when the model sees a new ride.

**Point to**

Taxi **2. Audit and clean**, cell [6] at `geographic_flag("pickup")`, `invalid_label`, and the passenger-count `.where(...)` check. In **5. Process and select pickup features**, show `passenger_fill` and `.fillna(passenger_fill)` in cell [10].

## 2:44–3:30 · Split the taxi trips in date order (46 seconds)

**Show on screen**

Show the three periods and the **unfinished at selection cutoff** column. Then highlight the sampling line and the row showing 121 training days.

**Say**

> I fit on January through April, pick a model in May, and save June for testing. There’s one detail in this split. A ride can start just before May begins and still be going after midnight. Its actual duration is available once it ends. So the training code also checks that the ride finished before May. I used the same idea at the end of validation. To keep fitting practical, I took a fixed sample of ten thousand training rides across all 121 training dates. I scored the final models on all 234,314 eligible June rides.

**Point to**

Taxi **3. Establish the chronological splits**, cell [7] at `dropoff_datetime` in the two cutoff filters and `StratifiedShuffleSplit(..., train_size=10_000, ...)`.

## 3:30–4:21 · Explain the taxi clusters and inputs (51 seconds)

**Show on screen**

Show the taxi cluster map and the silhouette table, then scroll to the feature ranking and highlight its eight `True` rows.

**Say**

> I ran K-means on the pickup locations in that training sample. I tried two through six groups. Two got the highest silhouette score, which rewards groups that are tight and well separated. Most pickups sit in the group near the city center. The smaller group has 238 rides and sits farther southeast. I used the coordinates themselves for prediction. In the next table, I rank features using training data. The eight selected inputs are latitude, longitude, two numbers for the hour, two for the weekday, the vendor, and the passenger count. With those time pairs, hours wrap at midnight and weekdays wrap at the end of the week.

**Point to**

Taxi **4. Cluster pickup catchments**, cell [8] at `KMeans(...)` and `silhouette_score(...)`. Then show **5. Process and select pickup features**, cell [10] at `rank_features(...)` and the `selected` column.

## 4:21–5:23 · Compare taxi models and find June 1 (62 seconds)

**Show on screen**

Show the two fitted estimators and May scores. On the June results, point to all three MAEs and then the `2016-06-01` row of the daily prediction table. End on the signed-error chart and the bar for 30 to under 60 minutes.

**Say**

> Auto ViML fitted a Linear S V R and a random forest. I chose the forest using the May scores. The baseline always predicts the training median. On the same June rides, the average miss was 10.081 minutes for the baseline, 9.636 for the linear model, and 9.405 for the forest. Now back to June first. Across 7,943 rides, the actual median was 12.68 minutes, and the median of the forest’s predictions was 10.47. The error chart shows how the forest did across different trip lengths. For rides lasting 30 to under 60 minutes, its median prediction error was about 23 minutes too short. Two trips can start on the same block and go very different distances.

**Point to**

Taxi **6. Fit and choose a duration model on May**, cells [11–12] at `Boosting_Flag=CONFIGURATIONS[name]` and `validation_scores`. Then **7. Score the frozen models on June**, cell [13] at `daily_medians`, and cell [14] at the actual-duration error groups.

## 5:23–6:17 · Turn the raw retail receipts into days (54 seconds)

**Show on screen**

Switch to the retail notebook. Show **Raw records cover most days, with gaps across the year**, then the receipt audit and the daily calendar counts. Highlight the May 23 row of the unusual-days table.

**Say**

> For retail, I’ll follow the forecast for November sixteenth, 2023. A raw row is one receipt. I add up Total Amount for each date to get the daily number I want to predict. The orange marks show days with no receipts in the file. There are 21 of those, which is why I build a full calendar before looking back a day or a week. In my main run those dates contribute zero recorded sales. Actual sales on those dates are unknown. This chart also has a spike on May twenty-third. The audit shows 8,455 across nine receipts that day. I kept it in my main analysis.

**Point to**

Retail **1. Explore the raw transaction file**, cell [3] at `.groupby("observed_date")` and the gap markers. In **2. Clean the receipts and construct a daily calendar**, point to `receipts.reindex(calendar)` and `daily["sales"].fillna(0)` in cell [6]. Show the flagged-date table in **3. Set the forecast dates and audit anomalies**, cell [7].

## 6:17–7:13 · Explain what the November 16 forecast knew (56 seconds)

**Show on screen**

Highlight the `2023-11-16` row in the forecast-origin table. Scroll up to `build_features()` and show the shift, the rolling average, and the median fill used for unknown gaps.

**Say**

> I’m making the November sixteenth forecast at the close of November fifteenth. By that close, I knew the fifteenth’s sales were 1,630. The same weekday a week earlier was 3,100, which I’ll use for the baseline. In the code, I shift sales by one row before computing the rolling average. That way the latest value in the window is November fifteenth. I checked this by blanking the target date and everything after it in a copy. The inputs stayed the same. I also tried treating the unlisted days as unknown. If that leaves a missing lagged value, I fill it with a median from earlier training history.

**Point to**

Retail **4. Create one-day-ahead features**, cell [8] at `prior_sales = sales.shift(1)`, `prior_sales.rolling(14, ...)`, `training_median`, and the `assert_series_equal` check.

## 7:13–8:02 · Explain the retail clusters and inputs (49 seconds)

**Show on screen**

Show both groups on the retail cluster plot, then the median previous-day totals of 500 and 1,975. Scroll to the feature ranking and highlight the six selected rows.

**Say**

> Here I cluster the recent sales history that was available for each training date. I give K-means the previous day’s sales, the past week’s average, and how much sales varied over that week. Two groups fit best by the same score I used for taxi. The median previous-day sales are 500 in the quieter group and 1,975 in the busier one. The feature ranking also uses training data. I kept six inputs for the forecasts. They’re weekday encoded in two numbers, yesterday’s sales and receipt count, sales fourteen days back, and the average of the previous fourteen days.

**Point to**

Retail **5. Cluster the sales history available at each training origin**, cell [9] at `cluster_columns` and `cluster_profile`. Then **6. Select predictors and use chronological validation for model choice**, cell [11] at `rank_features(..., n_keep=6, ...)` and the selected rows.

## 8:02–9:04 · Compare forecasts on November 16 and the full test period (62 seconds)

**Show on screen**

Show the retail split and validation tables. Scroll to the final score table and the first forecast row. Highlight 971.1 in the LinearSVR column and 1,500 in the actual column.

**Say**

> I train through September, choose a model on October first through November fifteenth, and test from November sixteenth through January first. Auto ViML uses random splits while it tunes, so I make the final model choice on my separate validation block in date order. Linear S V R has the lowest error there. On the 47 test days, the same-weekday baseline has an average miss of 1,129.6 units. The linear model gets 800.6, and the forest gets 789.1. I’d already picked the linear model before seeing those test scores. Its November sixteenth forecast was 971.1. The baseline gave 3,100, and the receipts for that day added up to 1,500. The linear forecast came in low and still landed closer than the baseline.

**Point to**

Retail **3. Set the forecast dates and audit anomalies**, cell [7] at the date boundaries. In **6. Select predictors and use chronological validation for model choice**, show cell [13] at `forecast_candidates()` and `chosen = validation_scores.index[0]`. Then show the final scores and example forecasts in **8. Evaluate on the final dates**, cell [15].

## 9:04–9:35 · Check how the cleaning choices affect the result (31 seconds)

**Show on screen**

Show the two sensitivity tables. Point to the 47-date comparison for unusual training days and the 46-date comparison for the unknown-gap rule.

**Say**

> Leaving out nine flagged training days barely moved the test error. It went from 800.6 to 800.4. Then I compared both gap rules on the same 46 dates with recorded totals. The average miss was 791.6 with zero filling and 769.9 when I treated gaps as unknown.

**Point to**

Retail **7. Fit the two sensitivity runs**, cell [14] at `trimmed_dates` and `unknown_train_y`. Then **8. Evaluate on the final dates**, cell [16] at the two comparison tables.
