# 2. Laboratorio

## 2.1 Órdenes de laboratorio

Ruta: **Laboratorio › Órdenes de Laboratorio** (*Órdenes de exámenes de laboratorio por paciente*). Las pestañas filtran por estado: **pendiente**, **en proceso**, **completada** y **anulada**.

<figure class="captura"><div class="marco"><img src="img/lab-ordenes.png" alt="Órdenes de laboratorio" data-ruta="/app/laboratorio/ordenes" data-perfil="Personal de laboratorio (datos de prueba)"></div>
<figcaption>Figura 1. Órdenes de laboratorio.</figcaption></figure>

Las órdenes llegan de las atenciones médicas. Para registrar una a mano, pulse **Nuevo**:

| Campo | Obligatorio | Descripción |
|---|:-:|---|
| Buscar paciente por DNI, HC o apellidos | <span class="si">Sí</span> | Si no aparece: *No se encontraron pacientes. Regístrelo primero en Gestión de Pacientes.* |
| Fecha | <span class="si">Sí</span> | Fecha de la orden. |
| Tipo de servicio | <span class="no">No</span> | **Consulta externa**, **Apoyo al diagnóstico**, **Hospitalización** o **Emergencia**. |
| N.° cuenta | <span class="no">No</span> | Cuenta del paciente. |
| Fuente de financiamiento | <span class="si">Sí</span> | Seguro o pago. |
| Servicio y Especialidad | <span class="si">Sí</span> / <span class="no">No</span> | Servicio que solicita y su especialidad. |
| Médico de la orden | <span class="si">Sí</span> | Quien indica los exámenes. |
| Indicación clínica | <span class="no">No</span> | Motivo del estudio. |
| Exámenes | <span class="si">Sí</span> | Use **Buscar exámenes** y agréguelos; **Quitar examen** los retira. |

Pulse **Guardar orden**.

## 2.2 Movimientos: agendar, tomar la muestra y entregar resultados

Ruta: **Laboratorio › Movimientos** (*Agendamiento, toma de muestra, resultados y validación de exámenes*).

<figure class="captura"><div class="marco"><img src="img/lab-movimientos.png" alt="Movimientos de laboratorio" data-ruta="/app/laboratorio/movimientos" data-perfil="Personal de laboratorio (datos de prueba)"></div>
<figcaption>Figura 2. Movimientos de laboratorio.</figcaption></figure>

<ol class="pasos">
<li><strong>Agendar:</strong> en las órdenes pendientes, pulse <strong>Agendar laboratorio</strong>. Complete la <strong>Fecha en que se realiza</strong>, el <strong>Médico de la orden</strong> y quien <strong>toma los exámenes</strong> (obligatorios), el <strong>Comprobante</strong> y los exámenes de la orden. Pulse <strong>Guardar movimiento</strong>.</li>
<li><strong>Toma de muestra:</strong> abra el movimiento y pulse <strong>Registrar toma de muestra</strong>. Pasa a <em>En proceso</em>. Puede imprimir el <strong>Ticket PDF</strong>.</li>
<li><strong>Resultados:</strong> para cada examen, agregue sus <strong>parámetros</strong> con <strong>Agregar parámetro</strong>: <strong>Parámetro</strong>, <strong>Resultado</strong>, <strong>Unidad</strong>, <strong>Referencia</strong> y <strong>Observación</strong>. Pulse <strong>Guardar resultados</strong>.</li>
<li><strong>Validar:</strong> con todos los exámenes completos, pulse <strong>Guardar y validar informe</strong>. El movimiento queda <em>Atendido</em> y puede descargar <strong>Resultados PDF</strong>.</li>
</ol>

| Regla | Mensaje |
|---|---|
| La orden debe estar firmada. | *La orden aún no está firmada: el médico debe cerrar y firmar la atención antes de procesarla.* |
| Se agenda con todos los exámenes. | *Debe incluir todos los exámenes solicitados en la orden* |
| Una orden, un movimiento. | *Esta orden ya tiene un movimiento* / *La orden ya fue procesada o anulada* |
| Antes de validar: muestra y resultados. | *Debe registrar la toma de muestra antes de validar* / *Registre resultados de todos los exámenes antes de validar* / *Complete al menos un resultado por examen.* |
| No se repiten resultados. | *No repita resultados del mismo examen* |
| Si otro usuario lo modificó. | *El movimiento cambió. Actualice la pantalla* |

**Anular:** pulse **Anular movimiento** y escriba el **motivo** (obligatorio: *Indique el motivo de anulación*). No se anula un movimiento cerrado: *No se puede anular un movimiento cerrado*. **Auditoría** y **Ver cambios** muestran quién hizo cada cambio.

## 2.3 Cupos

Ruta: **Laboratorio › Cupos** (*Cupos diarios disponibles para exámenes de laboratorio*). Pulse **Nuevo**:

| Campo | Descripción |
|---|---|
| Tipo de servicio | A quién se reservan los cupos. |
| Fecha | Obligatoria. |
| Cupos | Obligatorio: cuántos exámenes se atienden ese día. |

!!! important "Importante"
    **Sin cupos no se puede agendar:** *Configure los cupos de laboratorio para esta fecha* y, cuando se agotan, *No quedan cupos disponibles para esta fecha*. Para una fecha ya registrada use **Editar** (*Ya existe un registro para esta fecha; utilice Editar*). No se reducen por debajo de las reservas: *No puede reducir los cupos por debajo de las reservas activas*.

## 2.4 Ficha Covid

Ruta: **Laboratorio › Ficha Covid** (*Fichas de pruebas Covid y su resultado*). Con **Nuevo**, registre al paciente, el **Tipo de prueba** y la **Muestra** (obligatorios), el **Resultado** (**pendiente**, **positivo**, **negativo**, **indeterminado** o **inválido**) y las observaciones. Use **Guardar ficha**. Si otra persona la modificó antes: *La ficha cambió; vuelva a cargarla*.
