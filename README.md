# API Multiplicacion de Matrices

Link publico: https://TU-APP.vercel.app

## Endpoints
- POST /login -> devuelve el token
- POST /multiplica -> multiplica dos matrices (necesita token)
- GET /credenciales -> datos del usuario (necesita token)

Usuarios de prueba: admin / admin123, random / random123 y adrian / adrian123

## Ejecutar en local
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Crear un archivo `.env` con `DATABASE_URL` y `SECRET_KEY` (ver `.env.example`).

## Despliegue
- Base de datos: PostgreSQL en Neon
- API: Vercel
