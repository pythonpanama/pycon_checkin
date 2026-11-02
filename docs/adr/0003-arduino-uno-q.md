# ADR-0003: Arduino UNO Q como plataforma del kiosco prototipo

- **Estado:** Propuesta
- **Fecha:** 2026-11-02
- **Relacionado:** reemplaza parcialmente a [ADR-0001](0001-esp32-micropython.md)

## Contexto

El ADR-0001 descartó Arduino porque el Uno clásico no tiene Wi-Fi ni memoria para TLS. El equipo ya tiene un **Arduino UNO Q**, que es otra clase de placa: un Linux (Qualcomm, 4 núcleos ARM, 3.6 GB de RAM, eMMC de 29 GB) junto a un microcontrolador STM32 conectado por `arduino-router`.

Diagnóstico de la unidad disponible (2026-11-02):

| Prueba | Resultado |
| --- | --- |
| RAM | 3.6 GB (2.8 GB libres) + 1.8 GB de swap comprimido |
| Almacenamiento | 3.6 GB libres en la partición del sistema (9.8 GB) |
| Temperatura | 40 °C |
| Wi-Fi | 5 GHz, WPA2, 80 % de señal |
| Internet | 0 % de pérdida, ≈ 30 ms; DNS y NTP correctos |
| STM32 | `/dev/ttyHS1` presente y `arduino-router` activo, **con avisos** |
| Servicios | Docker, SSH, NetworkManager, Bluetooth y servicios de Arduino activos |

## Decisión

- Usar el **UNO Q** para el kiosco prototipo y la demostración en PyCon.
- Ejecutar el cliente en **CPython** en el lado Linux, como servicio `systemd`.
- Mantener el lector **GM65/GM861** (por USB o UART). La cámara USB con `pyzbar` queda como opción.
- Usar el **STM32** solo para el LED, el zumbador y la pantalla, a través de `arduino-router`.
- La autenticación sigue el [ADR-0002](0002-autenticacion-dispositivos.md): `device_key` y Edge Function `checkin-device`.

## Consecuencias

- ✅ Python completo: `requests`, TLS del sistema, registros con `journalctl` y acceso por SSH.
- ✅ Sin el riesgo de fugas de memoria de MicroPython en sesiones largas.
- ✅ Almacenamiento eMMC, más fiable que una tarjeta SD.
- ✅ Ya está disponible, así que no hay que comprar nada para el prototipo.
- ⚠️ El arranque es más lento (Linux) que el de un ESP32.
- ⚠️ Cuesta más por unidad; para varias unidades, el ESP32-S3 (ADR-0001) sigue siendo la opción barata.
- ⚠️ Consume más energía: hay que validar las 8 horas con el power bank.
- ⚠️ Hay que revisar los avisos del STM32 (`journalctl -u arduino-router`) antes de depender del LED y del zumbador.

## Alternativas descartadas

| Alternativa | Motivo |
| --- | --- |
| Solo ESP32-S3 (ADR-0001) | Se mantiene para producción en volumen, no para el prototipo |
| Raspberry Pi | Mismo modelo que el UNO Q, pero sin microcontrolador integrado y con tarjeta SD |
