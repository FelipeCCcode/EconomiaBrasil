from api_banco import buscar_dados_banco
import pandas as pd
import sqlite3
#Camada bronze
if __name__ == "__main__":
    indicadores = {
        "PIB": "NY.GDP.MKTP.CD", 
        "CO2": "EN.ATM.CO2E.KT",
        "Alfabetizacao": "SE.ADT.LITR.ZS",
        "Internet": "IT.NET.USER.ZS"
    }

    df_final = None

    for nome_indicador, codigo in indicadores.items():
        print(f"Buscando dados de: {nome_indicador}...")
        dados_brutos = buscar_dados_banco("br", codigo)
        
        if dados_brutos:
            df_temp = pd.DataFrame(dados_brutos)
            df_temp = df_temp[["date", "value"]]
            
            # Renomeamos a coluna 'value' genérica para o nome real da nossa variável (Ex: 'PIB')
            df_temp = df_temp.rename(columns={"value": nome_indicador})
            
            if df_final is None:
                # O primeiro indicador vira a nossa tabela base
                df_final = df_temp
            else:
                # Os próximos indicadores nós "colamos" lado-a-lado (merge) usando o Ano ('date') como chave
                df_final = pd.merge(df_final, df_temp, on="date", how="outer")

    if df_final is not None:
        # Ordenamos do passado para o futuro
        df_final = df_final.sort_values(by="date")
        
        # Removemos os anos em que a nossa variável principal (PIB) não existe (ex: anos futuros 2024/2025 vazios)
        df_final = df_final.dropna(subset=["PIB"])
        
        print("\nTabela Matriz Estrutural de Machine Learning gerada:")
        print(df_final.tail())
        
        conn = sqlite3.connect("banco_econometria.db")
        df_final.to_sql("pib_brasil", conn, if_exists="replace", index=False)
        print("\nTabela Multivariada salva na Camada Ouro com Sucesso!")
    else:
        print("Nenhum dado retornado.")