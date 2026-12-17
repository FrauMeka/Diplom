
from pathlib import Path
from time import perf_counter

import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.pipeline import make_pipeline

from sklearn.metrics import (
    accuracy_score,
    f1_score,
    classification_report,
    confusion_matrix
)

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "processed"
MODEL_DIR = ROOT / "models"
RESULT_DIR = ROOT / "results"

MODEL_DIR.mkdir(exist_ok=True)
RESULT_DIR.mkdir(exist_ok=True)

# Load datasets
train = pd.read_csv(DATA_DIR / "train.csv", keep_default_na=False)
validation = pd.read_csv(
    DATA_DIR / "validation.csv",
    keep_default_na=False
)

X_train = train["text"]
y_train = train["label"]

X_val = validation["text"]
y_val = validation["label"]

labels = ["Benign", "SQLi", "XSS"]

# Define three classifiers
models = {
    "baseline": LogisticRegression(
        max_iter=1000,
        random_state=42
    ),

    "balanced": LogisticRegression(
        max_iter=1000,
        random_state=42,
        class_weight="balanced"
    ),

    "svm": LinearSVC(
        max_iter=10000,
        random_state=42
    )
}

results = []

print("Training samples:", len(train))
print("Validation samples:", len(validation))

for name, classifier in models.items():

    print(f"\n=== {name.upper()} ===")

    # Convert text into numerical features
    model = make_pipeline(
        TfidfVectorizer(
            analyzer="char",
            ngram_range=(2, 4),
            max_features=50000,
            sublinear_tf=True
        ),
        classifier
    )

    # Train model
    start = perf_counter()
    model.fit(X_train, y_train)
    training_time = perf_counter() - start

    # Predict validation labels
    start = perf_counter()
    predictions = model.predict(X_val)
    prediction_time = perf_counter() - start

    latency = prediction_time / len(X_val) * 1000

    # Evaluate model
    accuracy = accuracy_score(y_val, predictions)

    macro_f1 = f1_score(
        y_val,
        predictions,
        labels=labels,
        average="macro",
        zero_division=0
    )

    report = classification_report(
        y_val,
        predictions,
        labels=labels,
        digits=4,
        zero_division=0
    )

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

    # Calculate missed attacks and false alarms
    tn, fp, fn, tp = confusion_matrix(
        y_val != "Benign",
        predictions != "Benign",
        labels=[False, True]
    ).ravel()

    fpr = fp / (fp + tn)
    fnr = fn / (fn + tp)

    xss_recall = matrix[2, 2] / matrix[2].sum()

    print(f"Accuracy: {accuracy:.4%}")
    print(f"Macro F1: {macro_f1:.4%}")
    print(f"FPR: {fpr:.4%}")
    print(f"FNR: {fnr:.4%}")
    print(f"Training time: {training_time:.2f} s")
    print(f"Batch prediction time: {latency:.4f} ms/sample")

    print("\nClassification Report:")
    print(report)

    print("\nConfusion Matrix:")
    print(matrix_df)

    # Save trained model
    joblib.dump(model, MODEL_DIR / f"{name}.joblib")

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Macro F1": macro_f1,
        "XSS Recall": xss_recall,
        "FPR": fpr,
        "FNR": fnr,
        "Training seconds": training_time,
        "Prediction ms/sample": latency
    })

# Save comparison table
comparison = pd.DataFrame(results)

comparison.to_csv(
    RESULT_DIR / "model_comparison.csv",
    index=False
)

print("\n=== MODEL COMPARISON ===")
print(comparison.to_string(index=False))

print("\nAll models saved successfully.")
