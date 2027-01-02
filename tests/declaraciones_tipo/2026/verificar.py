#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verificador independiente de las declaraciones tipo de Renta 2026 (formato v2).

Solo biblioteca estándar; no importa nada del repositorio. Reevalúa cada paso
desde los hechos y los parámetros declarados (inline o en los ficheros
compartidos de `parametros/` referenciados por `parametros_ref`), comprueba las
sumas de la cadena (bases, cuotas íntegras y líquidas, cuota diferencial), la
consistencia interna de las escalas (tipos en centésimos de punto porcentual,
cpp: se divide entre 10.000), la selección de tramos, los requisitos legibles
por máquina, que ningún paso calculado queda sin consumir, el bloque de
obligación de declarar (art. 96 LIRPF / art. 61 RIRPF, con la discrepancia
15.876 € / 15.000 €), la comparación individual/conjunta de P3, el bloque
`criterio_pendiente` de P6 (dos resultados completos, ninguno marcado como
correcto) y los SHA-256 de las fuentes citadas en `sources/` (registro
`fuentes.json`).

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

def es_entero(v):
    return isinstance(v, int) and not isinstance(v, bool)

OPS_COMPARACION = {
    "<": lambda a, b: a < b,
    "<=": lambda a, b: a <= b,
    ">": lambda a, b: a > b,
    ">=": lambda a, b: a >= b,
    "==": lambda a, b: a == b,
}

UNIDADES_VALIDAS = {"centimos", "cpp", "meses", "anios", "unidades", "milesimos"}
PERFILES_ESPERADOS = {"P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8"}
ORIGENES_VALIDOS = ("boe_statutory_reference", "official_manual")

# ---------------------------------------------------------------- fuentes ---

FUENTES = {}       # id -> {"ruta":..., "sha256":...} o {"url":...}
SHA_CACHE = {}     # ruta -> sha256 real o None si no existe

def sha_de_ruta(ruta):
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
    return SHA_CACHE[ruta]

def cargar_fuentes(doc, donde):
    if doc.get("tipo") != "fuentes":
        error("%s: fuentes.json con tipo inesperado: %r" % (donde, doc.get("tipo")))
    if doc.get("ejercicio") != 2026:
        error("%s: ejercicio inesperado: %r" % (donde, doc.get("ejercicio")))
    for fid, f in doc.get("fuentes", {}).items():
        if "ruta" in f:
            if not isinstance(f.get("sha256"), str):
                error("%s: fuente %s sin sha256" % (donde, fid))
            real = sha_de_ruta(f["ruta"])
            if real is None:
                error("%s: no existe la fuente citada: %s" % (donde, f["ruta"]))
            elif real != f.get("sha256"):
                error("%s: SHA-256 de %s no coincide (declarado %s, real %s)"
                      % (donde, f["ruta"], f.get("sha256"), real))
            FUENTES[fid] = f
        elif "url" in f:
            FUENTES[fid] = f
        else:
            error("%s: fuente %s sin ruta ni url" % (donde, fid))

def verificar_fuente_id(fid, donde):
    if not isinstance(fid, str) or fid not in FUENTES:
        error("%s: fuente no registrada en fuentes.json: %r" % (donde, fid))

# ------------------------------------------------- ficheros compartidos ---

COMPARTIDOS_CACHE = {}   # relpath -> doc validado

def validar_parametro(nombre, p, donde):
    for campo in ("valor", "unidad", "articulo", "fuente"):
        if campo not in p:
            error("%s: parámetro %s sin %s" % (donde, nombre, campo))
    if "valor" in p and not es_entero(p["valor"]):
        error("%s: parámetro %s con valor no entero: %r" % (donde, nombre, p["valor"]))
    if p.get("unidad") not in UNIDADES_VALIDAS:
        error("%s: parámetro %s con unidad no válida: %r" % (donde, nombre, p.get("unidad")))
    if "fuente" in p:
        verificar_fuente_id(p["fuente"], "%s/parámetro %s" % (donde, nombre))

def verificar_escala(nombre, tramos, donde, desviaciones=None):
    """La cuota publicada en el techo de cada tramo debe ser la del tramo anterior
    calculada con el tipo en centésimos de punto porcentual (se divide entre 10.000).

    `desviaciones` (opcional) es la lista declarada en el fichero de parámetros bajo
    la clave `desviaciones_cadena_admitidas` (nombre de escala -> lista de objetos
    {tramo, calculada, publicada, motivo}). Solo se admiten las desviaciones
    declaradas que coinciden exactamente con el recálculo y con la tabla transcrita;
    cualquier otra disparidad sigue siendo error, y una desviación declarada que no
    exista en la tabla (o con valores que no coinciden) también lo es. Sin declaración
    el comportamiento es idéntico al anterior."""
    declaradas = {}
    for d in (desviaciones or []):
        if (not isinstance(d, dict) or not isinstance(d.get("tramo"), int)
                or not es_entero(d.get("calculada")) or not es_entero(d.get("publicada"))
                or not isinstance(d.get("motivo"), str) or not d.get("motivo")):
            error("%s: escala %s: desviación de cadena mal formada: %r" % (donde, nombre, d))
            continue
        if not 0 <= d["tramo"] < len(tramos) - 1:
            error("%s: escala %s: desviación declarada en el tramo %r, fuera de rango"
                  % (donde, nombre, d["tramo"]))
            continue
        declaradas[d["tramo"]] = d
    for i, t in enumerate(tramos):
        if not (isinstance(t, list) and len(t) == 4):
            error("%s: escala %s: tramo %d mal formado: %r" % (donde, nombre, i, t))
            return
        li, cuota, ls, tipo = t
        if not all(es_entero(x) for x in (li, cuota, tipo)) or (ls is not None and not es_entero(ls)):
            error("%s: escala %s: tramo %d con valores no enteros: %r" % (donde, nombre, i, t))
            return
        if ls is not None and li >= ls:
            error("%s: escala %s: tramo %d con li >= ls" % (donde, nombre, i))
        if ls is None and i != len(tramos) - 1:
            error("%s: escala %s: solo el último tramo puede no tener techo" % (donde, nombre))
    admitidas = set()
    for i in range(len(tramos) - 1):
        li, cuota, ls, tipo = tramos[i]
        li2, cuota2 = tramos[i + 1][0], tramos[i + 1][1]
        if ls != li2:
            error("%s: escala %s: el tramo %d termina en %r y el siguiente empieza en %r"
                  % (donde, nombre, i, ls, li2))
            continue
        calculado = r2(Decimal(cuota) + Decimal(tipo) * (Decimal(ls) - Decimal(li)) / Decimal(10000))
        if calculado != cuota2:
            d = declaradas.get(i)
            if d is not None and d["calculada"] == calculado and d["publicada"] == cuota2:
                admitidas.add(i)
                print("NOTA %s: escala %s: desviación de cadena declarada y admitida en el "
                      "techo del tramo %d (recalculada %d, publicada %d): %s"
                      % (donde, nombre, i, calculado, cuota2, d["motivo"]))
                continue
            error("%s: escala %s: cuota en el techo del tramo %d recalculada %d != publicada %d"
                  % (donde, nombre, i, calculado, cuota2))
    for i in sorted(declaradas):
        if i not in admitidas:
            error("%s: escala %s: desviación de cadena declarada en el tramo %d pero no "
                  "corresponde a una disparidad real de la tabla (la cadena cierra ahí o los "
                  "valores declarados no coinciden)" % (donde, nombre, i))

def validar_tramos_tabla(nombre, tramos, donde):
    for i, t in enumerate(tramos):
        if not isinstance(t, dict):
            error("%s: tramos %s: entrada %d no es objeto" % (donde, nombre, i))
            return
        for campo in ("li", "ls", "incluye_inf", "incluye_sup", "formula"):
            if campo not in t:
                error("%s: tramos %s: entrada %d sin %s" % (donde, nombre, i, campo))
        li, ls = t.get("li"), t.get("ls")
        if li is not None and not es_entero(li):
            error("%s: tramos %s: li no entero en %d" % (donde, nombre, i))
        if ls is not None and not es_entero(ls):
            error("%s: tramos %s: ls no entero en %d" % (donde, nombre, i))
        if li is not None and ls is not None and li >= ls:
            error("%s: tramos %s: li >= ls en %d" % (donde, nombre, i))
        f = t.get("formula")
        if not (isinstance(f, list) and f):
            error("%s: tramos %s: fórmula mal formada en %d" % (donde, nombre, i))
        elif f[0] == "constante":
            if len(f) != 2 or not es_entero(f[1]):
                error("%s: tramos %s: fórmula constante mal formada en %d" % (donde, nombre, i))
        elif f[0] == "lineal":
            if len(f) != 4 or not all(es_entero(x) for x in f[1:]):
                error("%s: tramos %s: fórmula lineal mal formada en %d" % (donde, nombre, i))
        else:
            error("%s: tramos %s: tipo de fórmula desconocido %r en %d" % (donde, nombre, f[0], i))

def cargar_compartido(rel, donde):
    """Carga y valida una vez cada fichero de `parametros/`. Devuelve el doc o None."""
    if rel in COMPARTIDOS_CACHE:
        return COMPARTIDOS_CACHE[rel]
    camino = os.path.join(BASE, rel)
    if not os.path.isfile(camino):
        error("%s: no existe el fichero de parámetros referenciado: %s" % (donde, rel))
        COMPARTIDOS_CACHE[rel] = None
        return None
    try:
        with open(camino, encoding="utf-8") as f:
            doc = json.load(f)
    except Exception as e:
        error("%s: JSON inválido en %s: %s" % (donde, rel, e))
        COMPARTIDOS_CACHE[rel] = None
        return None
    d2 = "%s (%s)" % (donde, rel)
    if doc.get("tipo") != "parametros_compartidos":
        error("%s: tipo inesperado: %r" % (d2, doc.get("tipo")))
    if doc.get("ejercicio") != 2026:
        error("%s: ejercicio inesperado: %r" % (d2, doc.get("ejercicio")))
    if doc.get("fuentes_ref") != "fuentes.json":
        error("%s: fuentes_ref inesperado: %r" % (d2, doc.get("fuentes_ref")))
    for nombre, p in doc.get("parametros", {}).items():
        validar_parametro(nombre, p, d2)
    desv = doc.get("desviaciones_cadena_admitidas", {})
    if not isinstance(desv, dict):
        error("%s: desviaciones_cadena_admitidas no es un objeto" % d2)
        desv = {}
    for nombre in desv:
        if nombre not in doc.get("escalas", {}):
            error("%s: desviaciones_cadena_admitidas declara la escala %r, que no existe en "
                  "este fichero" % (d2, nombre))
    for nombre, esc in doc.get("escalas", {}).items():
        verificar_escala(nombre, esc, d2, desv.get(nombre))
    for nombre, trs in doc.get("tramos", {}).items():
        validar_tramos_tabla(nombre, trs, d2)
    COMPARTIDOS_CACHE[rel] = doc
    return doc

class Contexto:
    """Parámetros, escalas y tramos visibles para una declaración (inline + compartidos)."""
    def __init__(self):
        self.params = {}    # nombre -> Decimal
        self.escalas = {}   # nombre -> lista de tramos
        self.tramos = {}    # nombre -> lista de tramos con fórmula

    def add_params(self, params, donde):
        for nombre, p in params.items():
            if nombre in self.params and self.params[nombre] != Decimal(p["valor"]):
                error("%s: parámetro %s definido dos veces con valores distintos (%s vs %s)"
                      % (donde, nombre, self.params[nombre], p["valor"]))
            self.params[nombre] = Decimal(p["valor"])

    def add_tabla(self, clase, nombre, contenido, donde):
        destino = self.escalas if clase == "escalas" else self.tramos
        if nombre in destino and destino[nombre] != contenido:
            error("%s: %s %s definido dos veces con contenido distinto" % (donde, clase, nombre))
        destino[nombre] = contenido

def construir_contexto(dec, donde):
    ctx = Contexto()
    for nombre, p in dec.get("parametros", {}).items():
        validar_parametro(nombre, p, donde + "/parametros-inline")
    ctx.add_params(dec.get("parametros", {}), donde)
    refs = dec.get("parametros_ref")
    if not isinstance(refs, dict):
        error("%s: falta parametros_ref" % donde)
        return ctx
    for clave, rel in refs.items():
        doc = cargar_compartido(rel, donde)
        if doc is None:
            continue
        ctx.add_params(doc.get("parametros", {}), "%s/%s" % (donde, rel))
        for nombre, esc in doc.get("escalas", {}).items():
            ctx.add_tabla("escalas", nombre, esc, "%s/%s" % (donde, rel))
        for nombre, trs in doc.get("tramos", {}).items():
            ctx.add_tabla("tramos", nombre, trs, "%s/%s" % (donde, rel))
    return ctx

# ------------------------------------------------------------ evaluador ---

def recoger_refs_pasos(nodo, acc):
    """Acumula en `acc` los ids de paso referenciados por un árbol de cálculo."""
    if not isinstance(nodo, dict):
        return
    op = nodo.get("op")
    if op == "ref":
        r = nodo["ref"]
        if isinstance(r, str) and r.startswith("pasos."):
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
    """Reevaluador de árboles de cálculo con Decimal, independiente del generador.

    Semántica: cada paso guarda su resultado redondeado a céntimo (HALF_UP) y las
    referencias `pasos.X` usan ese valor redondeado; `escala`, `tramo`,
    `proporcion` y `redondear` redondean por sí mismas porque son magnitudes legales
    (ADR-003); `div` es división exacta Decimal; los tipos de escala y los
    porcentajes van en centésimos de punto porcentual (se divide entre 10.000).
    """

    def __init__(self, declaracion, ctx, donde):
        self.donde = donde
        self.hechos = declaracion["hechos"]
        self.params = ctx.params
        self.escalas = ctx.escalas
        self.tramos = ctx.tramos
        self.valores = {}  # id de paso -> Decimal ya redondeado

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
                if k not in self.hechos or not es_entero(self.hechos[k]):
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
            return self.eval(nodo["base"]) * Decimal(nodo["porcentaje_cpp"]) / Decimal(10000)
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
        """Cuota del tramo + tipo (cpp) sobre el exceso; un redondeo al final.

        Si la base es justo el techo de un tramo, la cuota es la que la tabla publica
        para esa base («Base liquidable hasta»), sin recalcularla."""
        if tabla not in self.escalas:
            error("%s: escala no declarada: %s" % (self.donde, tabla))
            return 0
        if base <= 0:
            return 0
        x = Decimal(base)
        for (li, cuota, ls, tipo) in self.escalas[tabla]:
            if x == Decimal(li):
                return Decimal(cuota)
            if ls is not None and x == Decimal(ls):
                continue
            if ls is None or x <= Decimal(ls):
                return r2(Decimal(cuota) + (x - Decimal(li)) * Decimal(tipo) / Decimal(10000))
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
        """Re-selecciona el tramo con la semántica de inclusión declarada en el
        fichero compartido y evalúa su fórmula; cruza con la fórmula embebida."""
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
        f = self.tramos[tabla][sel]["formula"]
        if f[0] == "constante":
            val = Decimal(f[1])
        else:
            val = Decimal(f[1]) - Decimal(f[2]) / Decimal(100) * (x - Decimal(f[3]))
        emb = nodo.get("formula")
        if emb is not None:
            if r2(self.eval(emb)) != r2(val):
                error("%s: tramo %s: la fórmula embebida no coincide con la del fichero compartido"
                      % (self.donde, tabla))
        return r2(val)

# ------------------------------------------------- verificación de pasos ---

def verificar_requisitos(p, donde):
    """Esquema de requisitos legibles por máquina y recálculo aritmético de `cumplido`."""
    reqs = p.get("requisitos")
    if reqs is None:
        return
    if not isinstance(reqs, list):
        error("%s: requisitos no es una lista" % donde)
        return
    vistos = set()
    for r in reqs:
        d2 = "%s/requisito[%s]" % (donde, r.get("id") if isinstance(r, dict) else "?")
        if not isinstance(r, dict):
            error("%s: requisito no es objeto" % donde)
            continue
        for campo in ("id", "tipo", "descripcion"):
            if campo not in r:
                error("%s: falta %s" % (d2, campo))
        rid = r.get("id")
        if rid in vistos:
            error("%s: id de requisito duplicado: %r" % (donde, rid))
        vistos.add(rid)
        tipo = r.get("tipo")
        if tipo not in ("condicion", "nota"):
            error("%s: tipo de requisito no válido: %r" % (d2, tipo))
        if tipo == "condicion" and not isinstance(r.get("cumplido"), bool):
            error("%s: condición sin cumplido booleano" % d2)
        if "fuente" in r:
            verificar_fuente_id(r["fuente"], d2)
        for campo in ("valor_centimos", "limite_centimos"):
            if campo in r and not es_entero(r[campo]):
                error("%s: %s no entero: %r" % (d2, campo, r[campo]))
        if "comparacion" in r and r["comparacion"] not in OPS_COMPARACION:
            error("%s: comparación no válida: %r" % (d2, r["comparacion"]))
        if all(k in r for k in ("valor_centimos", "limite_centimos", "comparacion")):
            fn = OPS_COMPARACION[r["comparacion"]]
            esperado = fn(Decimal(r["valor_centimos"]), Decimal(r["limite_centimos"]))
            if tipo == "condicion" and r.get("cumplido") != esperado:
                error("%s: cumplido declarado %r pero %d %s %d es %r"
                      % (d2, r.get("cumplido"), r["valor_centimos"], r["comparacion"],
                         r["limite_centimos"], esperado))

def verificar_declaracion(dec, ctx, donde):
    ev = Evaluador(dec, ctx, donde)
    pasos = dec["pasos"]
    ids = [p["id"] for p in pasos]
    if len(set(ids)) != len(ids):
        error("%s: ids de paso duplicados" % donde)
    for p in pasos:
        d2 = "%s/paso[%s]" % (donde, p.get("id"))
        for campo in ("id", "descripcion", "articulo", "fuente", "origen", "operacion",
                      "calculo", "resultado_centimos"):
            if campo not in p:
                error("%s: falta el campo %s" % (d2, campo))
        if p.get("origen") not in ORIGENES_VALIDOS:
            error("%s: origen no válido: %r" % (d2, p.get("origen")))
        if "fuente" in p:
            verificar_fuente_id(p["fuente"], d2)
        if not es_entero(p.get("resultado_centimos")):
            error("%s: resultado_centimos no entero: %r" % (d2, p.get("resultado_centimos")))
        if "informativo" in p and p["informativo"] is not True:
            error("%s: informativo debe ser true" % d2)
        verificar_requisitos(p, d2)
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
            if p.get("informativo"):
                continue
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
        if p.get("informativo"):
            continue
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

# ------------------------------------------------- obligación de declarar ---

def verificar_obligacion(dec, donde):
    ob = dec.get("obligacion_declarar")
    if ob is None:
        error("%s: falta el bloque obligacion_declarar" % donde)
        return
    d2 = donde + "/obligacion_declarar"
    for campo in ("articulo", "fuente", "fuente_reglamento", "origen", "rentas_exclusivamente_del_trabajo",
                  "otras_rentas_centimos", "rendimientos_integros_trabajo_centimos", "numero_pagadores",
                  "suma_segundo_y_restantes_pagadores_centimos", "limite_aplicable_centimos",
                  "regla_del_limite", "supera_el_limite", "reglas_especiales", "obligado", "motivo"):
        if campo not in ob:
            error("%s: falta el campo %s" % (d2, campo))
    verificar_fuente_id(ob.get("fuente"), d2)
    verificar_fuente_id(ob.get("fuente_reglamento"), d2)
    if ob.get("origen") not in ORIGENES_VALIDOS:
        error("%s: origen no válido: %r" % (d2, ob.get("origen")))
    hechos = dec["hechos"]
    claves = [k for k in hechos if k.startswith("rendimiento_integro_pagador_")]
    claves.sort(key=lambda k: int(k.rsplit("_", 1)[1]))
    if not claves:
        error("%s: sin hechos de rendimiento íntegro por pagador" % d2)
        return
    rits = [hechos[k] for k in claves]
    rit_total = sum(rits)
    n = len(rits)
    seg = rit_total - max(rits) if n > 1 else 0
    otras = hechos.get("otras_rentas_no_trabajo", 0)

    def chequea(cond, msg):
        if not cond:
            error("%s: %s" % (d2, msg))

    chequea(ob.get("rendimientos_integros_trabajo_centimos") == rit_total, "RIT total no cuadra con los hechos")
    chequea(ob.get("numero_pagadores") == n, "número de pagadores no cuadra")
    chequea(ob.get("suma_segundo_y_restantes_pagadores_centimos") == seg, "suma del segundo y restantes pagadores no cuadra")
    chequea(ob.get("otras_rentas_centimos") == otras, "otras_rentas_centimos no cuadra con los hechos")
    limite = 1587600 if (n > 1 and seg > 150000) else 2200000
    chequea(ob.get("limite_aplicable_centimos") == limite,
            "límite aplicable declarado %r, recalculado %d (art. 96.2.a) y 96.3.a) LIRPF)"
            % (ob.get("limite_aplicable_centimos"), limite))
    supera = rit_total > limite
    chequea(ob.get("supera_el_limite") == supera, "supera_el_limite no cuadra")
    chequea(ob.get("rentas_exclusivamente_del_trabajo") == (otras == 0),
            "rentas_exclusivamente_del_trabajo no cuadra con otras_rentas_no_trabajo")
    # reglas especiales rederivadas de los pasos
    esperadas = {}
    red_pen = next((p for p in dec["pasos"] if p["id"] == "reduccion_por_aportacion_a_plan_de_pensiones"), None)
    if red_pen is not None:
        esperadas["Art. 96.4 LIRPF"] = red_pen["resultado_centimos"] > 0
    if any(p["id"].startswith("deduccion_vivienda_habitual_dt18") for p in dec["pasos"]):
        esperadas["DT 18.ª.3 LIRPF"] = True
    declaradas = {}
    for e in ob.get("reglas_especiales", []):
        if not isinstance(e, dict) or "articulo" not in e or not isinstance(e.get("se_aplica"), bool):
            error("%s: regla especial mal formada: %r" % (d2, e))
            continue
        declaradas[e["articulo"]] = e["se_aplica"]
    chequea(set(declaradas) == set(esperadas),
            "reglas especiales declaradas %r != rederivadas %r" % (sorted(declaradas), sorted(esperadas)))
    for art, se in esperadas.items():
        if art in declaradas and declaradas[art] != se:
            error("%s: regla %s declarada se_aplica=%r, recalculado=%r" % (d2, art, declaradas[art], se))
    esp = any(declaradas.values())
    obligado = supera or esp
    chequea(ob.get("obligado") == obligado, "obligado no cuadra con límite y reglas especiales")
    # discrepancia LIRPF 96.3 (15.876 €) vs RIRPF 61.3.A)2.º (15.000 €)
    if limite == 1587600:
        chequea(ob.get("limite_alternativo_rirpf_centimos") == 1500000,
                "falta limite_alternativo_rirpf_centimos=1500000 en supuesto multipagador")
        chequea(isinstance(ob.get("discrepancia_lirpf_rirpf"), str) and ob["discrepancia_lirpf_rirpf"],
                "falta el texto discrepancia_lirpf_rirpf")
        obligado_rirpf = (rit_total > 1500000) or esp
        chequea(ob.get("sensible_a_discrepancia") == (obligado != obligado_rirpf),
                "sensible_a_discrepancia declarado %r, recalculado %r"
                % (ob.get("sensible_a_discrepancia"), obligado != obligado_rirpf))
    else:
        if "limite_alternativo_rirpf_centimos" in ob:
            error("%s: limite_alternativo_rirpf_centimos no procede con límite de 22.000 €" % d2)

# ------------------------------------------- comparación y criterio pendiente ---

def verificar_comparacion(doc, donde):
    comp = doc.get("comparacion")
    if comp is None:
        return
    d2 = donde + "/comparacion"
    decs = {d["id"]: d for d in doc["declaraciones"]}
    cds = {i: d["resultado_final"]["cuota_diferencial_centimos"] for i, d in decs.items()}

    def chequea(cond, msg):
        if not cond:
            error("%s: %s" % (d2, msg))

    conj = [i for i, d in decs.items() if d.get("modalidad") == "conjunta"]
    chequea(len(conj) == 1, "debe haber exactamente una declaración de modalidad conjunta")
    if len(conj) != 1:
        return
    conj_id = conj[0]
    inds = comp.get("declaraciones_individuales", [])
    for i in inds:
        chequea(i in decs, "declaración individual desconocida: %r" % i)
        if i in decs:
            chequea(decs[i].get("modalidad") == "individual", "%s no es individual" % i)
    chequea(set(inds) | {conj_id} == set(decs),
            "la comparación no cubre todas las declaraciones del fichero")
    suma_ind = sum(cds[i] for i in inds if i in cds)
    chequea(comp.get("suma_individuales_centimos") == suma_ind, "suma de individuales no cuadra")
    chequea(comp.get("conjunta_centimos") == cds.get(conj_id), "cuota de la conjunta no cuadra")
    conviene = "individual" if suma_ind < comp.get("conjunta_centimos", 0) else "conjunta"
    chequea(comp.get("conviene") == conviene, "la recomendación no cuadra con los importes")
    chequea(comp.get("diferencia_centimos") == abs(comp.get("conjunta_centimos", 0) - suma_ind),
            "diferencia no cuadra")

def verificar_criterio_pendiente(doc, donde):
    cp = doc.get("criterio_pendiente")
    if cp is None:
        return
    d2 = donde + "/criterio_pendiente"
    decs = {d["id"]: d for d in doc["declaraciones"]}

    def chequea(cond, msg):
        if not cond:
            error("%s: %s" % (d2, msg))

    for campo in ("id", "estado", "correcto", "declaraciones", "efecto_centimos", "argumentos"):
        if campo not in cp:
            error("%s: falta el campo %s" % (d2, campo))
    chequea(cp.get("estado") == "pendiente", "estado debe ser 'pendiente'")
    chequea(cp.get("correcto") is None, "correcto debe ser null: ninguna opción se marca como la correcta")
    chequea(cp.get("ninguno_marcado_como_correcto") is True,
            "falta ninguno_marcado_como_correcto=true")
    pares = cp.get("declaraciones", {})
    chequea(set(pares) == {"A", "B"}, "declaraciones debe tener exactamente las opciones A y B")
    cds = {}
    for opc in ("A", "B"):
        did = pares.get(opc)
        chequea(did in decs, "la opción %s referencia una declaración inexistente: %r" % (opc, did))
        if did not in decs:
            continue
        c = decs[did].get("criterio")
        chequea(isinstance(c, dict), "la declaración %s no tiene bloque criterio" % did)
        if isinstance(c, dict):
            chequea(c.get("id") == cp.get("id"), "criterio.id no coincide en %s" % did)
            chequea(c.get("opcion") == opc, "criterio.opcion debe ser %r en %s" % (opc, did))
            chequea(c.get("estado") == "pendiente", "criterio.estado debe ser pendiente en %s" % did)
        cds[opc] = decs[did]["resultado_final"]["cuota_diferencial_centimos"]
    if len(cds) == 2:
        chequea(cp.get("efecto_centimos") == abs(cds["B"] - cds["A"]),
                "efecto_centimos %r != |CD_B - CD_A| = %d"
                % (cp.get("efecto_centimos"), abs(cds["B"] - cds["A"])))
    args = cp.get("argumentos", {})
    for opc in ("A", "B"):
        chequea(isinstance(args.get(opc), str) and args[opc],
                "falta el argumento de la opción %s" % opc)

# ------------------------------------------------------------------ main ---

def main():
    # 1) registro de fuentes
    ruta_fuentes = os.path.join(BASE, "fuentes.json")
    if not os.path.isfile(ruta_fuentes):
        print("ERROR: falta fuentes.json en " + BASE)
        return 1
    try:
        with open(ruta_fuentes, encoding="utf-8") as f:
            doc_fuentes = json.load(f)
    except Exception as e:
        print("ERROR: fuentes.json inválido: %s" % e)
        return 1
    cargar_fuentes(doc_fuentes, "fuentes.json")

    # 2) recorrer los JSON: compartidos y declaraciones
    ficheros_decl = []   # (rel, doc)
    for raiz, _, nombres in os.walk(BASE):
        for n in sorted(nombres):
            if not n.endswith(".json"):
                continue
            ruta = os.path.join(raiz, n)
            rel = os.path.relpath(ruta, BASE)
            if rel == "fuentes.json":
                continue
            try:
                with open(ruta, encoding="utf-8") as f:
                    doc = json.load(f)
            except Exception as e:
                error("%s: JSON inválido: %s" % (rel, e))
                continue
            if doc.get("tipo") == "parametros_compartidos":
                if not rel.startswith("parametros" + os.sep):
                    error("%s: fichero compartido fuera de parametros/" % rel)
                cargar_compartido(rel, rel)
            elif "declaraciones" in doc:
                ficheros_decl.append((rel, doc))
            else:
                error("%s: JSON no reconocido (ni fuentes, ni parametros_compartidos, ni declaración)" % rel)
    ficheros_decl.sort()
    if not ficheros_decl:
        print("No se encontraron ficheros de declaración en " + BASE)
        return 1

    # 3) estructura: <comunidad>/<perfil>.json con los 8 perfiles por comunidad
    por_comunidad = {}
    for rel, doc in ficheros_decl:
        partes = rel.split(os.sep)
        if len(partes) != 2:
            error("%s: las declaraciones deben estar en <comunidad>/<perfil>.json" % rel)
            continue
        comunidad, fichero = partes
        if doc.get("comunidad") != comunidad:
            error("%s: comunidad declarada %r no coincide con el directorio" % (rel, doc.get("comunidad")))
        perfil = fichero[:-5] if fichero.endswith(".json") else fichero
        if doc.get("perfil") != perfil:
            error("%s: perfil declarado %r no coincide con el nombre del fichero" % (rel, doc.get("perfil")))
        por_comunidad.setdefault(comunidad, set()).add(perfil)
    for comunidad, perfiles in sorted(por_comunidad.items()):
        if perfiles != PERFILES_ESPERADOS:
            error("comunidad %s: perfiles %r != esperados %r"
                  % (comunidad, sorted(perfiles), sorted(PERFILES_ESPERADOS)))

    # 4) verificación de cada fichero de declaración
    n_decl = 0
    n_pasos = 0
    for rel, doc in ficheros_decl:
        donde = rel
        antes = len(ERRORES)
        for campo in ("version", "ejercicio", "devengo", "comunidad", "comunidad_nombre",
                      "perfil", "titulo", "fuentes_ref", "declaraciones"):
            if campo not in doc:
                error("%s: falta el campo de cabecera %s" % (donde, campo))
        if doc.get("version") != 2:
            error("%s: version inesperada: %r (se espera 2)" % (donde, doc.get("version")))
        if doc.get("ejercicio") != 2026 or doc.get("devengo") != "2026-12-31":
            error("%s: ejercicio/devengo inesperados: %r / %r"
                  % (donde, doc.get("ejercicio"), doc.get("devengo")))
        if doc.get("fuentes_ref") != "fuentes.json":
            error("%s: fuentes_ref inesperado: %r" % (donde, doc.get("fuentes_ref")))
        comunidad = doc.get("comunidad")
        for dec in doc.get("declaraciones", []):
            d2 = "%s/%s" % (donde, dec.get("id"))
            n_decl += 1
            for campo in ("id", "modalidad", "descripcion_hechos", "hechos", "parametros_ref",
                          "pasos", "resultado_final", "obligacion_declarar"):
                if campo not in dec:
                    error("%s: falta el campo %s" % (d2, campo))
            for k, val in dec.get("hechos", {}).items():
                if not es_entero(val):
                    error("%s: hecho no entero: %s=%r" % (d2, k, val))
            refs = dec.get("parametros_ref", {})
            if refs.get("estatal") != "parametros/estatal.json":
                error("%s: parametros_ref.estatal inesperado: %r" % (d2, refs.get("estatal")))
            esperado_aut = "parametros/%s.json" % comunidad
            if refs.get("autonomico") != esperado_aut:
                error("%s: parametros_ref.autonomico inesperado: %r (se espera %r)"
                      % (d2, refs.get("autonomico"), esperado_aut))
            ctx = construir_contexto(dec, d2)
            verificar_declaracion(dec, ctx, d2)
            n_pasos += len(dec.get("pasos", []))
            verificar_obligacion(dec, d2)
        verificar_comparacion(doc, donde)
        verificar_criterio_pendiente(doc, donde)
        if len(ERRORES) == antes:
            print("OK   %s (%d declaraciones, %d pasos)"
                  % (donde, len(doc.get("declaraciones", [])),
                     sum(len(d.get("pasos", [])) for d in doc.get("declaraciones", []))))
    print()
    if ERRORES:
        print("FALLAN %d comprobaciones (%d ficheros, %d declaraciones, %d pasos)."
              % (len(ERRORES), len(ficheros_decl), n_decl, n_pasos))
        return 1
    print("TODO CORRECTO: %d ficheros, %d declaraciones, %d pasos reevaluados con Decimal; "
          "cadena de sumas, escalas (tipos en cpp, /10.000), tramos, requisitos, obligación de "
          "declarar (art. 96 LIRPF / 61 RIRPF con discrepancia 15.876/15.000 €), comparación de P3, "
          "criterio pendiente de P6 y SHA-256 de las fuentes de fuentes.json, todo verificado."
          % (len(ficheros_decl), n_decl, n_pasos))
    return 0


if __name__ == "__main__":
    sys.exit(main())
