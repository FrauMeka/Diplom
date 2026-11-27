from pathlib import Path
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

ROOT = Path(__file__).resolve().parents[1]

def main():
    data = pd.read_csv(ROOT / 'data' / 'demo.csv')
    model = make_pipeline(TfidfVectorizer(analyzer='char', ngram_range=(2, 4)), LogisticRegression(max_iter=1000))
    model.fit(data['text'], data['label'])
    (ROOT / 'models').mkdir(exist_ok=True)
    joblib.dump(model, ROOT / 'models' / 'demo.joblib')
    print('Demo model saved. No independent evaluation performed.')

if __name__ == '__main__':
    main()
