from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

from app.config import ALGORITHM, SECRET_KEY, TOKEN_MINUTOS


def verificar_password(password, password_hash):
    return bcrypt.checkpw(password.encode(), password_hash.encode())


def crear_token(usuario_id):
    expira = datetime.now(timezone.utc) + timedelta(minutes=TOKEN_MINUTOS)
    return jwt.encode({"sub": str(usuario_id), "exp": expira}, SECRET_KEY, algorithm=ALGORITHM)


def leer_token(token):
    datos = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    return int(datos["sub"])
