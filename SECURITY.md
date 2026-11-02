# Política de seguridad

## Reportar una vulnerabilidad

> [!IMPORTANT]
> **No abras un issue público.** Usa [GitHub Security Advisories](../../security/advisories/new) para reportarla de forma privada.

Respondemos en un máximo de 72 horas.

## Modelo de amenazas

| Activo | Protección |
| --- | --- |
| Datos personales de asistentes | RLS en Supabase; solo voluntarios habilitados pueden buscar |
| Clave publicable (`env.js`) | Pública por diseño; sin permisos sin sesión |
| `service_role` | Solo en variables de entorno de la Edge Function |
| Clave de dispositivo | Solo su hash SHA-256 en la base; revocable por kiosco |
| Kiosco perdido o robado | `update dispositivos set activo = false where id = '...'` |

## Buenas prácticas

- Dependencias del CDN con versión fija y `integrity` (SRI).
- `config.py` del firmware excluido por `.gitignore`.
- Rotar las claves de los dispositivos después de cada evento.
