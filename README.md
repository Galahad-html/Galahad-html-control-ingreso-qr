# Sistema de Control de Ingreso con QR

Sistema para registrar la asistencia del personal mediante códigos QR. Consta de un servidor central en Docker (MySQL + Web Node.js + phpMyAdmin) y un lector en Python que usa la cámara web de cada puerta.

---

## Cómo funciona

1. En cada puerta se ejecuta `lector-qr/lector.py` (Python + OpenCV).
2. Al detectar un QR, el lector envía el código al servidor mediante `POST /api/asistencias/registro` autenticado con `x-api-key`.
3. El servidor valida el trabajador y la puerta, toma la fecha y hora directamente de MySQL, calcula la tardanza según la tolerancia configurada y guarda la asistencia (máximo una entrada por día por trabajador).
4. En el panel web (`http://localhost:3000`) se visualizan los ingresos del día, se gestionan trabajadores/QRs y se exportan reportes en Excel y PDF.

---

## Requisitos

* Docker Desktop
* Python 3.10+ y una cámara web (para la PC de cada puerta)

---

## Puesta en marcha

### 1. Configurar el servidor (Docker)
Copia `.env.example` como `.env` en la raíz del proyecto y define tus claves (asegúrate de recordar `PUERTAS_API_KEY`). Luego levanta los contenedores:

```bash
docker compose up -d --build
```

Accesos:
* **Panel Web:** `http://localhost:3000`
* **phpMyAdmin:** `http://localhost:8080`

### 2. Iniciar sesión por primera vez
Al arrancar el servidor se crea automáticamente el usuario administrador por defecto:
* **Correo:** `admin@empresa.com`
* **Contraseña:** `Admin123!`

*(Para restablecer esta contraseña manualmente ejecuta: `docker compose exec web node src/scripts/crear-admin.js`)*

### 3. Configurar y ejecutar el lector QR (`lector-qr/`)
Copia `lector-qr/.env.example` como `lector-qr/.env` y configura:
* `SERVIDOR_URL`: `http://localhost:3000` (en la misma PC) o `http://<IP_DEL_SERVIDOR>:3000` (en red local, abriendo el puerto `3000` en el firewall del servidor).
* `API_KEY`: debe ser igual a `PUERTAS_API_KEY` del servidor.
* `PUERTA_ID`: `1` o `2` (según la puerta registrada en la BD).

Crea el entorno virtual, instala las dependencias e inicia la cámara:

```powershell
cd lector-qr
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python lector.py
```

*(Presiona `q` en la ventana de la cámara para salir).*

---

## Roles y funciones principales

* **Supervisor:** consulta Dashboard, historial de Asistencias y Reportes (Excel/PDF).
* **RRHH:** todo lo anterior + crear/editar trabajadores, activar/desactivar y ver/descargar su QR en PNG.
* **Admin:** acceso total + configurar los minutos de tolerancia de ingreso (por defecto `5` min).

---

## Datos iniciales de prueba (`database/init.sql`)

* **Puertas:** `Puerta N°1` (ID `1`) y `Puerta N°2` (ID `2`).
* **Trabajadores demo** (imágenes listas en `lector-qr/qr_generados/`):
  * `QR-0001-DEMO` — Ana Quispe Rojas (`08:00`)
  * `QR-0002-DEMO` — Luis Mendoza Vega (`08:00`)
  * `QR-0003-DEMO` — Carla Torres Díaz (`08:30`)

---

## Estructura básica

* `docker-compose.yml`: levanta `db` (MySQL 8.0), `web` (Node.js/Express en `:3000`) y `phpmyadmin` (`:8080`).
* `database/init.sql`: tablas (`usuarios`, `trabajadores`, `puertas`, `asistencias`, `configuracion`) y datos de prueba.
* `web/src/`: aplicación web MVC (rutas, controladores, modelos SQL, servicios de registro/exportación y vistas EJS).
* `lector-qr/`: cliente de puerta en Python (`lector.py`, `api.py`, `config.py`, `sonidos.py`).
