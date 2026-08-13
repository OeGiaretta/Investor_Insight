import csv
from pathlib import Path

from app.core.carteira import CarteiraService


class ExportadorService:

    def __init__(self):
        self.carteira = CarteiraService()

    def exportar_carteira_csv(self):
        resumo = self.carteira.resumo()

        base_dir = Path(__file__).resolve().parent.parent.parent
        export_dir = base_dir / "exports"
        export_dir.mkdir(exist_ok=True)

        arquivo = export_dir / "carteira.csv"

        with open(arquivo, mode="w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)

            writer.writerow([
                "Ticker",
                "Quantidade",
                "Preço",
                "Variação (%)",
                "Total"
            ])

            for posicao in resumo["posicoes"]:
                writer.writerow([
                    posicao["ticker"],
                    posicao["quantidade"],
                    posicao["preco"],
                    posicao["variacao"],
                    posicao["total"]
                ])

        return arquivo