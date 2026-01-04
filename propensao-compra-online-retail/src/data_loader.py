import pandas as pd
from src.config import RAW_DATA_FILE

def load_raw_data():
    if not RAW_DATA_FILE.exists():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {RAW_DATA_FILE}. "
            "Coloque o dataset em data/raw/"
        )

    return pd.read_excel(RAW_DATA_FILE)
