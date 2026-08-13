from app.config.carteira import CARTEIRA
from app.services.mercado import Mercado
from datetime import datetime
from app.database.session import conectar


class CarteiraService:

    def __init__(self):
        self.mercado = Mercado()

    def resumo(self):
        patrimonio = 0
        posicoes = []

        for ticker, quantidade in CARTEIRA.items():
            ativo = self.mercado.buscar(ticker)

            if not ativo:
                continue

            total = round(ativo["preco"] * quantidade, 2)
            patrimonio += total

            posicoes.append({
                "ticker": ticker,
                "quantidade": quantidade,
                "preco": ativo["preco"],
                "variacao": ativo["variacao"],
                "total": total
            })

        return {
            "patrimonio": round(patrimonio, 2),
            "total_ativos": len(posicoes),
            "posicoes": posicoes
        }

    def insights(self):
        resumo = self.resumo()
        posicoes = resumo["posicoes"]

        if not posicoes:
            return {
                "mensagem": "Nenhum ativo encontrado"
            }

        maior_posicao = max(posicoes, key=lambda x: x["total"])
        maior_alta = max(posicoes, key=lambda x: x["variacao"])
        maior_queda = min(posicoes, key=lambda x: x["variacao"])

        return {
            "patrimonio": resumo["patrimonio"],
            "maior_posicao": maior_posicao["ticker"],
            "maior_alta": maior_alta["ticker"],
            "maior_queda": maior_queda["ticker"],
            "melhor_variacao": maior_alta["variacao"],
            "pior_variacao": maior_queda["variacao"]
        }

    def salvar_historico(self):
        resumo = self.resumo()

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO historico_patrimonio (data, patrimonio) VALUES (?, ?)",
            (
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                resumo["patrimonio"]
            )
        )

        conn.commit()
        conn.close()

        return {
            "mensagem": "Histórico salvo com sucesso",
            "patrimonio": resumo["patrimonio"]
        }

    def obter_historico(self):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT data, patrimonio FROM historico_patrimonio ORDER BY data DESC"
        )

        dados = cursor.fetchall()
        conn.close()

        return [
            {
                "data": data,
                "patrimonio": patrimonio
            }
            for data, patrimonio in dados
        ]

    def evolucao(self):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT
                substr(data, 1, 10) as dia,
                patrimonio
            FROM historico_patrimonio
            ORDER BY data ASC
            """
        )

        dados = cursor.fetchall()
        conn.close()

        return [
            {
                "data": dia,
                "patrimonio": patrimonio
            }
            for dia, patrimonio in dados
        ]

    def alocacao(self):
        resumo = self.resumo()

        patrimonio = resumo["patrimonio"]
        posicoes = resumo["posicoes"]

        if patrimonio == 0:
            return {
                "patrimonio": 0,
                "alocacao": []
            }

        alocacao = []

        for posicao in posicoes:
            peso = round((posicao["total"] / patrimonio) * 100, 2)

            alocacao.append({
                "ticker": posicao["ticker"],
                "total": posicao["total"],
                "peso": peso
            })

        alocacao.sort(key=lambda x: x["peso"], reverse=True)

        return {
            "patrimonio": patrimonio,
            "alocacao": alocacao
        }

    def rebalanceamento(self):
        dados_alocacao = self.alocacao()
        alocacao = dados_alocacao["alocacao"]

        if not alocacao:
            return {
                "mensagem": "Nenhum ativo encontrado"
            }

        mais_concentrado = max(alocacao, key=lambda x: x["peso"])
        menos_representativo = min(alocacao, key=lambda x: x["peso"])

        return {
            "patrimonio": dados_alocacao["patrimonio"],
            "mais_concentrado": {
                "ticker": mais_concentrado["ticker"],
                "peso": mais_concentrado["peso"]
            },
            "menos_representativo": {
                "ticker": menos_representativo["ticker"],
                "peso": menos_representativo["peso"]
            },
            "sugestao_aporte": menos_representativo["ticker"]
        }

    def metas(self):
        from app.config.metas import META_PATRIMONIO

        resumo = self.resumo()
        atual = resumo["patrimonio"]

        progresso = round((atual / META_PATRIMONIO) * 100, 2)
        falta = round(META_PATRIMONIO - atual, 2)

        return {
            "meta_patrimonio": META_PATRIMONIO,
            "atual": atual,
            "progresso": progresso,
            "falta": falta
        }