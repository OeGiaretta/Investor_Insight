from pydantic import BaseModel


class RelatorioDiarioSchema(BaseModel):
    data: str
    patrimonio: float
    maior_alta: str
    maior_queda: str
    progresso_meta: float
    mensagem: str