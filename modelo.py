import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

if __name__ == "__main__":
    print("Iniciando a Mágica do Machine Learning...")

    # carregando os dados do sqlite
    conn = sqlite3.connect("banco_econometria.db")
    df = pd.read_sql("SELECT * FROM pib_brasil", conn)

    # ordenar por data pra garantir cronologia
    df = df.sort_values("date")

    # imputacao temporal pra tratar nulos (ffill propaga do passado, bfill fecha o inicio da serie)
    df = df.ffill().bfill()

    # separando features e target
    X = df[["Alfabetizacao", "Internet"]] # alem disso, removi o CO2 porque ta dando erro na hora de carregar a API, ele não ta sendo puxado
    Y = df["PIB"] # target do modelo

    # split mantendo a ordem temporal (sem shuffle pra nao dar data leakage do futuro)
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, shuffle=False)

    # modelo baseline com random forest
    modelo = RandomForestRegressor(n_estimators=100, random_state=42)
    modelo.fit(X_train, Y_train)

    # gerando predicoes
    previsoes = modelo.predict(X)
    df["PIB_Previsto"] = previsoes
    
    # r2 score geral pra ver alinhamento da serie
    r2 = r2_score(Y, previsoes)
    print(f"Qualidade do Modelo Estrutural (R²): {r2*100:.2f}% de acurácia em decifrar o PIB!")

    # plot simples do historico real vs previsto
    plt.figure(figsize=(10, 6))
    plt.plot(df["date"], df["PIB"], label="PIB Real (Histórico Banco Mundial)", color="blue", linewidth=2)
    plt.plot(df["date"], df["PIB_Previsto"], label="PIB Previsto (Aprendizado do Motor Estrutural)", color="orange", linestyle="dashed", linewidth=2)
    
    # ajusta o eixox pra nao sobrepor os anos
    plt.xticks(df["date"][::5], rotation=45)
    
    plt.title("Modelo Preditivo: O Impacto da Alfabetização e Internet no PIB do Brasil", fontsize=12)
    plt.xlabel("Ano")
    plt.ylabel("PIB (Dólares Atuais)")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()
