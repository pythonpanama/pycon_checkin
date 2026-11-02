# Lector de check-in PyCon Panamá: lee el QR por UART y lo envía a la Edge Function.
import gc
import time

import network
import requests
from machine import WDT, Pin, UART, reset

import config

# Cuánto tiempo queda encendido el LED con el resultado (no bloquea la siguiente lectura).
LED_MS = 2500
# Ventana en la que se ignora el mismo código si sigue frente al lector.
REPETIDO_MS = 5000
HEX = "0123456789abcdef"

rojo = Pin(config.LED_ROJO, Pin.OUT)
verde = Pin(config.LED_VERDE, Pin.OUT)
azul = Pin(config.LED_AZUL, Pin.OUT)
zumbador = Pin(config.ZUMBADOR, Pin.OUT)
lector = UART(1, baudrate=config.UART_BAUDIOS, rx=config.UART_RX, tx=config.UART_TX, rxbuf=512)
wlan = network.WLAN(network.STA_IF)

COLORES = {
    "nuevo": (0, 1, 0),
    "repetido": (1, 1, 0),
    "no_valido": (1, 0, 0),
    "error": (1, 0, 1),
    "sin_conexion": (0, 0, 1),
    "conectando": (1, 1, 1),
}
PITIDOS = {
    "nuevo": [120],
    "repetido": [80, 80],
    "no_valido": [600],
    "error": [300, 300],
    "sin_conexion": [80, 80, 80],
}


def led(estado):
    r, v, a = COLORES.get(estado, (0, 0, 0))
    rojo.value(r)
    verde.value(v)
    azul.value(a)


def senal(estado):
    led(estado)
    for ms in PITIDOS.get(estado, []):
        zumbador.on()
        time.sleep_ms(ms)
        zumbador.off()
        time.sleep_ms(80)


def reposo():
    # En reposo el LED queda azul si no hay red, para que el voluntario lo note antes de escanear.
    led(None if wlan.isconnected() else "sin_conexion")


def conectar_wifi(esperar_s):
    wlan.active(True)
    if wlan.isconnected():
        return True
    try:
        wlan.connect(config.WIFI_SSID, config.WIFI_PASSWORD)
    except OSError:
        pass  # Ya hay un intento de conexión en curso.
    for _ in range(esperar_s * 10):
        if wlan.isconnected():
            return True
        time.sleep_ms(100)
    return wlan.isconnected()


def extraer_uuid(texto):
    # El re de MicroPython no admite {n}, así que se valida a mano.
    texto = texto.lower()
    for i in range(len(texto) - 35):
        candidato = texto[i:i + 36]
        if all((c == "-") if j in (8, 13, 18, 23) else (c in HEX) for j, c in enumerate(candidato)):
            return candidato
    return ""


class Lineas:
    """Junta los bytes del UART en líneas; el GM65 termina cada lectura con CR."""

    def __init__(self):
        self.buf = b""

    def siguiente(self):
        if lector.any():
            self.buf += lector.read()
        for fin in (b"\r", b"\n"):
            i = self.buf.find(fin)
            if i >= 0:
                linea, self.buf = self.buf[:i], self.buf[i + 1:]
                return linea.decode("utf-8", "ignore").strip() or None
        if len(self.buf) > 256:
            self.buf = b""  # Ruido sin terminador: se descarta.
        return None


def marcar(token):
    if not wlan.isconnected() and not conectar_wifi(3):
        return "sin_conexion"
    try:
        r = requests.post(
            config.ENDPOINT,
            json={"token": token},
            headers={"x-device-key": config.DEVICE_KEY},
            timeout=8,
        )
        try:
            if r.status_code == 200:
                return r.json().get("estado", "error")
            # 401 (clave revocada) o 5xx: no es culpa del QR de la persona.
            print("HTTP", r.status_code)
            return "error"
        finally:
            r.close()
    except (OSError, ValueError) as e:
        print("Fallo de red:", e)
        return "sin_conexion"
    finally:
        gc.collect()


def main():
    perro = WDT(timeout=30000)
    senal("conectando")
    conectar_wifi(20)
    senal("nuevo")  # Pitido de arranque: el lector está listo.
    reposo()

    lineas = Lineas()
    ultimo, ultimo_en = "", 0
    apagar_en = None
    while True:
        perro.feed()
        ahora = time.ticks_ms()
        if apagar_en is not None and time.ticks_diff(ahora, apagar_en) >= 0:
            apagar_en = None
            reposo()

        texto = lineas.siguiente()
        if texto is None:
            time.sleep_ms(20)
            continue

        token = extraer_uuid(texto) or "-"
        # El lector reenvía el mismo código mientras sigue frente a él.
        if token == ultimo and time.ticks_diff(ahora, ultimo_en) < REPETIDO_MS:
            continue
        ultimo, ultimo_en = token, ahora

        if token == "-":
            senal("no_valido")
        else:
            led("conectando")  # Blanco mientras se consulta: el voluntario sabe que leyó.
            senal(marcar(token))
        apagar_en = time.ticks_add(time.ticks_ms(), LED_MS)


try:
    main()
except Exception as e:
    print("Error fatal:", e)
    time.sleep(2)
    reset()
