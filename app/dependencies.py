import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Usuario
from app.security import leer_token

seguridad = HTTPBearer(auto_error=False)


def get_usuario_actual(
    credenciales: HTTPAuthorizationCredentials = Depends(seguridad),
    db: Session = Depends(get_db),
):
    if credenciales is None:
        raise HTTPException(status_code=401, detail="Token no enviado")

    try:
        usuario_id = leer_token(credenciales.credentials)
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Token invalido o expirado")

    usuario = db.get(Usuario, usuario_id)
    if usuario is None:
        raise HTTPException(status_code=401, detail="Usuario no encontrado")
    return usuario
