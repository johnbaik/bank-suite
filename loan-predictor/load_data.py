from pathlib import Path

import pandas as pd

RAW_CSV = Path(__file__).parent / "data" / "loan_approval_dataset.csv"

# Features named in the task, plus the target (loan_status)
COLUMNS = ["income_annum", "cibil_score", "loan_amount", "loan_term", "self_employed", "loan_status"]


# Loads the dataset with only the columns we use; skipinitialspace drops the space after each comma in the file
def load_raw() -> pd.DataFrame:
    df = pd.read_csv(RAW_CSV, skipinitialspace=True)
    return df[COLUMNS]
