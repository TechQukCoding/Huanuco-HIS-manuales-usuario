# 1. Introducción

<p class="lead">Laboratorio e Imágenes reciben las órdenes que piden los médicos, agendan al paciente, toman la muestra o el estudio y emiten el resultado o el informe, que el médico consulta después.</p>

## 1.1 Qué contiene

| Área | Pantallas | Capítulo |
|---|---|---|
| **Laboratorio** | Órdenes de Laboratorio, Movimientos, Cupos, Ficha Covid | 2 |
| **Imágenes** | Atenciones, Tickets, Hospitalizados, Reimpresiones | 3 |

## 1.2 El recorrido

<div class="flujo">
<span class="paso">Orden firmada</span><span class="flecha">›</span>
<span class="paso ok">Agendar</span><span class="flecha">›</span>
<span class="paso ok">Toma de muestra o estudio</span><span class="flecha">›</span>
<span class="paso ko">Resultado o informe validado</span>
</div>

- La **orden** la genera el médico en la atención (manuales HIS-02, HIS-03 y HIS-04). **Solo se procesa cuando la atención ya está firmada.**
- Al **agendar** se crea un **movimiento**; en Laboratorio, consume un **cupo** del día.
- El movimiento pasa por estados: **Agendado**, **En proceso** y **Atendido**; también puede quedar **Anulado**.
- Al **validar**, el resultado o informe queda disponible para el médico (HIS-02, capítulo 6) y se puede imprimir.

## 1.3 Qué debe estar listo antes

- **Catálogo de exámenes y estudios** activos, con precio (manual SIG-03, capítulo 6).
- **Cupos diarios** de laboratorio (capítulo 2).
