# 1. Introducción

<p class="lead">Farmacia controla <strong>qué medicamentos hay, dónde están y a quién se entregaron</strong>. Todo movimiento queda registrado con su lote y su vencimiento, y los informes se preparan para SISMED y DIGEMID.</p>

## 1.1 Qué contiene

| Grupo | Pantallas | Capítulo |
|---|---|---|
| **Atención al paciente** | Recetas, Dosis unitaria, Venta Farmacia | 2, 5 y 3 |
| **Movimientos** | Ingreso Almacén, Salida Almacén, Ingreso Farmacia, Salida Farmacia | 3 |
| **Catálogo y preparaciones** | Medicamentos, Farmacotecnia | 4 |
| **Informes** | ICI Diario, IDI Diario, Saldos, Saldo Almacén, Kardex, DIGEMID | 4 |

## 1.2 El recorrido del medicamento

<div class="flujo">
<span class="paso ok">Ingreso al almacén</span><span class="flecha">›</span>
<span class="paso">Distribución a la farmacia</span><span class="flecha">›</span>
<span class="paso ok">Dispensación o venta</span>
</div>

- Los medicamentos **entran al almacén** con su lote y fecha de vencimiento, y se **distribuyen** a las farmacias.
- La farmacia los **entrega** al paciente con una receta firmada (capítulo 2), por dosis unitaria a un paciente internado (capítulo 5) o por venta (capítulo 3).
- **FEFO:** al dispensar, el sistema entrega primero el lote que **vence antes**.

## 1.3 Qué debe estar listo antes

- **Almacenes, farmacias y catálogo de medicamentos** creados en SIGARH (manual SIG-03, capítulo 4).
- **Recetas firmadas** por el médico (manual HIS-02) y, para dosis unitaria, **órdenes en el expediente** del paciente (manual HIS-04).
