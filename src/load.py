import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

def load_data(df, connection_string: str):

    engine = create_engine(connection_string)

    df.to_sql(
        "crypto_market",
        engine,
        if_exists="append",
        index=False
    )

    print("Dados carregados no banco")


if __name__ == "__main__":
    df = pd.read_csv("data/processed/crypto_clean.csv")
    load_data(df, DATABASE_URL)