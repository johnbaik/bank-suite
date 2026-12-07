from pathlib import Path

import pandas as pd

from load_data import load_raw

pd.set_option("display.max_columns", None)  # print all columns, no "..."

PREPROCESSED_CSV = Path(__file__).parent / "data" / "loans_preprocessed.csv"


# Converts the text columns to numbers, since the models only accept numbers, and saves the result
def main() -> None:
    df = load_raw()

    df["self_employed"] = df["self_employed"].map({"Yes": 1, "No": 0})
    df["loan_status"] = df["loan_status"].map({"Approved": 1, "Rejected": 0})

    df.to_csv(PREPROCESSED_CSV, index=False)
    print(f"Saved {len(df)} rows to {PREPROCESSED_CSV.name}")
    print(df.head())


if __name__ == "__main__":
    main()
