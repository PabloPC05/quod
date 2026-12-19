"""Auditoría de duplicación y complejidad de la línea LG19 (ronda 2) — `docs/lg_simplifica.md`.

Se ejecutan sin red, sin Catala y sin dependencias: el medidor de este fichero es stdlib pura
(`ast` + `tokenize`) y corre sobre los siete `scripts/lg_*.py` del propio árbol, así que las cifras
que publica el documento se pueden reproducir con:

    python3 -m unittest tests.normative.test_lg_simplifica_r2 -v
    python3 tests/normative/test_lg_simplifica_r2.py          # imprime el informe medido

Lo que estos tests fijan:

1. **El medidor mide lo que dice medir.** Se autocomprueba sobre ficheros sintéticos: dos copias
   con los nombres cambiados son duplicación (tipo 2) y dos bloques con estructura distinta no lo
   son; la complejidad ciclomática cuenta las ramas que dice la tabla de `docs/lg_simplifica.md`.
2. **La medición es determinista** y recorre los siete módulos: el informe de hoy es el de mañana.
3. **El presupuesto de `scripts/lg_temporal.py` no se degrada.** Es el único módulo que esta ronda
   toca; los topes son cotas superiores, así que una simplificación posterior que los baje sigue
   pasando.
4. **Las simplificaciones aplicadas no cambian el resultado.** Los ayudantes nuevos (`_devengo`,
   `_anotar_laguna`, `_evidencia_de_la_redaccion`, y las fases `_vigente`/`_sin_redaccion` de
   `_fases`) se comparan con la forma que sustituyen, incluido el **orden de las claves**: la CLI
   imprime el JSON sin ordenar claves, así que ese orden es parte de la salida de bytes.
5. **El alcance de la CI admite los ficheros de esta ronda** (`.github/workflows/legalize.yml`):
   el patrón de nombres permitidos tiene que aceptar `*_r2` y seguir rechazando `sources/` y `src/`.
"""

from __future__ import annotations

import ast
import io
import json
import re
import sys
import tempfile
import tokenize
import unittest
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))

import lg_temporal  # noqa: E402  (el módulo que esta ronda simplifica)

SCRIPTS = sorted((REPO / "scripts").glob("lg_*.py"))
TEMPORAL = REPO / "scripts" / "lg_temporal.py"
LEGALIZE = REPO / ".github" / "workflows" / "legalize.yml"

# ---------------------------------------------------------------- parámetros del medidor
#
# Los valores están fijados aquí y repetidos en `docs/lg_simplifica.md`; si se cambian, el
# documento deja de ser reproducible y el test lo delata (el informe se imprime con las cifras
# de la ejecución, no con las del documento).
WINDOW = 8  # líneas significativas por ventana de comparación
MIN_WINDOW_TOKENS = 40  # una ventana con menos tokens reales no se considera duplicación
BRANCH_NODES = (
    ast.If,
    ast.IfExp,
    ast.For,
    ast.AsyncFor,
    ast.While,
    ast.ExceptHandler,
    ast.AsyncWith,
    ast.match_case,
)
COMPREHENSION_NODES = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
NESTING_NODES = (
    ast.If,
    ast.For,
    ast.AsyncFor,
    ast.While,
    ast.Try,
    ast.With,
    ast.AsyncWith,
    ast.match_case,
)

# Presupuesto de `scripts/lg_temporal.py` tras la ronda 2 (cotas superiores).
BUDGET_LINES = 1800
BUDGET_MAX_CC = 80
BUDGET_MAX_FUNCTION_LINES = 390
BUDGET_LAGUNA_SCHEMA = 2


# ---------------------------------------------------------------- medidor: líneas de código


def _docstring_lines(tree: ast.AST) -> set[int]:
    """Líneas ocupadas por docstrings: son prosa, no código duplicable."""
    lines: set[int] = set()
    for node in ast.walk(tree):
        if not isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        body = getattr(node, "body", [])
        if not body:
            continue
        first = body[0]
        if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant):
            if isinstance(first.value.value, str):
                start = first.lineno
                end = getattr(first, "end_lineno", start) or start
                lines.update(range(start, end + 1))
    return lines


def _fingerprint(token: tokenize.TokenInfo) -> str:
    """Huella de un token con los nombres y literales enmascarados (duplicación de tipo 2)."""
    if token.type == tokenize.NAME:
        return "$id"
    if token.type == tokenize.NUMBER:
        return "$num"
    if token.type == tokenize.STRING:
        return "$str"
    if tokenize.tok_name.get(token.type, "").startswith("FSTRING"):
        # Python 3.12 tokeniza la f-string entera como STRING y 3.13+ la parte en FSTRING_*;
        # el recuento de tokens por línea cambia, así que el medidor no fija cifras exactas
        # de tokens en sus aserciones (solo la composición de la ventana).
        return "$str"
    return token.string


def code_lines(path: Path) -> list[dict]:
    """Líneas significativas del fichero con su huella exacta y su huella normalizada."""
    source = Path(path).read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(path))
    skip = _docstring_lines(tree)

    exact: dict[int, list[str]] = defaultdict(list)
    norm: dict[int, list[str]] = defaultdict(list)
    depth_by_line: dict[int, int] = {}
    depth = 0
    for token in tokenize.generate_tokens(io.StringIO(source).readline):
        if token.type == tokenize.INDENT:
            depth += 1
            continue
        if token.type == tokenize.DEDENT:
            depth -= 1
            continue
        if token.type in (
            tokenize.COMMENT,
            tokenize.NL,
            tokenize.NEWLINE,
            tokenize.ENCODING,
            tokenize.ENDMARKER,
        ):
            continue
        row = token.start[0]
        if row in skip:
            continue
        exact[row].append(token.string)
        norm[row].append(_fingerprint(token))
        depth_by_line.setdefault(row, depth)

    return [
        {
            "line": row,
            "exact": " ".join(exact[row]),
            # la profundidad entra en la huella: el mismo código a otro nivel no es la misma línea
            "norm": f"{depth_by_line.get(row, 0)}|" + " ".join(norm[row]),
            "tokens": len(exact[row]),
        }
        for row in sorted(exact)
    ]


def duplicated_windows(paths: list[Path], window: int = WINDOW, min_tokens: int = MIN_WINDOW_TOKENS):
    """Ventanas de `window` líneas que aparecen en dos sitios distintos.

    Devuelve `(ventanas, líneas_duplicadas_por_fichero, líneas_de_código_por_fichero)`. Las
    ventanas se solapan por construcción; para el porcentaje se cuentan líneas distintas.
    """
    records = {str(Path(p)): code_lines(p) for p in paths}
    index: dict[str, list[tuple[str, int]]] = defaultdict(list)
    tokens: dict[str, int] = {}
    for name, lines in records.items():
        for position in range(len(lines) - window + 1):
            chunk = lines[position : position + window]
            key = "\n".join(item["norm"] for item in chunk)
            index[key].append((name, position))
            tokens[key] = sum(item["tokens"] for item in chunk)

    windows: list[dict] = []
    duplicated: dict[str, set[int]] = defaultdict(set)
    for key, sites in index.items():
        if len(sites) < 2 or tokens[key] < min_tokens:
            continue
        windows.append(
            {
                "tokens": tokens[key],
                "sites": [
                    {
                        "file": name,
                        "start": records[name][position]["line"],
                        "end": records[name][position + window - 1]["line"],
                    }
                    for name, position in sites
                ],
            }
        )
        for name, position in sites:
            duplicated[name].update(
                item["line"] for item in records[name][position : position + window]
            )
    return windows, duplicated, records


# ---------------------------------------------------------------- medidor: complejidad


def cyclomatic(node: ast.AST) -> int:
    """Complejidad ciclomática: 1 + ramas (if/for/while/except/BoolOp/comprehension/match)."""
    total = 1
    for child in ast.walk(node):
        if child is node:
            continue
        if isinstance(child, BRANCH_NODES):
            total += 1
        elif isinstance(child, ast.BoolOp):
            total += len(child.values) - 1
        elif isinstance(child, COMPREHENSION_NODES):
            total += len(child.generators) - 1 + sum(len(gen.ifs) for gen in child.generators)
    return total


def max_nesting(node: ast.AST, depth: int = 0) -> int:
    """Profundidad máxima de bloques anidados dentro del nodo."""
    best = depth
    for child in ast.iter_child_nodes(node):
        best = max(best, max_nesting(child, depth + (1 if isinstance(child, NESTING_NODES) else 0)))
    return best


def function_metrics(path: Path) -> list[dict]:
    """Una entrada por función: líneas, sentencias, argumentos, complejidad y anidamiento."""
    tree = ast.parse(Path(path).read_text(encoding="utf-8"), filename=str(path))
    metrics: list[dict] = []
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        start = node.lineno
        end = getattr(node, "end_lineno", start) or start
        metrics.append(
            {
                "file": str(path),
                "name": node.name,
                "line": start,
                "end": end,
                "length": end - start + 1,
                "statements": sum(1 for child in ast.walk(node) if isinstance(child, ast.stmt)),
                "args": len(node.args.args) + len(node.args.kwonlyargs),
                "cc": cyclomatic(node),
                "nesting": max_nesting(node),
            }
        )
    return metrics


def repeated_schemas(path: Path, min_keys: int = 4) -> dict[tuple[str, ...], list[int]]:
    """Esquemas de diccionario (mismas claves) escritos más de una vez en el fichero.

    Es la duplicación que domina en esta línea: el registro de una laguna o de una fase se
    escribe entero en cada punto donde se emite. La ventana de líneas no la ve, porque los
    valores cambian; las claves, no.
    """
    tree = ast.parse(Path(path).read_text(encoding="utf-8"), filename=str(path))
    groups: dict[tuple[str, ...], list[int]] = defaultdict(list)
    for node in ast.walk(tree):
        if not isinstance(node, ast.Dict) or len(node.keys) < min_keys:
            continue
        keys = tuple(
            key.value if isinstance(key, ast.Constant) else f"<{type(key).__name__}>"
            for key in node.keys
        )
        groups[keys].append(node.lineno)
    return {keys: lines for keys, lines in groups.items() if len(lines) > 1}


# ---------------------------------------------------------------- informe


def measure(paths: list[Path]) -> dict:
    """Informe completo y determinista sobre un conjunto de módulos."""
    windows, duplicated, records = duplicated_windows(paths)
    functions: list[dict] = []
    schemas: dict[str, int] = {}
    for path in paths:
        functions.extend(function_metrics(path))
        schemas[str(path)] = sum(len(lines) for lines in repeated_schemas(path).values())
    files = {}
    for name, lines in records.items():
        code = len(lines)
        duplicated_lines = len(duplicated.get(name, ()))
        files[name] = {
            "code_lines": code,
            "duplicated_lines": duplicated_lines,
            "duplicated_pct": round(100.0 * duplicated_lines / code, 1) if code else 0.0,
            "source_lines": len(Path(name).read_text(encoding="utf-8").splitlines()),
            "schema_instances": schemas.get(name, 0),
            "max_cc": max((f["cc"] for f in functions if f["file"] == name), default=0),
            "long_functions": sum(
                1 for f in functions if f["file"] == name and f["length"] > 60
            ),
        }
    return {"files": files, "windows": windows, "functions": functions}


def main() -> int:
    """Imprime el informe de los siete módulos (las cifras que cita el documento)."""
    report = measure(SCRIPTS)
    print(f"módulos: {len(SCRIPTS)} · ventanas duplicadas: {len(report['windows'])}")
    header = f"{'fichero':26s} {'líneas':>7s} {'código':>7s} {'dup%':>6s} {'dupL':>6s} {'esquemas':>9s} {'CCmáx':>6s}"
    print(header)
    for name, data in sorted(report["files"].items()):
        print(
            f"{Path(name).name:26s} {data['source_lines']:7d} {data['code_lines']:7d} "
            f"{data['duplicated_pct']:6.1f} {data['duplicated_lines']:6d} "
            f"{data['schema_instances']:9d} {data['max_cc']:6d}"
        )
    print("\nfunciones más complejas:")
    for item in sorted(report["functions"], key=lambda f: -f["cc"])[:10]:
        print(
            f"  CC={item['cc']:3d} líneas={item['length']:4d} anid={item['nesting']} "
            f"{Path(item['file']).name}:{item['line']} {item['name']}"
        )
    return 0


# ---------------------------------------------------------------- el medidor, a prueba


class MedidorTests(unittest.TestCase):
    """El medidor se comprueba sobre ficheros sintéticos antes de creer sus cifras."""

    def setUp(self) -> None:
        self._dir = tempfile.TemporaryDirectory()
        self.addCleanup(self._dir.cleanup)
        self.root = Path(self._dir.name)

    def _write(self, name: str, body: str) -> Path:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
        return path

    def test_detecta_el_mismo_codigo_con_otros_nombres(self) -> None:
        cuerpo = (
            "def calculo(valor):\n"
            "    total = 0\n"
            "    for item in valor:\n"
            "        if item > 0:\n"
            "            total += item * 2\n"
            "        else:\n"
            "            total -= item\n"
            "    resultado = {'total': total, 'n': len(valor)}\n"
            "    return resultado\n"
        )
        otro = cuerpo.replace("calculo", "cómputo").replace("valor", "entrada").replace(
            "total", "acumulado"
        ).replace("resultado", "salida").replace("item", "elemento")
        a = self._write("a.py", cuerpo)
        b = self._write("b.py", otro)

        windows, duplicated, _ = duplicated_windows([a, b])

        self.assertTrue(windows, "dos copias con los nombres cambiados son duplicación de tipo 2")
        self.assertTrue(duplicated.get(str(a)), "el fichero original queda marcado")
        self.assertTrue(duplicated.get(str(b)), "la copia queda marcada")

    def test_no_confunde_codigo_con_estructura_distinta(self) -> None:
        a = self._write(
            "a.py",
            "def uno(valor):\n"
            "    total = 0\n"
            "    for item in valor:\n"
            "        total += item\n"
            "    return total\n",
        )
        b = self._write(
            "b.py",
            "def dos(otro):\n"
            "    if otro:\n"
            "        while otro:\n"
            "            otro = otro[1:]\n"
            "    return otro\n",
        )

        windows, duplicated, _ = duplicated_windows([a, b])

        self.assertFalse(windows, "un for y un while anidado no son la misma línea")
        self.assertFalse(duplicated.get(str(a)))

    def test_cuenta_la_complejidad_de_una_funcion_sin_ramas(self) -> None:
        arbol = ast.parse("def f(a):\n    return a\n")
        self.assertEqual(cyclomatic(arbol.body[0]), 1)

    def test_cuenta_ramas_y_booleanos(self) -> None:
        fuente = (
            "def f(a, b):\n"
            "    if a and b:\n"
            "        return 1\n"
            "    for item in a:\n"
            "        if item:\n"
            "            continue\n"
            "    return [x for x in b if x]\n"
        )
        # 1 + if + (and aporta una rama más) + for + if + comprehension con un if
        self.assertEqual(cyclomatic(ast.parse(fuente).body[0]), 6)

    def test_cuenta_esquemas_de_diccionario_repetidos(self) -> None:
        fuente = (
            "def f():\n"
            "    uno = {'a': 1, 'b': 2, 'c': 3, 'd': 4}\n"
            "    dos = {'a': 9, 'b': 8, 'c': 7, 'd': 6}\n"
            "    tres = {'a': 0, 'z': 1}\n"
            "    return uno, dos, tres\n"
        )
        path = self._write("c.py", fuente)

        grupos = repeated_schemas(path)

        self.assertEqual(len(grupos), 1, "solo el esquema de cuatro claves se repite")
        self.assertEqual(len(next(iter(grupos.values()))), 2)
        self.assertNotIn("z", next(iter(grupos)))

    def test_la_medicion_es_determinista(self) -> None:
        primera = measure(SCRIPTS)
        segunda = measure(SCRIPTS)

        self.assertEqual(json.dumps(primera, sort_keys=True), json.dumps(segunda, sort_keys=True))

    def test_los_siete_modulos_se_parsean(self) -> None:
        """Los seis módulos y el integrador están, y **todos** los `lg_*.py` se parsean.

        Antes se contaba `len(SCRIPTS) == 7`. El glob es del repo y la ronda 2 añade módulos
        propios (`lg_ci_r2.py`), así que el número caduca y el recuento no dice lo que importa:
        qué módulos son imprescindibles. Nombrarlos es más fuerte que contarlos y no se rompe
        cuando la línea crece.
        """
        imprescindibles = {
            "lg_monitor.py",
            "lg_temporal.py",
            "lg_grafo.py",
            "lg_auditoria.py",
            "lg_backlog.py",
            "lg_cola.py",
            "lg_integracion.py",
        }
        nombres = {path.name for path in SCRIPTS}
        self.assertTrue(
            imprescindibles <= nombres,
            f"faltan módulos de la línea: {sorted(imprescindibles - nombres)}",
        )
        for path in SCRIPTS:
            with self.subTest(modulo=path.name):
                ast.parse(path.read_text(encoding="utf-8"))
                self.assertTrue(code_lines(path), f"{path.name} no tiene líneas de código")


# ---------------------------------------------------------------- presupuesto del módulo tocado


class PresupuestoTemporalTests(unittest.TestCase):
    """`scripts/lg_temporal.py` es el único módulo que esta ronda simplifica."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.metricas = function_metrics(TEMPORAL)
        cls.lineas = len(TEMPORAL.read_text(encoding="utf-8").splitlines())

    def _funcion(self, nombre: str) -> dict:
        for item in self.metricas:
            if item["name"] == nombre:
                return item
        raise AssertionError(f"{nombre} no está en lg_temporal.py")

    def test_el_fichero_no_crece(self) -> None:
        self.assertLessEqual(self.lineas, BUDGET_LINES)

    def test_ninguna_funcion_supera_el_tope_de_complejidad(self) -> None:
        peor = max(self.metricas, key=lambda item: item["cc"])
        self.assertLessEqual(
            peor["cc"], BUDGET_MAX_CC, f"{peor['name']} (línea {peor['line']}) sube de complejidad"
        )

    def test_ninguna_funcion_supera_el_tope_de_longitud(self) -> None:
        peor = max(self.metricas, key=lambda item: item["length"])
        self.assertLessEqual(
            peor["length"],
            BUDGET_MAX_FUNCTION_LINES,
            f"{peor['name']} (línea {peor['line']}) sube de longitud",
        )

    def test_resolve_baja_de_los_dos_topes_a_la_vez(self) -> None:
        resolve = self._funcion("resolve")
        self.assertLessEqual(resolve["cc"], BUDGET_MAX_CC)
        self.assertLessEqual(resolve["length"], BUDGET_MAX_FUNCTION_LINES)

    def test_el_esquema_de_laguna_ya_no_se_repite(self) -> None:
        grupos = repeated_schemas(TEMPORAL)
        laguna = ("desde", "hasta", "motivo", "detalle", "afecta_al_devengo", "review_required")
        self.assertIn(laguna, grupos, "queda al menos el ayudante y el caso con revisión propia")
        self.assertLessEqual(len(grupos[laguna]), BUDGET_LAGUNA_SCHEMA)
        self.assertLess(grupos[laguna][0], grupos[laguna][1])


# ---------------------------------------------------------------- equivalencia de lo simplificado


def _redaccion(
    source_id: str,
    vigencia: str,
    *,
    sha: str = "h1",
    entry_into_force: str | None = None,
    use_for: list[str] | None = None,
    frontmatter: dict[str, str] | None = None,
    entry_extra: dict | None = None,
) -> "lg_temporal.Redaccion":
    """`Redaccion` mínima para probar las fases sin depender del corpus real."""
    entry = {
        "id": source_id,
        "source_effective_date": vigencia,
        "use_for": list(use_for or []),
    }
    entry.update(entry_extra or {})
    fm = dict(frontmatter or {})
    if entry_into_force:
        fm.setdefault("entry_into_force", entry_into_force)
    return lg_temporal.Redaccion(
        root=Path("."),
        entry=entry,
        local_path=f"{source_id}.md",
        frontmatter=fm,
        preceptos={"art-24": {"line": 5, "end_line": 9, "sha256": sha, "derogado": False}},
        notas=[],
        digest="d",
        bytes=1,
    )


class EquivalenciaTests(unittest.TestCase):
    """Las formas que se sustituyeron siguen dando exactamente el mismo resultado."""

    def test_devengo_es_la_expresion_que_sustituye(self) -> None:
        def referencia(tax_year, as_of):
            return as_of or (f"{tax_year}-12-31" if tax_year is not None else None)

        for tax_year in (None, 2012, 2026):
            for as_of in (None, "", "2026-06-30"):
                with self.subTest(tax_year=tax_year, as_of=as_of):
                    self.assertEqual(
                        lg_temporal._devengo(tax_year, as_of), referencia(tax_year, as_of)
                    )

    def test_anotar_laguna_escribe_el_mismo_registro_y_en_el_mismo_orden(self) -> None:
        lagunas: list[dict] = []
        motivos: list[str] = []

        lg_temporal._anotar_laguna(lagunas, motivos, "motivo", "detalle")

        self.assertEqual(
            lagunas,
            [
                {
                    "desde": None,
                    "hasta": None,
                    "motivo": "motivo",
                    "detalle": "detalle",
                    "afecta_al_devengo": False,
                    "review_required": True,
                }
            ],
        )
        self.assertEqual(motivos, ["motivo"])
        # La CLI imprime el JSON sin ordenar claves: el orden de inserción es contrato de bytes.
        self.assertEqual(
            list(lagunas[0]),
            ["desde", "hasta", "motivo", "detalle", "afecta_al_devengo", "review_required"],
        )

    def test_anotar_laguna_admite_extremos_afectacion_y_motivo_de_revision(self) -> None:
        lagunas: list[dict] = []
        motivos: list[str] = []

        lg_temporal._anotar_laguna(
            lagunas,
            motivos,
            "precepto_derogado",
            "detalle",
            desde="2020-01-01",
            hasta="2021-01-01",
            afecta_al_devengo=True,
            motivo_revision="precepto_derogado_en_la_redaccion_seleccionada",
        )

        self.assertEqual(lagunas[0]["desde"], "2020-01-01")
        self.assertEqual(lagunas[0]["hasta"], "2021-01-01")
        self.assertTrue(lagunas[0]["afecta_al_devengo"])
        self.assertTrue(lagunas[0]["review_required"])
        self.assertEqual(motivos, ["precepto_derogado_en_la_redaccion_seleccionada"])

    def test_las_fases_sin_redaccion_llevan_su_laguna_y_piden_revision(self) -> None:
        precepto = lg_temporal._normalizar_precepto("art. 24")
        primera = _redaccion("X1", "2020-01-01", sha="h1", entry_into_force="2020-01-01")
        segunda = _redaccion("X2", "2021-01-01", sha="h2")

        calculo = lg_temporal._fases([primera, segunda], precepto)

        self.assertEqual(len(calculo["fases"]), 2)
        fase = calculo["fases"][0]
        self.assertEqual(
            list(fase),
            ["desde", "hasta", "source_id", "rol", "motivo", "detalle", "review_required"],
        )
        self.assertEqual(fase["rol"], "sin_redaccion")
        self.assertIsNone(fase["source_id"])
        self.assertTrue(fase["review_required"])
        self.assertEqual(fase["motivo"], "cambio_de_redaccion_sin_fecha_declarada")
        self.assertEqual(
            fase["detalle"],
            "el texto de art. 24 difiere entre X1 (2020-01-01) y X2 (2021-01-01) "
            "y ninguna nota fechada sitúa el cambio",
        )
        self.assertEqual(len(calculo["lagunas"]), 1)
        laguna = calculo["lagunas"][0]
        self.assertEqual(list(laguna), ["desde", "hasta", "motivo", "detalle", "review_required"])
        self.assertEqual(laguna["motivo"], fase["motivo"])
        self.assertEqual((laguna["desde"], laguna["hasta"]), (fase["desde"], fase["hasta"]))

    def test_las_fases_con_texto_identico_son_vigentes_y_no_piden_revision(self) -> None:
        precepto = lg_temporal._normalizar_precepto("art. 24")
        primera = _redaccion("X1", "2020-01-01", sha="h1", entry_into_force="2020-01-01")
        segunda = _redaccion("X2", "2021-01-01", sha="h1")

        calculo = lg_temporal._fases([primera, segunda], precepto)

        self.assertEqual(calculo["lagunas"], [])
        self.assertEqual([fase["motivo"] for fase in calculo["fases"]], [
            "texto_identico_en_la_siguiente_redaccion",
            "ultima_redaccion_fijada",
        ])
        for fase in calculo["fases"]:
            self.assertEqual(fase["rol"], "vigente")
            self.assertFalse(fase["review_required"])
        self.assertEqual(calculo["fases"][0]["source_id"], "X1")
        self.assertEqual(calculo["fases"][0]["detalle"],
                         "el cuerpo del precepto tiene la misma huella en X1 y en X2")
        self.assertIsNone(calculo["fases"][1]["hasta"])

    def test_la_evidencia_de_la_redaccion_conserva_texto_y_orden(self) -> None:
        precepto = lg_temporal._normalizar_precepto("art. 24")
        elegida = _redaccion(
            "X1",
            "2020-01-01",
            use_for=["art. 24"],
            frontmatter={
                "publication_date": "2019-12-31",
                "official_journal": "BOE",
                "entry_into_force": "2020-01-01",
            },
            entry_extra={"commit": "a" * 40, "reason": "motivo declarado"},
        )
        registro = {"line": 5, "title": "Rendimiento", "sha256": "x", "derogado": False}
        efectos = [{"linea": 7, "fecha": "2026-01-01"}, {"linea": 8, "fecha": None}]

        evidencia = lg_temporal._evidencia_de_la_redaccion(
            elegida, precepto, registro, efectos
        )

        self.assertEqual(
            evidencia,
            [
                "sources/MANIFEST.json › X1 › source_effective_date = 2020-01-01",
                "X1.md › frontmatter.publication_date = 2019-12-31",
                "X1.md › frontmatter.entry_into_force = 2020-01-01",
                "sources/MANIFEST.json › X1 › use_for[0] = «art. 24»",
                "X1.md:5 › encabezado «art. 24 Rendimiento»",
                f"sources/MANIFEST.json › X1 › commit = {'a' * 40}",
                "sources/MANIFEST.json › X1 › reason: «motivo declarado»",
                "X1.md:7 › nota con efectos 2026-01-01",
            ],
        )

    def test_la_evidencia_de_la_redaccion_avisa_si_el_precepto_no_esta_en_use_for(self) -> None:
        precepto = lg_temporal._normalizar_precepto("art. 24")
        elegida = _redaccion("X1", "2020-01-01", use_for=["art. 68.1"])

        evidencia = lg_temporal._evidencia_de_la_redaccion(elegida, precepto, {}, [])

        self.assertIn(
            "sources/MANIFEST.json › X1 › use_for: el precepto no figura", evidencia
        )

    def test_la_disposicion_unica_no_se_convierte_en_numero(self) -> None:
        info = lg_temporal._heading_precepto("Disposición adicional", " única. Deducciones")

        self.assertIsNotNone(info)
        self.assertEqual(info["kind"], "da")
        self.assertIsNone(info["number"], "«única» no es un número de disposición")
        self.assertEqual(info["key"], "da-unico")
        self.assertEqual(info["label"], "DA único")


# ---------------------------------------------------------------- alcance de la CI


class AlcanceCiTests(unittest.TestCase):
    """El alcance de la CI tiene que admitir los ficheros de ronda y rechazar lo ajeno.

    En la ronda 1 el patrón de nombres vivía en un `grep` de `legalize.yml`. La ronda 2 lo mueve a
    `scripts/lg_ci_r2.py` (`scope`), que es quien decide ahora, así que la comprobación se hace
    contra el decisor y no contra el texto del workflow: leer el YAML dejaría estos dos casos en
    `skip` —un verde que no comprueba nada— en cuanto el workflow cambie de forma.
    """

    def _alcance(self, *rutas: str) -> dict:
        import lg_ci_r2

        return lg_ci_r2.receipt(rutas)

    def test_admite_los_ficheros_de_la_ronda(self) -> None:
        informe = self._alcance(
            "scripts/lg_temporal.py",
            "tests/normative/test_lg_simplifica_r2.py",
            "docs/lg_simplifica_r2.md",
            "docs/lg_simplifica.md",
        )
        self.assertTrue(informe["ok"], informe["inesperados"])
        self.assertEqual(informe["aceptados"], 4)

    def test_sigue_rechazando_lo_que_no_es_de_la_linea(self) -> None:
        informe = self._alcance("sources/MANIFEST.json", "src/core/fiscal_types.catala_en.md")
        self.assertFalse(informe["ok"])
        motivos = {row["ruta"]: row["motivo"] for row in informe["inesperados"]}
        self.assertIn("sources/", motivos["sources/MANIFEST.json"])
        self.assertIn("src/", motivos["src/core/fiscal_types.catala_en.md"])


if __name__ == "__main__":
    if len(sys.argv) == 1:
        sys.exit(main())
    unittest.main()
