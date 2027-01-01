#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verificador independiente de las declaraciones tipo de Renta 2026.

Solo biblioteca estándar; no importa nada del repositorio. Reevalúa cada paso
desde los hechos y los parámetros declarados en los propios JSON, comprueba las
sumas de la cadena (bases, cuotas íntegras y líquidas, cuota diferencial),
la consistencia interna de las escalas, que ningún paso calculado queda sin
consumir, el bloque de obligación de declarar (art. 96 LIRPF), la comparación
individual/conjunta de P3 y los SHA-256 de las fuentes citadas en `sources/`.

Uso:  python3 tests/declaraciones_tipo/2026/verificar.py
Termina en segundos. Sale con código 1 si algo no cuadra.
"""
import hashlib
import json
import os
import sys
from decimal import Decimal, ROUND_HALF_UP, getcontext

getcontext().prec = 50

BASE = os.path.dirname(os.path.abspath(__file__))
RAIZ_REPO = os.path.abspath(os.path.join(BASE, "..", "..", ".."))

ERRORES = []

def error(msg):
    ERRORES.append(msg)
    print("ERROR: " + msg)

def r2(d):
    """Redondeo a céntimo entero, mitad al alza (convención ADR-003)."""
    return int(Decimal(d).quantize(Decimal("1"), rounding=ROUND_HALF_UP))

OPS_COMPARACION = {
    "<": lambda a, b: a < b,
    "<=": lambda a, b: a <= b,
    ">": lambda a, b: a > b,
    ">=": lambda a, b: a >= b,
    "==": lambda a, b: a == b,
}

def recoger_refs_pasos(nodo, acc):
    """Acumula en `acc` los ids de paso referenciados por un árbol de cálculo."""
    op = nodo.get("op")
    if op == "ref":
        r = nodo["ref"]
        if r.startswith("pasos."):
            acc.add(r[len("pasos."):])
    elif op in ("sum", "sub", "mul", "div", "min", "max"):
        for a in nodo["args"]:
            recoger_refs_pasos(a, acc)
    elif op == "redondear":
        recoger_refs_pasos(nodo["args"][0], acc)
    elif op == "pct":
        recoger_refs_pasos(nodo["base"], acc)
    elif op == "escala":
        recoger_refs_pasos(nodo["base"], acc)
    elif op == "tramo":
        recoger_refs_pasos(nodo["base"], acc)
        if nodo.get("formula"):
            recoger_refs_pasos(nodo["formula"], acc)
    elif op == "formula_lineal":
        recoger_refs_pasos(nodo["base"], acc)
    elif op == "proporcion":
        recoger_refs_pasos(nodo["anual"], acc)
        recoger_refs_pasos(nodo["meses"], acc)
    elif op == "cmp":
        recoger_refs_pasos(nodo["izq"], acc)
        recoger_refs_pasos(nodo["der"], acc)
    elif op == "si":
        recoger_refs_pasos(nodo["condicion"], acc)
        recoger_refs_pasos(nodo["si"], acc)
        recoger_refs_pasos(nodo["sino"], acc)

class Evaluador:
    """Reevaluador de árboles de cálculo con Decimal, independiente del generador."""

    def __init__(self, declaracion, donde):
        self.donde = donde
        self.hechos = declaracion["hechos"]
        self.params = {k: Decimal(v["valor"]) for k, v in declaracion["parametros"].items()}
        self.escalas = declaracion["escalas"]
        self.tramos = declaracion["tramos"]
        self.valores = {}  # id de paso -> Decimal ya redondeado (así se referencia en la cadena)

    def eval(self, nodo):
        op = nodo.get("op")
        if op == "const":
            return Decimal(nodo["centimos"])
        if op == "param":
            nombre = nodo["ref"]
            if nombre not in self.params:
                error("%s: parámetro no declarado: %s" % (self.donde, nombre))
                return Decimal(0)
            return self.params[nombre]
        if op == "ref":
            r = nodo["ref"]
            if r.startswith("hechos."):
                k = r[len("hechos."):]
                if k not in self.hechos or not isinstance(self.hechos[k], int):
                    error("%s: hecho no declarado o no entero: %s" % (self.donde, r))
                    return Decimal(0)
                return Decimal(self.hechos[k])
            if r.startswith("pasos."):
                k = r[len("pasos."):]
                if k not in self.valores:
                    error("%s: referencia a paso inexistente o posterior: %s" % (self.donde, r))
                    return Decimal(0)
                return self.valores[k]
            error("%s: referencia desconocida: %s" % (self.donde, r))
            return Decimal(0)
        if op in ("sum", "sub", "mul", "div", "min", "max"):
            args = [self.eval(a) for a in nodo["args"]]
            if op == "sum":
                return sum(args, Decimal(0))
            if op == "sub":
                if len(args) != 2:
                    error("%s: sub con %d operandos" % (self.donde, len(args)))
                    return Decimal(0)
                return args[0] - args[1]
            if op == "mul":
                v = Decimal(1)
                for a in args:
                    v = v * a
                return v
            if op == "div":
                if len(args) != 2 or args[1] == 0:
                    error("%s: div inválida" % self.donde)
                    return Decimal(0)
                return args[0] / args[1]
            if op == "min":
                return min(args)
            return max(args)
        if op == "redondear":
            return Decimal(r2(self.eval(nodo["args"][0])))
        if op == "pct":
            return self.eval(nodo["base"]) * Decimal(str(nodo["porcentaje"])) / Decimal(100)
        if op == "escala":
            base = r2(self.eval(nodo["base"]))
            return Decimal(self.aplicar_escala(nodo["tabla"], base))
        if op == "tramo":
            base = r2(self.eval(nodo["base"]))
            return Decimal(self.aplicar_tramo(nodo, base))
        if op == "formula_lineal":
            base = r2(self.eval(nodo["base"]))
            return self.valor_formula(nodo, base)
        if op == "proporcion":
            anual = self.eval(nodo["anual"])
            meses = self.eval(nodo["meses"])
            return Decimal(r2(anual * meses / Decimal(12)))
        if op == "cmp":
            a = self.eval(nodo["izq"])
            b = self.eval(nodo["der"])
            fn = OPS_COMPARACION.get(nodo["operador"])
            if fn is None:
                error("%s: operador de comparación desconocido: %r" % (self.donde, nodo["operador"]))
                return Decimal(0)
            return Decimal(1 if fn(a, b) else 0)
        if op == "si":
            cond = self.eval(nodo["condicion"])
            return self.eval(nodo["si"] if cond != 0 else nodo["sino"])
        error("%s: operación desconocida: %r" % (self.donde, op))
        return Decimal(0)

    def aplicar_escala(self, tabla, base):
        """Escala progresiva: cuota del tramo + tipo sobre el exceso; un redondeo al final."""
        if tabla not in self.escalas:
            error("%s: escala no declarada: %s" % (self.donde, tabla))
            return 0
        if base <= 0:
            return 0
        x = Decimal(base)
        for (li, cuota, ls, tipo) in self.escalas[tabla]:
            if ls is None or x <= Decimal(ls):
                return r2(Decimal(cuota) + (x - Decimal(li)) * Decimal(str(tipo)) / Decimal(100))
        error("%s: escala %s sin tramo aplicable a base %d" % (self.donde, tabla, base))
        return 0

    def valor_formula(self, f, base):
        if f["op"] == "const":
            return Decimal(f["centimos"])
        if f["op"] == "formula_lineal":
            return (Decimal(f["constante"])
                    - Decimal(f["coef_centesimal"]) / Decimal(100)
                    * (Decimal(base) - Decimal(f["limite_inferior"])))
        error("%s: fórmula de tramo desconocida: %r" % (self.donde, f.get("op")))
        return Decimal(0)

    def aplicar_tramo(self, nodo, base):
        """Re-selecciona el tramo con la semántica de inclusión declarada y evalúa su fórmula."""
        tabla = nodo["tabla"]
        if tabla not in self.tramos:
            error("%s: tabla de tramos no declarada: %s" % (self.donde, tabla))
            return 0
        x = Decimal(base)
        sel = None
        for i, t in enumerate(self.tramos[tabla]):
            li, ls = t.get("li"), t.get("ls")
            ok_inf = li is None or (x > Decimal(li) if not t.get("incluye_inf", False) else x >= Decimal(li))
            ok_sup = ls is None or (x < Decimal(ls) if not t.get("incluye_sup", True) else x <= Decimal(ls))
            if ok_inf and ok_sup:
                sel = i
                break
        if sel != nodo.get("seleccionado"):
            error("%s: tramo %s con base %d: declarado seleccionado=%r, recalculado=%r"
                  % (self.donde, tabla, base, nodo.get("seleccionado"), sel))
        if sel is None:
            return 0
        return r2(self.valor_formula(nodo["formula"], base))

def verificar_declaracion(dec, donde):
    ev = Evaluador(dec, donde)
    pasos = dec["pasos"]
    ids = [p["id"] for p in pasos]
    if len(set(ids)) != len(ids):
        error("%s: ids de paso duplicados" % donde)
    for p in pasos:
        d2 = "%s/paso[%s]" % (donde, p["id"])
        for campo in ("descripcion", "articulo", "origen", "operacion", "calculo", "resultado_centimos", "fuente"):
            if campo not in p:
                error("%s: falta el campo %s" % (d2, campo))
        if p.get("origen") not in ("boe_statutory_reference", "official_manual"):
            error("%s: origen no válido: %r" % (d2, p.get("origen")))
        val = ev.eval(p["calculo"])
        obtenido = r2(val)
        if obtenido != p["resultado_centimos"]:
            error("%s: resultado declarado %d pero recalculado %d  (%s)"
                  % (d2, p["resultado_centimos"], obtenido, str(p.get("operacion", ""))[:110]))
        ev.valores[p["id"]] = Decimal(obtenido)

    def v(pid):
        return ev.valores.get(pid)

    def chequea(cond, msg):
        if not cond:
            error("%s: %s" % (donde, msg))

    # ---- invariantes de la cadena (rederivadas de los valores de los pasos) ----
    rit, ss, otros, rnt = (v("rendimiento_integro_trabajo"), v("gastos_deducibles_seguridad_social"),
                           v("gastos_otros_deducibles"), v("rendimiento_neto_trabajo"))
    if None not in (rit, ss, otros, rnt):
        chequea(rnt == rit - ss - otros, "rendimiento neto != íntegro - SS - otros gastos")
    big, red, blg = (v("base_imponible_general"), v("reducciones_de_la_base_imponible_general"),
                     v("base_liquidable_general"))
    if None not in (big, red, blg):
        chequea(blg == max(Decimal(0), big - red), "BLG != max(0, BIG - reducciones)")
    bb, rc = v("base_imponible_general_bruta"), v("reduccion_por_tributacion_conjunta")
    if bb is not None and rc is not None and big is not None:
        chequea(big == bb - rc, "BIG en conjunta != BIG bruta - reducción de 3.400 €")
    cie, de, cle = v("cuota_integra_estatal_total"), v("deducciones_estatales_total"), v("cuota_liquida_estatal")
    if None not in (cie, de, cle):
        chequea(cle == max(Decimal(0), cie - de), "CL estatal != max(0, CI estatal - deducciones)")
    cia, da, cla = v("cuota_integra_autonomica_total"), v("deducciones_autonomicas_total"), v("cuota_liquida_autonomica")
    if None not in (cia, da, cla):
        chequea(cla == max(Decimal(0), cia - da), "CL autonómica != max(0, CI autonómica - deducciones)")
    clt = v("cuota_liquida_total")
    if None not in (cle, cla, clt):
        chequea(clt == cle + cla, "cuota líquida total != CL estatal + CL autonómica")
    cd, res = v("cuota_diferencial"), v("resultado_de_la_declaracion")
    if cd is not None and res is not None:
        chequea(cd == res, "resultado de la declaración != cuota diferencial")

    # ---- completitud: toda deducción/retención entre la CL total y la CD debe entrar en la CD ----
    if "cuota_liquida_total" in ids and "cuota_diferencial" in ids:
        i_clt, i_cd = ids.index("cuota_liquida_total"), ids.index("cuota_diferencial")
        refs_cd = set()
        recoger_refs_pasos(pasos[i_cd]["calculo"], refs_cd)
        for p in pasos[i_clt + 1:i_cd]:
            if (p["id"].startswith("deduccion") or p["id"] == "retenciones_e_ingresos_a_cuenta") \
                    and p["resultado_centimos"] != 0 and p["id"] not in refs_cd:
                error("%s: el paso %s (%d céntimos) no entra en la cuota diferencial"
                      % (donde, p["id"], p["resultado_centimos"]))

    # ---- todo paso con resultado no nulo debe ser consumido por un paso posterior ----
    consumidos = set()
    for i, p in enumerate(pasos):
        refs = set()
        recoger_refs_pasos(p["calculo"], refs)
        for r in refs:
            if r in ids and ids.index(r) < i:
                consumidos.add(r)
    for p in pasos[:-1]:
        if p["resultado_centimos"] != 0 and p["id"] not in consumidos:
            error("%s: el paso %s (%d céntimos) no lo consume ningún paso posterior"
                  % (donde, p["id"], p["resultado_centimos"]))

    # ---- resultado final ----
    rf = dec.get("resultado_final", {})
    if cd is not None:
        chequea(rf.get("cuota_diferencial_centimos") == int(cd), "resultado_final no coincide con la cuota diferencial")
        esperado_signo = "a_ingresar" if cd > 0 else ("a_devolver" if cd < 0 else "cero")
        chequea(rf.get("resultado") == esperado_signo, "resultado_final.signo incorrecto")
        chequea(rf.get("importe_centimos") == abs(int(cd)), "resultado_final.importe incorrecto")


def verificar_obligacion(dec, donde):
    ob = dec.get("obligacion_declarar")
    if ob is None:
        error("%s: falta el bloque obligacion_declarar" % donde)
        return
    hechos = dec["hechos"]
    rits = [hechos[k] for k in sorted(hechos) if k.startswith("rendimiento_integro_pagador_")]
    if not rits:
        error("%s: sin hechos de rendimiento íntegro por pagador" % donde)
        return
    rit_total = sum(rits)
    n = len(rits)
    seg = rit_total - max(rits) if n > 1 else 0

    def chequea(cond, msg):
        if not cond:
            error("%s/obligacion_declarar: %s" % (donde, msg))

    chequea(ob.get("rendimientos_integros_trabajo_centimos") == rit_total, "RIT total no cuadra con los hechos")
    chequea(ob.get("numero_pagadores") == n, "número de pagadores no cuadra")
    chequea(ob.get("suma_segundo_y_restantes_pagadores_centimos") == seg, "suma del segundo y restantes pagadores no cuadra")
    limite = 1587600 if (n > 1 and seg > 150000) else 2200000
    chequea(ob.get("limite_aplicable_centimos") == limite,
            "límite aplicable declarado %r, recalculado %d (art. 96.2.a) y 96.3.a))" % (ob.get("limite_aplicable_centimos"), limite))
    supera = rit_total > limite
    chequea(ob.get("supera_el_limite") == supera, "supera_el_limite no cuadra")
    chequea(ob.get("rentas_exclusivamente_del_trabajo") == (hechos.get("otras_rentas_no_trabajo", 0) == 0),
            "rentas_exclusivamente_del_trabajo no cuadra con otras_rentas_no_trabajo")
    # reglas especiales rederivadas de los pasos
    esperadas = {}
    red_pen = next((p for p in dec["pasos"] if p["id"] == "reduccion_por_aportacion_a_plan_de_pensiones"), None)
    if red_pen is not None:
        esperadas["Art. 96.4 LIRPF"] = red_pen["resultado_centimos"] > 0
    if any(p["id"] == "deduccion_vivienda_habitual_dt18_estatal" for p in dec["pasos"]):
        esperadas["DT 18.ª.3 LIRPF"] = True
    declaradas = {e.get("articulo"): e.get("se_aplica") for e in ob.get("reglas_especiales", [])}
    for art, se in esperadas.items():
        if art not in declaradas:
            error("%s/obligacion_declarar: falta la regla especial %s" % (donde, art))
        elif declaradas[art] != se:
            error("%s/obligacion_declarar: regla %s declarada se_aplica=%r, recalculado=%r"
                  % (donde, art, declaradas[art], se))
    esp = any(declaradas.get(a, False) for a in esperadas)
    chequea(ob.get("obligado") == (supera or esp), "obligado no cuadra con límite y reglas especiales")


def verificar_escala(nombre, tramos, donde):
    """La cuota publicada en el techo de cada tramo debe ser la del tramo anterior calculada."""
    for i in range(len(tramos) - 1):
        li, cuota, ls, tipo = tramos[i]
        li2, cuota2 = tramos[i + 1][0], tramos[i + 1][1]
        if ls != li2:
            error("%s: escala %s: el tramo %d termina en %r y el siguiente empieza en %r"
                  % (donde, nombre, i, ls, li2))
            continue
        calculado = r2(Decimal(cuota) + Decimal(str(tipo)) * (Decimal(ls) - Decimal(li)) / Decimal(100))
        if calculado != cuota2:
            error("%s: escala %s: cuota en el techo del tramo %d recalculada %d != publicada %d"
                  % (donde, nombre, i, calculado, cuota2))


def verificar_comparacion(doc, donde):
    comp = doc.get("comparacion")
    if comp is None:
        return
    cds = {d["id"]: d["resultado_final"]["cuota_diferencial_centimos"] for d in doc["declaraciones"]}

    def chequea(cond, msg):
        if not cond:
            error("%s/comparacion: %s" % (donde, msg))

    suma_ind = sum(cds[i] for i in comp["declaraciones_individuales"])
    chequea(comp.get("suma_individuales_centimos") == suma_ind, "suma de individuales no cuadra")
    chequea(comp.get("conjunta_centimos") == cds.get("conjunta"), "cuota de la conjunta no cuadra")
    conviene = "individual" if suma_ind < comp["conjunta_centimos"] else "conjunta"
    chequea(comp.get("conviene") == conviene, "la recomendación no cuadra con los importes")
    chequea(comp.get("diferencia_centimos") == abs(comp["conjunta_centimos"] - suma_ind), "diferencia no cuadra")


SHA_CACHE = {}

def verificar_fuente(fuente, donde):
    if "ruta" in fuente:
        ruta = fuente["ruta"]
        if ruta not in SHA_CACHE:
            camino = os.path.join(RAIZ_REPO, ruta)
            if not os.path.isfile(camino):
                SHA_CACHE[ruta] = None
            else:
                h = hashlib.sha256()
                with open(camino, "rb") as f:
                    for chunk in iter(lambda: f.read(65536), b""):
                        h.update(chunk)
                SHA_CACHE[ruta] = h.hexdigest()
        real = SHA_CACHE[ruta]
        if real is None:
            error("%s: no existe la fuente citada: %s" % (donde, ruta))
        elif real != fuente.get("sha256"):
            error("%s: SHA-256 de %s no coincide (declarado %s, real %s)"
                  % (donde, ruta, fuente.get("sha256"), real))
    elif "url" in fuente:
        pass  # fuente oficial en línea: no hasheable; documentada en DUDAS.md
    else:
        error("%s: fuente sin ruta ni url: %r" % (donde, fuente))


def main():
    ficheros = []
    for raiz, _, nombres in os.walk(BASE):
        for n in nombres:
            if n.endswith(".json"):
                ficheros.append(os.path.join(raiz, n))
    ficheros.sort()
    if not ficheros:
        print("No se encontraron ficheros JSON en " + BASE)
        return 1
    n_decl = 0
    n_pasos = 0
    for ruta in ficheros:
        donde = os.path.relpath(ruta, BASE)
        antes = len(ERRORES)
        try:
            with open(ruta, encoding="utf-8") as f:
                doc = json.load(f)
        except Exception as e:
            error("%s: JSON inválido: %s" % (donde, e))
            continue
        for campo in ("version", "ejercicio", "devengo", "comunidad", "perfil", "titulo", "declaraciones"):
            if campo not in doc:
                error("%s: falta el campo de cabecera %s" % (donde, campo))
        if doc.get("ejercicio") != 2026 or doc.get("devengo") != "2026-12-31":
            error("%s: ejercicio/devengo inesperados: %r / %r" % (donde, doc.get("ejercicio"), doc.get("devengo")))
        for dec in doc.get("declaraciones", []):
            d2 = "%s/%s" % (donde, dec.get("id"))
            n_decl += 1
            for campo in ("id", "modalidad", "descripcion_hechos", "hechos", "parametros",
                          "escalas", "tramos", "pasos", "resultado_final", "obligacion_declarar"):
                if campo not in dec:
                    error("%s: falta el campo %s" % (d2, campo))
            for k, val in dec.get("hechos", {}).items():
                if not isinstance(val, int):
                    error("%s: hecho no entero: %s=%r" % (d2, k, val))
            for nombre, p in dec.get("parametros", {}).items():
                for campo in ("valor", "unidad", "articulo", "fuente", "origen"):
                    if campo not in p:
                        error("%s/parámetro %s: falta %s" % (d2, nombre, campo))
                if "fuente" in p:
                    verificar_fuente(p["fuente"], "%s/parámetro %s" % (d2, nombre))
            for nombre, tramos in dec.get("escalas", {}).items():
                verificar_escala(nombre, tramos, d2)
            verificar_declaracion(dec, d2)
            n_pasos += len(dec.get("pasos", []))
            for p in dec.get("pasos", []):
                if "fuente" in p:
                    verificar_fuente(p["fuente"], "%s/paso[%s]" % (d2, p.get("id")))
            verificar_obligacion(dec, d2)
            if "fuente" in dec.get("obligacion_declarar", {}):
                verificar_fuente(dec["obligacion_declarar"]["fuente"], d2 + "/obligacion_declarar")
        verificar_comparacion(doc, donde)
        if len(ERRORES) == antes:
            print("OK   %s (%d declaraciones, %d pasos)" % (donde, len(doc.get("declaraciones", [])), sum(len(d.get("pasos", [])) for d in doc.get("declaraciones", []))))
    print()
    if ERRORES:
        print("FALLAN %d comprobaciones (%d ficheros, %d declaraciones, %d pasos)." % (len(ERRORES), len(ficheros), n_decl, n_pasos))
        return 1
    print("TODO CORRECTO: %d ficheros, %d declaraciones, %d pasos reevaluados con Decimal; "
          "cadena de sumas, escalas, obligación de declarar (art. 96), comparación de P3 "
          "y SHA-256 de las fuentes citadas, todo verificado." % (len(ficheros), n_decl, n_pasos))
    return 0


if __name__ == "__main__":
    sys.exit(main())
