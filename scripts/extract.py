import pandas as pd

FILE_PATH = "data/raw/retail_sales.csv"

def extract():
    df = pd.read_csv(FILE_PATH)

    print("=== EXTRACT STAGE ===")
    print(f"Jumlah baris      : {len(df)}")
    print(f"Jumlah kolom      : {len(df.columns)}")
    print("Nama kolom        :", df.columns.tolist())
    print("\nSample data:")
    print(df.head())

    return df


if __name__ == "__main__":
    extract()
