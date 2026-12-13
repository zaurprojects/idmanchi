from check_data import load_data


def clean_text(df):
    df["name"] = df["name"].str.strip()
    df["category"] = df["category"].str.strip().str.lower()
    return df


def main():
    df = load_data("data/raw/gyms.csv")
    df = clean_text(df)
    df.to_csv("data/clean/gyms.csv", index=False)
    print("Saved clean data to data/clean/gyms.csv")


if __name__ == "__main__":
    main()