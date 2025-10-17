# app/schemas/token.py

from pydantic import BaseModel

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    # --- CORREÇÃO APLICADA AQUI ---
    # Alteramos de 'email' para 'sub', que é o campo padrão do JWT para o identificador do usuário.
    sub: str | None = None
    # -----------------------------