#!/usr/bin/env python3
"""Toma las capturas de pantalla de los manuales con Playwright.

Lee docs/capturas-pendientes.md (que genera scripts/build.py), inicia sesión en cada panel
con una cuenta de PRUEBA y guarda cada PNG en content/<MANUAL>/img/<archivo>.

Uso:
  python scripts/capturas/capturar.py --lista                 # solo muestra qué se tomaría
  python scripts/capturas/capturar.py                         # todas las pendientes
  python scripts/capturas/capturar.py --manual HIS-01         # solo un manual
  python scripts/capturas/capturar.py --archivo adm-citados.png
  python scripts/capturas/capturar.py --headed                # con navegador visible
  python scripts/capturas/capturar.py --rehacer               # vuelve a tomar las que ya existen
"""
import argparse, os, re, sys, pathlib, time
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
CFG = yaml.safe_load((ROOT / "config/capturas.yml").read_text(encoding="utf8"))
# Ajustes propios de cada equipo (ids de registros de prueba, etc.): config/capturas.local.yml, que no se sube a git.
_LOCAL = ROOT / "config/capturas.local.yml"
if _LOCAL.exists():
    for _k, _v in (yaml.safe_load(_LOCAL.read_text(encoding="utf8")) or {}).items():
        if isinstance(_v, dict) and isinstance(CFG.get(_k), dict):
            CFG[_k].update(_v)
        else:
            CFG[_k] = _v


def leer_pendientes():
    filas = []
    for l in (ROOT / "docs/capturas-pendientes.md").read_text(encoding="utf8").splitlines():
        if l.startswith("| ") and not l.startswith("| Manual") and not l.startswith("|---"):
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if len(c) >= 5:
                filas.append(dict(manual=c[0], archivo=c[1], ruta=c[2], perfil=c[3], desc=c[4]))
    return filas


def panel_de(ruta):
    for nombre, p in CFG["paneles"].items():
        if ruta.startswith(p["prefijo"]):
            return nombre
    return None


def normalizar_totp(valor):
    """Quita espacios y guiones y valida que sea una clave base32 (A-Z y 2-7)."""
    clave = re.sub(r"[\s\-]", "", valor or "").upper()
    if not re.fullmatch(r"[A-Z2-7]{16,}", clave):
        sys.exit("CAP_ADMIN_TOTP no es una clave válida. Copie la 'clave manual' que aparece bajo el código QR del MFA "
                 "(solo letras A-Z y números 2-7; no use el texto de ejemplo).")
    return clave


def cuenta_para(panel, perfil):
    """Usuario a usar: para el HIS, la cuenta del perfil si existe en config; si no, la de CAP_HIS_USER."""
    pre = CFG["paneles"][panel]["env"]
    usr = os.environ.get(pre + "_USER")
    if panel == "his":
        for clave, correo in (CFG.get("cuentas_his") or {}).items():
            if clave.lower() in (perfil or "").lower():
                return correo
    return usr


def credenciales(panel, usuario=None):
    pre = CFG["paneles"][panel]["env"]
    usr, pwd = usuario or os.environ.get(pre + "_USER"), os.environ.get(pre + "_PASS")
    if not usr or not pwd:
        sys.exit(f"Faltan las variables de entorno {pre}_USER y {pre}_PASS (cuenta de PRUEBA del panel {panel}).")
    totp = os.environ.get(pre + "_TOTP")
    return usr, pwd, (normalizar_totp(totp) if (panel == "admin" and totp) else totp)


def volcar_diagnostico(page, panel, motivo):
    """Guarda una imagen y un resumen del texto visible para entender por qué falló el inicio de sesión."""
    destino = ROOT / "docs" / f"debug-login-{panel}.png"
    try:
        destino.parent.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=str(destino))
        texto = " ".join(page.inner_text("body").split())[:300]
    except Exception:
        texto = "(no se pudo leer la página)"
    return f"{motivo} Imagen: docs/debug-login-{panel}.png. Texto en pantalla: {texto}"


def iniciar_sesion(pw, browser, panel, usuario=None):
    from playwright.sync_api import TimeoutError as PWTimeout
    ctx = browser.new_context(viewport={"width": CFG["viewport"]["ancho"], "height": CFG["viewport"]["alto"]}, locale="es-PE")
    page = ctx.new_page()
    usr, pwd, totp = credenciales(panel, usuario)
    page.goto(CFG["base_url"] + CFG["paneles"][panel]["login"])
    page.get_by_label(re.compile("correo", re.I)).first.fill(usr)
    page.get_by_label(re.compile("contraseña", re.I)).first.fill(pwd)
    page.get_by_role("button", name=re.compile("iniciar sesión|ingresar", re.I)).first.click()
    if panel == "admin":
        # El ERP puede (a) entrar directo (MFA desactivado en pruebas), (b) pedir el código de seis casillas,
        # o (c) pedir configurar el MFA. Se espera a ver cuál ocurre.
        casilla = page.locator('input[autocomplete="one-time-code"], input[inputmode="numeric"], input[type="number"]').first
        modo = None
        for _ in range(60):                                  # hasta ~15 s
            if "login" not in page.url:
                modo = "directo"; break
            if casilla.count() and casilla.is_visible():
                modo = "codigo"; break
            if page.get_by_role("button", name=re.compile("ya la tengo", re.I)).count():
                modo = "configurar"; break
            page.wait_for_timeout(250)
        if modo == "configurar":
            sys.exit(volcar_diagnostico(page, panel, "La cuenta del ERP aún no tiene MFA configurado: confírmelo una vez a mano (o desactive el MFA en su entorno de pruebas)."))
        if modo is None:
            sys.exit(volcar_diagnostico(page, panel, "El ERP no respondió tras escribir la contraseña (¿credenciales incorrectas o bloqueo por intentos?)."))
        if modo == "codigo":
            if not totp:
                sys.exit("El panel ERP pide MFA: defina CAP_ADMIN_TOTP (la clave manual del MFA de la cuenta de prueba).")
            import pyotp
            resta = 30 - (time.time() % 30)
            if resta < 3:                                    # no usar un código a punto de vencer
                time.sleep(resta + 0.5)
            casilla.click()
            page.keyboard.type(pyotp.TOTP(totp).now(), delay=90)
    try:
        page.wait_for_url(lambda u: "login" not in u, timeout=20000)
    except PWTimeout:
        sys.exit(volcar_diagnostico(page, panel, f"No se pudo iniciar sesión en el panel {panel}."))
    return page          # se reutiliza esta pestaña: la aplicación guarda parte de la sesión por pestaña


def resolver_ruta(page, fila):
    """Devuelve la dirección final. Para rutas con [id] usa el override de config o entra al primer registro."""
    ruta = (CFG.get("rutas") or {}).get(fila["archivo"]) or fila["ruta"]
    if "[id]" not in ruta:
        return ruta
    lista = re.sub(r"/\[id\].*$", "", ruta)
    page.goto(CFG["base_url"] + lista)
    page.wait_for_load_state("networkidle")
    fila_tabla = page.locator("table tbody tr").first
    if fila_tabla.count() == 0:
        return None
    fila_tabla.click()
    page.wait_for_load_state("networkidle")
    return page.url.replace(CFG["base_url"], "")


def capturar(page, fila, destino):
    ruta = resolver_ruta(page, fila)
    if ruta is None:
        return "no hay registros de prueba para abrir"
    if not page.url.endswith(ruta):
        page.goto(CFG["base_url"] + ruta)
    page.wait_for_load_state("networkidle")
    from playwright.sync_api import TimeoutError as PWTimeout
    avisos = []
    for texto in (CFG.get("clics") or {}).get(fila["archivo"]) or []:
        try:
            page.get_by_role("button", name=re.compile(re.escape(texto), re.I)).first.click(timeout=10000)
            page.wait_for_load_state("networkidle")
        except PWTimeout:
            avisos.append(f"no se encontró el botón «{texto}»")
    page.wait_for_timeout(CFG.get("pausa_ms", 900))
    # Si la sesión se perdió, la pantalla es la de ingreso: NO se guarda (antes se guardaba como si fuera la captura).
    if "login" not in fila["ruta"].lower() and (
            "login" in page.url.lower() or (page.locator('input[type="password"]').count() > 0 and
            page.get_by_role("button", name=re.compile("iniciar sesión|ingresar", re.I)).count() > 0)):
        # Las páginas de perfil o de detalle de usuario tienen campos de contraseña propios: solo es el ingreso
        # si además aparece el botón «Iniciar sesión».
        return "La sesión se perdió: se mostró la pantalla de ingreso, no la página pedida. No se guardó la imagen."
    destino.parent.mkdir(parents=True, exist_ok=True)
    page.screenshot(path=str(destino), full_page=False)
    if avisos:   # la captura se guardó igual; se marca para que se revise
        try:
            texto_pantalla = " ".join(page.inner_text("body").split())[:250]
        except Exception:
            texto_pantalla = ""
        return "REVISAR: " + "; ".join(avisos) + f". Texto en pantalla: {texto_pantalla}"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manual"); ap.add_argument("--archivo")
    ap.add_argument("--lista", action="store_true"); ap.add_argument("--headed", action="store_true")
    ap.add_argument("--rehacer", action="store_true")
    a = ap.parse_args()

    filas = [f for f in leer_pendientes()
             if (not a.manual or f["manual"] == a.manual) and (not a.archivo or f["archivo"] == a.archivo)]
    if not a.rehacer:
        filas = [f for f in filas if not (ROOT / "content" / f["manual"] / "img" / f["archivo"]).exists()]
    if a.lista:
        for f in filas:
            print(f"{f['manual']:7} {f['archivo']:36} {f['ruta']:58} [{panel_de(f['ruta']) or 'público'}]  {f['perfil']}")
        print(f"\n{len(filas)} captura(s)."); return
    if not filas:
        print("No hay capturas pendientes."); return

    from playwright.sync_api import sync_playwright
    resultado, sesiones = [], {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=not a.headed)
        publico = browser.new_context(viewport={"width": CFG["viewport"]["ancho"], "height": CFG["viewport"]["alto"]}, locale="es-PE")
        for f in filas:
            panel = None if f["archivo"] in (CFG.get("sin_sesion") or []) else panel_de(f["ruta"])
            if f["perfil"].lower().startswith("administrador sin mfa"):
                resultado.append((f, "tome esta captura a mano (cuenta sin MFA configurado)")); continue
            usuario = cuenta_para(panel, f["perfil"]) if panel else None
            clave_ses = (panel, usuario)
            if panel and clave_ses not in sesiones:
                try:
                    sesiones[clave_ses] = iniciar_sesion(pw, browser, panel, usuario)
                except SystemExit as e:        # login imposible: se anota y se sigue con otros paneles
                    sesiones[clave_ses] = None
                    sesiones[(clave_ses, "motivo")] = str(e)
            if panel and sesiones.get(clave_ses) is None:
                resultado.append((f, "sin sesión: " + sesiones.get((clave_ses, "motivo"), "login falló")))
                print("FALLO", f["manual"], f["archivo"], "(no se pudo iniciar sesión)")
                continue
            if panel:
                page = sesiones[clave_ses]          # misma pestaña que inició sesión
            else:
                page = publico.new_page()
            destino = ROOT / "content" / f["manual"] / "img" / f["archivo"]
            try:
                err = capturar(page, f, destino)
            except Exception as e:                      # una captura fallida no detiene al resto
                err = f"{type(e).__name__}: {str(e)[:120]}"
                try:
                    (ROOT / "docs").mkdir(exist_ok=True)
                    page.screenshot(path=str(ROOT / "docs" / ("debug-" + f["archivo"])))
                    err += f" (imagen: docs/debug-{f['archivo']})"
                except Exception:
                    pass
            if not panel:
                page.close()
            resultado.append((f, err))
            print(("OK   " if not err else ("AVISO" if err.startswith("REVISAR") else "FALLO")), f["manual"], f["archivo"], err or "")
        browser.close()
    L = ["# Resultado de la última captura\n", "| Manual | Archivo | Resultado |", "|---|---|---|"]
    for f, e in resultado: L.append(f"| {f['manual']} | {f['archivo']} | {'OK' if not e else e} |")
    (ROOT / "docs/capturas-resultado.md").write_text("\n".join(L) + "\n", encoding="utf8")
    tomadas = sum(1 for _, e in resultado if not e or e.startswith("REVISAR"))
    print(f"\n{tomadas} de {len(resultado)} capturas tomadas. Detalle en docs/capturas-resultado.md")


if __name__ == "__main__":
    main()
