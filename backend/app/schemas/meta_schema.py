from pydantic import BaseModel


class MetaPatrimonioSchema(BaseModel):
    meta_patrimonio: float
    atual: float
    progresso: float
    falta: float