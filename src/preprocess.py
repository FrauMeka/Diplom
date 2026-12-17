
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

INPUT_PATH = ROOT / "data" / "raw" / "httpparams.csv"
OUTPUT_PATH = ROOT / "data" / "processed" / "dataset.csv"

# Load original data
df = pd.read_csv(INPUT_PATH)
print("Original samples:", len(df))

# Keep only required classes
df = df[df["attack_type"].isin(["norm", "sqli", "xss"])].copy()

df = df[["payload", "attack_type"]]

df = df.rename(columns={
    "payload": "text",
    "attack_type": "label"
})

# Remove missing and empty values
df = df.dropna(subset=["text", "label"])
df["text"] = df["text"].astype(str)
df = df[df["text"].str.strip() != ""]

# Remove conflicting labels
label_counts = df.groupby("text")["label"].nunique()
conflicts = label_counts[label_counts > 1].index

print("Conflicting payloads:", len(conflicts))

df = df[~df["text"].isin(conflicts)]

# Remove duplicate texts
before = len(df)
df = df.drop_duplicates(subset=["text"])

print("Duplicates removed:", before - len(df))

# Rename classes
df["label"] = df["label"].map({
    "norm": "Benign",
    "sqli": "SQLi",
    "xss": "XSS"
})

# Shuffle and save
df = df.sample(frac=1, random_state=42)
df = df.reset_index(drop=True)

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT_PATH, index=False)

print("\nTotal samples:", len(df))
print(df["label"].value_counts())
print("\nDataset saved successfully.")
