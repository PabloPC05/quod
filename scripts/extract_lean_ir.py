#!/usr/bin/env python3
"""Extrae de `PabloPC05/lean-ley-espanola` la IR que consumen los Planners de Quod.

Qué es esto
===========

El Spike B (`docs/reports/`, rama `spike/lean2catala-ir`) comprobó que el repositorio Lean
`PabloPC05/lean-ley-espanola` ya tiene investigadas, artículo a artículo, las trampas jurídicas
que el Planner de la Oleada 2 vuelve a descubrir desde cero. Este script convierte ese hallazgo
en herramienta: lee el repositorio Lean y emite un JSON limpio y determinista con

1. **Escalas autonómicas** (`List TramoEscala`, `List Tramo`, `List TramoPorBaseImponible`): cada
   tramo con su base acumulada, su cuota íntegra publicada y su tipo en puntos básicos, más la
   desviación entre la cuota publicada y la que resulta de la aritmética de los tramos.
2. **Parametrizaciones** (`def <nombre> : Parametros…`), con las dos formas del repositorio:
   el literal de registro (`def parametrosMadrid : ParametrosIRPFAutonomico := { … }`) de la capa
   autonómica del IRPF y la instancia de estructura
   (`def galicia : ParametrosITPAJDAutonomico where`) del ITPAJD, el ISD y el IP de las
   Oleadas 4 a 6. De cada parametrización se guarda su docstring (con `Norma:`, `Interpretación:`,
   `Caso:` y `Fuente:`) y sus campos ya normalizados.
3. **Bifurcaciones interpretativas** (`structure Criterios`): cada campo con su valor por defecto,
   su interpretación, su caso y su fuente.
4. **Notas jurídicas** de los docstrings: `Interpretación`, `Simplificación`, `Duda`, `Laguna`,
   `Fricción` y `Advertencia`, con sus citas `[Galicia 5.Dos]` y sus URLs (AEAT, autonómicas).
5. **Mapa de artículos formalizados y no formalizados**, con el motivo de cada ausencia.

También emite **avisos para el Planner** (`--planner-hints`), filtrados por comunidad o por
impuesto, que es la forma en que un Planner de la Oleada 2B o de las Oleadas 4 a 6 los consume.

Lo que este script **no** es
============================

La IR no es fuente legal y no sustituye al BOE: transcribe lo que el repositorio Lean afirma,
con su cita, para que el Planner sepa **qué preguntar** y lo contraste con `sources/` (AGENTS.md
§1.1). Lo único que calcula son conversiones de unidades (euros a céntimos, puntos básicos a
fracción) y la comprobación aritmética de las cuotas publicadas.

El JSON no contiene marcas de tiempo, rutas absolutas ni datos del entorno: los ficheros se citan
relativos a la raíz del clon y el único dato externo es el commit leído de `git`. Dos ejecuciones
sobre el mismo commit producen el mismo fichero byte a byte.

Uso
===

    python3 scripts/extract_lean_ir.py --lean-repo /ruta/al/clon --out ir/lean_ir.json
    python3 scripts/extract_lean_ir.py --lean-repo /ruta/al/clon \
        --planner-hints --ccaa galicia
    python3 scripts/extract_lean_ir.py --lean-repo /ruta/al/clon \
        --planner-hints --tax itpajd --out ir/itpajd_hints.json
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

# --------------------------------------------------------------------------------------
# Módulos que se leen y cómo se clasifican
# --------------------------------------------------------------------------------------

TERRITORIAL_DIR = "LeyEspanola/Territorial"

#: Constantes de importe del IRPF estatal a las que remiten los mínimos autonómicos.
MODULOS_CONSTANTES = ("LeyEspanola/IRPF/Minimos.lean",)

#: Impuestos que cubre la IR: los cuatro de las Oleadas 4 a 6 más el IRPF autonómico de la 2.
IMPUESTOS = ("irpf", "itpajd", "isd", "ip", "foral")

#: Clasificación por módulo: `(fragmento del nombre de fichero, impuestos)`.
CLASIFICACION_MODULOS = (
    ("ITPAJD", ("itpajd",)),
    ("ISDyIP", ("isd", "ip")),
    ("RegimenesForales", ("foral",)),
    ("IRPF", ("irpf",)),
    ("Deducciones", ("irpf",)),
    ("Minimos", ("irpf",)),
)

#: Tipo de parámetros -> impuesto. La clave es el prefijo del tipo Lean.
IMPUESTO_POR_TIPO = (
    ("ParametrosITPAJD", "itpajd"),
    ("ParametrosISD", "isd"),
    ("ParametrosIP", "ip"),
    ("ParametrosIRPF", "irpf"),
    ("ParametrosDeducciones", "irpf"),
    ("ParametrosForales", "foral"),
)

#: Constructor de importe del repositorio -> `(número de argumentos, importe en céntimos)`.
#: `eurosConCentimos 13362 22` son 13.362,22 €; `eurosC` es el alias corto del ISD y el IP.
CONSTRUCTORES_IMPORTE = {
    "euros": ("euros",),
    "eurosInt": ("euros",),
    "eurosConCentimos": ("euros", "centimos"),
    "eurosC": ("euros", "centimos"),
}

#: Comunidades del repositorio: identificador Lean -> slug de Quod (`src/ccaa/2026/<slug>/`).
#: El orden importa: las claves más largas se prueban primero para no confundir `valenciana`
#: con ninguna otra y `castillaYLeon` con `castillaLaMancha`.
COMUNIDADES = {
    "castillaYLeon": "castilla_y_leon",
    "castillaLaMancha": "castilla_la_mancha",
    "comunitatValenciana": "comunitat_valenciana",
    "illesBalears": "illes_balears",
    "valenciana": "comunitat_valenciana",
    "valencia": "comunitat_valenciana",
    "comunidadValenciana": "comunitat_valenciana",
    "madrid": "madrid",
    "galicia": "galicia",
    "cataluna": "cataluna",
    "andalucia": "andalucia",
    "aragon": "aragon",
    "asturias": "asturias",
    "cantabria": "cantabria",
    "laRioja": "la_rioja",
    "rioja": "la_rioja",
    "balears": "illes_balears",
    "baleares": "illes_balears",
    "canarias": "canarias",
    "extremadura": "extremadura",
    "murcia": "murcia",
    "navarra": "navarra",
    "alava": "alava",
    "bizkaia": "bizkaia",
    "gipuzkoa": "gipuzkoa",
}

#: Nombres de comunidad que aparecen en prosa o en una cita abreviada (`[Galicia 5.Dos]`).
COMUNIDADES_EN_PROSA = {
    "Galicia": "galicia",
    "Madrid": "madrid",
    "Cataluña": "cataluna",
    "Cataluna": "cataluna",
    "Andalucía": "andalucia",
    "Andalucia": "andalucia",
    "Valencia": "comunitat_valenciana",
    "Valenciana": "comunitat_valenciana",
    "Aragón": "aragon",
    "Aragon": "aragon",
    "Asturias": "asturias",
    "Cantabria": "cantabria",
    "Castilla y León": "castilla_y_leon",
    "Castilla-La Mancha": "castilla_la_mancha",
    "La Rioja": "la_rioja",
    "Baleares": "illes_balears",
    "Balears": "illes_balears",
    "Canarias": "canarias",
    "Extremadura": "extremadura",
    "Murcia": "murcia",
    "Navarra": "navarra",
}

#: Secciones de lista del docstring de módulo (`Interpretaciones:` y compañía).
SECCIONES_LISTA = {
    "Interpretaciones:": "Interpretación",
    "Simplificaciones:": "Simplificación",
    "Dudas:": "Duda",
    "Lagunas:": "Laguna",
    "Fricciones:": "Fricción",
    "Advertencias:": "Advertencia",
}

#: Cabeceras que cierran la sección de notas en curso. `No formalizado:` tiene parser propio
#: (`extraer_no_formalizado`), pero también marca el final de la lista anterior.
SECCIONES_DOCSTRING = frozenset(SECCIONES_LISTA) | {"Formalizado:", "No formalizado:"}

#: Prefijos de párrafo que abren una nota jurídica.
PREFIJOS_NOTA = (
    "Interpretación:",
    "Simplificación:",
    "Duda:",
    "Laguna:",
    "Fricción:",
    "Advertencia:",
)

#: Notas que un Planner debe leer antes de congelar la `catala-metadata`.
NOTAS_CON_CASO = ("Interpretación", "Duda", "Fricción")

DECLARACION = re.compile(
    r"^(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*"
    r"(def|theorem|lemma|structure|inductive|abbrev|instance|example|class)\s+"
    r"([^\s:(\[{]*)"
)
#: Cita jurídica abreviada: `[Galicia 5.Tres.2.b)]`, `[LIRPF 74.1.2.º]`.
CITA = re.compile(r"\[([^\[\]\n]+)\](?!\()")
#: Nombre de la norma o de la comunidad que abre una cita: una o varias palabras capitalizadas,
#: con los conectores en minúscula del repositorio (`La Rioja 32.3`, `Castilla y León 12`).
NOMBRE_DE_NORMA = (
    r"[A-ZÁÉÍÓÚÑ][\wÁÉÍÓÚÑáéíóúñ./-]*"
    r"(?:\s+(?:de|del|la|las|los|el|y|e|i)?\s*[A-ZÁÉÍÓÚÑ][\wÁÉÍÓÚÑáéíóúñ./-]*){0,3}"
)
#: Filtro de lo que es cita de precepto y no una sigla suelta (`[AEAT]`, `[ATRIGA]`).
CITA_LEY = re.compile(rf"^{NOMBRE_DE_NORMA}\s+(?:DT|DA|DD|DF|\d)")
#: `- [Galicia 5.Uno] no formalizado: …` en la lista del docstring de módulo.
NO_FORMALIZADO = re.compile(
    r"^-+\s*((?:\[[^\]]+\]\s*,?\s*(?:y\s*)?)+)\s*no\s+formalizad[oa]s?:?\s*(.*)$"
)
#: URL de una fuente (AEAT, sede autonómica) y huellas de publicación oficial.
URL = re.compile(r"https?://[^\s)\]>]+")
HUELLA_OFICIAL = re.compile(r"\b(?:BOE|BOCM|DOGC|DOGV|BOJA|DOG|BOPV|BON|BOIB|DOCM|DOE)-[A-Za-z0-9-]+")

#: Cabecera de una definición de parámetros, en sus dos formas: `:=` y `where`.
DEFINICION = re.compile(
    r"^def\s+([A-Za-z0-9_']+)\s*:\s*([A-Za-z][A-Za-z0-9_.]*)\s*(:=|where)\s*$"
)
#: Definición de una tabla de escala: `def escalaX : List TramoEscala :=`.
DEFINICION_ESCALA = re.compile(
    r"^def\s+([A-Za-z0-9_']+)\s*:\s*List\s+(TramoEscala|Tramo|TramoPorBaseImponible)\s*:=\s*$"
)
#: Campo de un literal de registro o de un bloque `where`: `nombre :=` (o `nombre : Tipo :=`).
CAMPO = re.compile(r"^(?P<nombre>[A-Za-z_][A-Za-z0-9_']*)\s*(?::[^:=]*)?:=\s*")
#: Campo de una `structure Criterios`: `nombre : Tipo := defecto`.
CAMPO_CRITERIO = re.compile(r"^\s+([\w']+)\s*:\s*(.+?)(?:\s*:=\s*(.+))?$")


# --------------------------------------------------------------------------------------
# Comunidades e impuestos
# --------------------------------------------------------------------------------------

def comunidad_de_identificador(identificador: str) -> str | None:
    """Slug de Quod del identificador Lean que contiene el nombre de una comunidad.

    Se prueban primero las claves más largas para que `castillaYLeon` no caiga en `castilla`
    ni `valenciana` en `valencia`.
    """
    for clave in sorted(COMUNIDADES, key=len, reverse=True):
        if clave.lower() in identificador.lower():
            return COMUNIDADES[clave]
    return None


def comunidades_en_texto(texto: str) -> list[str]:
    """Slugs de las comunidades que el texto nombra, en el orden en que aparecen."""
    encontradas: list[str] = []
    for nombre, slug in COMUNIDADES_EN_PROSA.items():
        if nombre in texto and slug not in encontradas:
            encontradas.append(slug)
    return encontradas


def comunidades_de_citas(citas: list[str], previas: list[str]) -> list[str]:
    """Slugs de las comunidades que abren las citas (`[La Rioja 32.3]`, `[Galicia 5.Dos]`)."""
    encontradas = list(previas)
    for cita in citas:
        for nombre, slug in COMUNIDADES_EN_PROSA.items():
            if cita.startswith(nombre) and slug not in encontradas:
                encontradas.append(slug)
    return encontradas


def impuestos_de_modulo(fichero: str) -> list[str]:
    """Impuestos de un módulo, por su nombre de fichero."""
    for fragmento, impuestos in CLASIFICACION_MODULOS:
        if fragmento in fichero:
            return list(impuestos)
    return []


def impuesto_de_tipo(tipo: str) -> str:
    """Impuesto que parametriza un tipo Lean (`ParametrosITPAJDAutonomico` -> `itpajd`)."""
    for prefijo, impuesto in IMPUESTO_POR_TIPO:
        if tipo.startswith(prefijo):
            return impuesto
    return "otro"


# --------------------------------------------------------------------------------------
# Lectura de ficheros y de comentarios
# --------------------------------------------------------------------------------------

def leer(ruta: Path) -> list[str]:
    return ruta.read_text(encoding="utf-8").splitlines()


def docstrings_modulo(lineas: list[str]) -> tuple[int, int] | None:
    """Rango `[inicio, fin]` del docstring de módulo `/-! … -/`, si lo hay."""
    inicio = None
    for i, linea in enumerate(lineas):
        if inicio is None and linea.startswith("/-!"):
            inicio = i
        elif inicio is not None and "-/" in linea:
            return (inicio, i)
    return None


def bloque_comentario(lineas: list[str], indice: int) -> tuple[list[str], int]:
    """Cuerpo de un comentario `/-- … -/` y el índice de la línea que le sigue.

    El cierre `-/` puede ir en su propia línea o al final de la última línea de texto —el
    repositorio usa las dos formas—, así que se corta en cuanto aparece, no solo al principio.
    """
    resto = lineas[indice][3:]
    if "-/" in resto:
        return [resto.split("-/")[0]], indice + 1
    cuerpo: list[str] = [resto] if resto.strip() else []
    i = indice + 1
    while i < len(lineas):
        if "-/" in lineas[i]:
            antes = lineas[i].split("-/")[0]
            if antes.strip():
                cuerpo.append(antes)
            return cuerpo, i + 1
        cuerpo.append(lineas[i])
        i += 1
    return cuerpo, i


def citas_de(texto: str) -> list[str]:
    """Citas de precepto del texto, en orden y sin repetir; descarta siglas y enlaces."""
    salida: list[str] = []
    for coincidencia in CITA.finditer(texto.replace("\n", " ")):
        cita = coincidencia.group(1).strip()
        if "http" in cita or "://" in cita:
            continue
        if not CITA_LEY.match(cita):
            continue
        if cita not in salida:
            salida.append(cita)
    return salida


def urls_de(texto: str) -> list[str]:
    """URLs y huellas de publicación oficial citadas como fuente, sin repetir."""
    salida: list[str] = []
    for coincidencia in URL.finditer(texto):
        url = coincidencia.group(0).rstrip(".,;")
        if url not in salida:
            salida.append(url)
    for coincidencia in HUELLA_OFICIAL.finditer(texto):
        huella = coincidencia.group(0)
        if huella not in salida:
            salida.append(huella)
    return salida


def partir_caso_fuente(cuerpo: str) -> tuple[str, str, str]:
    """Separa el cuerpo de una nota en `(texto, caso, fuente)`.

    `Caso:` y `Fuente:` abren un bloque que sigue hasta el siguiente prefijo, de modo que una
    fuente partida en varias líneas se une en una sola cadena.
    """
    texto: list[str] = []
    bloques: dict[str, list[str]] = {"caso": [], "fuente": []}
    actual: str | None = None
    for linea in cuerpo.splitlines():
        limpia = linea.strip()
        if limpia.startswith("Caso:"):
            actual = "caso"
            bloques["caso"].append(limpia[len("Caso:"):].strip())
        elif limpia.startswith("Fuente:"):
            actual = "fuente"
            bloques["fuente"].append(limpia[len("Fuente:"):].strip())
        elif actual is None:
            texto.append(linea)
        else:
            bloques[actual].append(limpia)
    caso = " ".join(x for x in bloques["caso"] if x).strip()
    fuente = " ".join(x for x in bloques["fuente"] if x).strip()
    return "\n".join(texto).strip(), caso, fuente


# --------------------------------------------------------------------------------------
# Analizador de valores Lean
# --------------------------------------------------------------------------------------

APERTURA = "([{⟨"
CIERRE = ")]}⟩"
#: Caracteres con los que puede empezar un átomo de una aplicación.
ATOMO_INICIAL = '_.("-[{⟨'
_NOMBRE = re.compile(r"\.?[A-Za-z_][A-Za-z0-9_.']*")


class ValorError(ValueError):
    """El texto no es un valor Lean reconocible."""


def quitar_comentarios(texto: str) -> str:
    """Elimina los comentarios de línea (`--`) y de bloque (`/- … -/`) de un texto Lean."""
    salida: list[str] = []
    i, n = 0, len(texto)
    while i < n:
        caracter = texto[i]
        if caracter == '"':
            j = i + 1
            while j < n and texto[j] != '"':
                j += 1
            salida.append(texto[i : j + 1])
            i = j + 1
            continue
        if texto.startswith("/-", i):
            profundidad, j = 1, i + 2
            while j < n and profundidad:
                if texto.startswith("/-", j):
                    profundidad, j = profundidad + 1, j + 2
                elif texto.startswith("-/", j):
                    profundidad, j = profundidad - 1, j + 2
                else:
                    j += 1
            i = j
            continue
        if texto.startswith("--", i):
            while i < n and texto[i] != "\n":
                i += 1
            continue
        salida.append(caracter)
        i += 1
    return "".join(salida)


class Analizador:
    """Analizador descendente de los valores Lean que aparecen en una parametrización.

    Reconoce listas, registros, tuplas (`⟨a, b, c⟩`), aplicaciones (`euros 240000`,
    `some (euros 240000)`, `.fijo 600`), cadenas, enteros y nombres. Los campos de un registro
    pueden separarse por coma o por salto de línea (el repositorio usa las dos formas), de modo
    que un nombre seguido de `:=` o `=>` cierra el valor anterior en lugar de ser su argumento.
    """

    def __init__(self, texto: str) -> None:
        self.texto = quitar_comentarios(texto)
        self.i = 0

    # -- utilidades ------------------------------------------------------------------

    def _saltar(self) -> None:
        while self.i < len(self.texto) and self.texto[self.i] in " \t\r\n":
            self.i += 1

    def _falla(self, mensaje: str) -> ValorError:
        fragmento = self.texto[self.i : self.i + 40].replace("\n", "\\n")
        return ValorError(f"{mensaje} en {fragmento!r}")

    def _nombre(self) -> str:
        coincidencia = _NOMBRE.match(self.texto, self.i)
        if not coincidencia:
            raise self._falla("se esperaba un nombre")
        self.i = coincidencia.end()
        return coincidencia.group(0)

    def _empieza_campo(self) -> bool:
        """¿Lo que sigue es `nombre :=` o `nombre =>`? Entonces cierra el valor anterior."""
        respaldo = self.i
        try:
            self._saltar()
            _NOMBRE.match(self.texto, self.i)
            if not _NOMBRE.match(self.texto, self.i):
                return False
            self.i = _NOMBRE.match(self.texto, self.i).end()  # type: ignore[union-attr]
            self._saltar()
            return self.texto.startswith(":=", self.i) or self.texto.startswith("=>", self.i)
        finally:
            self.i = respaldo

    # -- gramática -------------------------------------------------------------------

    def valor(self) -> object:
        self._saltar()
        cabeza = self.atomo()
        argumentos: list[object] = []
        while True:
            self._saltar()
            if self.i >= len(self.texto):
                break
            caracter = self.texto[self.i]
            if caracter in CIERRE or caracter in ",:":
                break
            if not (caracter.isalnum() or caracter in ATOMO_INICIAL):
                break
            if self._empieza_campo():
                break
            argumentos.append(self.atomo())
        if argumentos:
            return ("aplicacion", cabeza, argumentos)
        return cabeza

    def valor_recuperable(self) -> object:
        """Como `valor`, pero transcribe la expresión si usa operadores infijos.

        El repositorio escribe algunas cuantías como aritmética
        (`diezPorCientoMas (importeGeneralArt57 + incrementoMayorDe65) - importeGeneralArt57`).
        La IR no evalúa esas expresiones —no es un intérprete de Lean—, pero tampoco puede
        perder la parametrización entera: se guarda el texto tal cual, bajo `expresion`, para
        que el Planner vea la fórmula y la resuelva contra el BOE.
        """
        respaldo = self.i
        try:
            return self.valor()
        except ValorError:
            self.i = respaldo
            self._saltar()
            return ("texto", self._texto_sin_interpretar())

    def _texto_sin_interpretar(self) -> str:
        """Texto del valor que el analizador no entiende, hasta el final del campo.

        Una expresión con operadores infijos puede continuar en la línea siguiente (`- C`),
        así que tras un salto de línea se sigue leyendo si la continuación empieza por un
        operador.
        """
        inicio = self.i
        while self.i < len(self.texto):
            profundidad = 0
            while self.i < len(self.texto):
                caracter = self.texto[self.i]
                if caracter in APERTURA:
                    profundidad += 1
                elif caracter in CIERRE:
                    if profundidad == 0:
                        return self.texto[inicio : self.i].strip()
                    profundidad -= 1
                elif profundidad == 0 and caracter in ",\n":
                    break
                self.i += 1
            if self.i >= len(self.texto) or self.texto[self.i] == ",":
                break
            siguiente = self.i
            while siguiente < len(self.texto) and self.texto[siguiente] in " \t\r\n":
                siguiente += 1
            if siguiente < len(self.texto) and self.texto[siguiente] in "+-*/":
                self.i = siguiente + 1
                continue
            break
        return self.texto[inicio : self.i].strip()

    def atomo(self) -> object:
        self._saltar()
        if self.i >= len(self.texto):
            raise self._falla("fin inesperado")
        caracter = self.texto[self.i]
        if caracter == '"':
            return self._cadena()
        if caracter == "[":
            return self._secuencia("[", "]", separador=",")
        if caracter == "(":
            return self._grupo("(", ")")
        if caracter == "⟨":
            return self._grupo("⟨", "⟩")
        if caracter == "{":
            return self._registro()
        if caracter.isdigit() or (
            caracter == "-" and self.texto[self.i + 1 : self.i + 2].isdigit()
        ):
            return self._entero()
        if caracter.isalpha() or caracter in "_.":
            return ("nombre", self._nombre())
        raise self._falla("carácter inesperado")

    def _cadena(self) -> str:
        j = self.i + 1
        while j < len(self.texto) and self.texto[j] != '"':
            j += 1
        if j >= len(self.texto):
            raise self._falla("cadena sin cerrar")
        cadena = self.texto[self.i + 1 : j]
        self.i = j + 1
        return cadena

    def _entero(self) -> int:
        j = self.i + 1 if self.texto[self.i] == "-" else self.i
        while j < len(self.texto) and self.texto[j].isdigit():
            j += 1
        entero = int(self.texto[self.i : j])
        self.i = j
        return entero

    def _secuencia(self, abre: str, cierra: str, separador: str) -> list[object]:
        self.i += len(abre)
        elementos: list[object] = []
        while True:
            self._saltar()
            if self.i >= len(self.texto):
                raise self._falla(f"falta {cierra!r}")
            if self.texto[self.i] == cierra:
                self.i += 1
                return elementos
            if self.texto[self.i] == separador:
                self.i += 1
                continue
            elementos.append(self.valor_recuperable())

    def _grupo(self, abre: str, cierra: str) -> object:
        """Tupla `⟨a, b, c⟩` o `(a, b)`; un paréntesis con un solo elemento es un agrupado."""
        elementos = self._secuencia(abre, cierra, separador=",")
        if len(elementos) == 1:
            return elementos[0]
        return ("tupla", elementos)

    def _registro(self) -> object:
        self.i += 1  # '{'
        self._saltar()
        base: str | None = None
        actualizacion = re.compile(r"([A-Za-z_][A-Za-z0-9_.']*)\s+with\b")
        coincidencia = actualizacion.match(self.texto, self.i)
        if coincidencia:
            base = coincidencia.group(1)
            self.i = coincidencia.end()
        campos: dict[str, object] = {}
        while True:
            self._saltar()
            if self.i >= len(self.texto):
                raise self._falla("falta '}'")
            if self.texto[self.i] == "}":
                self.i += 1
                break
            if self.texto[self.i] == ",":
                self.i += 1
                continue
            nombre = self._nombre()
            self._saltar()
            if self.texto.startswith(":=", self.i):
                self.i += 2
            campos[nombre] = self.valor_recuperable()
        return ("hereda", base, campos) if base else ("registro", campos)


# --------------------------------------------------------------------------------------
# Normalización a JSON
# --------------------------------------------------------------------------------------

def normalizar(valor: object) -> object:
    """Traduce el árbol del analizador a JSON, con los importes en céntimos.

    - `euros 240000` -> `{"importe_centimos": 24000000}`
    - `some x` -> `{"definido": true, "valor": …}`, `none` -> `{"definido": false}`
    - `.fijo 600` -> `{"aplicacion": ".fijo", "args": [600]}`
    - `escalaAutonomicaMadrid` -> `{"referencia": "escalaAutonomicaMadrid"}`
    - `{ parametrosGalicia with … }` -> `{"hereda_de": "parametrosGalicia", "campos": {…}}`
    """
    if isinstance(valor, bool) or isinstance(valor, int):
        return valor
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return [normalizar(elemento) for elemento in valor]
    if not isinstance(valor, tuple):
        raise ValorError(f"valor no normalizable: {valor!r}")

    clase = valor[0]
    if clase == "texto":
        return {"expresion": valor[1]}
    if clase == "nombre":
        nombre = valor[1]
        if nombre == "none":
            return {"definido": False}
        if nombre in ("true", "false"):
            return nombre == "true"
        if nombre.startswith("."):
            return {"constructor": nombre[1:]}
        return {"referencia": nombre}
    if clase == "tupla":
        return [normalizar(elemento) for elemento in valor[1]]
    if clase == "registro":
        return {nombre: normalizar(v) for nombre, v in valor[1].items()}
    if clase == "hereda":
        return {
            "hereda_de": valor[1],
            "campos": {nombre: normalizar(v) for nombre, v in valor[2].items()},
        }
    if clase == "aplicacion":
        cabeza, argumentos = valor[1], [normalizar(a) for a in valor[2]]
        return _normalizar_aplicacion(cabeza, argumentos)
    raise ValorError(f"clase desconocida: {clase!r}")


def _normalizar_aplicacion(cabeza: object, argumentos: list[object]) -> object:
    if isinstance(cabeza, tuple) and cabeza[0] == "nombre":
        nombre = cabeza[1]
        if nombre in CONSTRUCTORES_IMPORTE:
            return {"importe_centimos": _importe_centimos(nombre, argumentos)}
        if nombre == "some":
            return {"definido": True, "valor": argumentos[0] if argumentos else None}
        if nombre.startswith("."):
            return {"aplicacion": nombre, "args": argumentos}
        return {"aplicacion": nombre, "args": argumentos}
    if isinstance(cabeza, tuple) and cabeza[0] == "registro":
        return {"registro": normalizar(cabeza), "args": argumentos}
    raise ValorError(f"cabeza de aplicación no reconocida: {cabeza!r}")


def _importe_centimos(constructor: str, argumentos: list[object]) -> int:
    partes = CONSTRUCTORES_IMPORTE[constructor]
    if len(argumentos) < len(partes):
        raise ValorError(f"a {constructor!r} le faltan argumentos")
    euros = argumentos[0]
    if not isinstance(euros, int) or isinstance(euros, bool):
        raise ValorError(f"importe no entero en {constructor!r}: {argumentos!r}")
    if len(partes) == 1:
        return euros * 100
    centimos = argumentos[1]
    if not isinstance(centimos, int) or isinstance(centimos, bool) or not 0 <= centimos < 100:
        raise ValorError(f"céntimos fuera de rango en {constructor!r}: {argumentos!r}")
    return euros * 100 + centimos


def centimos_de(valor: object) -> int | None:
    """Céntimos de un valor ya normalizado, o `None` si no es un importe."""
    if isinstance(valor, dict) and "importe_centimos" in valor:
        return int(valor["importe_centimos"])
    return None


def _centimos_de_campo(valor: object) -> int | None:
    """Céntimos de un campo declarado `Centimos`.

    `euros 240000` llega como importe normalizado, pero un literal sin constructor (`0`) ya está
    en céntimos, porque el tipo del campo lo es: en la tabla del IP, `cuotaAcumulada := 0` son
    cero céntimos y `tipoRestoPB := 25` son 25 puntos básicos.
    """
    if isinstance(valor, dict) and "importe_centimos" in valor:
        return int(valor["importe_centimos"])
    if isinstance(valor, int) and not isinstance(valor, bool):
        return valor
    return None


# --------------------------------------------------------------------------------------
# Extracción de las definiciones
# --------------------------------------------------------------------------------------

def texto_del_valor(lineas: list[str], indice: int, columna: int) -> tuple[str, int]:
    """Texto del valor que empieza en `lineas[indice][columna:]`, con sus continuaciones.

    Devuelve el texto y el índice de la última línea consumida. Las continuaciones se aceptan
    mientras queden corchetes abiertos, que es como el repositorio parte listas y registros.
    """
    piezas: list[str] = [lineas[indice][columna:]]
    profundidad = _profundidad(piezas[0])
    i = indice
    while profundidad > 0 and i + 1 < len(lineas):
        i += 1
        piezas.append(lineas[i])
        profundidad += _profundidad(lineas[i])
    texto = "\n".join(piezas).strip()
    if not texto and i + 1 < len(lineas):
        # `def x : Parametros… :=` con el literal en la línea siguiente.
        i += 1
        texto, i = texto_del_valor(lineas, i, 0)
    return texto, i


def _profundidad(texto: str) -> int:
    limpio = quitar_comentarios(texto)
    return sum(limpio.count(abre) for abre in APERTURA) - sum(
        limpio.count(cierra) for cierra in CIERRE
    )


def _cuerpo_where(lineas: list[str], indice: int) -> tuple[str, int]:
    """Cuerpo indentado de una definición `where`: sus líneas, hasta la siguiente sin sangría."""
    cuerpo: list[str] = []
    i = indice + 1
    while i < len(lineas) and (not lineas[i].strip() or lineas[i][:1] in (" ", "\t")):
        cuerpo.append(lineas[i])
        i += 1
    return "\n".join(cuerpo), i - 1


def docstring_previo(lineas: list[str], indice: int) -> str:
    """El `/-- … -/` inmediatamente anterior a `lineas[indice]`, si lo hay."""
    j = indice - 1
    while j >= 0 and not lineas[j].strip():
        j -= 1
    if j < 0 or not lineas[j].rstrip().endswith("-/"):
        return ""
    fin = j
    while j >= 0 and not lineas[j].lstrip().startswith(("/--", "/-!")):
        j -= 1
    if j < 0:
        return ""
    return "\n".join(lineas[j : fin + 1])


def _docstring_en_datos(docstring: str) -> dict:
    """Docstring de una definición -> texto, caso, fuente, citas, urls y norma."""
    if not docstring:
        return {"texto": "", "caso": "", "fuente": "", "citas": [], "urls": [], "norma": ""}
    cuerpo = docstring
    for marca in ("/--", "/-!"):
        if cuerpo.lstrip().startswith(marca):
            cuerpo = cuerpo.lstrip()[len(marca):]
    cuerpo = cuerpo.rstrip()
    if cuerpo.endswith("-/"):
        cuerpo = cuerpo[: -len("-/")]
    texto, caso, fuente = partir_caso_fuente(cuerpo)
    norma = ""
    for linea in texto.splitlines():
        if linea.strip().startswith("Norma:"):
            norma = linea.strip()[len("Norma:") :].strip()
            break
    return {
        "texto": texto.strip(),
        "caso": caso,
        "fuente": fuente,
        "norma": norma,
        "citas": citas_de(texto + " " + fuente),
        "urls": urls_de(texto + " " + fuente),
    }


def extraer_escalas(lineas: list[str], fichero: str) -> list[dict]:
    """Tablas de escala del módulo: `def escalaX : List TramoEscala := [ … ]`."""
    escalas: list[dict] = []
    for i, linea in enumerate(lineas):
        coincidencia = DEFINICION_ESCALA.match(linea)
        if not coincidencia:
            continue
        nombre, tipo = coincidencia.group(1), coincidencia.group(2)
        texto, _ = texto_del_valor(lineas, i, coincidencia.end())
        try:
            bruto = Analizador(texto).valor()
        except ValorError:
            continue
        tramos = _tramos_de(normalizar(bruto))
        if not tramos:
            continue
        docstring = _docstring_en_datos(docstring_previo(lineas, i))
        cita = next(
            (c for c in docstring["citas"] if c.split()[0] in COMUNIDADES_EN_PROSA),
            "",
        )
        escalas.append(
            {
                "definicion": nombre,
                "tipo": f"List {tipo}",
                "impuestos": impuestos_de_modulo(fichero),
                "ccaa": comunidad_de_identificador(nombre),
                "cita": f"[{cita}]" if cita else "",
                "fichero": fichero,
                "linea": i + 1,
                "docstring": docstring,
                "tramos": tramos,
                "desviacion_maxima_centimos": _desviacion_maxima(tramos),
            }
        )
    return escalas


def _tramos_de(valor: object) -> list[dict]:
    """Tramos de una tabla ya normalizada.

    Acepta las tres formas del repositorio: la tupla `⟨hasta, cuota, tipo⟩` de la escala
    autonómica del IRPF, el registro `{ hasta, cuotaAcumulada, tipoRestoPB }` del ISD y el IP, y
    el registro `{ hasta, porcentajePB, incluyeElUmbral }` de las escalas de deducción por base
    imponible (Murcia), donde el umbral y el porcentaje son opcionales: `none` en el umbral es el
    tramo abierto por arriba y `none` en el porcentaje, el tramo en que la norma no da derecho a
    deducir.
    """
    if not isinstance(valor, list):
        return []
    tramos: list[dict] = []
    for elemento in valor:
        tramo = _tramo_de(elemento)
        if tramo is None:
            continue
        publicada = {
            "hasta_centimos": tramo["hasta_centimos"],
            "cuota_previa_centimos": tramo["cuota_previa_centimos"],
            "tipo_pb": tramo["tipo_pb"],
            "tipo": None if tramo["tipo_pb"] is None else f"{tramo['tipo_pb'] / 100:.2f}",
        }
        if tramo["incluye_el_umbral"] is not None:
            publicada["incluye_el_umbral"] = tramo["incluye_el_umbral"]
        tramos.append(publicada)
    return tramos


def _tramo_de(elemento: object) -> dict | None:
    """Un tramo de la tabla, con los valores opcionales sin definir en `None`."""
    if isinstance(elemento, list) and len(elemento) == 3:
        hasta, cuota, tipo = elemento
        return {
            "hasta_centimos": _centimos_de_campo(hasta),
            "cuota_previa_centimos": _centimos_de_campo(cuota),
            "tipo_pb": tipo if isinstance(tipo, int) else None,
            "incluye_el_umbral": None,
        }
    if not isinstance(elemento, dict):
        return None
    incluye = elemento.get("incluyeElUmbral")
    return {
        "hasta_centimos": _centimos_de_campo(_opcional_desenvuelto(elemento.get("hasta"))),
        "cuota_previa_centimos": _centimos_de_campo(
            _opcional_desenvuelto(elemento.get("cuotaAcumulada", elemento.get("cuota")))
        ),
        "tipo_pb": _entero(
            _opcional_desenvuelto(
                elemento.get("tipoRestoPB", elemento.get("tipoPB", elemento.get("porcentajePB")))
            )
        ),
        "incluye_el_umbral": incluye if isinstance(incluye, bool) else None,
    }


def _opcional_desenvuelto(valor: object) -> object:
    """`{"definido": true, "valor": x}` -> `x`; `{"definido": false}` -> `None`."""
    if isinstance(valor, dict) and "definido" in valor:
        return valor.get("valor") if valor["definido"] else None
    return valor


def _entero(valor: object) -> int | None:
    if isinstance(valor, int) and not isinstance(valor, bool):
        return valor
    if isinstance(valor, dict) and "importe_centimos" in valor:
        return int(valor["importe_centimos"])
    return None


def cuota_acumulada(tramos: list[dict], hasta_centimos: int) -> int:
    """Cuota acumulada al límite `hasta_centimos`, truncando como Lean (`Nat` división)."""
    total = 0
    for indice, tramo in enumerate(tramos):
        if tramo["hasta_centimos"] >= hasta_centimos:
            break
        siguiente = (
            tramos[indice + 1]["hasta_centimos"]
            if indice + 1 < len(tramos)
            else None
        )
        ancho = hasta_centimos - tramo["hasta_centimos"]
        if siguiente is not None:
            ancho = min(ancho, siguiente - tramo["hasta_centimos"])
        total += ancho * tramo["tipo_pb"] // 10000
    return total


def _desviacion_maxima(tramos: list[dict]) -> int | None:
    """Máxima diferencia entre la cuota publicada y la calculada, en céntimos.

    Es la firma del truncamiento del repositorio: cada cuota se publica redondeada al céntimo y
    la aritmética sobre puntos básicos trunca, de modo que la diferencia se acumula tramo a tramo
    y no pasa de unos pocos céntimos (2 en las escalas autonómicas del IRPF, 4 en la del IP).
    Una desviación mayor señalaría un error de transcripción en la tabla.

    Es `None` cuando la tabla no publica cuotas —las escalas de deducción por base imponible solo
    dan el porcentaje de cada tramo— o cuando algún tramo es abierto.
    """
    if any(tramo["hasta_centimos"] is None for tramo in tramos):
        return None
    desviaciones = [
        abs(tramo["cuota_previa_centimos"] - cuota_acumulada(tramos, tramo["hasta_centimos"]))
        for tramo in tramos[1:]
        if tramo["cuota_previa_centimos"] is not None
    ]
    return max(desviaciones) if desviaciones else None


def extraer_parametros(lineas: list[str], fichero: str) -> list[dict]:
    """Parametrizaciones del módulo, en las dos formas del repositorio.

    - `def parametrosMadrid : ParametrosIRPFAutonomico := { … }` (IRPF autonómico).
    - `def galicia : ParametrosITPAJDAutonomico where` (ITPAJD, ISD e IP de las Oleadas 4 a 6).
    """
    parametros: list[dict] = []
    for i, linea in enumerate(lineas):
        coincidencia = DEFINICION.match(linea)
        if not coincidencia:
            continue
        nombre, tipo, forma = coincidencia.groups()
        if not tipo.startswith("Parametros"):
            continue
        if forma == "where":
            cuerpo, _ = _cuerpo_where(lineas, i)
            texto = "{\n" + cuerpo + "\n}"
        else:
            texto, _ = texto_del_valor(lineas, i, coincidencia.end())
        if "=>" in quitar_comentarios(texto):
            # Un bloque de ecuaciones (`| .madrid => …`) no es un registro: se anota y se sigue.
            parametros.append(
                {
                    "definicion": nombre,
                    "tipo": tipo,
                    "forma": forma,
                    "impuesto": impuesto_de_tipo(tipo),
                    "fichero": fichero,
                    "linea": i + 1,
                    "comunidad": None,
                    "ejercicio": None,
                    "campos": {},
                    "referencias": [],
                    "docstring": _docstring_en_datos(docstring_previo(lineas, i)),
                    "estructurado": False,
                    "prueba": _es_prueba(nombre),
                }
            )
            continue
        try:
            bruto = Analizador(texto).valor()
        except ValorError:
            continue
        campos = normalizar(bruto)
        if isinstance(campos, dict) and "hereda_de" in campos:
            hereda = campos["hereda_de"]
            campos = {"hereda_de": hereda, **campos["campos"]}
        if not isinstance(campos, dict):
            continue
        comunidad = None
        declarada = campos.get("comunidad")
        if isinstance(declarada, dict) and "constructor" in declarada:
            comunidad = comunidad_de_identificador(str(declarada["constructor"]))
        if comunidad is None:
            comunidad = comunidad_de_identificador(nombre)
        parametros.append(
            {
                "definicion": nombre,
                "tipo": tipo,
                "forma": forma,
                "impuesto": impuesto_de_tipo(tipo),
                "fichero": fichero,
                "linea": i + 1,
                "comunidad": comunidad,
                "ejercicio": campos.get("ejercicio")
                if isinstance(campos.get("ejercicio"), int)
                else None,
                "campos": campos,
                "referencias": _referencias(campos),
                "docstring": _docstring_en_datos(docstring_previo(lineas, i)),
                "estructurado": True,
                "prueba": _es_prueba(nombre),
            }
        )
    return parametros


def _es_prueba(nombre: str) -> bool:
    """¿La definición es un registro de prueba y no una parametrización legal?

    El repositorio usa `parametrosIRPFDePrueba` en sus propias demostraciones; no es una
    parametrización de ninguna comunidad y no debe llegar al Planner como si lo fuera.
    """
    return "DePrueba" in nombre


def _referencias(campos: object) -> list[str]:
    """Nombres de otras definiciones a las que remite un registro, sin repetir."""
    encontradas: list[str] = []

    def recorrer(valor: object) -> None:
        if isinstance(valor, dict):
            for clave, contenido in valor.items():
                if clave == "referencia" and isinstance(contenido, str):
                    if contenido not in encontradas:
                        encontradas.append(contenido)
                elif clave == "hereda_de" and isinstance(contenido, str):
                    if contenido not in encontradas:
                        encontradas.append(contenido)
                else:
                    recorrer(contenido)
        elif isinstance(valor, list):
            for elemento in valor:
                recorrer(elemento)

    recorrer(campos)
    return encontradas


def extraer_criterios(lineas: list[str], fichero: str) -> list[dict]:
    """Campos de cada `structure Criterios`: su defecto, su interpretación, su caso y su fuente."""
    criterios: list[dict] = []
    i = 0
    while i < len(lineas):
        if not re.match(r"^structure\s+Criterios\s+where\s*$", lineas[i]):
            i += 1
            continue
        i += 1
        doc = ""
        while i < len(lineas):
            linea = lineas[i]
            if linea.strip().startswith("/--"):
                bloque: list[str] = []
                while i < len(lineas):
                    bloque.append(lineas[i])
                    if lineas[i].rstrip().endswith("-/"):
                        i += 1
                        break
                    i += 1
                doc = "\n".join(bloque)
                continue
            coincidencia = CAMPO_CRITERIO.match(linea)
            if coincidencia:
                campo, tipo_lean, defecto = (
                    coincidencia.group(1),
                    coincidencia.group(2).strip(),
                    (coincidencia.group(3) or "").strip(),
                )
                docstring = _docstring_en_datos(doc)
                interpretacion = ""
                for parrafo in docstring["texto"].splitlines():
                    if parrafo.strip().startswith("Interpretación:"):
                        interpretacion = parrafo.strip()[len("Interpretación:") :].strip()
                        break
                if not interpretacion:
                    interpretacion = docstring["texto"].strip()
                criterios.append(
                    {
                        "fichero": fichero,
                        "linea": i + 1,
                        "campo": campo,
                        "tipo_lean": tipo_lean,
                        "defecto": defecto,
                        "impuestos": impuestos_de_modulo(fichero),
                        "ccaa": comunidad_de_identificador(fichero),
                        "ccaa_mencionadas": comunidades_de_citas(
                            docstring["citas"],
                            comunidades_en_texto(docstring["caso"] + " " + docstring["texto"]),
                        ),
                        "citas": docstring["citas"],
                        "interpretacion": interpretacion,
                        "caso": docstring["caso"],
                        "fuente": docstring["fuente"],
                        "urls": docstring["urls"],
                    }
                )
                doc = ""
                i += 1
                continue
            if linea.strip().startswith("deriving") or (
                linea.strip() and not linea[:1].isspace()
            ):
                break
            i += 1
    return criterios


def extraer_notas(lineas: list[str], fichero: str) -> list[dict]:
    """Notas jurídicas de los docstrings `/-- … -/` y `/-! … -/` del módulo."""
    notas: list[dict] = []
    declaracion = "(docstring de módulo)"
    i = 0
    while i < len(lineas):
        linea = lineas[i]
        coincidencia = DECLARACION.match(linea)
        if coincidencia:
            declaracion = coincidencia.group(2)
        if linea.startswith(("/--", "/-!")):
            es_modulo = linea.startswith("/-!")
            inicio = i
            cuerpo, i = bloque_comentario(lineas, i)
            notas.extend(
                _notas_de_bloque(cuerpo, fichero, inicio + 1, declaracion, es_modulo)
            )
            continue
        i += 1
    return notas


def _notas_de_bloque(
    cuerpo: list[str], fichero: str, linea_inicial: int, declaracion: str, es_modulo: bool
) -> list[dict]:
    """Recorre un docstring línea a línea y devuelve sus notas jurídicas.

    Una nota empieza con un prefijo (`Interpretación:`, `Duda:`…) y termina en la primera línea
    en blanco; dentro de una sección de lista del docstring de módulo (`Dudas:`) cada viñeta
    `*` abre una nota propia que dura hasta la viñeta siguiente.
    """
    notas: list[dict] = []
    seccion: str | None = None
    actual: dict | None = None

    def cerrar() -> None:
        nonlocal actual
        if actual is None:
            return
        if any(linea.strip() for linea in actual["cuerpo"]):
            notas.append(
                _nota(actual["tipo"], fichero, actual["linea"], declaracion, actual["cuerpo"])
            )
        actual = None

    for desplazamiento, linea in enumerate(cuerpo):
        numero = linea_inicial + desplazamiento
        limpia = linea.strip()
        if not limpia:
            if seccion is None:
                cerrar()
            elif not _continua_la_vineta(cuerpo, desplazamiento):
                cerrar()
            continue
        tipo, resto = _tipo_de_nota(limpia)
        if tipo is not None:
            cerrar()
            actual = {"tipo": tipo, "linea": numero, "cuerpo": [resto]}
            continue
        if es_modulo and limpia in SECCIONES_DOCSTRING:
            cerrar()
            seccion = SECCIONES_LISTA.get(limpia)
            continue
        if seccion is not None and limpia.startswith("*"):
            cerrar()
            actual = {"tipo": seccion, "linea": numero, "cuerpo": [limpia[1:].strip()]}
            continue
        if actual is not None:
            actual["cuerpo"].append(linea)
    cerrar()
    return notas


def _continua_la_vineta(cuerpo: list[str], desplazamiento: int) -> bool:
    """¿La viñeta abierta sigue tras la línea en blanco? Sí si la siguiente es texto o `*`."""
    for siguiente in cuerpo[desplazamiento + 1 :]:
        limpia = siguiente.strip()
        if not limpia:
            continue
        return not limpia.startswith("*") and limpia not in SECCIONES_DOCSTRING
    return False


def _tipo_de_nota(primera: str) -> tuple[str | None, str]:
    for prefijo in PREFIJOS_NOTA:
        if primera.startswith(prefijo):
            return prefijo[:-1], primera[len(prefijo) :].strip()
    return None, ""


def _nota(
    tipo: str, fichero: str, linea: int, declaracion: str, cuerpo: list[str]
) -> dict:
    texto, caso, fuente = partir_caso_fuente("\n".join(cuerpo))
    completo = texto + " " + fuente
    citas = citas_de(completo)
    return {
        "tipo": tipo,
        "fichero": fichero,
        "linea": linea,
        "declaracion": declaracion,
        "impuestos": impuestos_de_modulo(fichero),
        "ccaa": comunidad_de_identificador(fichero + " " + declaracion),
        "ccaa_mencionadas": comunidades_de_citas(
            citas, comunidades_en_texto(caso + " " + texto)
        ),
        "citas": citas,
        "texto": texto,
        "caso": caso,
        "fuente": fuente,
        "urls": urls_de(completo),
    }


def extraer_no_formalizado(lineas: list[str], fichero: str) -> list[dict]:
    """Entradas de la lista «No formalizado» del docstring de módulo, con su motivo."""
    rango = docstrings_modulo(lineas)
    if rango is None:
        return []
    salida: list[dict] = []
    dentro = False
    actual: dict | None = None
    for i in range(rango[0], rango[1] + 1):
        limpia = lineas[i].strip()
        if limpia == "No formalizado:":
            dentro = True
            continue
        if not dentro:
            continue
        coincidencia = NO_FORMALIZADO.match(limpia)
        if coincidencia:
            if actual:
                actual["motivo"] = actual["motivo"].strip()
                salida.append(actual)
            actual = {
                "fichero": fichero,
                "linea": i + 1,
                "citas": citas_de(coincidencia.group(1)),
                "motivo": coincidencia.group(2).strip(),
            }
        elif actual is not None and limpia.startswith("- "):
            actual["motivo"] = actual["motivo"].strip()
            salida.append(actual)
            actual = {
                "fichero": fichero,
                "linea": i + 1,
                "citas": citas_de(limpia),
                "motivo": limpia[2:].strip(),
            }
        elif actual is not None and limpia:
            actual["motivo"] += " " + limpia
        elif actual is None and limpia and not limpia.startswith("("):
            break
    if actual:
        actual["motivo"] = actual["motivo"].strip()
        salida.append(actual)
    return salida


def extraer_constantes(lineas: list[str]) -> dict[str, int]:
    """Constantes de importe de un módulo: `def nombre : Centimos := euros 1150`.

    Permite resolver las remisiones de los mínimos autonómicos al módulo estatal
    (`LeyEspanola.IRPF.Minimos.incrementoMayorDe65`) sin inventar valores.
    """
    constantes: dict[str, int] = {}
    i = 0
    while i < len(lineas):
        coincidencia = re.match(r"^def\s+([A-Za-z0-9_']+)\s*:\s*Centimos\s*:=\s*(.*)$", lineas[i])
        if not coincidencia:
            i += 1
            continue
        nombre, resto = coincidencia.group(1), coincidencia.group(2).strip()
        if not resto and i + 1 < len(lineas):
            i += 1
            resto = lineas[i].strip()
        try:
            valor = normalizar(Analizador(resto).valor())
        except ValorError:
            i += 1
            continue
        centimos = centimos_de(valor)
        if centimos is not None:
            constantes[nombre] = centimos
        i += 1
    return constantes


# --------------------------------------------------------------------------------------
# IR completa
# --------------------------------------------------------------------------------------

def construir_ir(repo: Path) -> dict:
    """IR completa del repositorio Lean: escalas, parametrizaciones, criterios y notas."""
    ir: dict = {
        "meta": {
            "esquema": 1,
            "herramienta": "scripts/extract_lean_ir.py",
            "origen": "PabloPC05/lean-ley-espanola",
            "commit": _commit(repo),
            "modulos_leidos": [],
            "leyenda": {
                "importe_centimos": "importe en céntimos de euro",
                "puntos": "los tipos de tramo van en puntos básicos (600 = 6,00 %)",
                "referencia": "remisión a otra definición del mismo repositorio",
                "aplicacion": "constructor aplicado a argumentos (`.fijo 600` = tipo único de 600 pb)",
                "definido": "opcional de Lean: `some x` -> definido, `none` -> no definido",
                "aviso": (
                    "la IR transcribe el repositorio Lean y no es fuente legal: el Planner "
                    "contrasta cada cita con sources/ antes de congelar la catala-metadata"
                ),
            },
        },
        "escalas": [],
        "parametros": [],
        "criterios": [],
        "notas": [],
        "no_formalizado": [],
        "mapa_articulos": {"formalizado": {}, "no_formalizado": {}},
        "inventario": [],
        "constantes": {},
        "resumen": {},
    }

    for rel in MODULOS_CONSTANTES:
        ruta = repo / rel
        if not ruta.exists():
            continue
        lineas = leer(ruta)
        ir["constantes"].update(extraer_constantes(lineas))
        ir["meta"]["modulos_leidos"].append(rel)
        # De los módulos estatales solo interesan sus notas y sus criterios: son los que citan
        # las cuantías a las que remiten las parametrizaciones autonómicas.
        ir["criterios"].extend(extraer_criterios(lineas, rel))
        ir["notas"].extend(extraer_notas(lineas, rel))

    territorial = repo / TERRITORIAL_DIR
    ficheros = sorted(territorial.glob("*.lean")) if territorial.is_dir() else []
    for ruta in ficheros:
        rel = ruta.relative_to(repo).as_posix()
        lineas = leer(ruta)
        ir["meta"]["modulos_leidos"].append(rel)
        escalas = extraer_escalas(lineas, rel)
        parametros = extraer_parametros(lineas, rel)
        criterios = extraer_criterios(lineas, rel)
        notas = extraer_notas(lineas, rel)
        no_formalizado = extraer_no_formalizado(lineas, rel)
        ir["escalas"].extend(escalas)
        ir["parametros"].extend(parametros)
        ir["criterios"].extend(criterios)
        ir["notas"].extend(notas)
        ir["no_formalizado"].extend(no_formalizado)
        ir["inventario"].append(
            {
                "fichero": rel,
                "lineas": len(lineas),
                "impuestos": impuestos_de_modulo(rel),
                "escalas": len(escalas),
                "parametrizaciones": len(parametros),
                "criterios": len(criterios),
                "notas": len(notas),
                "no_formalizado": len(no_formalizado),
            }
        )

    ir["mapa_articulos"] = _mapa_articulos(ir)
    ir["resumen"] = _resumen(ir)
    return ir


def _mapa_articulos(ir: dict) -> dict:
    """Artículos que el repositorio declara formalizados y los que declara no formalizados."""
    formalizado: dict[str, list[str]] = {}
    for entrada in [*ir["notas"], *ir["criterios"]]:
        for cita in entrada["citas"]:
            formalizado.setdefault(cita, []).append(
                f"{entrada['fichero']}:{entrada['linea']}"
            )
    no_formalizado: dict[str, str] = {}
    for entrada in ir["no_formalizado"]:
        for cita in entrada["citas"]:
            no_formalizado[cita] = entrada["motivo"]
    return {"formalizado": formalizado, "no_formalizado": no_formalizado}


def _resumen(ir: dict) -> dict:
    """Cifras de la extracción: lo que el informe de `docs/reports/` publica."""
    por_impuesto = {impuesto: 0 for impuesto in IMPUESTOS}
    de_prueba = 0
    for parametros in ir["parametros"]:
        if parametros["prueba"]:
            de_prueba += 1
            continue
        impuesto = parametros["impuesto"]
        por_impuesto[impuesto] = por_impuesto.get(impuesto, 0) + 1
    por_tipo: dict[str, int] = {}
    con_caso = 0
    con_fuente = 0
    con_url = 0
    for nota in ir["notas"]:
        por_tipo[nota["tipo"]] = por_tipo.get(nota["tipo"], 0) + 1
        con_caso += 1 if nota["caso"] else 0
        con_fuente += 1 if nota["fuente"] else 0
        con_url += 1 if nota["urls"] else 0
    comunidades_irpf = sorted(
        {
            parametros["comunidad"]
            for parametros in ir["parametros"]
            if parametros["impuesto"] == "irpf" and parametros["comunidad"]
        }
    )
    return {
        "modulos": len(ir["meta"]["modulos_leidos"]),
        "escalas": len(ir["escalas"]),
        "parametrizaciones": len(ir["parametros"]) - de_prueba,
        "parametrizaciones_de_prueba": de_prueba,
        "parametrizaciones_por_impuesto": por_impuesto,
        "ccaa_irpf": len(comunidades_irpf),
        "ccaa_irpf_slugs": comunidades_irpf,
        "criterios": len(ir["criterios"]),
        "criterios_con_caso_y_fuente": sum(
            1 for c in ir["criterios"] if c["caso"] and c["fuente"]
        ),
        "notas": len(ir["notas"]),
        "notas_por_tipo": dict(sorted(por_tipo.items())),
        "notas_con_caso": con_caso,
        "notas_con_fuente": con_fuente,
        "notas_con_url": con_url,
        "no_formalizado": len(ir["no_formalizado"]),
        "articulos_formalizados": len(ir["mapa_articulos"]["formalizado"]),
        "articulos_no_formalizados": len(ir["mapa_articulos"]["no_formalizado"]),
    }


def _commit(repo: Path) -> str | None:
    try:
        return subprocess.run(
            ["git", "-C", str(repo), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
            timeout=30,
        ).stdout.strip()
    except (OSError, subprocess.SubprocessError):  # la IR sirve también sin la huella
        return None


# --------------------------------------------------------------------------------------
# Avisos para el Planner
# --------------------------------------------------------------------------------------

def avisos_planner(ir: dict, ccaa: str | None = None, impuesto: str | None = None) -> dict:
    """Avisos de la IR filtrados por comunidad y por impuesto.

    Es la forma en que un Planner los consume: una lista de trampas jurídicas —criterios y notas
    con `Caso:` y `Fuente:`— más las parametrizaciones y los artículos no formalizados de la
    comunidad, para inyectar en su prompt antes de congelar la `catala-metadata`.
    """
    def casa_ccaa(entrada: dict) -> bool:
        if ccaa is None:
            return True
        return entrada.get("ccaa") == ccaa or ccaa in entrada.get("ccaa_mencionadas", [])

    def casa_impuesto(entrada: dict) -> bool:
        if impuesto is None:
            return True
        declarados = entrada.get("impuestos")
        if declarados is None:
            declarados = [entrada["impuesto"]] if entrada.get("impuesto") else []
        return impuesto in declarados

    avisos: list[dict] = []
    for criterio in ir["criterios"]:
        if not (casa_ccaa(criterio) and casa_impuesto(criterio)):
            continue
        avisos.append(
            {
                "clase": "criterio",
                "tipo": "Criterio interpretativo",
                "campo": criterio["campo"],
                "declaracion": "Criterios",
                "defecto": criterio["defecto"],
                "texto": criterio["interpretacion"],
                "caso": criterio["caso"],
                "fuente": criterio["fuente"],
                "citas": criterio["citas"],
                "urls": criterio["urls"],
                "ccaa": criterio["ccaa"],
                "ccaa_mencionadas": criterio["ccaa_mencionadas"],
                "impuestos": criterio["impuestos"],
                "fichero": criterio["fichero"],
                "linea": criterio["linea"],
            }
        )
    for nota in ir["notas"]:
        if not (casa_ccaa(nota) and casa_impuesto(nota)):
            continue
        avisos.append(
            {
                "clase": "nota",
                "tipo": nota["tipo"],
                "campo": "",
                "declaracion": nota["declaracion"],
                "defecto": "",
                "texto": nota["texto"],
                "caso": nota["caso"],
                "fuente": nota["fuente"],
                "citas": nota["citas"],
                "urls": nota["urls"],
                "ccaa": nota["ccaa"],
                "ccaa_mencionadas": nota["ccaa_mencionadas"],
                "impuestos": nota["impuestos"],
                "fichero": nota["fichero"],
                "linea": nota["linea"],
            }
        )
    avisos.sort(
        key=lambda aviso: (
            aviso["impuestos"][0] if aviso["impuestos"] else "",
            aviso["ccaa"] or "",
            aviso["fichero"],
            aviso["linea"],
            aviso["clase"],
        )
    )

    parametrizaciones = [
        {
            "definicion": parametros["definicion"],
            "tipo": parametros["tipo"],
            "impuesto": parametros["impuesto"],
            "comunidad": parametros["comunidad"],
            "ejercicio": parametros["ejercicio"],
            "fichero": parametros["fichero"],
            "linea": parametros["linea"],
            "norma": parametros["docstring"]["norma"],
            "caso": parametros["docstring"]["caso"],
            "fuente": parametros["docstring"]["fuente"],
            "campos": parametros["campos"],
        }
        for parametros in ir["parametros"]
        if not parametros["prueba"]
        and casa_ccaa(
            {
                "ccaa": parametros["comunidad"],
                "ccaa_mencionadas": comunidades_en_texto(
                    parametros["docstring"]["texto"] + " " + parametros["docstring"]["caso"]
                ),
            }
        )
        and casa_impuesto(parametros)
    ]

    no_formalizado = [
        entrada
        for entrada in ir["no_formalizado"]
        if casa_ccaa({"ccaa": comunidad_de_identificador(entrada["fichero"])})
        and casa_impuesto({"impuestos": impuestos_de_modulo(entrada["fichero"])})
    ]

    return {
        "meta": {
            "esquema": 1,
            "herramienta": "scripts/extract_lean_ir.py --planner-hints",
            "origen": ir["meta"]["origen"],
            "commit": ir["meta"]["commit"],
            "aviso": (
                "Los avisos transcriben el repositorio Lean con su cita. No son fuente legal: el "
                "Planner los usa para saber qué preguntar y contrasta el precepto con sources/ "
                "antes de congelar la catala-metadata (AGENTS.md §1.1 y §5.1)."
            ),
        },
        "filtro": {"ccaa": ccaa, "impuesto": impuesto},
        "avisos": avisos,
        "parametrizaciones": parametrizaciones,
        "no_formalizado": no_formalizado,
    }


# --------------------------------------------------------------------------------------
# Programa principal
# --------------------------------------------------------------------------------------

def escribir_json(datos: dict, destino: Path | None) -> None:
    texto = json.dumps(datos, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    if destino is None:
        sys.stdout.write(texto)
        return
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(texto, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="IR de lean-ley-espanola para los Planners de Quod.",
    )
    parser.add_argument(
        "--lean-repo",
        required=True,
        type=Path,
        help="raíz del clon de lean-ley-espanola",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="fichero JSON de salida (sin él, la IR se escribe en la salida estándar)",
    )
    parser.add_argument(
        "--planner-hints",
        action="store_true",
        help="emite los avisos para el Planner en lugar de la IR completa",
    )
    parser.add_argument("--ccaa", default=None, help="slug de la comunidad (galicia, madrid, …)")
    parser.add_argument(
        "--tax",
        default=None,
        choices=IMPUESTOS,
        help="impuesto a filtrar (irpf, itpajd, isd, ip o foral)",
    )
    args = parser.parse_args(argv)

    if not (args.lean_repo / TERRITORIAL_DIR).is_dir():
        parser.error(f"{args.lean_repo} no parece el repositorio lean-ley-espanola")
    if args.planner_hints and args.ccaa and args.tax:
        parser.error("--ccaa y --tax son excluyentes: filtra por uno de los dos")
    if not args.planner_hints and (args.ccaa or args.tax):
        parser.error("--ccaa y --tax solo valen con --planner-hints")

    ir = construir_ir(args.lean_repo)
    if args.planner_hints:
        escribir_json(avisos_planner(ir, ccaa=args.ccaa, impuesto=args.tax), args.out)
        return 0

    escribir_json(ir, args.out)
    resumen = ir["resumen"]
    print(
        f"escalas {resumen['escalas']} · parametrizaciones {resumen['parametrizaciones']} · "
        f"criterios {resumen['criterios']} · notas {resumen['notas']} · "
        f"no formalizado {resumen['no_formalizado']}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
