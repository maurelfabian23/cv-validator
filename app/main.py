"""Rutas HTTP de la API."""

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse

from app.ai_service import ErrorConfiguracion, ErrorIA, analizar_cv
from app.schemas import RespuestaAnalisis, SolicitudAnalisis

load_dotenv()  # Carga el archivo .env (si existe) en las variables de entorno.

app = FastAPI(title="Asistente de Validación y Mejora de CV")


@app.get("/", include_in_schema=False)
def inicio():
    # Comodidad: al abrir la raíz se va directamente a la documentación.
    return RedirectResponse(url="/docs")


@app.get("/health")
def health():
    return {"status": "online", "framework": "FastAPI"}


@app.post("/analizar", response_model=RespuestaAnalisis)
async def analizar(solicitud: SolicitudAnalisis):
    try:
        analisis = await analizar_cv(solicitud.perfil, solicitud.vacante)
    except ErrorConfiguracion:
        raise HTTPException(status_code=503, detail="El servicio de IA no está configurado.")
    except ErrorIA:
        raise HTTPException(status_code=502, detail="No se pudo obtener el análisis de la IA.")
    return RespuestaAnalisis(exito=True, **analisis.model_dump())
