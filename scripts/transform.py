import pandas as pd

INPUT_PATH = "data/raw/retail_sales.csv"
OUTPUT_PATH = "data/cleaned/retail_sales_cleaned.csv"


def transform():
    df = pd.read_csv(INPUT_PATH)

    print("=== TRANSFORM STAGE ===")
    print(f"Raw rows: {len(df)}")

    # 1. Standardize column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # 2. Rename date column
    if "date" in df.columns:
        df.rename(columns={"date": "transaction_date"}, inplace=True)

    # 3. Cast data types
    df["transaction_date"] = pd.to_datetime(df["transaction_date"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["price_per_unit"] = pd.to_numeric(df["price_per_unit"], errors="coerce")

    # 4. Drop invalid rows
    df = df.dropna(subset=["transaction_id", "transaction_date"])
    df = df[df["quantity"] > 0]
    df = df[df["price_per_unit"] > 0]

    # 5. Remove duplicate transactions
    df = df.drop_duplicates(subset=["transaction_id"])

    # 6. Recalculate total_amount
    df["total_amount"] = df["quantity"] * df["price_per_unit"]

    # 7. Sort by date
    df = df.sort_values("transaction_date")

    print(f"Cleaned rows: {len(df)}")

    # 8. Save cleaned data
    df.to_csv(OUTPUT_PATH, index=False)
   
    print(f"Cleaned data saved to: {OUTPUT_PATH}")

    return df


if __name__ == "__main__":
    transform()
