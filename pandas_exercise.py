import pandas as pd

print("=== 1. DataFrame Info ===")
df = pd.read_csv("sqs_logs.csv", header=0, dtype=str)
print(f"Shape: {df.shape}")
print("\nData types:")
print(df.dtypes)
print("\nFirst 3 rows:")
print(df.head(3))
print("\nMissing values:")
print(df.isnull().sum())

print("\n=== 2. Handle Missing Data ===")
df["queue_delay_ms"] = pd.to_numeric(df["queue_delay_ms"], errors="coerce")
median_delay = df["queue_delay_ms"].median()
print(f"Median queue_delay_ms: {median_delay}")
df["queue_delay_ms"] = df["queue_delay_ms"].fillna(median_delay)
print("Missing values after fill:")
print(df.isnull().sum())

df["message_size_bytes"] = pd.to_numeric(df["message_size_bytes"], errors="coerce")

print("\n=== 3. Create New Columns (Operations) ===")
df["message_size_kb"] = df["message_size_bytes"] / 1024
print("Unique event_types:", df["event_type"].unique())
print("Unique regions:", df["region"].unique())
print("Value counts by event_type:")
print(df["event_type"].value_counts())

print("\n=== 4. Delay Category with pd.cut ===")
bins = [-1, 99, 500, float("inf")]
labels = ["low", "medium", "high"]
df["delay_category"] = pd.cut(df["queue_delay_ms"], bins=bins, labels=labels)
print("Delay category distribution:")
print(df["delay_category"].value_counts().sort_index())

print("\n=== 5. Conditional Selection ===")
large_messages = df[df["message_size_bytes"] > 1500]
print(f"Large messages (>1500 bytes): {len(large_messages)}")
print(large_messages[["user_id", "event_type", "message_size_bytes"]].head())

print("\n=== 6. GroupBy with Multiple Aggregations ===")
summary = (
    df.groupby(["event_type", "region"])
    .agg(
        event_count=("user_id", "count"),
        mean_msg_size=("message_size_bytes", "mean"),
        std_msg_size=("message_size_bytes", "std"),
        mean_delay=("queue_delay_ms", "mean"),
        std_delay=("queue_delay_ms", "std"),
    )
    .round(1)
    .reset_index()
    .sort_values("mean_delay", ascending=False)
)
print("Grouped summary:")
print(summary)

print("\n=== 7. Summary Statistics ===")
print("\nDataFrame describe:")
print(df.describe())

print("\n=== 8. Sort Values ===")
sorted_by_delay = df.sort_values("queue_delay_ms", ascending=False)
print("Top 5 highest delays:")
print(sorted_by_delay[["user_id", "queue_delay_ms", "delay_category"]].head())

print("\n=== 9. Drop Duplicates Example ===")
df_with_dupes = pd.concat([df.iloc[:3], df.iloc[0:3]])
print(f"Before drop_duplicates: {len(df_with_dupes)}")
df_unique = df_with_dupes.drop_duplicates()
print(f"After drop_duplicates: {len(df_unique)}")

print("\n=== 10. High-Delay EU Purchase Filter ===")
high_delay_purchases = df[
    (df["queue_delay_ms"] > 1000) &
    (df["event_type"] == "purchase") &
    (df["region"] == "EU")
]
print(f"High-delay EU purchases: {len(high_delay_purchases)}")
print(high_delay_purchases)

print("\n=== 11. Save Outputs ===")
summary.to_csv("sqs_summary.csv", index=False)
high_delay_purchases.to_csv("sqs_high_delay_eu_purchases.csv", index=False)
df.to_csv("sqs_logs_processed.csv", index=False)
print("Files saved: sqs_summary.csv, sqs_high_delay_eu_purchases.csv, sqs_logs_processed.csv")
