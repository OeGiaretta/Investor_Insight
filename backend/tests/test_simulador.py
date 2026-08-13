from app.core.simulador import SimuladorService


def test_simulador_retorna_ativo_sugerido():
    simulador = SimuladorService()
    resultado = simulador.simular_aporte(200)

    assert resultado["valor_aporte"] == 200
    assert "ativo_sugerido" in resultado
    assert isinstance(resultado["ativo_sugerido"], str)