# 4. Empleados y catálogos generales (consulta)

## 4.1 Seguridad › Empleados

Ruta: **Seguridad › Empleados** (*Cuentas administradas en SIGARH › Mantenimiento › Usuarios. Solo consulta desde aquí*). Sirve para ver quién tiene cuenta y qué puede hacer.

- **Filtros:** **Buscar** (nombre, correo o DNI), **Rol** y **Estado**.
- **Tabla:** Empleado, Cuenta, Rol, **Perfil hospitalario** y Estado. **Ver detalle** amplía la ficha.

| Aviso | Qué significa |
|---|---|
| *No vinculado a ningún empleado* | La cuenta no tiene ficha de personal; no podrá firmar ni usar su bandeja (SIG-01). |
| *No tiene perfil asignado — no puede operar módulos hasta que SIGARH le asigne uno* | Falta asignarle un perfil (manual SIG-04, capítulo 4). |

## 4.2 General

Tres catálogos de consulta, con búsqueda y paginación de 20 en 20:

| Pantalla | Qué muestra | Filtros |
|---|---|---|
| **Servicios** | Los servicios hospitalarios del catálogo de Mantenimiento: Código, Nombre, Departamento y **Tiempo de atención**. Si no está configurado, indica *No configurado (usa 15 min por defecto)*. | *Nombre o código…* |
| **Diagnósticos** | El catálogo **CIE-10**: Código, Descripción, Capítulo y Sexo. | *Código CIE-10 o descripción…* y **Capítulo** |
| **Paquetes** | Paquetes de medicamentos por especialidad: Código, Nombre y Especialidad; **Ver detalle** lista cada Medicamento, su DCI, Presentación y Cantidad. | *Nombre o código…* |

Para cambiar un servicio, un tiempo de atención o un paquete, use SIGARH (manual SIG-03, capítulo 7).
