import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from .routers import auth, books

load_dotenv()
origins = [o.strip() for o in os.getenv("CORS_ORIGINS", "").split(",") if o.strip()] or ["*"]

app = FastAPI(
    title="Semana 12 - Aplicación Web con FastAPI",
    description="API para gestionar usuarios y libros con seguridad JWT, validación y roles.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(books.router)

@app.get("/", tags=["estado"], summary="Estado del servidor")
def health():
    return {"ok": True}
