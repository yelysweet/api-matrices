from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from app.routers import auth, matrices, usuarios

app = FastAPI(title="API Multiplicacion de Matrices")

app.include_router(auth.router)
app.include_router(matrices.router)
app.include_router(usuarios.router)


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def inicio():
    return (Path(__file__).parent / "static" / "index.html").read_text(encoding="utf-8")
