# Limpeza, Qualidade e padronização. Tratamento dos dados carregados
import pandas as pd

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    # Ajuste na coluna 4 "No of Sellers "
    df["No of Sellers"] = (
        df["No of Sellers"]
        .str.replace(" Sellers", "", regex = False)
        .astype(int)
    )

    # Ajuste na coluna 5 "Rank"
    df["Rank"] = (
        df["Rank"]
        .str.replace("#", "", regex = False)
        .astype(int)
    )

    # ajuste na coluna 7 "Reviews Count"
    df["Reviews Count"] = (
        df["Reviews Count"]
        .str.replace(",","", regex = False)
        .astype(int)
    )

    # conversao da coluna 8 "Price" para numero
    df["Price"] = (
        df["Price"]
        .str.replace("$", "", regex = False)
        .str.strip()
        .astype(float)
    )

    return df