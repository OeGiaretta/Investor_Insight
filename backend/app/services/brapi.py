import requests


class Brapi:

    URL = "https://brapi.dev/api/quote/"

    def buscar(self, ticker: str):
        resposta = requests.get(f"{self.URL}{ticker}")

        if resposta.status_code != 200:
            return None

        dados = resposta.json()

        if not dados.get("results"):
            return None

        resultado = dados["results"][0]

        return {
            "ticker": resultado["symbol"],
            "nome": resultado.get("shortName")
                or resultado.get("longName")
                or ticker,
            "preco": resultado.get("regularMarketPrice", 0),
            "variacao": resultado.get("regularMarketChangePercent", 0),
        }