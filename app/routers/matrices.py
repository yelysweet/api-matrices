from fastapi import APIRouter, Depends

from app.dependencies import get_usuario_actual
from app.schemas import MatricesRequest

router = APIRouter(tags=["Matrices"])


def multiplicar(a, b):
    resultado = []
    for i in range(len(a)):
        fila = []
        for j in range(len(b[0])):
            suma = 0
            for k in range(len(b)):
                suma += a[i][k] * b[k][j]
            fila.append(suma)
        resultado.append(fila)
    return resultado


@router.post("/multiplica", dependencies=[Depends(get_usuario_actual)])
def multiplica(datos: MatricesRequest):
    return {"resultado": multiplicar(datos.matriz_a, datos.matriz_b)}
