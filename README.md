# Asistente de Validación y Mejora de CV

API hecha con FastAPI que recibe el perfil profesional de un candidato y la descripción de una vacante, calcula su compatibilidad con ayuda de la IA (Google Gemini) y sugiere 3 mejoras puntuales.

## Requisitos

- Git
- Python 3.11
- Docker (solo para ejecutarlo en contenedor)
- Una clave de la API de Gemini (tiene nivel gratuito)

## Instalación

```bash
git clone https://github.com/maurelfabian23/cv-validator.git
cd cv-validator
python3.11 -m venv venv
source venv/bin/activate          # En Windows: venv\Scripts\activate
pip install -r requirements.txt
```

En Windows, si `python3.11` no existe, usa `py -3.11 -m venv venv`.

## Configurar la clave

1. Crea una clave en [Google AI Studio](https://aistudio.google.com/apikey).
2. Copia el archivo de ejemplo:

   ```bash
   cp .env.example .env          # En Windows: copy .env.example .env
   ```

3. Rellena `.env`, sin comillas:

   ```
   AI_API_KEY=tu_clave
   AI_MODEL=gemini-3.5-flash-lite
   ```

El archivo `.env` está en `.gitignore` y `.dockerignore`: no se sube a GitHub ni se copia en la imagen.

## Ejecución local

```bash
uvicorn app.main:app --reload
```

Abre <http://127.0.0.1:8000>; redirige a la documentación interactiva (`/docs`), donde se pueden probar los endpoints.

En GitHub Codespaces, abre el puerto 8000 desde la pestaña **Ports**.

## Ejecución con Docker

```bash
docker build -t api-ia-proyecto .
docker run -d --name mi-servidor-ia -p 8000:8000 --env-file .env api-ia-proyecto
docker logs mi-servidor-ia
```

Para detener y borrar el contenedor:

```bash
docker rm -f mi-servidor-ia
```

Si cambias el código, borra el contenedor y repite `docker build` y `docker run`.

## Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/health` | Indica que el servicio está activo |
| POST | `/analizar` | Compara un perfil con una vacante |
| GET | `/` | Redirige a `/docs` |

`perfil` y `vacante` son obligatorios y deben tener entre 30 y 10000 caracteres (sin contar los espacios de los extremos).

### Ejemplo

Petición (en Linux, macOS o Codespaces):

```bash
curl -X POST http://127.0.0.1:8000/analizar \
  -H "Content-Type: application/json" \
  -d '{
    "perfil": "Estudiante de Ingenieria Informatica con experiencia en Python y SQL.",
    "vacante": "Se busca desarrollador backend junior con Python, FastAPI y Docker."
  }'
```

Respuesta (el contenido cambia según la IA):

```json
{
  "compatibilidad": 70,
  "justificacion": "Tiene experiencia en Python y SQL, pero no menciona FastAPI ni Docker.",
  "mejoras": [
    "Crear un proyecto práctico con FastAPI.",
    "Aprender a empaquetar una aplicación con Docker.",
    "Detallar en el CV los proyectos hechos con Python y SQL."
  ],
  "exito": true
}
```

### Errores

| Código | Motivo |
|---|---|
| 422 | Entrada inválida |
| 502 | La IA falló, tardó demasiado (más de 30 s de espera) o respondió algo inválido |
| 503 | Falta `AI_API_KEY` o `AI_MODEL` |

## Pruebas

```bash
pytest
```

Las pruebas simulan la IA: no necesitan clave ni conexión. La aplicación siempre usa la IA real.

## Estructura

```
├── app/
│   ├── __init__.py      # marca app como paquete de Python
│   ├── main.py          # rutas HTTP
│   ├── schemas.py       # validación con Pydantic
│   └── ai_service.py    # prompt y conexión con la IA
├── tests/test_api.py    # pruebas
├── pytest.ini           # configuración de las pruebas
├── requirements.txt     # dependencias con versión fija
├── Dockerfile           # imagen del servicio
├── .env.example         # variables necesarias, sin valores
├── .dockerignore
└── .gitignore
```

## Privacidad y limitaciones

- El perfil y la vacante se envían a Google Gemini. En el nivel gratuito, Google puede usar ese contenido para mejorar sus productos: **usa datos ficticios y no envíes currículums reales**.
- La puntuación es una orientación generada por IA, no una decisión de selección.
- La API no tiene autenticación ni límite de peticiones: está pensada para uso local o académico.
