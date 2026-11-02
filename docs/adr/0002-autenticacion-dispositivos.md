# ADR-0002: Autenticación de dispositivos con Edge Function

- **Estado:** Propuesta
- **Fecha:** 2026-11-02

## Contexto

El cliente web llama a `checkin_marcar` con la sesión de un voluntario. Guardar usuario y contraseña de una persona en un dispositivo físico es inseguro: si se pierde el kiosco, se compromete la cuenta.

## Decisión

- Cada kiosco tiene una **clave propia** (`device_key`) de 32 bytes aleatorios.
- La base guarda solo su **hash SHA-256** en la tabla `dispositivos`.
- El kiosco llama a la Edge Function `checkin-device` con la cabecera `x-device-key`.
- La función valida el hash y llama a `checkin_marcar` con `p_metodo = 'dispositivo:<id>'`.

## Consecuencias

- ✅ Revocación inmediata por dispositivo (`activo = false`).
- ✅ Auditoría de qué kiosco registró cada entrada.
- ✅ La `service_role` nunca sale del servidor.
- ⚠️ Hay que confirmar que `checkin_marcar` acepta llamadas con `service_role`.
