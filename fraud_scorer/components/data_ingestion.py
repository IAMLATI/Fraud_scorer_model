import pandas as pd 
from sqlalchemy import create_engine 
ENGINE = create_engine("postgresql+psycopg2://fraud:fraud@localhost:5432/fraud")

def load(sql="SELECT * FROM transactions"):
    df = pd.read_sql(sql, ENGINE)
    df["amount"] = df["amount"].astype(float) 
    return df

load().to_parquet(
    "data/processed/transactions.parquet",
    index=False
)