from pydantic import BaseModel
from app.schemas.ativo_schema import PosicaoSchema


class ResumoCarteiraSchema(BaseModel):
    patrimonio: float
    total_ativos: int
    posicoes: list[PosicaoSchema]