from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Permitir que el frontend (otro puerto) llame al backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # para prueba; en real se restringe
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class NombreIn(BaseModel):
    nombre: str

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/saludo")
def saludo(payload: NombreIn):
    nombre = payload.nombre.strip()
    if not nombre:
        return {"mensaje": "Escribe un nombre 🙂"}
    return {"mensaje": f"Hola, {nombre} 👋"}
