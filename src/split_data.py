
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = BASE_DIR / "data" / "processed"
DATA_PATH = DATA_DIR / "dataset.csv"

RANDOM_STATE = 42

# 1. Load cleaned dataset
df = pd.read_csv(DATA_PATH)

# 2. Split into training and temporary sets
train_df, temp_df = train_test_split(
    df,
    test_size=0.30,
    random_state=RANDOM_STATE,
    stratify=df["label"]
)

# 3. Split temporary set into validation and test
val_df, test_df = train_test_split(
    temp_df,
    test_size=0.50,
    random_state=RANDOM_STATE,
    stratify=temp_df["label"]
)

# 4. Check for data leakage
train_texts = set(train_df["text"])
val_texts = set(val_df["text"])
test_texts = set(test_df["text"])

assert not train_texts.intersection(val_texts)
assert not train_texts.intersection(test_texts)
assert not val_texts.intersection(test_texts)

assert len(train_df) + len(val_df) + len(test_df) == len(df)

print("Data leakage check: PASSED")

# 5. Save datasets
datasets = {
    "train": train_df,
    "validation": val_df,
    "test": test_df
}

for name, dataset in datasets.items():
    output_path = DATA_DIR / f"{name}.csv"

    dataset.to_csv(output_path, index=False)

    print(f"\n=== {name.upper()} DATASET ===")
    print("Total samples:", len(dataset))
    print(dataset["label"].value_counts())
    print("Saved:", output_path.name)

print("\nDataset splitting completed successfully.")
