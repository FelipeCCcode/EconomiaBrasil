# Previsão do PIB Brasileiro com Machine Learning 🇧🇷

Este é um projeto prático de Ciência de Dados e Econometria. O objetivo principal é tentar prever o crescimento do Produto Interno Bruto (PIB) do Brasil entendendo o impacto que fatores como o acesso à **Internet** e a **Alfabetização** possuem sobre a nossa economia.

Para isso, o projeto se conecta diretamente à base oficial de dados públicos do Banco Mundial (The World Bank).

## 🛠️ Tecnologias Utilizadas
* Python
* **Requests** (consumo da API)
* **Pandas** (manipulação inicial, limpeza de dados e criação das tabelas)
* **SQLite3** (armazenamento dos dados)
* **Scikit-Learn (Random Forest)** (criação do modelo de Inteligência Artificial)
* **Matplotlib** (visualização dos resultados em gráficos)

## 📁 Como o Projeto está Dividido?

O projeto funciona seguindo três etapas fáceis (como uma linha de produção):

1. **`api_banco.py`:** 
   Responsável somente por fazer a conexão oficial com o Banco Mundial e baixar o histórico "cru" dos indicadores desde os anos 60.

2. **`database.py`:** 
   Aqui usamos o Pandas para filtrar apenas o que importa, unir todas as tabelas (PIB, Internet e Educação) em uma única tabela mestre. Depois, salvamos de forma segura dentro de um banco de dados local (`banco_econometria.db`).

3. **`modelo.py`:** 
   Onde a mágica do Machine Learning acontece! O robô (Random Forest) estuda a tabela do nosso banco de dados, aprende as regras da economia brasileira, testa na prática, e cospe pra gente um Gráfico lindo mostrando o qual perto ele chegou da realidade.

## 🚀 Como Rodar o Projeto no seu Computador

1. Crie o seu ambiente virtual (`.venv`) e instale as bibliotecas necessárias:
```bash
pip install requests pandas matplotlib scikit-learn
```

2. Primeiro, baixe e prepare o banco de dados rodando:
```bash
python database.py
```

3. Em seguida, acione o robô para gerar o gráfico na sua tela:
```bash
python modelo.py
```
# EconomiaBrasil
