from pathlib import Path
import joblib

ROOT = Path(__file__).resolve().parents[1]

def main():
    model = joblib.load(ROOT / 'models' / 'demo.joblib')
    while True:
        text = input('Request text (empty to exit): ')
        if not text:
            break
        print('Predicted class:', model.predict([text])[0])

if __name__ == '__main__':
    main()
