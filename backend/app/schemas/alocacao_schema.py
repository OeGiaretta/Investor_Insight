from pydantic import BaseModel


class ItemAlocacaoSchema(BaseModel):
    ticker: str
    total: float
    peso: float


class AlocacaoSchema(BaseModel):
    patrimonio: float
    alocacao: list[ItemAlocacaoSchema]