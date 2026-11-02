# ADR-0001: ESP32-S3 con MicroPython y lector QR dedicado

- **Estado:** Propuesta (para producción en volumen; el prototipo usa el UNO Q, ver [ADR-0003](0003-arduino-uno-q.md))
- **Fecha:** 2026-11-02

## Contexto

Queremos un kiosco físico de check-in. Un Arduino Uno no tiene Wi-Fi ni memoria para TLS. Decodificar QR con una cámara (ESP32-CAM) es lento y falla con poca luz.

## Decisión

- Usar **ESP32-S3** (Wi-Fi, TLS, 8 MB de PSRAM).
- Leer el QR con un módulo **GM65/GM861** que entrega el texto por UART.
- Escribir el firmware en **MicroPython**.

## Consecuencias

- ✅ Encaja con la comunidad Python y sirve como taller en PyCon.
- ✅ La decodificación del QR no consume recursos del microcontrolador.
- ⚠️ MicroPython tiene menos control de memoria que C++; hay que vigilar fugas en sesiones largas.
- ⚠️ El lector suma unos 25 USD por unidad.

## Alternativas descartadas

| Alternativa | Motivo |
| --- | --- |
| Arduino Uno / Nano | Sin Wi-Fi ni TLS |
| ESP32-CAM + decodificación propia | Lenta y poco fiable con pantallas |
| Raspberry Pi | Más cara, arranque lento, tarjeta SD frágil |
