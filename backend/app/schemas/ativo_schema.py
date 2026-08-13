from pydantic import BaseModel


class PosicaoSchema(BaseModel):
    ticker: str
    quantidade: int
    preco: float
    variacao: float
    total: float