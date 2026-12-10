"""Contratos de entrada y salida del modelo (TU).

Las reglas de cada campo estan en la tabla del enunciado.
"""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

MAX_HUESPEDES = 6


class ReservaEntrada(BaseModel):
    """Datos de una reserva que recibe el modelo."""
    # TODO 1: rechazar campos que no existan en el contrato. Investiga
    #   model_config = ConfigDict(...) y la opcion `extra`.
    #   Comprobacion: test_schemas.py::test_campo_inventado_se_rechaza
    model_config = ConfigDict(extra="forbid")

    # TODO 2: los 8 campos con su tipo y sus rangos usando Field(ge=, gt=, le=).
    #   `canal` solo admite "web", "agencia" o "telefono": usa Literal.
    #   Los nombres deben coincidir con VARIABLES (data/features.py).
    #   Comprobacion: test_schemas.py::test_valores_fuera_de_rango y test_los_limites_son_validos
    antelacion_dias: int = Field(ge=0, le=365)
    noches: int = Field(ge=1, le=30)
    adultos: int = Field(ge=1, le=4)
    ninos: int = Field(ge=0, le=4)
    precio_noche: float = Field(gt=0, le=1000)
    canal: Literal["web", "agencia", "telefono"]
    #luego tengo que aceptar mayusculas y espacios
    cancelaciones_previas: int = Field(ge=0, le=10)
    peticiones_especiales: int = Field(ge=0, le=5)
    # TODO 3: normalizar `canal` antes de validarlo. Usa field_validator
    #   en modo "before" para quitar espacios y pasar a minusculas.
    #   Comprobacion: test_schemas.py::test_canal_se_normaliza
    @field_validator("canal", mode="before")
    @classmethod
    def normalizar_canal(cls, value):
        if isinstance(value, str):
            return value.strip().lower()
        return value

    # TODO 4: valida que adultos + ninos no supere MAX_HUESPEDES con un
    #   model_validator en modo "after". Devuelve self si es valido.
    #   Comprobacion: test_schemas.py::test_capacidad_*
    @model_validator(mode="after")
    def validar_capacidad(self):
        huespedes = self.adultos + self.ninos
        if huespedes > MAX_HUESPEDES:
            raise ValueError(f"La suma de adultos y niños no puede superar el máximo de 6 huespedes")
        return self

class PrediccionSalida(BaseModel):
    """Respuesta del modelo."""

    # TODO 5: define la probabilidad entre 0 y 1 y el riesgo como Literal.
    #   Comprobacion: test_schemas.py::test_salida_*
    probabilidad_cancelacion: float = Field(ge=0, le=1)
    riesgo: Literal["bajo", "medio", "alto"]


