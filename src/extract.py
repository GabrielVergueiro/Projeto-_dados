import requests
import pandas as pd
from datetime import datetime

URL = "https://api.coingecko.com/api/v3/coins/markets"

PARAMS = {
    "vs_currency": "usd",
    "order": "market_cap_desc",
    "per_page": 50,
    "page": 1
}

def extract_data():

    response = requests.get(URL, params=PARAMS)

    if response.status_code != 200:
        raise Exception("Erro ao acessar API")

    data = response.json()

    df = pd.DataFrame(data)

    df["extraction_timestamp"] = datetime.utcnow()

    df.to_csv("data/raw/crypto_raw.csv", index=False)

    print("Dados extraídos com sucesso")

    return df  


if __name__ == "__main__":
    extract_data()