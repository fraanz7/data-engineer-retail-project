import pandas as pd
from sqlalchemy import create_engine

# Database connection
DB_USER = "retail_user"
DB_PASSWORD = "retail_password"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "retail_db"

engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# Load cleaned data
df = pd.read_csv("data/cleaned/retail_sales_cleaned.csv")

# Insert into staging table
df.to_sql(
    "stg_retail_sales",
    engine,
    schema="public",
    if_exists="replace",  
    index=False
)

print("Connected to PostgreSQL")
print("Data loaded successfully")
