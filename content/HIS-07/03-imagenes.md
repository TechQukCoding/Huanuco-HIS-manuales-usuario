# 3. Imágenes

Cuatro pantallas comparten el mismo diseño: **Atenciones**, **Tickets**, **Hospitalizados** y **Reimpresiones**. Cada una filtra el mismo flujo.

## 3.1 Atenciones

Ruta: **Imágenes › Atenciones** (*Bandeja de órdenes, agendamiento, toma del estudio e informe radiológico*).

<figure class="captura"><div class="marco"><img src="img/img-atenciones.png" alt="Atenciones de imágenes" data-ruta="/app/imagenes/atenciones" data-perfil="Técnico de imágenes (datos de prueba)"></div>
<figcaption>Figura 3. Atenciones de imágenes.</figcaption></figure>

- **Pestañas de estado:** **Todos**, **Agendados**, **En proceso**, **Atendidos** y **Anulados**. **Más filtros** abre tipo de servicio, fechas y otros.
- **Ver más órdenes** carga las órdenes pendientes de agendar.

<ol class="pasos">
<li><strong>Agendar:</strong> elija la orden pendiente y complete el formulario igual que en Laboratorio: <strong>Fecha en que se realiza</strong>, <strong>Médico de la orden</strong>, <strong>Técnico responsable</strong> (obligatorios), comprobante y estudios. Pulse <strong>Guardar movimiento</strong>.</li>
<li><strong>Toma del estudio:</strong> pulse <strong>Registrar toma del estudio</strong>. Pasa a <em>En proceso</em>. Imprima el <strong>Ticket PDF</strong>.</li>
<li><strong>Informe radiológico:</strong> para cada estudio escriba la <strong>Técnica</strong>, los <strong>Hallazgos</strong> y la <strong>Impresión diagnóstica</strong> (los dos últimos obligatorios) y pulse <strong>Guardar informe</strong>.</li>
<li><strong>Validar:</strong> pulse <strong>Guardar y validar informe</strong>. Queda <em>Atendido</em> y puede descargar el <strong>Informe PDF</strong>.</li>
</ol>

| Regla | Mensaje |
|---|---|
| La orden debe estar firmada. | *La orden aún no está firmada: el médico debe cerrar y firmar la atención antes de procesarla.* |
| Se agenda con todos los estudios. | *Debe incluir todos los estudios solicitados en la orden* |
| Antes de validar: toma e informes. | *Debe registrar la toma del estudio antes de validar* / *Registre hallazgos e impresión diagnóstica de todos los estudios antes de validar* |
| No se repite el informe de un estudio. | *No repita el informe del mismo estudio* |
| El informe se emite al validar todo. | *El informe se emite después de validar todos los estudios* |

**Anular:** con **Anular movimiento** y su motivo. **Auditoría** y **Ver cambios** muestran el historial. **Exportar CSV** descarga el listado (hasta 10 000 registros: *Acote los filtros*).

## 3.2 Tickets, hospitalizados y reimpresiones

| Pantalla | Qué muestra |
|---|---|
| **Tickets** | Tickets de los estudios agendados (*Tickets de los estudios de imagenología agendados*). Imprímalos con **Ticket PDF**. |
| **Hospitalizados** | Estudios de pacientes hospitalizados; ya filtrada por ese tipo de servicio. |
| **Reimpresiones** | Informes **ya validados** para volver a imprimirlos con **Informe PDF**. |
