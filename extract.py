import pandas as pd

def load_to_powerbi(df:pd.DataFrame, path: str):
    df.to_csv(path, index=False)    
