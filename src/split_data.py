
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "processed"

df = pd.read_csv(DATA_DIR / "dataset.csv")

# Split into 70% training and 30% temporary data
train, temp = train_test_split(
    df,
    test_size=0.30,
    random_state=42,
    stratify=df["label"]
)

# Split remaining data into validation and test
validation, test = train_test_split(
    temp,
    test_size=0.50,
    random_state=42,
    stratify=temp["label"]
)

# Check exact text overlap
train_texts = set(train["text"])
val_texts = set(validation["text"])
test_texts = set(test["text"])

assert not train_texts.intersection(val_texts)
assert not train_texts.intersection(test_texts)
assert not val_texts.intersection(test_texts)

assert len(train) + len(validation) + len(test) == len(df)

print("Exact overlap check: PASSED")

# Save all three datasets
datasets = {
    "train": train,
    "validation": validation,
    "test": test
}

for name, dataset in datasets.items():
    dataset.to_csv(DATA_DIR / f"{name}.csv", index=False)

    print(f"\n{name.upper()}: {len(dataset)} samples")
    print(dataset["label"].value_counts())

print("\nDataset splitting completed.")
