"""Avisos sonoros de la puerta (solo Windows; en otros sistemas no suena)."""
import threading

try:
    import winsound
except ImportError:  # Linux / Mac
    winsound = None

NOTAS_EXITO = [(1000, 150), (1400, 200)]
NOTAS_ERROR = [(300, 450)]


def _tocar(notas):
    if winsound is None:
        return
    for frecuencia, duracion in notas:
        winsound.Beep(frecuencia, duracion)


def _en_segundo_plano(notas):
    # Beep bloquea; en un hilo aparte la cámara no se congela
    threading.Thread(target=_tocar, args=(notas,), daemon=True).start()


def exito():
    _en_segundo_plano(NOTAS_EXITO)


def error():
    _en_segundo_plano(NOTAS_ERROR)