from app.core.carteira import CarteiraService


class SimuladorService:

    def __init__(self):
        self.carteira = CarteiraService()

    def simular_aporte(self, valor: float):
        rebalanceamento = self.carteira.rebalanceamento()

        ativo = rebalanceamento["menos_representativo"]

        return {
            "valor_aporte": round(valor, 2),
            "ativo_sugerido": ativo["ticker"],
            "peso_atual": ativo["peso"],
            "motivo": "Ativo com menor participação na carteira atual"
        }