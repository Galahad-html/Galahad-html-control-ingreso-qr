"""Configuración del lector, leída desde variables de entorno (.env)."""
import os

from dotenv import load_dotenv

load_dotenv()

SERVIDOR_URL = os.getenv("SERVIDOR_URL", "http://localhost:3000").rstrip("/")
API_KEY = os.getenv("API_KEY", "")
PUERTA_ID = int(os.getenv("PUERTA_ID", "1"))
CAMARA_INDEX = int(os.getenv("CAMARA_INDEX", "0"))
SEGUNDOS_ANTIRREBOTE = int(os.getenv("SEGUNDOS_ANTIRREBOTE", "5"))
TIMEOUT_SEGUNDOS = int(os.getenv("TIMEOUT_SEGUNDOS", "3"))