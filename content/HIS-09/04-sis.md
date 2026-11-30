# 4. SIS: afiliaciones y formato FUA

El **FUA** (Formato Único de Atención) es el documento con el que el hospital cobra al **Seguro Integral de Salud** las atenciones de sus afiliados. Se genera **desde una atención firmada** y se sigue hasta su pago.

## 4.1 Afiliaciones SIS

Ruta: **SIS › Afiliaciones SIS**. La tabla muestra Paciente, DNI, H.C., Seguro, **N.° de afiliación** y Estado. Para corregir un dato, pulse **Corregir afiliación**, escriba el **N.° de afiliación SIS** y confirme. **Un FUA no se puede enviar sin el número de afiliación.**

## 4.2 Formato FUA

Ruta: **SIS › Formato FUA** (*SIS · Seguro Integral de Salud*).

<figure class="captura"><div class="marco"><img src="img/sis-fua.png" alt="Formato FUA" data-ruta="/app/sis/formato-fua" data-perfil="Personal de seguros (datos de prueba)"></div>
<figcaption>Figura 2. Formato FUA.</figcaption></figure>

- **Filtros:** *Paciente, DNI o N.° FUA* y **Estado**. **Actualizar** recarga la lista.
- **Tabla:** N.° FUA, Paciente, Seguro, Fecha de atención y Estado.

### Generar un FUA

Pulse **Generar FUA** y elija la atención.

| Regla | Mensaje |
|---|---|
| Solo atenciones firmadas. | *Solo se genera FUA de una atención firmada* |
| En hospitalización, tras el alta. | *El FUA de una hospitalización se genera después del alta con epicrisis firmada* |
| El seguro debe ser el SIS. | *Esta atención no está financiada por un seguro que exija FUA (SIS)* |
| Un solo FUA por atención. | *Esta atención ya tiene un FUA generado* |

### Completar y enviar

Abra el FUA con **Ver detalle**: verá las **prestaciones** (código, descripción, tipo, cantidad y fuente), las **observaciones** del SIS y el **historial** de cambios. El aviso **Antes de enviar, complete:** lista lo que falta; cuando todo está listo dice **Listo para enviar.**

| Para enviar el FUA debe existir | Dónde se corrige |
|---|---|
| Documento de identidad del paciente | Admisión › Pacientes (manual HIS-01) |
| Número de afiliación SIS | **Corregir afiliación** (4.1) |
| Diagnóstico CIE-10 del episodio | La atención médica |
| Profesional responsable con colegiatura | SIGARH › Recursos Humanos (SIG-01) |
| Prestaciones consolidadas | **Volver a consolidar prestaciones** |
| Epicrisis firmada (hospitalización) | Expediente (HIS-04) |

Si falta algo: *No se puede enviar: …*.

### Estados del FUA

<div class="flujo">
<span class="paso">Generado</span><span class="flecha">›</span>
<span class="paso ko">Enviado</span><span class="flecha">›</span>
<span class="paso ok">Pagado</span>
</div>

| Acción | Efecto |
|---|---|
| **Marcar enviado** | Pasa a **Enviado** (cuando el FUA está listo). |
| **Registrar observación del SIS** | El SIS lo observó: escriba el **Código de la observación** y el motivo. Pasa a **Observado**. |
| **Subsanar** / **Reenviar al SIS** | Corrija lo observado y reenvíelo. |
| **Marcar pagado** | Escriba el **Monto pagado por el SIS (S/)**. Pasa a **Pagado**. |
| **Marcar rechazado** | El SIS lo rechazó: escriba el **motivo**. |
| **Anular** | Deja sin efecto el FUA, con su **motivo**. |
| **PDF** | Descarga el FUA. |

Un FUA ya cerrado no admite cambios (*Este FUA ya está … y no admite más cambios*), y solo se pasa de un estado a los permitidos (*No se puede pasar de '…' a '…'*).
