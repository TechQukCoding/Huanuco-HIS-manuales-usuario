-- Datos FICTICIOS de Centro Quirurgico para la captura del manual HIS-05 (cq-cirugia.png).
-- Crea, si no existen: un quirofano (sala tipo QUIROFANO), 1 solicitud quirurgica y 1 cirugia PROGRAMADA para manana.
-- Es seguro repetirlo: si ya existe, no hace nada. Usa un paciente, empleados y un diagnostico CIE-10 que ya existan.
--
-- Ejecutar desde la carpeta del repo de manuales (cmd):
--   docker exec -i -e PGPASSWORD=erp_password erp_postgres psql -U erp_user -d his_prueba < scripts\capturas\datos_cirugia_prueba.sql
DO $$
DECLARE
  tid uuid; pid uuid; sid uuid; piso uuid; cie uuid; cir uuid; anes uuid; sol uuid;
  utc timestamp := (now() AT TIME ZONE 'utc');
  manana timestamp := date_trunc('day', now() AT TIME ZONE 'America/Lima') + interval '1 day 9 hours';
BEGIN
  IF EXISTS (SELECT 1 FROM cq_cirugias WHERE numero = 'CQ-PRUEBA-0001') THEN
    RAISE NOTICE 'La cirugia de prueba ya existe: no se repite.'; RETURN;
  END IF;

  SELECT p.id, p.tenant_id INTO pid, tid FROM patients p WHERE p.is_active ORDER BY p.dni LIMIT 1;
  IF pid IS NULL THEN RAISE EXCEPTION 'No hay pacientes activos en la base.'; END IF;

  SELECT id INTO sid FROM sigarh_salas WHERE tenant_id = tid AND tipo = 'QUIROFANO' AND is_active ORDER BY nombre LIMIT 1;
  IF sid IS NULL THEN
    SELECT id INTO piso FROM sigarh_pisos WHERE tenant_id = tid ORDER BY nombre LIMIT 1;
    sid := gen_random_uuid();
    INSERT INTO sigarh_salas (id, tenant_id, piso_id, nombre, codigo, capacidad, tipo, is_active, created_at, updated_at)
    VALUES (sid, tid, piso, 'Quirofano 1 (prueba)', 'QX-PRUEBA-1', 1, 'QUIROFANO', true, utc, utc);
  END IF;

  SELECT id INTO cie FROM sigarh_diagnosticos_cie10
   WHERE codigo_cie10 IN ('K35.8','K358','K35.9','K359') ORDER BY codigo_cie10 LIMIT 1;
  IF cie IS NULL THEN SELECT id INTO cie FROM sigarh_diagnosticos_cie10 ORDER BY codigo_cie10 LIMIT 1; END IF;
  IF cie IS NULL THEN RAISE EXCEPTION 'El catalogo CIE-10 esta vacio.'; END IF;

  SELECT e.id INTO cir FROM sigarh_empleados e JOIN sigarh_profesiones pr ON pr.id = e.profesion_id
   WHERE e.tenant_id = tid AND pr.nombre ILIKE 'M_dico Cirujano%' ORDER BY e.id LIMIT 1;
  IF cir IS NULL THEN SELECT id INTO cir FROM sigarh_empleados WHERE tenant_id = tid ORDER BY id LIMIT 1; END IF;
  IF cir IS NULL THEN RAISE EXCEPTION 'No hay empleados registrados (SIG-01).'; END IF;
  SELECT id INTO anes FROM sigarh_empleados WHERE tenant_id = tid AND id <> cir ORDER BY id LIMIT 1;

  sol := gen_random_uuid();
  INSERT INTO cq_solicitudes (id, tenant_id, numero, patient_id, prioridad, diagnostico_cie10_id, procedimiento_propuesto,
                              lateralidad, tipo_anestesia_propuesta, duracion_estimada_min, cirujano_id, observaciones,
                              estado, registrado_por, created_at, updated_at)
  VALUES (sol, tid, 'SQ-PRUEBA-0001', pid, 'ELECTIVA', cie, 'Apendicectomia laparoscopica (dato ficticio)',
          'NO_APLICA', 'GENERAL', 90, cir, 'Solicitud ficticia para las capturas del manual HIS-05',
          'PROGRAMADA', 'Datos de prueba', utc, utc);

  INSERT INTO cq_cirugias (id, tenant_id, numero, solicitud_id, patient_id, sala_id, inicio_programado, fin_programado,
                           cirujano_id, anestesiologo_id, estado, muestra_patologia, registrado_por, created_at, updated_at)
  VALUES (gen_random_uuid(), tid, 'CQ-PRUEBA-0001', sol, pid, sid, manana, manana + interval '90 minutes',
          cir, anes, 'PROGRAMADA', false, 'Datos de prueba', utc, utc);
  RAISE NOTICE 'Cirugia de prueba creada.';
END $$;

\pset format unaligned
\pset tuples_only on
\echo
\echo === Copie esta linea en config/capturas.local.yml, debajo de la linea rutas: ===
SELECT '  "cq-cirugia.png": "/app/centro-quirurgico/cirugia/' || id || '"'
  FROM cq_cirugias WHERE numero = 'CQ-PRUEBA-0001';
