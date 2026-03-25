import requests

def buscar_dados_banco(cod_pais,cod_indicador):

    url = f"http://api.worldbank.org/v2/country/{cod_pais}/indicator/{cod_indicador}?format=json&per_page=200"
    try:
        response = requests.get(url)
        response.raise_for_status()
        dados = response.json()
        if isinstance(dados, list) and len(dados) > 1 and dados[1]:
            return dados[1]
        else:
            return None
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar dados: {e}")
        return None

