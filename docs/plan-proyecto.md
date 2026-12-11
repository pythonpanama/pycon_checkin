# Plan de proyecto: kiosco de check-in

| Campo | Valor |
| --- | --- |
| Proyecto | Kiosco físico de check-in para PyCon Panamá 2026 |
| Responsable | Python Panamá |
| Estado | 🚧 Fase 0 (definición) |
| Última actualización | 2026-11-02 |

## Objetivo

Reducir el tiempo de entrada por persona y la dependencia de celulares de voluntarios, **sin reemplazar** la página web, que sigue siendo el plan B.

## Opciones de alcance

| Opción | Descripción | Recomendación |
| --- | --- | --- |
| **A. Autoservicio** | El asistente escanea solo; pantalla con nombre | Meta final |
| **B. Lector para voluntarios** | Lector rápido con LED y zumbador | ✅ **Primera entrega** |
| **C. Vitrina / taller** | Proyecto didáctico replicable por la comunidad | Complemento |

## Fases

| Fase | Entregable | Criterio de "listo" |
| --- | --- | --- |
| 0. Definición | Alcance, presupuesto, número de kioscos | Decisiones registradas en este documento |
| 1. Backend | Edge Function + tabla `dispositivos` | Un `curl` con clave de dispositivo marca un check-in |
| 2. Prototipo | ESP32 + GM65 + LED en protoboard | Escaneo → Supabase en menos de 2 s |
| 3. Robustez | Reintentos, cola sin conexión, OLED | 200 escaneos seguidos sin fallas |
| 4. Producto | Carcasa y guía de montaje | Un voluntario lo arma con la guía |
| 5. Piloto | Prueba en un meetup de Python Panamá | Tasa de error < 1 % |

```mermaid
---
config:
  gantt:
    useWidth: 1000
---
gantt
    title Cronograma propuesto
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    section Definición
    Fase 0 Decisiones        :f0, 2026-11-03, 7d
    section Construcción
    Fase 1 Backend           :f1, after f0, 7d
    Compra de materiales     :c1, after f0, 14d
    Fase 2 Prototipo         :f2, after c1, 10d
    Fase 3 Robustez          :f3, after f2, 14d
    Fase 4 Producto          :f4, after f3, 10d
    section Validación
    Fase 5 Piloto en meetup  :milestone, f5, after f4, 1d
```

## Riesgos

| # | Riesgo | Prob. | Impacto | Mitigación |
| --- | --- | :---: | :---: | --- |
| R1 | Wi-Fi del venue con portal cautivo o saturado | Alta | Alto | Router 4G propio; modo sin conexión |
| R2 | Fuga de la clave de un dispositivo | Media | Medio | Hash en BD, revocación inmediata, límite de peticiones |
| R3 | El lector no lee pantallas con poco brillo | Media | Medio | Probar antes de comprar en volumen; GM861 como alternativa |
| R4 | Retraso en la llegada de componentes | Media | Alto | Comprar en la fase 0; proveedor local de respaldo |
| R5 | Una sola persona sabe montar el kiosco | Alta | Alto | Guía de montaje y taller con al menos 2 voluntarios |
| R6 | `checkin_marcar` exige sesión de voluntario | Media | Alto | Crear `checkin_marcar_dispositivo` (ver [arquitectura](arquitectura.md)) |

```mermaid
quadrantChart
    title Matriz de riesgos
    x-axis Baja probabilidad --> Alta probabilidad
    y-axis Bajo impacto --> Alto impacto
    quadrant-1 Atender ya
    quadrant-2 Vigilar
    quadrant-3 Aceptar
    quadrant-4 Mitigar
    R1 Wi-Fi: [0.85, 0.85]
    R2 Clave: [0.45, 0.5]
    R3 Lector: [0.5, 0.45]
    R4 Envío: [0.5, 0.8]
    R5 Bus factor: [0.8, 0.75]
    R6 RPC: [0.5, 0.8]
```

## Decisiones pendientes

- [ ] Alcance: A, B o C.
- [ ] Número de puntos de entrada y asistentes esperados.
- [ ] Condiciones de red del venue (¿portal cautivo?).
- [ ] Lenguaje del firmware (propuesta: MicroPython, ver [ADR-0001](adr/0001-esp32-micropython.md)).
- [ ] Presupuesto o patrocinador de hardware.

## Presupuesto estimado

| Concepto | Cant. | Unitario | Total |
| --- | :---: | ---: | ---: |
| Kiosco completo | 3 | 62 USD | 186 USD |
| Router 4G + plan de datos | 1 | 60 USD | 60 USD |
| Repuestos (lector extra) | 1 | 25 USD | 25 USD |
| **Total** | | | **271 USD** |
