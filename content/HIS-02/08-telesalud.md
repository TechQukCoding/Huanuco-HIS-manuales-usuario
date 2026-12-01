# 8. Telesalud

**Telesalud** gestiona las **teleconsultas**: consultas a distancia con médicos que tienen programaciones **virtuales**, es decir, con la modalidad **Virtual** en su programación médica (manual HIS-01, capítulo 4). Tiene cinco opciones.

## 8.1 Resumen de teleconsultas

*Citas virtuales, teleconsultas firmadas y no asistencia en el rango.* Elija **Desde** y **Hasta** (obligatorios) y pulse **Buscar**.

- **Indicadores:** **Citas virtuales programadas**, **Teleconsultas firmadas** y **Tasa de no asistencia**, que se resalta cuando **supera el 20 %**.
- **Tabla por médico:** Médico, Especialidad, Citas y Teleconsultas firmadas.

## 8.2 Guía rápida, monitor y médicos

- **Guía rápida MINSA:** pantalla de lectura con el **marco legal, las modalidades y la lista de verificación** de telesalud.
- **Monitor:** Fecha, Hora, Paciente, DNI, Médico y Estado de cada cita virtual del día.
- **Médicos** con programación virtual: Médico, DNI, CMP, Especialidades (con su RNE) y Contacto.

## 8.3 Formulario de solicitud

Una solicitud es un pedido del paciente para ser atendido a distancia.

<ol class="pasos">
<li>Pulse <strong>Nueva solicitud</strong>.</li>
<li>Escriba el <strong>DNI o ID del paciente</strong> (obligatorio).</li>
<li>Elija el <strong>Medio preferido</strong>: <strong>Llamada</strong>, <strong>WhatsApp</strong> o <strong>Videollamada</strong>.</li>
<li>Escriba el <strong>Motivo</strong> (obligatorio) y, si es distinto del registrado, el <strong>Contacto</strong>.</li>
<li>Pulse <strong>Registrar solicitud</strong>. Queda <strong>Pendiente</strong>.</li>
</ol>

Las solicitudes se filtran por estado (**Todas**, **Pendiente**, **Programada**, **Rechazada**). Una solicitud **pendiente** se resuelve así:

- **Programar:** la enlaza con una **cita virtual** del mismo paciente, si tiene una por enlazar.
- **Rechazar:** la cierra sin programar.

| Regla | Mensaje |
|---|---|
| La cita debe ser del mismo paciente. | *La cita pertenece a otro paciente* |
| La cita debe tener modalidad virtual. | *La cita debe pertenecer a una programación con modalidad VIRTUAL* |
| Una cita se enlaza a una sola solicitud. | *Esa cita ya está enlazada a otra solicitud* |
