# 4. Medicina Física

Organiza la rehabilitación por **programas** (por ejemplo, terapia física o respiratoria), con **tecnólogos** asignados y **sesiones** reservadas por cupos.

## 4.1 Programas y tecnólogos

- **Medicina Física › Programas** (*Crear programa*): **Nombre** (obligatorio, único: *Ya existe un programa con ese nombre*), **Duración de sesión (min)** y **Descripción**. **Desactivar** / **Activar** decide si se ofrece.
- **Medicina Física › Tecnólogo por Programa:** con **Asignar**, elija el **Programa** y el **Tecnólogo** (obligatorios). Un tecnólogo no se asigna dos veces (*Este tecnólogo ya está asignado a este programa*). **Quitar** lo retira.

## 4.2 Bloqueo de programación

Ruta: **Medicina Física › Bloqueo de Programación**. **Crear** una programación: **Programa**, **Tecnólogo** y **Fecha** (obligatorios), **Turno**, **Hora inicio** y **Hora fin**. De ella salen los **cupos** de sesiones. **Bloquear** impide nuevas reservas (por ejemplo, por ausencia del tecnólogo); **Desbloquear** las reabre (*La programación no está bloqueada* si no lo estaba).

!!! note "Nota"
    El tecnólogo debe estar habilitado para el programa: *El tecnólogo no está habilitado para este programa*.

## 4.3 Sesiones

Ruta: **Medicina Física › Sesiones**. Elija la **Fecha** y la programación: verá los cupos con Hora, Paciente, Estado y **EVA dolor**.

<ol class="pasos">
<li>En un cupo libre pulse <strong>Reservar</strong> y elija al paciente.</li>
<li>Durante el día, marque cada sesión como <strong>Atendida</strong> o <strong>No asistió</strong>.</li>
</ol>

| Regla | Mensaje |
|---|---|
| El cupo debe existir y estar libre. | *La hora indicada no corresponde a un cupo válido de esta programación* / *Ese cupo ya está ocupado* |
| La programación debe estar activa. | *La programación está en estado '…', no se pueden agendar sesiones* |
| Una sesión se cierra una vez. | *La sesión ya está en estado '…'* |

## 4.4 Reprogramaciones en bloque

Ruta: **Medicina Física › Reprogramaciones en Bloque**. Mueve varias sesiones a otra programación, por ejemplo cuando un tecnólogo falta. La pantalla pide los **códigos de las sesiones a mover** (separados por coma) y el **código de la programación destino**, con un **Mensaje** opcional para los pacientes; cópielos de las pantallas de *Sesiones* y *Bloqueo de Programación*, y pulse **Reprogramar**. Si le resulta difícil, pida apoyo a soporte técnico. La tabla muestra Tecnólogo, Paciente, Nueva programación y Nueva hora.

| Regla | Mensaje |
|---|---|
| La destino debe estar activa. | *La programación destino no está activa* |
| Debe tener cupos para todas. | *La programación destino no tiene cupos suficientes para reprogramar todas las sesiones* |
| Solo se mueven sesiones programadas. | *La sesión … no está en estado 'programada'* |

## 4.5 Tablero de control

Ruta: **Medicina Física › Tablero de Control**. Resume por **Fecha** las programaciones con su Programa, Tecnólogo, Turno, **Cupos**, Estado y, si están bloqueadas, el **Motivo**.
