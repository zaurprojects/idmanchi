import pandas as pd


def load_data(path):
    return pd.read_csv(path, dtype={"phone": str})


def report_missing(df):
    print("--- Missing values ---")
    print(df.isna().sum())


def report_duplicates(df):
    dupes = df[df.duplicated(subset="name", keep=False)]
    print(f"--- Duplicate names: {len(dupes)} ---")


def report_categories(df):
    print("--- Categories ---")
    print(df["category"].value_counts())


def main():
    df = load_data("data/raw/gyms.csv")
    report_missing(df)
    report_duplicates(df)
    report_categories(df)


if __name__ == "__main__":
    main()