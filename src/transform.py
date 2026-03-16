import pandas as pd

def transform_data(df: pd.DataFrame) -> pd.DataFrame:

    columns = [
        "id",
        "symbol",
        "name",
        "current_price",
        "market_cap",
        "total_volume",
        "price_change_percentage_24h",
        "extraction_timestamp"
    ]

    df = df.loc[:, columns].copy()

    df = df.dropna()

    df["price_change_percentage_24h"] = df["price_change_percentage_24h"].astype(float)

    df["volatility"] = abs(df["price_change_percentage_24h"])

    df.to_csv("data/processed/crypto_clean.csv", index=False)

    print("Dados transformados com sucesso")

    return df


if __name__ == "__main__":
    df_raw = pd.read_csv("data/raw/crypto_raw.csv")
    transform_data(df_raw)