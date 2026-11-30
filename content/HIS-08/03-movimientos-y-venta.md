# 3. Ingresos, salidas y venta

Cuatro pantallas registran los movimientos y comparten el mismo formulario: **Ingreso Almacén**, **Salida Almacén**, **Ingreso Farmacia** y **Salida Farmacia**. **Venta Farmacia** es la misma idea para ventas.

<figure class="captura"><div class="marco"><img src="img/farm-movimiento.png" alt="Nueva nota de ingreso" data-ruta="/app/farmacia/ingreso-almacen" data-perfil="Personal de almacén (datos de prueba)"></div>
<figcaption>Figura 2. Movimientos de almacén.</figcaption></figure>

## 3.1 La lista de movimientos

Elija el **Almacén / farmacia**, el rango de fechas y pulse **Buscar**. La tabla muestra Movimiento, Fecha, Concepto, Estado y Total. **Detalle** abre el movimiento, **PDF** y **CSV** lo exportan.

## 3.2 Registrar una nota

Pulse **Nueva nota** (en ventas, **Nueva venta**).

| Campo | Obligatorio | Descripción |
|---|:-:|---|
| Almacén / farmacia de origen | <span class="si">Sí</span> | Dónde ocurre el movimiento. |
| Destino | <span class="si">Sí</span> | Solo en transferencias: el otro almacén o farmacia. |
| Concepto del movimiento | <span class="si">Sí</span> | **Ingresos:** Compra, Transferencia, Devolución, Donación, Ajuste de inventario. **Salidas:** Distribución, Transferencia, Dispensación, Devolución, Merma, Ajuste de inventario. **Venta:** Venta. |
| N.º documento y Documento origen | <span class="no">No</span> | Factura, guía u otro respaldo. |
| N.º cuenta paciente y Fuente de financiamiento | <span class="no">No</span> | Para dispensaciones y ventas. |
| Observaciones | <span class="no">No</span> | Notas. |

**Líneas de la nota** (use **Añadir** para cada medicamento):

| Campo | Ingreso | Salida o venta |
|---|---|---|
| Medicamento | Obligatorio | Se elige junto con el lote |
| Lote y Vencimiento | Obligatorios | Se muestran el lote y el **stock disponible** |
| Cantidad | Obligatoria, mayor que cero | Obligatoria, no mayor que el stock |
| Precio | Opcional | Opcional |

Pulse **Confirmar movimiento**.

| Mensaje | Qué hacer |
|---|---|
| *Selecciona un medicamento.* / *Selecciona un lote con stock disponible.* | Complete la línea. |
| *El lote está vencido; no puede incorporarse al stock disponible.* | No se acepta un lote vencido. |
| *La cantidad debe ser mayor que cero.* | Corrija la cantidad. |
| *Selecciona el concepto del movimiento.* / *…el almacén o farmacia de origen / destino.* | Complete el dato que falta. |
| *Stock insuficiente para …, lote …* | Reduzca la cantidad o use otro lote. |

## 3.3 Anular un movimiento

**Anular** deja sin efecto un movimiento **confirmado**: *Solo se anulan movimientos confirmados*. No se anula si el medicamento ya se usó: *No se puede anular: el lote ya fue consumido* o *El stock transferido ya fue consumido en destino*.

!!! note "Nota"
    En **Venta Farmacia** se registra la venta; **el cobro se hace en Caja** (manual HIS-09).
