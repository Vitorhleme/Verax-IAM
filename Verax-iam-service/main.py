# main.py

from fastapi import FastAPI
from app.api.v1.endpoints import auth, users # Importando o novo router de usuários

app = FastAPI(
    title="Verax IAM - Serviço de Identidade",
    description="O serviço central de autenticação e gerenciamento de usuários para o ecossistema Verax.",
    version="1.0.0"
)

# Inclui o router de autenticação
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Autenticação"])

# Inclui o router de usuários
app.include_router(users.router, prefix="/api/v1/users", tags=["Usuários"])

@app.get("/")
def read_root():
    return {"message": "Bem-vindo ao Verax IAM Service"}