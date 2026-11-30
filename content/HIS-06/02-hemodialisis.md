# 2. Hemodiálisis

Cuatro pantallas: **Programa**, **Agenda de sesiones**, **Puestos** e **Indicadores**.

<div class="flujo">
<span class="paso">Inscribir al paciente</span><span class="flecha">›</span>
<span class="paso ok">Serología vigente</span><span class="flecha">›</span>
<span class="paso">Agenda de sesiones</span><span class="flecha">›</span>
<span class="paso ko">Sesión en un puesto</span>
</div>

## 2.1 Programa de hemodiálisis

Ruta: **Hemodiálisis › Programa** (*Pacientes del programa crónico con su serología, acceso, agenda y último Kt/V*).

<figure class="captura"><div class="marco"><img src="img/hd-programa.png" alt="Programa de hemodiálisis" data-ruta="/app/hemodialisis/programa" data-perfil="Nefrólogo (datos de prueba)"></div>
<figcaption>Figura 1. Programa de hemodiálisis.</figcaption></figure>

La tabla muestra Paciente, **Agenda y acceso**, **Serología**, **Último Kt/V**, Última sesión y Estado. **Ficha** abre al paciente.

### Inscribir a un paciente

Pulse **Inscribir paciente**:

| Campo | Obligatorio | Descripción |
|---|:-:|---|
| Paciente | <span class="si">Sí</span> | Si ya está inscrito: *Este paciente ya está inscrito en el programa de hemodiálisis*. |
| Peso seco (kg) | <span class="si">Sí</span> | Peso objetivo sin exceso de líquido. |
| Diagnóstico (CIE-10) y Nefrólogo responsable | <span class="no">No</span> | Diagnóstico de base y médico a cargo. |
| Acceso vascular y fecha de creación | <span class="no">No</span> | Tipo de acceso y cuándo se creó (no puede ser futura). |
| Turno habitual y Días de diálisis | <span class="no">No</span> | Para generar la agenda. |
| Observaciones | <span class="no">No</span> | Notas. |

### La ficha del paciente

| Sección | Qué se registra |
|---|---|
| **Datos del programa** | Turno habitual, días, nefrólogo, diagnóstico y observaciones. |
| **Prescripción** | Pulse **Prescribir**: Nefrólogo, **Duración (h)**, **Peso seco**, **Qb** y **Qd** (flujos de sangre y dializado), **Dializador** (obligatorios), baño de sodio, potasio y calcio, bicarbonato, anticoagulación, dosis de heparina e indicaciones. |
| **Serología** | **Fecha**, **HBsAg**, **Anti-VHC**, **VIH** y **Anti-HBs**. *La fecha de la serología no puede ser futura.* |
| **Controles de laboratorio** | **Kt/V**, **URR**, **Hb**, **albúmina**, K, Ca, P y PTH. El Kt/V se calcula con una sesión completada. |
| **Accesos vasculares** | **Registrar acceso** (Tipo, Sitio, Fecha de creación); **Retirar** cuando se retira. |
| **Últimas sesiones** | Fecha, puesto, peso antes y después, UF, complicaciones y estado. |

**Egreso del programa…** da de baja al paciente con su motivo. Un paciente que ya egresó no recibe sesiones (*El paciente no está activo en el programa*).

## 2.2 Agenda de sesiones

Ruta: **Hemodiálisis › Agenda de sesiones** (*Sesiones del día por turno, ocupación de puestos e inicio de la diálisis*).

<ol class="pasos">
<li>Pulse <strong>Generar agenda de 7 días</strong>: el sistema programa las sesiones según el turno y los días de cada paciente activo. Se genera desde hoy en adelante.</li>
<li>Para una sesión fuera de agenda, use <strong>Sesión extra</strong> (<strong>Paciente del programa</strong>, <strong>Fecha</strong> y <strong>Turno</strong>).</li>
<li>Al llegar el paciente, pulse <strong>Iniciar</strong>: elija el <strong>Puesto</strong> (obligatorio), el <strong>Peso pre (kg)</strong>, la <strong>UF programada (L)</strong> y la <strong>PA pre</strong> (sistólica y diastólica), y confirme con <strong>Iniciar diálisis</strong>.</li>
<li>Si no llega, marque <strong>No asistió</strong>.</li>
</ol>

| Para iniciar la sesión | Mensaje si no se cumple |
|---|---|
| El paciente debe tener **serología** registrada (HBsAg y anti-VHC). | *Registre la serología (HBsAg y anti-VHC) antes de dializar al paciente* |
| La serología tiene **vigencia de 6 meses**. | *Serología vencida el …: actualícela (vigencia de 6 meses)* |
| El puesto debe estar disponible. | *El puesto … está en …* / *El puesto … tiene otra sesión en curso* |
| El **área** del puesto debe corresponder a la serología del paciente (común, VHB o VHC). | *Paciente de área …: el puesto … es de área …* |
| La sesión debe estar programada. | *No se puede iniciar una sesión '…'* |

### Durante y al final de la sesión

Abra la sesión en curso: en **Monitoreo intradiálisis** registre la **Hora**, la **PA** y una observación. Al terminar, en **Fin de la sesión** complete la **Hora de fin**, el **Peso post (kg)**, la **PA post**, las **Complicaciones** (con su detalle) y las observaciones, y pulse **Finalizar sesión**. Con **Suspender sesión…** la interrumpe con su motivo.

## 2.3 Puestos

Ruta: **Hemodiálisis › Puestos** (*Sillones y máquinas con su área serológica: común, VHB, VHC*). Con **Nuevo puesto** registre el **Código** (obligatorio, único: *Ya existe el puesto …*), el **Área serológica**, la **Marca / modelo de la máquina**, el **N.° de serie**, el **Estado** y una observación. **Editar** lo modifica; un puesto con sesión en curso no se cambia (*El puesto tiene una sesión en curso*).

!!! important "Importante"
    **Los pacientes con hepatitis B o C se dializan en puestos de su misma área.** Configure bien el área de cada puesto: el sistema no deja iniciar la sesión en uno que no corresponda.

## 2.4 Indicadores de calidad

Ruta: **Hemodiálisis › Indicadores** (*Adecuación dialítica, anemia, nutrición, accesos, serología y complicaciones del mes*). Elija el **Mes** para ver cómo se cumplen las metas del programa.
