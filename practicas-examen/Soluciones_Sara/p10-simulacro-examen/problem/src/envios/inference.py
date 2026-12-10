"""Inferencia: de un EnvioEntrada validado a un PrediccionSalida validado (B4)."""
from envios.data.features import preparar_fila
from envios.model.cargador import ModeloCargado, cargar_modelo
from envios.schemas import EnvioEntrada, PrediccionSalida

UMBRAL_RIESGO = 0.35
UMBRAL_RETRASO = 0.65


def clasificar_nivel(probabilidad: float) -> str:
    """Devuelve "a_tiempo" si p < 0.35, "riesgo" si p < 0.65 y "retraso_probable" en el resto."""
    # TODO B4a
    if probabilidad < UMBRAL_RIESGO:
        nivel = "a_tiempo"
    elif probabilidad < UMBRAL_RETRASO:
        nivel = "riesgo"
    else: 
        nivel = "retraso_probable"
    return nivel


def predecir(entrada: EnvioEntrada, modelo: ModeloCargado | None = None) -> PrediccionSalida:
    """Probabilidad de retraso y nivel. Si no se pasa `modelo`, se carga el de disco."""
    # TODO B4b: usa preparar_fila(...) con los datos de la entrada y la
    #   probabilidad de la clase 1 (retraso). Redondea a 4 decimales.
    fila = preparar_fila(entrada.model_dump())
    if modelo is None:
        modelo = cargar_modelo()
    modelo_entrenado = modelo.modelo
    modelo_version = modelo.version
    probabilida_retraso = round(float(modelo_entrenado.predict_proba(fila)[0][1]), 4)
    nivel = clasificar_nivel(probabilida_retraso)
    return PrediccionSalida(
        probabilidad_retraso=probabilida_retraso,
        nivel=nivel,
        version_modelo=modelo_version
    )