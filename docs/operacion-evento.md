# Operación el día del evento

Guía para los responsables de puerta.

## Antes de abrir (T − 60 min)

- [ ] Router 4G encendido y con señal.
- [ ] Cada kiosco encendido muestra **"Listo"** en la pantalla.
- [ ] Probar un QR de prueba en cada kiosco (debe dar 🟢 la primera vez y 🟡 la segunda).
- [ ] Al menos 2 voluntarios con sesión abierta en la página web (plan B).
- [ ] Power banks cargados y uno de repuesto.

## Señales del kiosco

| Señal | Significado | Qué hacer |
| --- | --- | --- |
| 🟢 Verde, 1 pitido | Entrada registrada | Dejar pasar |
| 🟡 Amarillo, 2 pitidos | Ya había entrado | Si es la misma persona, puede pasar |
| 🔴 Rojo, pitido largo | QR no válido | Buscar por nombre en la página web |
| 🔵 Azul | Sin conexión, guardado localmente | Avisar al responsable de red |
| ⚪ Parpadeo blanco | Conectando a Wi-Fi | Esperar 30 s; si sigue, reiniciar |

## Resolución de problemas

```mermaid
flowchart TD
    A[El kiosco no responde] --> B{¿Pantalla encendida?}
    B -- No --> C[Revisar power bank y cable USB-C]
    B -- Sí --> D{¿LED azul o blanco?}
    D -- Sí --> E[Revisar router 4G] --> F[Reiniciar kiosco]
    D -- No --> G{¿Rojo con todos los QR?}
    G -- Sí --> H[Clave de dispositivo revocada:<br/>avisar a la organización]
    G -- No --> I[Usar la página web como plan B]
```

> [!IMPORTANT]
> Ante cualquier duda, **la página web es el plan B oficial**. Nunca detengas la fila por un kiosco.

## Revocar un kiosco perdido

En el SQL Editor de Supabase:

```sql
update dispositivos set activo = false where id = 'kiosco-01';
```
