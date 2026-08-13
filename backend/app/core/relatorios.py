from datetime import datetime

from app.core.carteira import CarteiraService


class RelatorioService:

    def __init__(self):
        self.carteira = CarteiraService()

    def diario(self):
        resumo = self.carteira.resumo()
        insights = self.carteira.insights()
        metas = self.carteira.metas()

        mensagem = (
            "Sua carteira apresentou movimentações relevantes hoje. "
            f"O ativo {insights['maior_alta']} teve o melhor desempenho do dia."
        )

        return {
            "data": datetime.now().strftime("%Y-%m-%d"),
            "patrimonio": resumo["patrimonio"],
            "maior_alta": insights["maior_alta"],
            "maior_queda": insights["maior_queda"],
            "progresso_meta": metas["progresso"],
            "mensagem": mensagem
        }