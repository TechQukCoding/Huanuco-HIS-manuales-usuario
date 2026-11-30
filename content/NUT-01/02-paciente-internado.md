# 2. Paciente internado

Ruta: **Nutrición y Dietética › Pacientes** (*Pacientes internados*). La lista muestra Cama, Paciente, **Evaluación nutricional** (*Sin evaluación* si falta) y **Prescripción vigente** (*Sin prescripción* si falta). **Abrir** entra a la **Ficha nutricional** (*Evaluación, prescripción dietética y raciones del paciente internado*).

<figure class="captura"><div class="marco"><img src="img/nut-ficha.png" alt="Ficha nutricional" data-ruta="/app/nutricion/paciente/[id]" data-perfil="Nutricionista (datos de prueba)"></div>
<figcaption>Figura 1. Ficha nutricional del paciente.</figcaption></figure>

La ficha tiene cinco bloques: **Evaluación nutricional**, **Prescripción dietética vigente**, **Historial de prescripciones**, **Evaluaciones anteriores** y **Raciones de los últimos 7 días**.

## 2.1 Evaluación nutricional

Pulse **Nueva evaluación**:

| Campo | Obligatorio | Descripción |
|---|:-:|---|
| Nutricionista | <span class="si">Sí</span> | Quien evalúa. |
| Peso (kg) y Talla (cm) | <span class="si">Sí</span> | El sistema calcula el **IMC**: *Peso y talla dan un IMC imposible; revise los datos* si no es creíble. |
| Circunferencia braquial (cm) | <span class="no">No</span> | Opcional. |
| NRS-2002: deterioro nutricional y severidad de la enfermedad | <span class="no">No</span> | Puntajes de riesgo; con ellos el sistema indica si hay **riesgo nutricional** o *Sin riesgo nutricional*. |
| Diagnóstico nutricional | <span class="si">Sí</span> | Conclusión de la evaluación. |
| Energía (kcal/día) y Proteínas (g/día) | <span class="no">No</span> | Requerimientos calculados. |
| Fecha y hora | <span class="no">No</span> | Por defecto, el momento actual. |
| Plan nutricional | <span class="no">No</span> | Conducta a seguir. |

Pulse **Guardar**. Las evaluaciones previas quedan en *Evaluaciones anteriores* (Fecha, Peso e IMC, NRS y Diagnóstico).

## 2.2 Prescripción dietética

Pulse **Prescribir**:

| Campo | Obligatorio | Descripción |
|---|:-:|---|
| Vía | <span class="si">Sí</span> | **Oral**, **Enteral**, **Parenteral** o **NPO** (nada por vía oral). |
| Prescribe | <span class="si">Sí</span> | Quien indica la dieta. |
| Régimen | <span class="si">Sí</span> | Tipo de dieta (capítulo 3). Debe estar activo: *El régimen está inactivo*. |
| Fórmula (enteral) o Mezcla (parenteral) | <span class="si">Sí</span> | Solo según la vía. |
| Volumen (ml/día) | <span class="si">Sí</span> | En vías enteral y parenteral. |
| Energía (kcal/día) | <span class="no">No</span> | Aporte indicado. |
| Tiempos de comida (oral) o Tomas | <span class="si">Sí</span> | Desayuno, almuerzo, cena, etc. |
| Restricciones e indicaciones (o Motivo si es NPO) | <span class="no">No</span> | Alergias, restricciones y otras indicaciones. |

Pulse **Guardar**. Para retirar la dieta, pulse **Suspender**; una prescripción cerrada ya no se modifica (*La prescripción ya está cerrada*).

| Mensaje | Qué significa |
|---|---|
| *El paciente ya fue dado de alta* | No se registra nada de un paciente egresado. |
| *Hospitalización no encontrada* | Revise la hospitalización (HIS-04). |
| *Fecha u hora inválida* | Corrija la fecha. |
