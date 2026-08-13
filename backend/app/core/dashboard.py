from app.core.carteira import CarteiraService


class DashboardService:

    def __init__(self):
        self.carteira = CarteiraService()

    def dados(self):
        return {
            "resumo": self.carteira.resumo(),
            "insights": self.carteira.insights(),
            "alocacao": self.carteira.alocacao(),
            "historico": self.carteira.obter_historico()[:10]
        }

    def executivo(self):
        resumo = self.carteira.resumo()
        insights = self.carteira.insights()
        metas = self.carteira.metas()
        rebalanceamento = self.carteira.rebalanceamento()

        return {
            "patrimonio": resumo["patrimonio"],
            "total_ativos": resumo["total_ativos"],
            "maior_alta": insights["maior_alta"],
            "maior_queda": insights["maior_queda"],
            "maior_posicao": insights["maior_posicao"],
            "progresso_meta": metas["progresso"],
            "sugestao_aporte": rebalanceamento["sugestao_aporte"]
        }