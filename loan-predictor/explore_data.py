import pandas as pd

from load_data import load_raw

pd.set_option("display.max_columns", None)  # print all columns, no "..."


# First look at the data before preprocessing
def main() -> None:
    df = load_raw()

    print(f"Rows: {len(df)}, columns: {len(df.columns)}")

    print("\nMissing values:")
    print(df.isna().sum())

    print(f"\nDuplicate rows: {df.duplicated().sum()}")

    # Statistics of the numeric columns, one row per column
    print("\nNumeric columns:")
    print(df.describe().T)

    # Percentage of rows for each value (0.62 = 62%), e.g. how many loans were approved vs rejected
    for column in ["self_employed", "loan_status"]:
        print(f"\n{column}:")
        print(df[column].value_counts(normalize=True))


if __name__ == "__main__":
    main()
