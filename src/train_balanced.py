
from pathlib import Path
from time import perf_counter

import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    classification_report,
    confusion_matrix
)


# Project paths
ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "processed"
MODEL_DIR = ROOT / "models"

MODEL_DIR.mkdir(exist_ok=True)


# Load training and validation datasets
train = pd.read_csv(
    DATA_DIR / "train.csv",
    keep_default_na=False
)

validation = pd.read_csv(
    DATA_DIR / "validation.csv",
    keep_default_na=False
)

X_train = train["text"]
y_train = train["label"]

X_val = validation["text"]
y_val = validation["label"]

print("Training samples:", len(X_train))
print("Validation samples:", len(X_val))


# Create baseline model
model = make_pipeline(
    TfidfVectorizer(
        analyzer="char",
        ngram_range=(2, 4),
        max_features=50000,
        sublinear_tf=True
    ),
    LogisticRegression(
        max_iter=1000,
        random_state=42,
        class_weight="balanced"
    )
)


# Train model
print("\nTraining balanced model...")

start = perf_counter()

model.fit(X_train, y_train)

training_time = perf_counter() - start

print(f"Training time: {training_time:.2f} seconds")


# Make predictions
start = perf_counter()

predictions = model.predict(X_val)

prediction_time = perf_counter() - start

latency = prediction_time / len(X_val) * 1000


# Evaluate classification performance
labels = ["Benign", "SQLi", "XSS"]

accuracy = accuracy_score(y_val, predictions)

macro_f1 = f1_score(
    y_val,
    predictions,
    labels=labels,
    average="macro",
    zero_division=0
)

print("\n--- BALANCED MODEL RESULTS ---")
print(f"Accuracy: {accuracy:.4f}")
print(f"Macro F1: {macro_f1:.4f}")

print("\nClassification Report:")

print(
    classification_report(
        y_val,
        predictions,
        labels=labels,
        digits=4,
        zero_division=0
    )
)


# Multiclass confusion matrix
matrix = confusion_matrix(
    y_val,
    predictions,
    labels=labels
)

matrix_df = pd.DataFrame(
    matrix,
    index=labels,
    columns=labels
)

print("\nConfusion Matrix:")
print(matrix_df)


# Binary attack detection metrics
actual_attack = y_val != "Benign"
predicted_attack = predictions != "Benign"

tn, fp, fn, tp = confusion_matrix(
    actual_attack,
    predicted_attack,
    labels=[False, True]
).ravel()

fpr = fp / (fp + tn)
fnr = fn / (fn + tp)

print(f"\nFalse Positive Rate: {fpr:.4%}")
print(f"False Negative Rate: {fnr:.4%}")

print(f"Total prediction time: {prediction_time:.4f} s")
print(f"Average batch prediction time: {latency:.4f} ms/sample")


# Save trained model
model_path = MODEL_DIR / "balanced.joblib"

joblib.dump(model, model_path)

print(f"\nModel saved to: {model_path}")
