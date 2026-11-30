# 5. Salud Ambiental: certificados de defunción

Ruta: **Salud Ambiental › Defunciones**. Registra el **certificado de defunción** de un paciente fallecido en el hospital y su envío a la autoridad de salud.

<figure class="captura"><div class="marco"><img src="img/sa-defunciones.png" alt="Certificados de defunción" data-ruta="/app/salud-ambiental/defunciones" data-perfil="Médico certificador (datos de prueba)"></div>
<figcaption>Figura 3. Certificados de defunción.</figcaption></figure>

La lista muestra **N.° de certificado**, **Fallecido**, Fecha, Tipo, **Causa A**, Médico y **Envío**. Se filtra por estado y por tipo.

## 5.1 Registrar un certificado

Pulse **Nuevo certificado**:

| Campo | Obligatorio | Descripción |
|---|:-:|---|
| Origen y código del origen | Según el caso | La atención de emergencia o la hospitalización donde falleció. |
| Código del paciente | Según el caso | Código largo del paciente (copie la parte final de la dirección de su ficha; si le resulta difícil, pida apoyo a soporte técnico). |
| Médico certificador | <span class="si">Sí</span> | Debe tener **colegiatura y habilitación registradas**. |
| Fecha y hora de defunción | <span class="si">Sí</span> | Momento del fallecimiento. |
| Lugar de defunción | <span class="si">Sí</span> | Dónde ocurrió. |
| Tipo de muerte | <span class="no">No</span> | Natural, violenta u otra. |
| **Causa A, directa (CIE-10)** | <span class="si">Sí</span> | Diagnóstico que causó directamente la muerte. |
| Causas B (intermedia), C (básica) y D (contribuyente) | <span class="no">No</span> | Cadena de causas, en CIE-10. |
| Observaciones | <span class="no">No</span> | Notas. |

Pulse **Emitir certificado**. Para ver o imprimir, use **PDF**.

| Regla | Mensaje |
|---|---|
| Un certificado por atención u hospitalización. | *Ya existe un certificado de defunción para esta atención / hospitalización* |
| Los diagnósticos deben existir. | *… diagnóstico CIE-10 no encontrado* |
| El médico debe estar habilitado. | *El médico certificador debe tener colegiatura y habilitación registrada* |

## 5.2 Marcar el envío

Cuando el certificado se envió a la autoridad, ábralo y pulse **Marcar enviado**. No se marca dos veces: *Este certificado ya fue marcado como enviado*.
