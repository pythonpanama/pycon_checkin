# Cómo contribuir

¡Gracias por tu interés! Este proyecto lo mantiene la comunidad de Python Panamá.

## Flujo de trabajo

```mermaid
flowchart LR
    A[Abre o elige un issue] --> B[Crea una rama<br/>feat/... o fix/...]
    B --> C[Haz tus cambios]
    C --> D[Prueba local]
    D --> E[Abre un Pull Request]
    E --> F[Revisión]
    F --> G[Merge a main]
```

1. Busca un issue existente o abre uno nuevo con la plantilla adecuada.
2. Crea una rama desde `main`: `feat/oled-kiosco`, `fix/lectura-repetida`, `docs/hardware`.
3. Escribe mensajes de commit claros en español, en modo imperativo: `Agrega cola sin conexión al firmware`.
4. Abre el PR usando la plantilla y enlaza el issue.

## Estilo

| Área | Convención |
| --- | --- |
| Idioma | Español en código, comentarios y documentación |
| Web | HTML + JS sin build; dependencias desde CDN con versión fija e `integrity` |
| Firmware | MicroPython, PEP 8, nombres en español |
| Edge Functions | TypeScript para Deno |
| Documentación | Markdown con diagramas Mermaid y alertas de GitHub |

## Probar cambios

- **Web:** `python3 -m http.server 8000` y prueba en un celular real.
- **Edge Function:** `supabase functions serve checkin-device` y prueba con `curl`.
- **Firmware:** sigue [firmware/README.md](firmware/README.md).

> [!WARNING]
> Nunca subas claves: `service_role`, `DEVICE_KEY` ni contraseñas de Wi-Fi. La clave publicable de [env.js](env.js) sí es pública por diseño.

## Código de Conducta

Al participar aceptas el [Código de Conducta](CODE_OF_CONDUCT.md).
