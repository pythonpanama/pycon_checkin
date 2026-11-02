# Check-in PyCon Panamá 2026

[![Licencia: MIT](https://img.shields.io/badge/licencia-MIT-blue.svg)](LICENSE)
![Estado web](https://img.shields.io/badge/web-en%20producci%C3%B3n-brightgreen)
![Estado hardware](https://img.shields.io/badge/kiosco%20ESP32-en%20dise%C3%B1o-orange)
![Backend](https://img.shields.io/badge/backend-Supabase-3ecf8e)
![Firmware](https://img.shields.io/badge/firmware-MicroPython-2b5b84)

Sistema de registro de entrada (check-in) para **PyCon Panamá 2026**. Tiene dos clientes que comparten el mismo backend:

| Cliente | Qué es | Estado |
| --- | --- | --- |
| **Página web** ([index.html](index.html)) | Voluntarios escanean el QR con la cámara del celular o buscan por nombre. | ✅ En producción |
| **Kiosco físico** ([firmware/](firmware/)) | ESP32-S3 con un lector QR dedicado, LED y zumbador. | 🚧 En diseño (fase 1–2) |

> [!IMPORTANT]
> La página web solo funciona con una cuenta de voluntario habilitada en Supabase. Sin sesión no puede leer ni marcar nada. El kiosco usa una **clave por dispositivo**, nunca credenciales de una persona.

## Contenido

- [Arquitectura](#arquitectura)
- [Inicio rápido](#inicio-rápido)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Documentación](#documentación)
- [Contribuir](#contribuir)
- [Licencia](#licencia)

## Arquitectura

```mermaid
flowchart LR
    A[QR del asistente] --> W[Página web<br/>html5-qrcode]
    A --> K[Kiosco ESP32-S3<br/>lector GM65/GM861]
    W -- "RPC con sesión<br/>de voluntario" --> S[(Supabase<br/>checkin_marcar)]
    K -- "HTTPS + x-device-key" --> E[Edge Function<br/>checkin-device]
    E -- "service role" --> S
```

Toda la lógica de negocio (validar el token, detectar repetidos, registrar la hora) vive en Supabase. Los clientes solo leen el QR y muestran el resultado. Detalle completo en [docs/arquitectura.md](docs/arquitectura.md).

## Inicio rápido

### Página web

1. Copia la configuración pública de Supabase en [env.js](env.js) (URL y clave publicable).
2. Sirve la carpeta con cualquier servidor estático:

   ```bash
   python3 -m http.server 8000
   ```

3. Abre `http://localhost:8000` e inicia sesión con una cuenta de voluntario.

> [!NOTE]
> La cámara del navegador requiere HTTPS o `localhost`. En producción el sitio se publica con GitHub Pages (por eso existe `.nojekyll`).

### Kiosco (ESP32)

Sigue la guía paso a paso en [firmware/README.md](firmware/README.md) y el cableado en [docs/hardware.md](docs/hardware.md).

## Estructura del repositorio

```text
pycon_checkin/
├── index.html                  # Cliente web (voluntarios)
├── env.js                      # Configuración pública de Supabase
├── firmware/                   # Kiosco ESP32-S3 en MicroPython
│   ├── main.py
│   ├── config.example.py
│   └── README.md
├── supabase/
│   ├── functions/checkin-device/index.ts   # Edge Function para dispositivos
│   └── migrations/                         # Tabla de dispositivos
├── docs/
│   ├── arquitectura.md
│   ├── hardware.md
│   ├── plan-proyecto.md
│   ├── operacion-evento.md
│   └── adr/                    # Registros de decisiones de arquitectura
└── .github/                    # Plantillas de issues y PR
```

## Documentación

| Documento | Para quién |
| --- | --- |
| [Arquitectura](docs/arquitectura.md) | Desarrolladores |
| [Hardware y cableado](docs/hardware.md) | Quien arma los kioscos |
| [Plan de proyecto](docs/plan-proyecto.md) | Organización y coordinación |
| [Operación el día del evento](docs/operacion-evento.md) | Voluntarios y responsables de puerta |
| [Decisiones de arquitectura (ADR)](docs/adr/) | Mantenedores |
| [Seguridad](SECURITY.md) | Todos |
| [Historial de cambios](CHANGELOG.md) | Todos |

## Contribuir

Las contribuciones son bienvenidas. Lee [CONTRIBUTING.md](CONTRIBUTING.md) y el [Código de Conducta](CODE_OF_CONDUCT.md) antes de abrir un PR.

## Licencia

[MIT](LICENSE) © 2026 Python Panamá
