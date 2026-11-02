# Copia este archivo como config.py y súbelo al ESP32. config.py no se versiona.

WIFI_SSID = "PyConPanama"
WIFI_PASSWORD = "cambiar"

ENDPOINT = "https://<proyecto>.supabase.co/functions/v1/checkin-device"
DEVICE_KEY = "pegar-aqui-la-clave-de-64-caracteres-hex"

# Pines (ver docs/hardware.md)
UART_RX = 18
UART_TX = 17
UART_BAUDIOS = 9600
LED_ROJO = 4
LED_VERDE = 5
LED_AZUL = 6
ZUMBADOR = 7
