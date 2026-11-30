# 3. Banco de Sangre

Dos pantallas: **Movimientos** (donantes, unidades y componentes) y **Solicitud Transfusional** (lo que piden los servicios).

<div class="flujo">
<span class="paso">Donante</span><span class="flecha">›</span>
<span class="paso">Extracción</span><span class="flecha">›</span>
<span class="paso ok">Tamizaje</span><span class="flecha">›</span>
<span class="paso ok">Componentes</span><span class="flecha">›</span>
<span class="paso ko">Transfusión</span>
</div>

## 3.1 Donantes, extracción y tamizaje

Ruta: **Banco de Sangre › Movimientos**.

<figure class="captura"><div class="marco"><img src="img/bs-movimientos.png" alt="Banco de sangre" data-ruta="/app/banco-sangre/movimientos" data-perfil="Personal de banco de sangre (datos de prueba)"></div>
<figcaption>Figura 2. Movimientos del banco de sangre.</figcaption></figure>

| Paso | Cómo se registra |
|---|---|
| **Donante** | **Registrar donante**: **DNI**, **Nombres**, **Apellidos** y **Fecha de nacimiento** (obligatorios), sexo, celular y correo. Un DNI no se repite: *Ya existe un donante registrado con ese DNI*. |
| **Extracción** | **Registrar extracción**: elija al **Donante**, y anote **Grupo sanguíneo**, **Factor Rh**, **Peso**, **Hemoglobina** y **PA**; si no es apto, el **Motivo de diferimiento**. Un donante diferido permanentemente no dona (*El donante está diferido permanentemente*). |
| **Tamizaje** | **Registrar tamizaje** de la unidad: resultado de cada prueba (*No reactivo* o reactivo). **Una unidad tiene un solo tamizaje**: *Esta unidad ya tiene tamizaje registrado*. |
| **Componentes** | **Producir componentes** / **Fraccionar**: solo con unidades aptas (*Solo se pueden fraccionar unidades aptas (tamizaje no reactivo)*). |

El inventario muestra por unidad: **Código**, Tipo, **Grupo/Rh**, **Vencimiento**, **Días** y Estado.

## 3.2 Solicitud transfusional

Ruta: **Banco de Sangre › Solicitud Transfusional** (*lo que piden los servicios*).

<ol class="pasos">
<li>Pulse <strong>Registrar solicitud</strong>. Indique el <strong>Origen</strong> (de dónde viene el pedido: atención, hospitalización o emergencia) y su código, el <strong>Tipo de componente</strong>, la <strong>Cantidad de unidades</strong>, el <strong>Grupo sanguíneo</strong> y <strong>Factor Rh del paciente</strong>, la <strong>Urgencia</strong> y el <strong>Motivo clínico</strong> (obligatorio).</li>
<li>Pulse <strong>Asignar componente</strong> y elija una unidad del inventario.</li>
<li>Registre la <strong>prueba cruzada</strong>: <strong>Compatible</strong> o <strong>Incompatible</strong>.</li>
<li>Con prueba compatible, pulse <strong>Dispensar</strong> para entregar el componente al servicio.</li>
</ol>

| Regla | Mensaje |
|---|---|
| El componente debe corresponder a lo pedido. | *El tipo de componente no coincide con lo solicitado* |
| Grupo y Rh deben ser compatibles con el paciente. | *Componente ABO/Rh incompatible con el paciente* |
| Una unidad, una solicitud. | *Ese componente ya está asignado a otra solicitud* |
| Solo se dispensa con prueba cruzada compatible. | *Solo se dispensan componentes con prueba cruzada compatible* |
| No se dispensa dos veces. | *Este componente ya fue dispensado* |

**Anular** una solicitud solo antes de dispensar: *No se puede anular una solicitud ya dispensada*.

!!! important "Importante"
    **El sistema no deja asignar un componente incompatible, pero no reemplaza la verificación al lado del paciente.** Confirme grupo, Rh y datos de la unidad antes de transfundir.
