
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_PATH = BASE_DIR / "data" / "raw" / "httpparams.csv"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "dataset.csv"

# 1. Load original dataset
df = pd.read_csv(INPUT_PATH)

print("Original dataset:", len(df))

# 2. Select relevant attack types
target_classes = ["norm", "sqli", "xss"]

df = df[df["attack_type"].isin(target_classes)].copy()

print("After filtering:", len(df))

# 3. Select required columns
df = df[["payload", "attack_type"]]

# 4. Rename columns
df = df.rename(columns={
    "payload": "text",
    "attack_type": "label"
})

# 5. Remove missing and empty values
df = df.dropna(subset=["text", "label"])
df["text"] = df["text"].astype(str)
df = df[df["text"].str.strip() != ""]

# 6. Remove conflicting labels
label_counts = df.groupby("text")["label"].nunique()
conflicts = label_counts[label_counts > 1].index

print("Conflicting payloads:", len(conflicts))

df = df[~df["text"].isin(conflicts)]

# 7. Remove duplicate payloads
before = len(df)

df = df.drop_duplicates(subset=["text"])

print("Duplicates removed:", before - len(df))

# 8. Rename class labels
label_mapping = {
    "norm": "Benign",
    "sqli": "SQLi",
    "xss": "XSS"
}

df["label"] = df["label"].map(label_mapping)

# 9. Shuffle dataset
df = df.sample(frac=1, random_state=42)
df = df.reset_index(drop=True)

# 10. Save processed dataset
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(OUTPUT_PATH, index=False)

print("\n=== PROCESSED DATASET ===")
print("Total samples:", len(df))

print("\n=== CLASS DISTRIBUTION ===")
print(df["label"].value_counts())

print("\n=== CLASS PERCENTAGES ===")
print(df["label"].value_counts(normalize=True) * 100)

print("\nDataset saved successfully:")
print(OUTPUT_PATH)
