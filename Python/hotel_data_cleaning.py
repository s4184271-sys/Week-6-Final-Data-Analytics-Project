from pathlib import Path
import pandas as pd

project = Path(__file__).resolve().parent.parent
input_file = project / "Dataset" / "hotels.csv"
output_file = project / "Dataset" / "hotels_cleaned.csv"

# Read everything as text first, like Power Query does
df = pd.read_csv(input_file, dtype=str, keep_default_na=False)
print("Original rows:", len(df))

df = df.drop_duplicates()
print("After removing duplicates:", len(df))

# Fix values
df["children"] = df["children"].replace("NA", "0")
df["country"] = df["country"].replace("NULL", "Unknown")
df["meal"] = df["meal"].replace("Undefined", "SC")

# Change data types
number_cols = ["is_canceled", "lead_time", "stays_in_weekend_nights",
               "stays_in_week_nights", "adults", "children", "babies",
               "total_of_special_requests"]
df[number_cols] = df[number_cols].astype(int)
df["adr"] = df["adr"].astype(float)

# Remove invalid records
df["Guests"] = df["adults"] + df["children"] + df["babies"]
df = df[(df["Guests"] > 0) & (df["adr"] >= 0) & (df["adr"] < 1000)].copy()

# New columns
df["Nights"] = df["stays_in_weekend_nights"] + df["stays_in_week_nights"]
df["Arrival Date"] = pd.to_datetime(
    df["arrival_date_year"] + "-" + df["arrival_date_month"] + "-"
    + df["arrival_date_day_of_month"], format="%Y-%B-%d")

# Keep and rename columns
names = {"hotel": "Hotel", "is_canceled": "Cancelled", "lead_time": "Lead Time",
         "meal": "Meal Code", "country": "Country",
         "market_segment": "Market Segment", "adr": "ADR",
         "total_of_special_requests": "Special Requests"}
df = df.rename(columns=names)
df = df[["Hotel", "Cancelled", "Lead Time", "Arrival Date", "Nights", "Guests",
         "Meal Code", "Country", "Market Segment", "ADR", "Special Requests"]]

df.to_csv(output_file, index=False)

print("Final rows:", len(df))
print("Cancellation rate:", round(df["Cancelled"].mean() * 100, 2), "%")
print("Average ADR:", round(df["ADR"].mean(), 2))
print("Saved:", output_file.name)