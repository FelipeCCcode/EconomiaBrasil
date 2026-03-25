import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

if __name__ == "__main__":
    print("Iniciando a Mágica do Machine Learning...")

    # 1. Carregando os Dados
    conn = sqlite3.connect("banco_econometria.db")
    df = pd.read_sql("SELECT * FROM pib_brasil", conn)

    # Ordenar por data
    df = df.sort_values("date")

    # 2. Tratamento de Dados Ausentes (Limpeza Profunda)
    # Como Emissão de CO2 ou Alfabetização podem ter "buracos" (anos em que a pesquisa não foi feita),
    # nós usamos ffill/bfill para "puxar" os dados do ano anterior ou seguinte e preencher os vazios.
    df = df.ffill().bfill()

    # 3. Separando os Motores (X) e o Alvo (Y)
    X = df[["Alfabetizacao", "Internet"]] # Essas variáveis vão tentar explicar...
    Y = df["PIB"] # ... o crescimento dessa!

    # Dividindo em treino (passado) e teste (presente)
    # shuffle=False é vital em séries temporais para não misturarmos o ano 1980 com 2020!
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, shuffle=False)

    # 4. Treinando o Robô (Random Forest)
    modelo = RandomForestRegressor(n_estimators=100, random_state=42)
    modelo.fit(X_train, Y_train)

    # 5. Fazendo a Previsão
    previsoes = modelo.predict(X)
    df["PIB_Previsto"] = previsoes
    
    # Avaliando quão bem a Internet/CO2 explicam o PIB
    r2 = r2_score(Y, previsoes)
    print(f"✅ Qualidade do Modelo Estrutural (R²): {r2*100:.2f}% de acurácia em decifrar o PIB!")

    # 6. O Gráfico Final para o Portfólio!
    plt.figure(figsize=(10, 6))
    plt.plot(df["date"], df["PIB"], label="PIB Real (Histórico Banco Mundial)", color="blue", linewidth=2)
    plt.plot(df["date"], df["PIB_Previsto"], label="PIB Previsto (Aprendizado do Motor Estrutural)", color="orange", linestyle="dashed", linewidth=2)
    
    # Pulando rótulos do eixo X para não virar uma bagunça ilegível
    plt.xticks(df["date"][::5], rotation=45)
    
    plt.title("Modelo Preditivo: O Impacto da Alfabetização e Internet no PIB do Brasil", fontsize=12)
    plt.xlabel("Ano")
    plt.ylabel("PIB (Dólares Atuais)")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()