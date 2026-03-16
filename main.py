import os
from dotenv import load_dotenv
from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data

load_dotenv()

CONNECTION_STRING = os.getenv("DATABASE_URL")

def main():
    print("Iniciando pipeline...")

    print("[1/3] Extraindo dados da API...")
    df_raw = extract_data()

    print("[2/3] Transformando dados...")
    df_transformed = transform_data(df_raw)

    print("[3/3] Carregando dados no banco...")
    load_data(df_transformed, CONNECTION_STRING)

    print("Pipeline finalizado com sucesso!")

if __name__ == "__main__":
    main()