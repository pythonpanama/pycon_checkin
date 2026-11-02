# Arquitectura

> [!NOTE]
> Este documento describe el sistema actual (cliente web) y la extensión propuesta (kiosco ESP32). Las decisiones de fondo están en [adr/](adr/).

## Visión general

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 260, "nodeSpacing": 40, "rankSpacing": 60, "padding": 16}}}%%
flowchart LR
    subgraph Clientes
        direction TB
        W["🌐 Página web<br/>index.html"]
        K["📟 Kiosco<br/>ESP32-S3"]
    end
    subgraph Supabase
        direction TB
        AUTH["🔐 Auth<br/>voluntarios"]
        EF["⚡ Edge Function<br/>checkin-device"]
        DEV[("dispositivos")]
        RPC["RPC<br/>checkin_marcar<br/>checkin_buscar"]
        DB[("asistentes<br/>check-ins")]
    end
    W -- "login" --> AUTH
    W -- "RPC + JWT" --> RPC
    K -- "POST + clave" --> EF
    EF -- "valida hash" --> DEV
    EF -- "service role" --> RPC
    RPC --> DB
```

## Componentes

| Componente | Tecnología | Responsabilidad |
| --- | --- | --- |
| Cliente web | HTML + JS sin build, `supabase-js@2.117.2`, `html5-qrcode@2.3.8` | Escanear con cámara, búsqueda manual por nombre |
| Kiosco | ESP32-S3 + lector GM65/GM861, MicroPython | Escanear y mostrar resultado con LED, zumbador y pantalla |
| Edge Function `checkin-device` | Deno (TypeScript) | Autenticar el dispositivo y reenviar el token a `checkin_marcar` |
| `checkin_marcar(p_token, p_metodo)` | PL/pgSQL | Validar token, registrar entrada, detectar repetidos |
| `checkin_buscar(p_texto)` | PL/pgSQL | Búsqueda por nombre (solo cliente web) |

## Contrato de `checkin_marcar`

Respuesta según el uso actual en [index.html](../index.html):

| `estado` | Campos extra | Significado | Señal en kiosco |
| --- | --- | --- | --- |
| `nuevo` | `nombre`, `inscrito_hoy` | Primera entrada registrada | 🟢 LED verde + 1 pitido |
| `repetido` | `nombre`, `hora` | Ya había entrado | 🟡 LED amarillo + 2 pitidos |
| `no_valido` | — | El token no existe | 🔴 LED rojo + pitido largo |
| _(error)_ | — | 401 o fallo del servidor: no es culpa del QR | 🟣 LED morado + 2 pitidos largos |
| _(sin conexión)_ | — | Sin Wi-Fi o tiempo agotado | 🔵 LED azul + 3 pitidos cortos |

Error `42501` significa que el usuario no está autorizado.

## Flujo de check-in desde el kiosco

```mermaid
sequenceDiagram
    autonumber
    participant P as Asistente
    participant L as Lector GM65
    participant E as ESP32-S3
    participant F as Edge Function
    participant S as Supabase (RPC)
    P->>L: Muestra su QR
    L->>E: Texto del QR por UART
    E->>E: Extrae UUID y descarta lecturas repetidas (2,5 s)
    E->>F: POST /checkin-device {token}<br/>x-device-key
    F->>F: SHA-256 de la clave → busca dispositivo activo
    alt dispositivo desconocido o inactivo
        F-->>E: 401
        E-->>P: 🔴 rojo
    else autorizado
        F->>S: rpc checkin_marcar(token, 'dispositivo:<id>')
        S-->>F: {estado, nombre, ...}
        F-->>E: 200 {estado, nombre}
        E-->>P: 🟢 / 🟡 / 🔴
    end
```

## Seguridad

- El kiosco **nunca** guarda la `service_role` ni la contraseña de un voluntario. Solo tiene su `device_key`, que se puede revocar desactivando la fila en `dispositivos`.
- En la base solo se guarda el **hash SHA-256** de cada clave.
- La Edge Function devuelve solo `estado`, `nombre` y `hora`: los datos mínimos.
- `checkin_buscar` no se expone a dispositivos porque devuelve datos personales.
- Cada check-in queda auditado con `p_metodo = 'dispositivo:<id>'`.

> [!WARNING]
> **Pendiente de verificar:** la Edge Function llama a `checkin_marcar` con la `service_role`. Hay que confirmar que esa función no exige `auth.uid()` de un voluntario. Si lo exige, hace falta una variante `checkin_marcar_dispositivo` con `SECURITY DEFINER` y permiso solo para `service_role`.

## Modo sin conexión (fase 3)

```mermaid
stateDiagram-v2
    [*] --> EnLinea
    EnLinea --> SinConexion: falla Wi-Fi o timeout
    SinConexion --> EnLinea: reconecta
    SinConexion: Guarda token + hora en cola.jsonl
    SinConexion: LED azul = "registrado localmente"
    EnLinea: Envía primero la cola pendiente
```

> [!CAUTION]
> Sin conexión **no se pueden detectar repetidos** en tiempo real. En ese modo el kiosco solo debe usarse con un voluntario presente.
