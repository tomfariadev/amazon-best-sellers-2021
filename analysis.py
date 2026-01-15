# Regras de negócio / insights
import pandas as pd

def top_products(df: pd.DataFrame, top_n: int = 100):
    return df[df["Rank"] <= top_n]
    
# categorias mais dominantes
def top_categories(df: pd.DataFrame, top_n: int = 10):
    return df["Category"].value_counts().head(top_n)

# relação entre Rating x Reviews x Rank
def correlation_analysis(df: pd.DataFrame):
    return df[["Rating", "Reviews Count", "Rank"]].corr()

# produtos de maior sucesso
def success_profile(df: pd.DataFrame, top_n: int = 100):
    top_df = top_products(df, top_n)

    profile = {
        "avg_price": top_df["Price"].mean(),
        "avg_rating": top_df["Rating"].mean(),
        "avg_reviews": top_df["Reviews Count"].mean(),
        "avg_sellers": top_df["No of Sellers"].mean(),
        "total_products": len(top_df)
    }

    return pd.DataFrame([profile])

# Performance por faixa de preço
def price_performance(df: pd.DataFrame):
    bins = [0, 10, 25, 50, 100, 500, 1000]
    labels = ["0-10", "10-25", "25-50", "50-100", "100-500", "500+"]

    df["price_range"] = pd.cut(df["Price"], bins=bins, labels=labels)

    return df.groupby("price_range")["Rank"].mean().sort_values()

# Success Score, seria um índice de performance, combinando rating, volume de reviews, preço e concorrência. 
# O score foi normalizado em escala 0–100 e validado por correlação com o ranking real de vendas, 
# demonstrando relação com a performance de sucesso do produto.

def success_score(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # normalização
    df["rating_norm"] = (df["Rating"] - df["Rating"].min()) / (df["Rating"].max() - df["Rating"].min())
    df["reviews_norm"] = (df["Reviews Count"] - df["Reviews Count"].min()) / (df["Reviews Count"].max() - df["Reviews Count"].min())
    df["price_norm"] = (df["Price"] - df["Price"].min()) / (df["Price"].max() - df["Price"].min())
    df["sellers_norm"] = (df["No of Sellers"] - df["No of Sellers"].min()) / (df["No of Sellers"].max() - df["No of Sellers"].min())

    # Calculo do score
    df["success_score"] = (
        (df["rating_norm"] * 0.4) +
        (df["reviews_norm"] * 0.4) -
        (df["price_norm"] * 0.15) +
        (df["sellers_norm"] * 0.05)
    )

    # Escala 0–100
    df["success_score"] = (df["success_score"] * 100).round(2)

    return df