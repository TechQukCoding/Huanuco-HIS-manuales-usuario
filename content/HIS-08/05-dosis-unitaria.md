# 5. Dosis unitaria

Ruta: **Farmacia › Dosis unitaria** (*Despacho diario por cama a partir de las indicaciones de medicamento del expediente de hospitalización*). Entrega a cada paciente internado **solo las dosis del día**.

<figure class="captura compacta"><div class="marco"><img src="img/farm-dosis-unitaria.png" alt="Dosis unitaria" data-ruta="/app/farmacia/dosis-unitaria" data-perfil="Personal de farmacia (datos de prueba)"></div>
<figcaption>Figura 3. Dosis unitaria.</figcaption></figure>

## 5.1 Despachar

<ol class="pasos">
<li>Elija la <strong>farmacia que despacha</strong> (<em>Seleccione la farmacia que despacha para ver el stock y despachar</em>).</li>
<li>En <strong>Por despachar</strong> verá cada indicación con su Dosis / vía, Horarios, Dosis, Unidades por dosis, cantidad <strong>A despachar</strong> y Stock.</li>
<li>Pulse <strong>Despachar</strong>. El despacho queda en <strong>Despachos del día</strong>.</li>
<li>Abra el despacho con <strong>Abrir</strong> y descargue la <strong>Hoja de despacho (PDF)</strong> para llevarla al servicio.</li>
</ol>

| Regla | Mensaje |
|---|---|
| La indicación debe estar vigente y vinculada al catálogo. | *La indicación … está suspendida* / *… no está vinculada al catálogo de medicamentos* |
| El paciente debe seguir internado. | *El paciente ya no está internado* |
| Una dosis se despacha una vez por día. | *… ya se despachó para el …* |
| Debe haber stock. | *Stock insuficiente de … en …* |

## 5.2 Devolver o anular

- **Devolución:** en el despacho, elija **Devolución** y complete la **Cantidad**, la **Condición** (reintegrable, o *No reintegrable: dañado, contaminado, vencido*) y el **Motivo**. Pulse **Registrar devolución**. Solo se devuelve lo no usado (*Solo quedan … unidades por devolver*); un lote vencido solo se devuelve como no reintegrable.
- **Anular:** deja sin efecto el despacho completo, y solo si **no tiene devoluciones** registradas.
