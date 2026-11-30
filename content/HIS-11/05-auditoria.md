# 5. Auditoría

La auditoría guarda **qué se hizo, quién lo hizo y cuándo**. Es de solo consulta.

## 5.1 Auditoría

Ruta: **Auditoría › Auditoría** (*Registro detallado de cambios por módulo, usuario y acción*).

<figure class="captura"><div class="marco"><img src="img/audit-his.png" alt="Auditoría del hospital" data-ruta="/app/auditoria/auditoria" data-perfil="Jefatura (datos de prueba)"></div>
<figcaption>Figura 3. Auditoría.</figcaption></figure>

- **Filtros:** **Módulo**, **Acción**, **Usuario**, **Buscar** (por código o descripción), **Desde** y **Hasta**. **Limpiar** los quita.
- **Tabla:** Fecha, Usuario, Módulo, Acción y Registro. **Ver detalle** muestra el cambio completo.
- **Exportar CSV** descarga la consulta actual.

!!! important "Importante"
    **Las fechas de la auditoría están en hora UTC**, no en hora de Lima: la hora de Lima es 5 horas **menos**. Téngalo en cuenta al comparar con otros registros.

## 5.2 Auditoría General

Ruta: **Auditoría › Auditoría General** (*Resumen agregado de la actividad registrada en el período*). Elija **Desde** y **Hasta** para ver cuánta actividad hubo, agrupada por módulo y por acción. Úsela para detectar picos o módulos con movimientos inusuales y luego revise el detalle en *Auditoría*.

!!! tip "Consejo"
    Ante un cambio sospechoso, filtre por **Usuario** y por **Módulo** y use **Ver detalle**: muestra los valores **antes** y **después** del cambio.
