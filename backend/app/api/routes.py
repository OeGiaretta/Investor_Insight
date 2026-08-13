from fastapi import APIRouter
from fastapi.responses import FileResponse
from app.config.carteira import CARTEIRA
from app.services.mercado import Mercado

from app.core.carteira import CarteiraService
from app.core.dashboard import DashboardService
from app.core.relatorios import RelatorioService
from app.core.simulador import SimuladorService
from app.core.exportador import ExportadorService

from app.schemas.resumo_schema import ResumoCarteiraSchema
from app.schemas.insight_schema import InsightSchema
from app.schemas.alocacao_schema import AlocacaoSchema
from app.schemas.rebalanceamento_schema import RebalanceamentoSchema
from app.schemas.meta_schema import MetaPatrimonioSchema
from app.schemas.dashboard_schema import DashboardExecutivoSchema
from app.schemas.relatorio_schema import RelatorioDiarioSchema
from app.schemas.aporte_schema import (AporteRequestSchema, AporteResponseSchema)

router = APIRouter()

@router.get("/carteira")
def obter_carteira():
    return {
        "ativos": CARTEIRA,
        "total_ativos": len(CARTEIRA)
    }


@router.get("/mercado/{ticker}")
def obter_ativo(ticker: str):
    mercado = Mercado()
    return mercado.buscar(ticker.upper())


@router.get("/carteira/resumo", response_model=ResumoCarteiraSchema)
def resumo_carteira():
    carteira = CarteiraService()
    return carteira.resumo()

@router.get("/carteira/insights", response_model=InsightSchema)
def obter_insights():
    carteira = CarteiraService()
    return carteira.insights()

@router.post("/carteira/historico")
def salvar_historico():
    carteira = CarteiraService()
    return carteira.salvar_historico()

@router.get("/carteira/historico")
def obter_historico():
    carteira = CarteiraService()
    return carteira.obter_historico()

@router.get("/carteira/alocacao", response_model=AlocacaoSchema)
def obter_alocacao():
    carteira = CarteiraService()
    return carteira.alocacao()

@router.get("/dashboard")
def obter_dashboard():
    dashboard = DashboardService()
    return dashboard.dados()

@router.get("/carteira/evolucao")
def obter_evolucao():
    carteira = CarteiraService()
    return carteira.evolucao()

@router.get("/carteira/rebalanceamento", response_model=RebalanceamentoSchema)
def obter_rebalanceamento():
    carteira = CarteiraService()
    return carteira.rebalanceamento()

@router.get("/carteira/metas", response_model=MetaPatrimonioSchema)
def obter_metas():
    carteira = CarteiraService()
    return carteira.metas()

@router.get("/dashboard/executivo",response_model=DashboardExecutivoSchema)
def obter_dashboard_executivo():
    dashboard = DashboardService()
    return dashboard.executivo()

@router.get("/relatorios/diario",response_model=RelatorioDiarioSchema)
def obter_relatorio_diario():
    relatorio = RelatorioService()
    return relatorio.diario()

@router.get("/exportar/carteira")
def exportar_carteira():
    exportador = ExportadorService()
    arquivo = exportador.exportar_carteira_csv()

    return FileResponse(
        path=arquivo,
        filename="carteira.csv",
        media_type="text/csv"
    )

@router.post("/simulador/aporte", response_model=AporteResponseSchema)
def simular_aporte(dados: AporteRequestSchema):
    simulador = SimuladorService()
    return simulador.simular_aporte(dados.valor)

