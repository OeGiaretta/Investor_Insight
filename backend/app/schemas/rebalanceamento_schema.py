from pydantic import BaseModel


class PosicaoRebalanceamentoSchema(BaseModel):
    ticker: str
    peso: float


class RebalanceamentoSchema(BaseModel):
    patrimonio: float
    mais_concentrado: PosicaoRebalanceamentoSchema
    menos_representativo: PosicaoRebalanceamentoSchema
    sugestao_aporte: str