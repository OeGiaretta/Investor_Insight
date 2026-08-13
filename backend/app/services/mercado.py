from app.services.brapi import Brapi


class Mercado:

    def __init__(self):
        self.api = Brapi()

    def buscar(self, ticker: str):
        return self.api.buscar(ticker)