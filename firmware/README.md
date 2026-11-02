# Firmware del kiosco (MicroPython)

> [!NOTE]
> Estado: **prototipo (fase 2)**. Aún no incluye pantalla OLED ni cola sin conexión (fase 3).

## Requisitos

- ESP32-S3 con [MicroPython](https://micropython.org/download/ESP32_GENERIC_S3/) 1.23 o superior.
- [`mpremote`](https://docs.micropython.org/en/latest/reference/mpremote.html): `pip install mpremote`
- Hardware cableado según [docs/hardware.md](../docs/hardware.md).

## Instalación

1. **Grabar MicroPython** (una sola vez):

   ```bash
   pip install esptool
   esptool.py --chip esp32s3 erase_flash
   esptool.py --chip esp32s3 write_flash -z 0 ESP32_GENERIC_S3-*.bin
   ```

2. **Instalar la librería `requests`:**

   ```bash
   mpremote mip install requests
   ```

3. **Registrar el dispositivo en Supabase** (ver [la migración](../supabase/migrations/20261102000000_dispositivos.sql)):

   ```bash
   CLAVE=$(openssl rand -hex 32)
   echo -n "$CLAVE" | shasum -a 256   # este hash va a la tabla dispositivos
   ```

4. **Configurar:** copia `config.example.py` a `config.py` y completa Wi-Fi, `ENDPOINT` y `DEVICE_KEY`.

5. **Subir y ejecutar:**

   ```bash
   mpremote cp config.py main.py :
   mpremote reset
   ```

> [!CAUTION]
> `config.py` contiene la clave del dispositivo. Está en `.gitignore`; nunca lo subas al repositorio.

## Señales para el voluntario

| LED | Pitidos | Significado |
| --- | --- | --- |
| ⚪ Blanco | — | Leyó el QR y está consultando |
| 🟢 Verde | 1 corto | ¡Adelante! Primera entrada |
| 🟡 Amarillo | 2 cortos | Ya había entrado |
| 🔴 Rojo | 1 largo | QR no válido: buscar por nombre en la web |
| 🟣 Morado | 2 largos | Error del servidor o lector revocado: usar la web |
| 🔵 Azul | 3 cortos | Sin conexión (azul fijo en reposo = sin Wi-Fi) |

Al encender da un pitido corto cuando está listo. Si se cuelga, el *watchdog* lo reinicia en 30 s.

## Prueba sin hardware

Puedes probar la Edge Function desde tu computadora:

```bash
curl -X POST "$ENDPOINT" \
  -H "x-device-key: $CLAVE" \
  -H "Content-Type: application/json" \
  -d '{"token":"00000000-0000-0000-0000-000000000000"}'
```

Respuesta esperada: `{"estado":"no_valido"}`.
