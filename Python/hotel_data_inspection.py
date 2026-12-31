from pathlib import Path
import pandas as pd

# Find the dataset from this script's location
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "Dataset" / "hotels.csv"

df = pd.read_csv(file_path)

print("\n--- ROWS AND COLUMNS ---")
print(df.shape)

print("\n--- COLUMN NAMES AND DATA TYPES ---")
print(df.dtypes.to_string())

print("\n--- MISSING VALUES ---")
missing = df.isnull().sum()
print(missing[missing > 0].to_string())

print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

print("\n--- NUMERIC SUMMARY ---")
print(df.describe().T.to_string())