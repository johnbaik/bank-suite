# Loan Approval Prediction: KNN vs Decision Tree

Predicting loan approval with KNN and a decision tree, and comparing the two.

## 1. Data

**Source:** [Loan Approval Prediction Dataset](https://www.kaggle.com/datasets/architsharma01/loan-approval-prediction-dataset)
on Kaggle, file `data/loan_approval_dataset.csv`, used as downloaded. 4,269 applications, 13 columns.

**Columns used** (the features named in the task, plus the target):

| Column | Meaning | Range |
|---|---|---|
| `income_annum` | Annual income | 200,000 – 9,900,000 |
| `cibil_score` | Credit score (CIBIL, India) | 300 – 900 |
| `loan_amount` | Loan amount | 300,000 – 39,500,000 |
| `loan_term` | Loan term, in years | 2 – 20 |
| `self_employed` | Employment status | Yes / No |
| `loan_status` | **Target**: the bank's decision | Approved / Rejected |

**Quality:** no missing values and no duplicate rows. Applications are 62% approved and 38% rejected.

## 2. Results

Both models were trained on 80% of the applications (3,415) and tested on the other 20% (854), which they had not
seen. KNN uses `k=5` with features scaled by `StandardScaler`; the decision tree uses `max_depth=4`.

**Confusion matrices** (854 test applications):

| | KNN | Decision tree |
|---|---|---|
| Correct rejections | 305 | 298 |
| Bad loans approved (rejected in reality, model approves) | 18 | 25 |
| Good clients rejected (approved in reality, model rejects) | 16 | 1 |
| Correct approvals | 515 | 530 |
| **Total errors** | **34** | **26** |

**Metrics** (precision, recall and F1 for the "approved" class):

| Model | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| KNN | 0.960 | 0.966 | 0.970 | 0.968 |
| Decision tree | 0.970 | 0.955 | 0.998 | **0.976** |

The two models make different errors: the decision tree almost never rejects a good client (1 of 531) but approves slightly more applications that the bank rejected (25 of 323, against 18 for KNN).

## 3. Chosen model: decision tree

The model with the highest F1 is chosen, because F1 balances the bank's two errors: approving bad loans (precision) and
rejecting good clients (recall).

The decision tree has the higher F1 (0.976 against 0.968) and makes fewer errors in total. It also has an advantage for
a bank: every decision can be explained by the rules that led to it. KNN can only say that the 5 most similar past
applications were mostly approved or rejected.

If the bank cared most about avoiding bad loans, KNN would be the better choice, because it approves fewer of them
(18 against 25).

## 4. Most important features

Measured with permutation importance.

| Feature | KNN | Decision tree |
|---|---|---|
| `cibil_score` | 0.319 | 0.311 |
| `loan_term` | 0.038 | 0.044 |
| `income_annum` | 0.023 | 0.017 |
| `loan_amount` | 0.020 | 0.014 |
| `self_employed` | 0.001 | 0.000 |

- Credit score is the most important feature.
- Loan term is second.
- Income and loan amount have a small effect.
- Employment status has no effect.

Both models rank the features in the same order.

## 5. How the decision is made

The decision tree's rules, as printed by `train_models.py`:

```
|--- cibil_score <= 549.50
|   |--- loan_term <= 5.00
|   |   |--- loan_amount <= 26250000.00
|   |   |   |--- income_annum <= 7050000.00
|   |   |   |   |--- class: Approved
|   |   |   |--- income_annum >  7050000.00
|   |   |   |   |--- class: Rejected
|   |   |--- loan_amount >  26250000.00
|   |   |   |--- income_annum <= 9650000.00
|   |   |   |   |--- class: Approved
|   |   |   |--- income_annum >  9650000.00
|   |   |   |   |--- class: Approved
|   |--- loan_term >  5.00
|   |   |--- class: Rejected
|--- cibil_score >  549.50
|   |--- income_annum <= 350000.00
|   |   |--- loan_amount <= 1150000.00
|   |   |   |--- cibil_score <= 883.50
|   |   |   |   |--- class: Approved
|   |   |   |--- cibil_score >  883.50
|   |   |   |   |--- class: Rejected
|   |   |--- loan_amount >  1150000.00
|   |   |   |--- class: Rejected
|   |--- income_annum >  350000.00
|   |   |--- income_annum <= 3250000.00
|   |   |   |--- loan_amount <= 12100000.00
|   |   |   |   |--- class: Approved
|   |   |   |--- loan_amount >  12100000.00
|   |   |   |   |--- class: Approved
|   |   |--- income_annum >  3250000.00
|   |   |   |--- loan_amount <= 31050000.00
|   |   |   |   |--- class: Approved
|   |   |   |--- loan_amount >  31050000.00
|   |   |   |   |--- class: Approved
```

Learned by the decision tree (`max_depth=4`) from the 3,415 training applications. Each indented line is the next
question for applications that answered the line above; `class` is the decision at the end of a branch. The first
question is the credit score (549.5), and below it the loan term (5 years).

## 6. Recommendation to the bank

**Use a credit score of about 550 as the first check of every application.** It is the factor that decides almost every
application: above it, 99.5% are approved and can be answered quickly; below it, most are rejected, and all of those
asking for more than 5 years. The bank can make this threshold an explicit, published rule, so applicants know where
they stand and staff spend their time on the few applications below it that might still be approved.
