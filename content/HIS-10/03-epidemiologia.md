# 3. Epidemiología: fichas de notificación

Algunas enfermedades **deben notificarse** al sistema de vigilancia epidemiológica (*Ficha de notificación obligatoria al sistema de vigilancia epidemiológica*). El hospital lleva cinco fichas: **Covid**, **Cáncer**, **Diabetes**, **Dengue** y **Leptospirosis**. Cada una es una pantalla con la misma estructura.

<figure class="captura"><div class="marco"><img src="img/epi-ficha.png" alt="Ficha epidemiológica" data-ruta="/app/epidemiologia/ficha-dengue" data-perfil="Médico (datos de prueba)"></div>
<figcaption>Figura 2. Ficha de notificación.</figcaption></figure>

La lista muestra **N.° de ficha**, **Paciente**, **Origen**, **Fecha de notificación**, **Médico notificante** y **Envío**. Se filtra por **Todas**, **Registradas** y **Enviadas a la red de salud**. **Ver** abre la ficha.

## 3.1 Registrar una ficha

Pulse **Nueva ficha**.

| Campo | Obligatorio | Descripción |
|---|:-:|---|
| Origen | <span class="no">No</span> | La atención de la que nace la ficha (consulta externa o emergencia). |
| Código del origen y código del paciente | Según el origen | Códigos largos de la atención y del paciente, que se copian de la dirección de su pantalla (manuales HIS-02, HIS-03). Si le resulta difícil, pida apoyo a soporte técnico. |
| Médico notificante | <span class="si">Sí</span> | Quien notifica. Debe tener **colegiatura y habilitación registradas**. |
| Diagnóstico CIE-10 | <span class="no">No</span> | Opcional. |
| **Datos clínicos** | Ver tabla | Cambian según la enfermedad. |
| Observaciones | <span class="no">No</span> | Notas. |

### Datos clínicos de cada ficha

| Ficha | Campos (\* = obligatorio) |
|---|---|
| **Covid** | Fecha de inicio de síntomas\*, síntomas, contacto con caso confirmado, tipo y resultado de la prueba, fecha de la prueba, condición, requiere aislamiento |
| **Dengue** | Fecha de inicio de síntomas\*, signos de alarma, **clasificación**\*, prueba serológica y su resultado, zona probable de infección, plaquetas, hematocrito |
| **Leptospirosis** | Fecha de inicio de síntomas\*, exposición a agua contaminada y a roedores, ocupación de riesgo, síntomas, prueba diagnóstica y su resultado |
| **Diabetes** | **Tipo de diabetes**\*, **fecha de diagnóstico**\*, glucosa en ayunas (mg/dL), HbA1c (%), IMC, complicaciones, tratamiento |
| **Cáncer** | **Sitio primario**\*, estadio, **fecha de diagnóstico**\*, **método diagnóstico**\*, tratamiento indicado, hábito de tabaco, antecedente familiar |

Pulse **Registrar ficha**. Para cada atención hay **una sola ficha de cada tipo**: *Ya existe una ficha … para esta atención*.

## 3.2 Enviar la ficha

Cuando la ficha esté lista, ábrala con **Ver** y pulse **Marcar enviado** una vez enviada a la red de salud. Pasa de **Registrada** a **Enviada a la red de salud**; no se marca dos veces (*Esta ficha ya fue marcada como enviada*).

| Mensaje | Qué hacer |
|---|---|
| *El médico notificante debe tener colegiatura y habilitación registrada* | Complete la ficha del médico en SIGARH (SIG-01). |
| *Atención médica no encontrada* / *Atención de emergencia no encontrada* | Revise el código del origen. |
| *Paciente no encontrado* / *Diagnóstico CIE-10 no encontrado* | Revise el código escrito. |
