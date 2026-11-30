# Nota de versionado de la API

- La API pasa a `2.0.0` porque ahora exige una clave para llamar a `POST /v1/predictions`.
- El front de S7 hacía esa llamada sin clave y ahora recibiría un `401`, así que el cambio rompe la compatibilidad y requiere una versión mayor.
- En el cliente HTTP del front añadiría la cabecera `X-API-Key` a cada petición de predicción.
- Usaría una clave del cliente `front` con el permiso `predict`.
- Guardaría esa clave en una variable de entorno del servidor de Streamlit, como `WINE_API_KEY`, y el cliente HTTP la leería al iniciarse.
- En desarrollo cargaría la variable desde un `.env` local excluido de Git y mantendría la clave en el servidor, fuera del código y del navegador.
