"""Validación de los datos que entran y salen de la API (Pydantic)."""

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints

TextoNoVacio = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class SolicitudAnalisis(BaseModel):
    """Lo que envía el cliente a POST /analizar."""

    # Quita los espacios de los extremos ANTES de comprobar la longitud.
    model_config = ConfigDict(str_strip_whitespace=True)

    perfil: str = Field(min_length=30, max_length=10000)
    vacante: str = Field(min_length=30, max_length=10000)


class AnalisisIA(BaseModel):
    """Lo que tiene que devolver el modelo de IA."""

    # strict=True: solo acepta un entero de verdad, no "72" ni 72.0.
    compatibilidad: int = Field(strict=True, ge=0, le=100)
    justificacion: TextoNoVacio
    mejoras: list[TextoNoVacio] = Field(min_length=3, max_length=3)


class RespuestaAnalisis(AnalisisIA):
    """Lo que devuelve la API: el análisis más el indicador de éxito."""

    exito: bool
