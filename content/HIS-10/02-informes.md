# 2. Informes de gestión

## 2.1 Reporte por médico

Ruta: **Informes › Reporte por Médico**. Elija **Desde**, **Hasta** y, si lo desea, un **Médico**.

<figure class="captura compacta"><div class="marco"><img src="img/inf-reporte-medico.png" alt="Reporte por médico" data-ruta="/app/informes/reporte-medico" data-perfil="Jefatura (datos de prueba)"></div>
<figcaption>Figura 1. Reporte por médico.</figcaption></figure>

La tabla muestra, por médico: **DNI**, **Citas programadas**, **Atendidas**, **No asistió**, **Canceladas**, **Atenciones firmadas** (con el desglose de consulta externa y emergencia) e **Interconsultas**. Arriba indica cuántos médicos tuvieron actividad en el rango. Si no hubo: *Sin actividad médica registrada en este rango.*

## 2.2 Reportes de hospitalización

Ruta: **Informes › Reportes de Hospitalización** (*Ingresos, altas, estancia y ocupación de camas*). Muestra indicadores del rango y una tabla por **Especialidad** con los **ingresos**. Úselo para ver cuánto se ocupan las camas y cuánto dura la estancia.

## 2.3 Gestión de cupos

Ruta: **Informes › Gestión Cupos** (*Cupos programados, usados y disponibles por programación*). Cada fila es una programación médica: **Código**, **Fecha**, **Turno**, **Médico**, **Servicio**, **Estado**, **Cupos totales**, **Usados**, **Disponibles** y **% de ocupación**. Sirve para ver qué agendas están llenas y cuáles tienen cupos sin usar (manual HIS-01, capítulo 3).

## 2.4 Gestión de tickets

Ruta: **Informes › Gestión Tickets** (*Órdenes de laboratorio, imagenología y recetas por estado*). Cuenta cuántas **órdenes de laboratorio**, **estudios de imágenes** y **recetas** hay en cada estado (pendiente, en proceso, atendida…), para detectar cuellos de botella (manuales HIS-07 y HIS-08).

## 2.5 Visor de colas

Ruta: **Informes › Visor Colas** (*Pacientes en espera por servicio en este momento*). Muestra cuántos pacientes esperan en cada fila del turnero (manual HIS-01, capítulo 6). Pulse **Actualizar** para ver el estado actual.

## 2.6 Externos

Ruta: **Informes › Externos**. Lista las **referencias** enviadas a otros establecimientos: N.° de referencia, Fecha, Destino, Especialidad, Estado, si ya hay **contrarreferencia** y los **días** transcurridos (manual HIS-01, capítulo 7).

!!! tip "Consejo"
    En **Externos**, ordene por los **días** transcurridos para encontrar las referencias que llevan mucho tiempo **sin contrarreferencia** y reclamarlas.
