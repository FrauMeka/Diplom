
# Diplom

Machine-Learning-Assisted Web Application Firewall
for SQL Injection and XSS Detection.

Diploma project at Ala-Too International University.

## Project Overview

MekaWAF is an educational web application firewall prototype.
It combines simple detection rules and machine learning.

The prototype supports three detection modes:

- Rules Only
- Machine Learning Only
- Hybrid Detection

## Technologies

- Python 3.9.5
- Pandas
- Scikit-learn
- FastAPI
- HTML and CSS
- Jinja2
- Pytest

## Dataset

Source:
https://github.com/Morzeux/HttpParamsDataset

Original dataset: 31,067 samples.

Processed dataset: 30,688 samples.

- Benign: 19,304
- SQLi: 10,852
- XSS: 532

Data split:

- Training: 70%
- Validation: 15%
- Testing: 15%

## Machine Learning Models

Three classifiers were compared:

- Logistic Regression
- Balanced Logistic Regression
- Linear SVM

Linear SVM was selected for the initial prototype.

Preliminary validation results:

- Accuracy: 99.91%
- Macro F1: 99.74%
- XSS Recall: 98.75%
- False Positive Rate: 0%

These results are limited to the validation dataset.

## MVP Features

- HTTP payload classification
- Rule-based detection
- Machine learning detection
- Hybrid detection
- HTTP 200 and 403 responses
- Detection time measurement
- Recent request history
- Web dashboard

## Installation

Install dependencies:

    python -m pip install -r requirements.txt

Download the dataset:

    mkdir -p data/raw
    curl -fL https://raw.githubusercontent.com/Morzeux/HttpParamsDataset/master/payload_full.csv -o data/raw/httpparams.csv

Prepare data and train models:

    python src/inspect_data.py
    python src/preprocess.py
    python src/split_data.py
    python src/train_models.py

## Run the Application

    python -m uvicorn app:app --app-dir src --reload

Open http://127.0.0.1:8000

## Automated Testing

    python -m pytest tests/test_app.py -v

Initial MVP test results: 22 out of 22 passed.

## Limitations

This is an educational prototype, not a production WAF.
It inspects a single demonstration endpoint.
The detection rules are simplified.
Request history is stored in memory.
Independent test-set evaluation is pending.

## Future Development

- NGINX and ModSecurity integration
- OWASP Core Rule Set
- PostgreSQL database
- Authentication
- Extended security and performance testing
- Docker deployment

## AI Assistance

ChatGPT assisted with code development, documentation,
debugging, and learning. The student reviews and tests
the implementation.
