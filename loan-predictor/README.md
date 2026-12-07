# Loan Predictor

Predicts loan approval with KNN and a decision tree and compares the two. Findings are in [REPORT.md](REPORT.md).

## Dataset

- `data/loan_approval_dataset.csv`: the [Kaggle dataset](https://www.kaggle.com/datasets/architsharma01/loan-approval-prediction-dataset), as downloaded.
- `data/loans_preprocessed.csv`: the preprocessed dataset, created by `preprocess.py`.

## Setup

Requires Python 3.12. From the `loan-predictor` folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

With the virtual environment active, in this order:

```bash
python explore_data.py    # first look at the data: missing values, ranges, approved vs rejected
python preprocess.py      # turns the text columns into numbers and saves data/loans_preprocessed.csv
python train_models.py    # trains KNN and the decision tree, compares them, prints feature importance and the tree's rules
```
