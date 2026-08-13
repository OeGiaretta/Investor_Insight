from pydantic import BaseModel


class DashboardExecutivoSchema(BaseModel):
    patrimonio: float
    total_ativos: int
    maior_alta: str
    maior_queda: str
    maior_posicao: str
    progresso_meta: float
    sugestao_aporte: str