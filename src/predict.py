
from pathlib import Path
import joblib

ROOT = Path(__file__).resolve().parents[1]

# Load trained SVM model
model = joblib.load(ROOT / "models" / "svm.joblib")

print("MekaWAF - ML Prototype")
print("Press Enter to exit.")

while True:
    text = input("\nEnter text: ")

    if not text.strip():
        break

    prediction = model.predict([text])[0]

    print("Prediction:", prediction)

    if prediction == "Benign":
        print("Proposed decision: ALLOW")
    else:
        print("Proposed decision: BLOCK")
