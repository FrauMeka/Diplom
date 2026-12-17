
from pathlib import Path
import pandas as pd

# Dataset location
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "raw" / "httpparams.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

print("=== DATASET OVERVIEW ===")
print("Total rows:", len(df))
print("Total columns:", len(df.columns))

print("\n=== COLUMN NAMES ===")
print(df.columns.tolist())

# Check data quality
print("\n=== MISSING VALUES ===")
print(df.isnull().sum())

print("\n=== DUPLICATES ===")
print("Duplicate rows:", df.duplicated().sum())

# Count samples in each category
print("\n=== ATTACK DISTRIBUTION ===")
print(df["attack_type"].value_counts())
