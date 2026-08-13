from app.core.carteira import CarteiraService


def test_resumo_retorna_patrimonio():
    carteira = CarteiraService()
    resumo = carteira.resumo()

    assert "patrimonio" in resumo
    assert resumo["patrimonio"] > 0


def test_resumo_tem_posicoes():
    carteira = CarteiraService()
    resumo = carteira.resumo()

    assert len(resumo["posicoes"]) > 0


def test_insights_retorna_maior_alta():
    carteira = CarteiraService()
    insights = carteira.insights()

    assert "maior_alta" in insights
    assert isinstance(insights["maior_alta"], str)


def test_alocacao_soma_aproximadamente_100():
    carteira = CarteiraService()
    dados = carteira.alocacao()

    soma = sum(item["peso"] for item in dados["alocacao"])

    assert 99 <= soma <= 101