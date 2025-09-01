# FastAPI App (SQLite)

## Quick Start
Clonar el repositorio o copiar el proyecto:

git clone <https://github.com/Sebasmor2/s12-bdr>
cd proyecto_fastapi_bd


Crear y activar entorno virtual:

python -m venv .venv
source .venv/bin/activate   Linux/Mac
.venv\Scripts\activate      Windows


Instalar dependencias:

pip install -r requirements.txt


Ejecutar el servidor de desarrollo:

uvicorn main:app --reload


Abrir en el navegador:

http://127.0.0.1:8000/docs