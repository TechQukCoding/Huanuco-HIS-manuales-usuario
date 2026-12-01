# 2. Recetas y dispensación

Ruta: **Farmacia › Recetas** (*Recetas emitidas y dispensación por FEFO*). Aquí se entregan los medicamentos que el médico recetó.

<figure class="captura compacta"><div class="marco"><img src="img/farm-recetas.png" alt="Recetas de farmacia" data-ruta="/app/farmacia/recetas" data-perfil="Personal de farmacia (datos de prueba)"></div>
<figcaption>Figura 1. Recetas emitidas.</figcaption></figure>

- **Filtros:** **Almacén / farmacia**, **Fecha desde**, **Fecha hasta** y **Buscar**.
- **Tabla:** Receta, Paciente, Documento, Servicio y Estado. **Detalle** muestra los medicamentos; **PDF** descarga la receta.

## 2.1 Dispensar una receta

<ol class="pasos">
<li>Busque la receta y pulse <strong>Detalle</strong>.</li>
<li>Pulse <strong>Dispensar por FEFO</strong>.</li>
<li>Elija la <strong>Farmacia que dispensa</strong> y confirme la <strong>cantidad a dispensar</strong> de cada medicamento.</li>
<li>Pulse confirmar. Use <strong>Imprimir / PDF</strong> para entregar la constancia.</li>
</ol>

El sistema toma de cada medicamento el **lote que vence primero** y descuenta el stock de la farmacia elegida.

!!! important "Importante"
    Si la receta no aparece o está sin firmar, **la atención del médico aún no se cerró** (manual HIS-02, capítulo 4). Pídale que la firme con su PIN.

| Regla | Mensaje |
|---|---|
| Solo se dispensan recetas **firmadas**. | *La receta aún no está firmada: el médico debe cerrar y firmar la atención.* |
| No se entrega más de lo recetado. | *La cantidad supera lo prescrito* |
| Debe haber stock. | *Stock insuficiente: …* |
