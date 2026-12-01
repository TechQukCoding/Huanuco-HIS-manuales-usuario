# Manuales de usuario · ERP Hospitalario (Techquk)

Documentación de usuario del ERP Hospitalario (paneles **ERP**, **HIS** y **SIGARH**).
Se redacta en Markdown + CSS y se exporta a PDF con el estilo del brochure de Techquk.

## Uso rápido

```bash
pip install weasyprint markdown jinja2 pyyaml pymupdf
python scripts/build.py            # genera dist/*.pdf de todos los manuales
python scripts/build.py HIS-08     # solo uno
python scripts/cobertura.py ../ERP--Hospital-Nivel-II--Huanuco-   # ¿algún grupo del menú sin manual?
```

No requiere navegador: el PDF se genera con WeasyPrint.

## Estructura

```
config/proyecto.yml     datos del cliente/versión (portada, contraportada)
config/manuales.yml     mapa de los 18 manuales -> grupos del menú del ERP
theme/                  theme.css, fuentes (Sora, Inter) y logos
content/<CODIGO>/       manual.yml + capítulos .md (orden alfabético) + img/
capturas/               capturas originales por manual
scripts/                build.py, cobertura.py
docs/cobertura.md       generado: grupo del ERP -> manual
dist/                   salida (PDF ignorados por git; publicar como releases)
```

## Los 18 manuales

GEN-00 · ERP-01 · SIG-01…04 · HIS-01…11 · NUT-01 (ver `config/manuales.yml`).

## Reglas de estilo

- Marca Techquk; el hospital aparece solo como "Preparado para" (`config/proyecto.yml`).
- Capturas con llamadas numeradas (`<span class="pin">`) y su leyenda (`<ol class="leyenda">`).
- Procedimientos en `<ol class="pasos">`; avisos con `!!! tip|important|note`.
- Solo datos ficticios en capturas y ejemplos. Nunca datos reales de pacientes.
- Cada manual indica la versión del ERP contra la que se validó.

## Estado

| Manual | Estado |
|---|---|
| GEN-00 Acceso y uso general | Versión final 1.0 · 18 págs · capturas reales · PDF en `pdf/` |
| ERP-01 Administración central | Versión final 1.0 · 21 págs · capturas reales · PDF en `pdf/` |
| SIG-04 Mantenimiento y seguridad | Versión final 1.0 · 25 págs · capturas reales · PDF en `pdf/` |
| SIG-01 RR. HH. y Movimientos | Versión final 1.0 · 25 págs · capturas reales · PDF en `pdf/` |
| SIG-02 Roles de turno | Versión final 1.0 · 20 págs · capturas reales · PDF en `pdf/` |
| SIG-03 Infraestructura y configuración | Versión final 1.0 · 21 págs · capturas reales · PDF en `pdf/` |
| HIS-01 Admisión, Turnero y Referencias | Versión final 1.0 · 27 págs · capturas reales · PDF en `pdf/` |
| HIS-02 Consulta Externa, Telesalud y Procedimientos | Versión final 1.0 · 25 págs · capturas reales · PDF en `pdf/` |
| HIS-03 Emergencia | Versión final 1.0 · 16 págs · capturas reales · PDF en `pdf/` |
| HIS-04 Hospitalización y Cuidados Intensivos | Versión final 1.0 · 17 págs · capturas reales · PDF en `pdf/` |
| HIS-05 Áreas quirúrgicas y de apoyo | Versión final 1.0 · 20 págs · capturas reales · PDF en `pdf/` |
| HIS-08 Farmacia | Versión final 1.0 · 11 págs · capturas reales · PDF en `pdf/` |
| HIS-09 Caja, Facturación y SIS | Versión final 1.0 · 11 págs · capturas reales · PDF en `pdf/` |
| HIS-07 Laboratorio e Imágenes | Versión final 1.0 · 11 págs · capturas reales · PDF en `pdf/` |
| HIS-11 Archivo Clínico, Firma y Administración del HIS | Versión final 1.0 · 11 págs · capturas reales · PDF en `pdf/` |
| HIS-10 Informes, Epidemiología y Registro HIS | Versión final 1.0 · 11 págs · capturas reales · PDF en `pdf/` |
| NUT-01 Nutrición y Dietética | Versión final 1.0 · 11 págs · capturas reales · PDF en `pdf/` |
| HIS-06 Servicios especializados | Versión final 1.0 · 15 págs · capturas reales · PDF en `pdf/` |

**Los 18 manuales están redactados (borrador 0.9).** Falta: capturas restantes, números de llamada, revisión con la aplicación y PDF finales.

Capturas por tomar: `docs/capturas-pendientes.md` (se regenera con `build.py`). Cómo tomarlas: `scripts/capturas/README.md`.
Puntos por confirmar con la app corriendo: `docs/pendientes-de-validacion.md`.
