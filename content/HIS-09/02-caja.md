# 2. Caja: turno, cobros y comprobantes

Las cuatro pantallas de Caja aparecen como pestañas: **Mi Caja**, **Cuentas**, **Cobro por Paciente** y **Comprobantes de Pago**.

## 2.1 Mi Caja: abrir y cerrar el turno

Ruta: **Caja › Mi Caja** (*Apertura y cierre del turno de caja con arqueo*). **Sin turno abierto no se puede cobrar**: *No tiene un turno de caja abierto*.

<figure class="captura"><div class="marco"><img src="img/caja-mi-caja.png" alt="Mi caja" data-ruta="/app/caja/mi-caja" data-perfil="Cajero (datos de prueba)"></div>
<figcaption>Figura 1. Mi Caja.</figcaption></figure>

**Abrir turno:** elija la **Caja** y escriba el **Monto de apertura S/** (obligatorios), con **Observaciones** si desea, y pulse **Abrir turno**.

Con el turno abierto verá el resumen por **Forma de pago** (cobros y total). Al terminar, pulse **Cerrar turno**, cuente el efectivo y escriba el **Monto contado en caja S/** (obligatorio). *El sistema calculará la diferencia frente al efectivo cobrado durante el turno.*

| Regla | Mensaje |
|---|---|
| Una caja tiene un solo turno abierto. | *Esta caja ya tiene un turno abierto* |
| Una persona, un turno a la vez. | *Ya tiene un turno abierto en otra caja; ciérrelo antes de abrir uno nuevo* |
| El turno se cierra una vez. | *Este turno ya está cerrado* |
| La cuenta debe ser de un empleado. | *La cuenta debe estar vinculada a un empleado para operar Caja* |

## 2.2 Cuentas (Estado de Cuenta)

Ruta: **Caja › Cuentas** o **Facturación › Estado de Cuenta** (*Consulta de cargos y saldos por número de cuenta o paciente*). Busque por **N.° de cuenta**, **DNI** o **apellido**: la pantalla muestra los cargos y el saldo de la cuenta. Es una consulta; el cobro se hace en la pestaña siguiente.

## 2.3 Cobro por paciente

Ruta: **Caja › Cobro por Paciente** (*Cobro de los cargos pendientes de la cuenta del paciente*).

<ol class="pasos">
<li>Escriba el <strong>N.° de cuenta, DNI o apellido</strong> y pulse <strong>Buscar</strong>. Si no hay resultados: <em>No se encontraron cuentas</em>.</li>
<li>Elija la cuenta y pulse <strong>Cobrar esta cuenta</strong>. La tabla muestra cada cargo con su <strong>Origen</strong> (consulta, emergencia, laboratorio…), su <strong>Descripción</strong> y el importe <strong>A cobrar S/</strong>.</li>
<li>Marque los cargos que se cobran ahora (puede ajustar el monto de cada uno).</li>
<li>Elija la <strong>Forma de pago</strong> (obligatoria): <strong>Efectivo</strong>, <strong>Tarjeta</strong>, <strong>Transferencia</strong> o <strong>Seguro</strong>, y la <strong>Fuente de financiamiento</strong> si corresponde.</li>
<li>Pulse <strong>Registrar cobro</strong>. Se emite el comprobante: descárguelo con <strong>Comprobante PDF</strong>.</li>
</ol>

| Regla | Mensaje |
|---|---|
| Debe haber turno abierto. | *La sesión de caja no está abierta* |
| El servicio debe tener tarifa. | *'…' no tiene tarifa configurada. Regístrela en SIGARH…* (manual SIG-03, sección 5.3) |
| No se cobra más de lo pendiente. | *El monto de '…' excede lo pendiente (S/ …)* |

## 2.4 Comprobantes de pago

Ruta: **Caja › Comprobantes de Pago** (*Comprobantes emitidos, anulación y exportación*). Filtre por **N.° de comprobante**, **N.° de cuenta**, **Fecha**, **Estado** y **Forma de pago**. La tabla muestra N.°, Fecha, Cuenta, Paciente, Forma de pago y Estado.

- **Ver detalle** y **Comprobante PDF** muestran y descargan el comprobante.
- **Exportar CSV** descarga los cobros (hasta 10 000 registros: *Acote los filtros* si hay más).
- **Anular cobro:** escriba el **Motivo de anulación** (obligatorio). Solo se anula con el turno aún abierto: *No se puede anular un cobro de una sesión de caja ya cerrada*; y un cobro anulado no se vuelve a anular (*Este cobro ya está anulado*).

!!! important "Importante"
    Cierre el turno **solo después de cobrar y anular todo lo pendiente**: una vez cerrado, los cobros de ese turno ya no se anulan.
