from pydantic import BaseModel, ConfigDict, model_validator


class LoginRequest(BaseModel):
    username: str
    password: str


class UsuarioResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str


class MatricesRequest(BaseModel):
    matriz_a: list[list[float]]
    matriz_b: list[list[float]]

    @model_validator(mode="after")
    def validar(self):
        a = self.matriz_a
        b = self.matriz_b

        if not a or not b or not a[0] or not b[0]:
            raise ValueError("Las matrices no pueden estar vacias")

        if any(len(fila) != len(a[0]) for fila in a):
            raise ValueError("Todas las filas de la matriz A deben tener el mismo tamaño")
        if any(len(fila) != len(b[0]) for fila in b):
            raise ValueError("Todas las filas de la matriz B deben tener el mismo tamaño")

        if len(a[0]) != len(b):
            raise ValueError("Matrices incompatibles: las columnas de A deben ser iguales a las filas de B")
        return self
