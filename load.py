# Entrada de dados
import pandas as pd

def load_csv(file: str, sep: str) -> pd.DataFrame:
    df = pd.read_csv(file, sep = sep)
    return df