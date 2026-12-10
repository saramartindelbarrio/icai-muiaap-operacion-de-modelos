"""Carga del modelo entrenado (TU)."""

from pathlib import Path
from functools import lru_cache

import joblib

from reservas.config import RUTA_MODELO


# TODO: el modelo debe cargarse UNA sola vez y reutilizarse en las siguientes
#   llamadas (cargarlo en cada prediccion es lento). Investiga
#   functools.lru_cache y aplicalo como decorador a esta funcion.
#   Comprobacion: tests/test_cargador.py::test_el_modelo_se_carga_una_sola_vez
@lru_cache(maxsize=1)
def cargar_modelo(ruta: Path = RUTA_MODELO):
    """Carga el joblib una sola vez y reutiliza el mismo objeto en las siguientes llamadas."""
    # TODO: si el fichero no existe, lanza FileNotFoundError con un mensaje que
    #   diga como generarlo ("uv run entrenar"). Si existe, cargalo con joblib.
    #   Comprobacion: tests/test_cargador.py::test_ruta_inexistente_da_un_error_claro
    ruta = Path(ruta)
    if not ruta.exists():
        raise FileNotFoundError(f"No existe el modelo en {ruta}. Ejecuta  'uv run entrenar' ")
    return joblib.load(ruta)
#
#@lru_cache(maxsize=1) es un decorador que guarda en memoria el resultado de una función para reutilizarlo cuando se llama con los mimso argumentos
# el 1 significa que queremos almacenar como máximo un resultado en la caché