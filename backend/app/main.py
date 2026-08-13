from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import router
from app.core.carteira import CarteiraService
from app.database.session import criar_tabelas, historico_hoje_existe


@asynccontextmanager
async def lifespan(app: FastAPI):
    criar_tabelas()

    if not historico_hoje_existe():
        carteira = CarteiraService()
        carteira.salvar_historico()
        print("[Investor Insight] Snapshot diário salvo automaticamente.")
    else:
        print("[Investor Insight] Snapshot de hoje já existe.")

    yield


app = FastAPI(
    title="Investor Insight API",
    lifespan=lifespan
)

app.include_router(router, prefix="/api")


@app.get("/")
def home():
    return {
        "mensagem": "Investor Insight API online"
    }