from pydantic import BaseModel, Field


class AporteRequestSchema(BaseModel):
    valor: float = Field(..., gt=0, description="Valor do aporte")


class AporteResponseSchema(BaseModel):
    valor_aporte: float
    ativo_sugerido: str
    peso_atual: float
    motivo: str