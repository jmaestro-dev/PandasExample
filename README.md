## Exercise statement

**Exercise: Analyze and Clean SQS Message Logs with Pandas**

You manage a backend service that uses AWS SQS to process user events such as logins and purchases. Every day, your system exports queue activity logs to a CSV file named `sqs_logs.csv`. The file contains the following columns: `timestamp`, `user_id`, `event_type`, `region`, `message_size_bytes`, and `queue_delay_ms`, with some missing values in `queue_delay_ms`.

Your task is to build a Pandas-based analysis script that explores, cleans, transforms, and summarizes this log data. The goal is to simulate a realistic backend data-processing workflow while practicing the main topics from the course: Series and DataFrames, selection and filtering, missing data, operations, groupby, sorting, duplicates, and data input/output.

### Tasks

1. Read the CSV file using Pandas and inspect the dataset using methods such as `head()`, `dtypes`, shape inspection, and missing-value counts.
2. Convert `queue_delay_ms` to numeric if needed and fill missing values with the median of the column.
3. Create a new column called `message_size_kb` by converting `message_size_bytes` to kilobytes.
4. Inspect categorical data by showing unique values for `event_type` and `region`, and count the frequency of each event type with `value_counts()`.
5. Create a new column called `delay_category` with these rules: `low` for delays under 100 ms, `medium` for delays from 100 to 500 ms, and `high` for delays above 500 ms. Use `pd.cut()` or `apply()`.
6. Use conditional selection to find messages larger than 1500 bytes and display a subset of useful columns.
7. Group the data by `event_type` and `region`, then compute:
   - event count,
   - mean and standard deviation of `message_size_bytes`,
   - mean and standard deviation of `queue_delay_ms`.
8. Reset the grouped index and sort the final summary by average queue delay in descending order.
9. Display summary statistics for the numeric columns using `describe()`.
10. Sort the original DataFrame by `queue_delay_ms` to identify the highest-delay messages.
11. Create a small duplicated DataFrame sample and remove duplicates using `drop_duplicates()` to demonstrate duplicate handling.[6]
12. Filter all events where `queue_delay_ms > 1000`, `event_type == 'purchase'`, and `region == 'EU'`.
13. Save the following outputs as CSV files:
   - the grouped summary,
   - the filtered high-delay EU purchase events,
   - the processed full dataset.