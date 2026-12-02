"""Comunicación con la API del servidor."""
import requests

from config import API_KEY, PUERTA_ID, SERVIDOR_URL, TIMEOUT_SEGUNDOS

URL_REGISTRO = f"{SERVIDOR_URL}/api/asistencias/registro"


def registrar_entrada(codigo_qr):
    """
    Envía el QR al servidor y devuelve su respuesta como diccionario.
    Si no hay conexión o el servidor falla, devuelve un estado de error
    en lugar de lanzar una excepción, para que el lector siga funcionando.
    """
    try:
        respuesta = requests.post(
            URL_REGISTRO,
            json={"codigo_qr": codigo_qr, "puerta_id": PUERTA_ID},
            headers={"x-api-key": API_KEY},
            timeout=TIMEOUT_SEGUNDOS,
        )
    except requests.RequestException:
        return {"estado": "sin_conexion"}

    if respuesta.status_code == 401:
        return {"estado": "clave_invalida"}
    if respuesta.status_code != 200:
        return {"estado": "error_servidor"}
    return respuesta.json()