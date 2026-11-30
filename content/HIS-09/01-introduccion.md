# 1. Introducción

<p class="lead">Caja cobra lo que el paciente consumió en el hospital. Cada atención genera <strong>cargos</strong> en una <strong>cuenta</strong>; Caja los cobra y emite el comprobante. Si el paciente tiene SIS, además se prepara el <strong>FUA</strong> para cobrar al seguro.</p>

## 1.1 Qué contiene

| Grupo del menú | Pantallas | Capítulo |
|---|---|---|
| **Caja** | Mi Caja, Cobro por Paciente, Comprobantes de Pago, Cuentas | 2 |
| **Facturación** | Estado de Cuenta (la misma pantalla de Cuentas) | 2 |
| **Fact - Config** | Catálogo de Bienes e Insumos, Catálogo de Servicios | 3 |
| **SIS** | Afiliaciones SIS, Formato FUA | 4 |

## 1.2 El recorrido

<div class="flujo">
<span class="paso">Atención con cargos</span><span class="flecha">›</span>
<span class="paso ok">Cobro en Caja</span><span class="flecha">›</span>
<span class="paso ok">Comprobante</span><span class="flecha">›</span>
<span class="paso ko">FUA (pacientes SIS)</span>
</div>

## 1.3 Qué debe estar listo antes

- **Cajas** y **tarifas** configuradas en SIGARH (manual SIG-03, capítulo 5). Sin tarifa, el sistema no puede cobrar un servicio.
- La cuenta de quien cobra debe estar **vinculada a su ficha de empleado** (SIG-01, SIG-04).
