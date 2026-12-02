"""Lector de QR de la puerta de ingreso: webcam -> OpenCV -> API del servidor."""
import time
import unicodedata

import cv2

import sonidos
from api import registrar_entrada
from config import CAMARA_INDEX, PUERTA_ID, SEGUNDOS_ANTIRREBOTE

VERDE = (0, 160, 0)
ROJO = (0, 0, 220)
NARANJA = (0, 140, 255)
SEGUNDOS_MENSAJE = 3
SEGUNDOS_REINTENTO = 2


def sin_tildes(texto):
    """OpenCV no dibuja tildes ni ñ; las reemplaza por letras simples."""
    normalizado = unicodedata.normalize("NFD", texto)
    return "".join(c for c in normalizado if unicodedata.category(c) != "Mn")


def interpretar(respuesta):
    """
    Convierte la respuesta del servidor en (mensaje, color, procesado).
    `procesado` es False cuando hubo un fallo temporal y conviene reintentar.
    """
    estado = respuesta.get("estado")
    nombre = sin_tildes(respuesta.get("nombre", ""))

    if estado == "registrado":
        sonidos.exito()
        tardanza = respuesta["minutos_tardanza"]
        if tardanza > 0:
            return f"Bienvenido {nombre} (tardanza: {tardanza} min)", VERDE, True
        return f"Bienvenido {nombre}", VERDE, True

    if estado == "duplicado":
        sonidos.error()
        return f"{nombre}: ya registrado hoy", ROJO, True

    if estado == "invalido":
        sonidos.error()
        return "QR no valido", ROJO, True

    sonidos.error()
    if estado == "sin_conexion":
        return "Sin conexion con el servidor", NARANJA, False
    if estado == "clave_invalida":
        return "API key invalida: revisar .env", NARANJA, False
    return "Error del servidor", NARANJA, False


def leer_qr(detector, frame):
    """Devuelve el texto del QR del frame, o '' si no hay ninguno legible."""
    try:
        codigo, _, _ = detector.detectAndDecode(frame)
        return codigo
    except cv2.error:
        return ""


def dibujar_mensaje(frame, mensaje, color):
    cv2.rectangle(frame, (0, 0), (frame.shape[1], 50), color, -1)
    cv2.putText(frame, mensaje, (10, 33), cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (255, 255, 255), 2)


def main():
    camara = cv2.VideoCapture(CAMARA_INDEX)
    if not camara.isOpened():
        print("No se pudo abrir la camara.")
        return

    detector = cv2.QRCodeDetector()
    ultimo_codigo = None
    ultima_lectura = 0.0
    mensaje, color, mensaje_hasta = "", VERDE, 0.0

    print(f"Puerta N°{PUERTA_ID} activa. Presiona 'q' para salir.")

    while True:
        ok, frame = camara.read()
        if not ok:
            break

        codigo = leer_qr(detector, frame)
        ahora = time.time()

        es_nuevo = codigo != ultimo_codigo or ahora - ultima_lectura > SEGUNDOS_ANTIRREBOTE
        if codigo and es_nuevo:
            mensaje, color, procesado = interpretar(registrar_entrada(codigo))
            ahora = time.time()  # la llamada a la red pudo tardar
            mensaje_hasta = ahora + SEGUNDOS_MENSAJE
            ultimo_codigo = codigo
            # Si falló la red, se permite reintentar pronto con el mismo QR
            ultima_lectura = ahora if procesado else ahora - SEGUNDOS_ANTIRREBOTE + SEGUNDOS_REINTENTO
            print(mensaje)

        if ahora < mensaje_hasta:
            dibujar_mensaje(frame, mensaje, color)

        cv2.imshow(f"Puerta N°{PUERTA_ID}", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camara.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()