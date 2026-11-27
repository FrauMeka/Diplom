# Initial ML Prototype Testing

**Date:** November 27, 2026

## Methodology

The initial prototype uses character-level TF-IDF feature extraction and Logistic Regression for three-class classification: Benign, SQL Injection, and XSS.

The model was trained on 20 demonstration samples and manually tested using eight input samples.

## Results

- Total test samples: 8
- Correct predictions: 7
- Incorrect predictions: 1
- Observed accuracy: 87.5%
- Attack detection rate: 50%
- False positive rate: 0%
- False negative rate: 50%

## Observed Limitations

The prototype correctly classified all six benign samples and detected the XSS sample. However, it failed to identify the SQL Injection test sample.

The small demonstration dataset limits the reliability and generalizability of the results. These preliminary tests do not constitute an independent scientific evaluation.

## Future Improvements

- Collect larger and more diverse datasets.
- Establish independent training and testing datasets.
- Compare machine learning algorithms.
- Integrate a rule-based detection engine.
- Evaluate the performance of the hybrid WAF.