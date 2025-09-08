from data import download_dataset

if __name__ == "__main__":
    df = download_dataset()
    if df is not None:
        print("\nFirst few rows of the dataset:")
        print(df.head())
