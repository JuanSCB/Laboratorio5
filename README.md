# Predicciones de Partidos (Flask + PostgreSQL + Docker)

Este repositorio contiene una aplicación web en Python/Flask organizada en una arquitectura de 3 capas (Presentación — Servicios — Acceso a Datos) que permite cargar partidos (desde una API pública o simulada) y registrar predicciones.

**Estructura principal**
- `app/` - código de la aplicación
  - `models/` - modelos SQLAlchemy
  - `repositories/` - repositorios (Repository pattern)
  - `services/` - lógica de negocio y validaciones
  - `routes/` - rutas Flask (views)
  - `templates/` - vistas HTML con Bootstrap
- `run.py` - entrypoint para desarrollo
- `Dockerfile`, `docker-compose.yml` - para despliegue con Docker
- `.env.example` - variables de entorno ejemplo

Variables importantes (ver `.env.example`):
- `DATABASE_URL` — cadena de conexión SQLAlchemy (ej: `postgresql+psycopg2://postgres:postgres@db:5432/predicciones_db`)
- `API_MATCHES_URL` — (opcional) URL que devuelva JSON con partidos; si no se define se usan partidos simulados
- `SECRET_KEY` — clave de Flask

Requisitos
- Docker y Docker Compose (recomendado)
- Python 3.11+ (si ejecutas local sin Docker)

Instalación y ejecución local (sin Docker)

1. Crear y activar entorno virtual:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1   # PowerShell
venv\Scripts\activate.bat    # cmd.exe
```

2. Instalar dependencias:

```powershell
pip install -r requirements.txt
```

3. Variable de entorno (ejemplo rápido con SQLite local):

PowerShell:
```powershell
$env:DATABASE_URL = "sqlite:///dev.db"
python run.py
```

cmd.exe:
```cmd
set DATABASE_URL=sqlite:///dev.db
python run.py
```

La aplicación quedará disponible en http://127.0.0.1:5000/ (modo desarrollo). Las tablas se crean automáticamente y, al primer request, se cargan partidos (desde `API_MATCHES_URL` o simulados).

Ejecución con Docker Compose (PostgreSQL 15)

1. Copiar ejemplo de variables si quieres personalizar:

```bash
cp .env.example .env
```

2. Levantar servicios:

```bash
docker compose up --build
```

3. Acceder en http://localhost:8000/

Parar y limpiar:

```bash
docker compose down
```

Notas sobre la base de datos
- El contenedor `db` ejecuta PostgreSQL 15. La app usa `DATABASE_URL` para conectar.
- No se usan migraciones (Alembic) en este ejemplo: las tablas se crean con `Base.metadata.create_all()` en la inicialización.

Endpoints y vistas
- `/` — Lista de partidos (plantilla `templates/index.html`).
- `/predicciones` — Lista de predicciones (`templates/predicciones.html`).
- `/prediccion/new/<id>` — Formulario para registrar una predicción (`templates/new_prediction.html`).

Reglas de negocio importantes
- Una predicción debe contener: `partido_id`, `ganador` ("local", "visitante" o "empate"), `goles_local`, `goles_visitante`.
- Se validan existencia del partido, ganador válido y goles >= 0.

Personalizar carga de partidos
- Define `API_MATCHES_URL` apuntando a una API que retorne JSON con objetos que tengan `equipo_local`, `equipo_visitante`, `fecha` (ISO) y `estadio`.

Desarrollo y debug
- Para desarrollo rápido puedes usar `python run.py` (debug True en `run.py`).
- Para producción se empaqueta con Gunicorn (Dockerfile ya lo usa).

Contacto y próximos pasos
- Si quieres, puedo:
  - añadir migraciones con Alembic;
  - integrar autenticación básica;
  - implementar tests unitarios/integración.

Archivo creado en `README.md`."# Laboratorio5" 
