# Restaurant Review Sentiment Analysis

Logistic regression with TF-IDF for Indonesian restaurant reviews, including ROC-AUC evaluation and experiments with imbalance and noisy labels.

## Start here

[Open `LogisticRegression.ipynb`](LogisticRegression.ipynb)

Read the [review dataset](dataset_review_restoran.csv) alongside the notebook. Follow the TF-IDF features into the classifier, then compare ROC-AUC across the label noise and class imbalance experiments.

## Check the data before training

Run `python check_data.py` with Python 3.9 or newer. The check uses only the standard library and leaves the files unchanged.

Repeated reviews can appear on both sides of a random split. Group by normalized text before splitting to evaluate unseen reviews. Inspect conflicts before dropping records. The check reports counts without printing review text.

## Notebook setup

Open the notebook in Jupyter with a Python kernel. Check its imports and dataset paths before running cells in order. Keep the original data files unchanged.
