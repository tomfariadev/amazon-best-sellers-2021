from load import load_csv
from clean import clean_data
from analysis import top_products, top_categories, correlation_analysis, success_profile, price_performance, success_score
from extract import load_to_powerbi

def main():
    # EXTRACT: carregamento da planilha
    df = load_csv("data/Amazon_Best_Seller_2021_June_ok.csv",";")
    
    # TRANSFORM: Tratamento dos dados da planilha
    df = clean_data(df)

    # analises 
    print("\n --- Top products --- ")
    print(top_products(df).head())

    print("\n --- Top categories --- ")
    print(top_categories(df, 10))

    print("\n --- Correlação --- ")
    print(correlation_analysis(df))

    print("\n --- Produtos de maior sucesso --- ")
    print(success_profile(df, 10))

    print("\n --- Performance por faixa de preço --- ")
    print(price_performance(df))

    df = success_score(df)

    print("\n --- Success Score ---")
    print(df.sort_values("success_score", ascending=False).head(10)[
        ["ASIN", "Category", "Price", "Rating", "Reviews Count", "No of Sellers", "success_score"]
    ])

    # Comparação com ranking real
    print("\n Comparação Score x Rank:")
    print(df[["success_score", "Rank"]].corr())

    # LOAD: 
    load_to_powerbi(df, "data/amazon_powerbi.csv")
    print("Arquivo gerado para Power BI!")
if __name__ == "__main__":
    main()