from fastapi import APIRouter, Depends

from app.dependencies import get_usuario_actual
from app.schemas import UsuarioResponse

router = APIRouter(tags=["Usuarios"])


@router.get("/credenciales", response_model=UsuarioResponse)
def credenciales(usuario=Depends(get_usuario_actual)):
    return usuario
