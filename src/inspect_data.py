
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "raw" / "httpparams.csv"

df = pd.read_csv(DATA_PATH)

print("=== DATASET OVERVIEW ===")
print("Total rows:", len(df))
print("Total columns:", len(df.columns))

print("\n=== COLUMN NAMES ===")
print(df.columns.tolist())

print("\n=== DATA TYPES ===")
print(df.dtypes)

print("\n=== MISSING VALUES ===")
print(df.isnull().sum())

print("\n=== DUPLICATES ===")
print("Duplicate rows:", df.duplicated().sum())

print("\n=== LABEL DISTRIBUTION ===")

for column in df.columns:
    if df[column].nunique() <= 15:
        print(f"\nColumn: {column}")
        print(df[column].value_counts())
