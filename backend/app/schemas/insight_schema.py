from pydantic import BaseModel


class InsightSchema(BaseModel):
    patrimonio: float
    maior_posicao: str
    maior_alta: str
    maior_queda: str
    melhor_variacao: float
    pior_variacao: float