"""Tests de `scripts/lg_inv_scopes.py` (cruce de símbolos, código y unidades, línea INV19).

Sin red y sin Catala: el corpus es un repo mínimo de mentira (`sources/`, `src/`, `docs/`, `clerk.toml`)
con la forma de los ficheros reales —`MANIFEST` con instantánea `use_for`, encabezados
`###### Artículo N.`, marcadores de apartado `1\\.`, índice de símbolos con su tabla alfabética y
matriz de cobertura con y sin columna de artículo— para poder mover el corpus sin tocar `sources/`
ni `src/` del repositorio.

Lo que estos tests fijan:

1. **La lectura es la del repo real**, no la que convendría: el índice de símbolos se lee de su
   tabla alfabética, la cobertura admite tablas con artículo y tablas de esqueleto (sin artículo) y
   los rangos de artículo (`Arts. 22–24`) se abren con el analizador de citas de `normative_impact`.
2. **Los tres ejes van separados**: un vínculo puede tener cita sin cuerpo, cuerpo sin validación o
   las tres cosas, y cada nivel se informa con su nombre; ningún total los suma.
3. **Los huérfanos son comprobables**: scope declarado sin cuerpo, scope fuera del índice, scope
   fantasma en el índice, módulo sin registrar en `clerk.toml`, scope sin norma y unidad fijada que
   ningún scope cita.
4. **Las ambigüedades no se desempatan a dedo**: cita sin resolver en un módulo (con el scope que la
   contiene), misma clave de precepto atribuida a dos normas y cobertura que declara dos estados
   distintos para la misma unidad.
5. **El contrato de eventos se respeta**: los ocho campos, `kind` `inv_scopes`, `null` donde falta el
   dato, `article` sin la norma, `unit_path` con apartados y letras, `source_id` con la instantánea
   que resolvió y `payload.norma` con la norma canónica del `snapshot_of`.
6. **La CLI** respeta `--root`, `--fuente`, `--max-events` y `--strict`.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_inv_scopes  # noqa: E402

COMMIT_A = "a" * 40
COMMIT_B = "b" * 40
COMMIT_SNAPSHOT = "c" * 40

#: La norma del IRPF. Art. 24 con apartados 1 y 2 (y la letra `a` del 1), art. 25 y un art. 26 que
#: nadie modela: es la unidad huérfana del fixture.
LEY_IRPF = r"""---
title: "Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas"
identifier: "BOE-A-2006-20764"
publication_date: "2006-11-29"
last_updated: "2026-11-26"
entry_into_force: "2007-01-01"
status: "in_force"
official_journal: "Boletín Oficial del Estado"
---

# Ley 35/2006, del IRPF

###### Artículo 24. Base liquidable.

1\. La base liquidable se obtiene aplicando las reducciones del artículo 25 de esta Ley.

a) Reducción por parentesco.

2\. En los casos de donación, la base liquidable coincide con la imponible.

###### Artículo 25. Reducciones.

1\. Las reducciones se determinan conforme al artículo 24 de esta Ley.

###### Artículo 26. Precepto que ningún scope modela.

El artículo 26 no se ha modelado todavía.
"""

#: La segunda norma, con un art. 24 propio: sirve para la atribución ambigua.
LEY_RIRPF = r"""---
title: "Real Decreto 439/2007, de 30 de marzo, por el que se aprueba el Reglamento del IRPF"
identifier: "BOE-A-2007-6820"
publication_date: "2007-03-31"
last_updated: "2026-03-27"
status: "in_force"
---

# Real Decreto 439/2007

###### Artículo 24. Reducciones del reglamento.

1\. El reglamento también tiene un artículo 24 con su apartado uno.

2\. El apartado dos no se usa.

###### Artículo 25. Precepto del reglamento que ningún scope modela.

El artículo 25 del reglamento no se ha modelado.
"""

#: La instantánea `use_for` del art. 24: mismos preceptos, redacción vigente en 2026.
LEY_IRPF_PRE2027 = r"""---
title: "Ley 35/2006, snapshot pre2027 del artículo 24"
identifier: "BOE-A-2006-20764"
publication_date: "2006-11-29"
last_updated: "2026-11-26"
status: "in_force"
---

# Ley 35/2006 (instantánea pre2027)

###### Artículo 24. Base liquidable.

1\. La base liquidable se obtiene aplicando las reducciones del artículo 25 de esta Ley.

a) Reducción por parentesco.

2\. En los casos de donación, la base liquidable coincide con la imponible.
"""

#: Módulo completo: dos scopes con cuerpo y cita, uno declarado sin cita y una unidad del módulo
#: (`Art. 26`) que ningún scope reclama. La cita del scope `Base` es la de la instantánea `use_for`.
MODULO_BASE = r"""> Module Base

# Ley 35/2006 — artículos 24 y 25

Texto copiado de `sources/lirpf_35_2006.md`; el art. 24 en la redacción vigente en 2026.

```catala-metadata
declaration scope Base:
  # Art. 24.1.a.
  output base content money

declaration scope Reducciones:
  # Art. 25.1.
  output reduccion content money

declaration scope SinCita:
  output otro content money
```

```catala
scope Base:
  definition base equals 0

scope Reducciones:
  definition reduccion equals 0
```
"""

#: Módulo esqueleto: declara un scope sin cuerpo y no está registrado en `clerk.toml`.
MODULO_ESQUELETO = r"""> Module Esqueleto

# Pendiente de modelar

Texto copiado de `sources/lirpf_35_2006.md`.

```catala-metadata
declaration scope Sombra:
  # Art. 25.1.
  output valor content money
```
"""

#: Módulo con dos citas de la misma clave: una resuelta por alias a la LIRPF y otra por ruta
#: explícita al reglamento. El scope reclama dos normas para el mismo precepto.
MODULO_DUAL = r"""> Module Dual

# Dos lecturas del mismo precepto

```catala-metadata
declaration scope Base:
  # Art. 24.1 de la Ley 35/2006.
  output base content money

  # Redacción del reglamento: `sources/ley_rirpf.md`, art. 24 leído al pie de la letra.
  output anterior content money
```

```catala
scope Base:
  definition base equals 0
  definition anterior equals 0
```
"""

#: Módulo que menciona las dos normas junto a la misma cita: `fuente_ambigua`, sin desempate.
MODULO_DUDOSO = r"""> Module Dudoso

# Sin norma decidida

Texto copiado de `sources/lirpf_35_2006.md` y de `sources/ley_rirpf.md`, sin decir cuál manda.

```catala-metadata
declaration scope Base:
  # Art. 24.
  output base content money
```
"""

TEST_BASE = r"""> Using Base

# Tests — `Base` (art. 24 Ley 35/2006)

Cabecera copiada de `sources/lirpf_35_2006.md` y de `sources/ley_rirpf.md`: el art. 24 sin decidir.

```catala
#[test]
declaration scope Test_Base:
  output money scope Base.Base
```
"""

#: Módulo agregador: `Total` no cita nada y compone los sub-scopes que sí tienen norma. `Ciclo` y
#: `Otro` se componen entre sí, sin ninguna unidad: la herencia tiene que cortar el ciclo.
MODULO_AGREGADO = r"""> Module Agregado

# Agregado del mínimo

Texto copiado de `sources/lirpf_35_2006.md`.

```catala-metadata
declaration scope Total:
  input base scope Base.Base
  input reduccion scope Base.Reducciones
  output total content money

declaration scope Ciclo:
  input otro scope Agregado.Otro
  output valor content money

declaration scope Otro:
  input vuelta scope Agregado.Ciclo
  output valor content money
```

```catala
scope Total:
  definition total equals 0

scope Ciclo:
  definition valor equals 0

scope Otro:
  definition valor equals 0
```
"""

#: Un test cuya cita no se puede atribuir a ninguna norma fijada: el cruce no debe contar esa
#: ambigüedad como si fuera de un scope.
TEST_SUELTO = r"""> Using ModuloInexistente

# Tests — precepto sin norma

El art. 99 no se puede atribuir a ninguna norma fijada.

```catala
#[test]
declaration scope Test_Suelto:
  output money content 0
```
"""

#: El índice publica los scopes reales **y uno fantasma** (`Sombra` no está, `Fantasma` no existe).
INDICE = """# Índice de símbolos Catala — Quod

| Magnitud | Total |
| :--- | ---: |
| Módulos | 3 |
| Scopes | 6 |

## 3. Índice alfabético

| Símbolo | Clase | Módulo | Archivo |
| :--- | :--- | :--- | :--- |
| `Base` | scope | `Base` | `src/lirpf/2026/base.catala_en.md` |
| `Base` | scope | `Dual` | `src/lirpf/2026/dual.catala_en.md` |
| `Dudoso` | structure | `Dudoso` | `src/lirpf/2026/dudoso.catala_en.md` |
| `Fantasma` | scope | `Base` | `src/lirpf/2026/base.catala_en.md` |
| `Reducciones` | scope | `Base` | `src/lirpf/2026/base.catala_en.md` |
| `SinCita` | scope | `Base` | `src/lirpf/2026/base.catala_en.md` |
"""

#: La tabla de la Oleada 1 nombra el artículo (validación por unidad) y declara el art. 24 dos veces
#: con estados distintos; la tabla de esqueletos no lo nombra (solo hay estado de módulo).
COBERTURA = """# Matriz de cobertura normativa

| Norma | Artículo | Descripción | Módulo Catala | Estado | Notas |
| :--- | :--- | :--- | :--- | :--- | :--- |
| LIRPF | Arts. 24 y 25 | Base y reducciones | `src/lirpf/2026/base.catala_en.md` | `contrastado` | W1-04 |
| LIRPF | Art. 24 | Base (segunda lectura) | `src/lirpf/2026/base.catala_en.md` | `auditado` | revisión |
| LIRPF | Arts. 22–24 | Rango de artículos | `src/lirpf/2026/dual.catala_en.md` | `auditado` | rango |

## Oleada 2 — esqueletos

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-XX-01 | `Esqueleto` | `src/lirpf/2026/esqueleto.catala_en.md` | `pendiente` |
| W2-XX-02 | `Dudoso` | `src/lirpf/2026/dudoso.catala_en.md` | `sin_estado_raro` |
"""

CLERK = """[project]
name = "quod"
include_dirs = ["src"]

[[target]]
name = "lirpf_2026"
modules = ["Agregado", "Base", "Dual", "Dudoso"]
tests = ["src/lirpf/tests/"]
backends = ["ocaml"]
"""


def _digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Fixture:
    """Repo mínimo: dos normas, una instantánea, cuatro módulos, un test, índice y cobertura."""

    def __init__(self, root: Path) -> None:
        self.root = root
        (root / "sources").mkdir(parents=True)
        (root / "src" / "lirpf" / "2026").mkdir(parents=True)
        (root / "src" / "lirpf" / "tests").mkdir(parents=True)
        (root / "docs").mkdir(parents=True)
        (root / "sources" / "lirpf_35_2006.md").write_text(LEY_IRPF, encoding="utf-8")
        (root / "sources" / "ley_rirpf.md").write_text(LEY_RIRPF, encoding="utf-8")
        (root / "sources" / "lirpf_35_2006_pre2027.md").write_text(LEY_IRPF_PRE2027, encoding="utf-8")
        modulos = {
            "base": MODULO_BASE,
            "esqueleto": MODULO_ESQUELETO,
            "dual": MODULO_DUAL,
            "dudoso": MODULO_DUDOSO,
            "agregado": MODULO_AGREGADO,
        }
        for nombre, texto in modulos.items():
            (root / "src" / "lirpf" / "2026" / f"{nombre}.catala_en.md").write_text(texto, encoding="utf-8")
        (root / "src" / "lirpf" / "tests" / "test_base.catala_en.md").write_text(TEST_BASE, encoding="utf-8")
        (root / "src" / "lirpf" / "tests" / "test_suelto.catala_en.md").write_text(TEST_SUELTO, encoding="utf-8")
        (root / "docs" / "SYMBOLS_INDEX.md").write_text(INDICE, encoding="utf-8")
        (root / "docs" / "COVERAGE.md").write_text(COBERTURA, encoding="utf-8")
        (root / "clerk.toml").write_text(CLERK, encoding="utf-8")
        self.write_manifest()

    def _entry(self, *, id_: str, path: str, **extra: object) -> dict:
        fichero = self.root / path
        entry = {
            "id": id_,
            "boe_id": "BOE-A-2006-20764" if id_.lower().startswith("lirpf") else "BOE-A-2007-6820",
            "title": id_,
            "tax_year": 2026,
            "local_path": path,
            "commit": COMMIT_A if id_.lower().startswith("lirpf") else COMMIT_B,
            "sha256": _digest(fichero),
            "bytes": fichero.stat().st_size,
            "source_effective_date": "2026-11-26",
        }
        entry.update(extra)
        return entry

    def manifest(self) -> dict:
        return {
            "source_repo": "https://example.invalid/legalize-es",
            "pinned_commit": None,
            "norms": [
                self._entry(id_="LIRPF_35_2006", path="sources/lirpf_35_2006.md"),
                self._entry(id_="RIRPF_439_2007", path="sources/ley_rirpf.md"),
                self._entry(
                    id_="LIRPF_35_2006_PRE2027_A",
                    path="sources/lirpf_35_2006_pre2027.md",
                    snapshot_of="LIRPF_35_2006",
                    commit=COMMIT_SNAPSHOT,
                    use_for=["LIRPF art. 24"],
                ),
            ],
        }

    def write_manifest(self) -> None:
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(self.manifest(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )


class FixtureTestCase(unittest.TestCase):
    """Construye el fixture una vez por clase: el corpus se analiza una sola vez."""

    @classmethod
    def setUpClass(cls) -> None:
        cls._tmp = tempfile.TemporaryDirectory()
        cls.root = Path(cls._tmp.name)
        cls.fixture = Fixture(cls.root)
        cls.analisis = lg_inv_scopes.analizar(cls.root)

    @classmethod
    def tearDownClass(cls) -> None:
        cls._tmp.cleanup()

    # -- ayudas

    def vinculo(self, scope: str, unidad: str) -> lg_inv_scopes.Vinculo:
        for vinculo in self.analisis.vinculos:
            if vinculo.scope.cualificado == scope and vinculo.unidad.clave_completa == unidad:
                return vinculo
        self.fail(f"no hay vínculo {scope} ↔ {unidad}; hay {len(self.analisis.vinculos)} vínculos")

    def huerfanos(self, clase: str) -> list[dict]:
        return [entrada for entrada in self.analisis.huerfanos if entrada["clase"] == clase]

    def ambiguos(self, clase: str) -> list[dict]:
        return [entrada for entrada in self.analisis.ambiguos if entrada["clase"] == clase]

    def eventos(self) -> list[dict]:
        return lg_inv_scopes.run(self.root, [], corpus=self.analisis.corpus, grafo=self.analisis.grafo)

    def eventos_tipo(self, tipo: str) -> list[dict]:
        return [evento for evento in self.eventos() if evento["payload"]["tipo"] == tipo]


# ------------------------------------------------------------------- lectura


class IndiceTests(FixtureTestCase):
    def test_lee_las_filas_de_la_tabla_alfabetica(self) -> None:
        indice = self.analisis.indice
        self.assertTrue(indice.presente)
        self.assertEqual(indice.total_declarado, 6)
        self.assertEqual(len(indice.scopes), 5)
        self.assertEqual(indice.scopes[("Base", "Base")], "src/lirpf/2026/base.catala_en.md")

    def test_las_estructuras_no_cuentan_como_scope(self) -> None:
        self.assertNotIn(("Dudoso", "Dudoso"), self.analisis.indice.scopes)

    def test_un_total_que_no_casa_con_sus_filas_se_avisa(self) -> None:
        avisos = self.analisis.indice.avisos
        self.assertTrue(any("declara 6 scopes" in aviso for aviso in avisos), avisos)

    def test_sin_indice_el_cruce_sigue_y_lo_dice(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "docs").mkdir(parents=True)
            indice = lg_inv_scopes.leer_indice(raiz)
            self.assertFalse(indice.presente)
            self.assertTrue(indice.avisos)


class CoberturaTests(FixtureTestCase):
    def test_la_fila_con_articulo_da_estado_por_unidad(self) -> None:
        cobertura = self.analisis.cobertura
        self.assertEqual(
            cobertura.por_unidad[("src/lirpf/2026/base.catala_en.md", "art-25")], ["contrastado"]
        )

    def test_la_tabla_de_esqueleto_solo_da_estado_de_modulo(self) -> None:
        cobertura = self.analisis.cobertura
        self.assertEqual(cobertura.por_ruta["src/lirpf/2026/esqueleto.catala_en.md"], ["pendiente"])
        self.assertFalse(
            [clave for (ruta, clave) in cobertura.por_unidad if ruta.endswith("esqueleto.catala_en.md")]
        )

    def test_un_estado_desconocido_se_avisa_y_no_se_inventa(self) -> None:
        avisos = self.analisis.cobertura.avisos
        self.assertTrue(any("no declara estado conocido" in aviso for aviso in avisos), avisos)
        self.assertEqual(self.analisis.cobertura.por_ruta["src/lirpf/2026/dudoso.catala_en.md"], [])

    def test_los_rangos_de_articulo_se_abren(self) -> None:
        claves = lg_inv_scopes.claves_de_articulo("Arts. 22–24")
        self.assertEqual(claves, ("art-22", "art-23", "art-24"))

    def test_el_rango_con_la_palabra_a_tambien(self) -> None:
        self.assertEqual(lg_inv_scopes.claves_de_articulo("arts. 51 a 53"), ("art-51", "art-52", "art-53"))

    def test_una_fecha_no_se_convierte_en_rango_de_articulos(self) -> None:
        self.assertEqual(lg_inv_scopes.claves_de_articulo("2026-12-15, sin artículos"), ())

    def test_las_disposiciones_adicionales_se_leen(self) -> None:
        self.assertEqual(lg_inv_scopes.claves_de_articulo("DA 61.ª"), ("da-61",))

    def test_sin_cobertura_el_cruce_sigue(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cobertura = lg_inv_scopes.leer_cobertura(Path(tmp))
            self.assertFalse(cobertura.presente)
            self.assertTrue(cobertura.avisos)


class ClerkTests(FixtureTestCase):
    def test_lee_los_modulos_registrados(self) -> None:
        self.assertEqual(lg_inv_scopes.leer_clerk(self.root), {"Agregado", "Base", "Dual", "Dudoso"})

    def test_sin_clerk_no_hay_modulos(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(lg_inv_scopes.leer_clerk(Path(tmp)), set())


class CodigoTests(FixtureTestCase):
    def _scope(self, cualificado: str) -> lg_inv_scopes.ScopeCodigo:
        for scope in self.analisis.scopes:
            if scope.cualificado == cualificado:
                return scope
        self.fail(f"falta el scope {cualificado}")

    def test_un_scope_con_reglas_esta_implementado(self) -> None:
        scope = self._scope("Base.Base")
        self.assertEqual(scope.cuerpo, lg_inv_scopes.CUERPO_IMPLEMENTADO)
        self.assertEqual([nombre for _, nombre in scope.reglas], ["base"])
        self.assertIsNotNone(scope.linea_declaracion)
        self.assertGreater(scope.linea_cuerpo or 0, scope.linea_declaracion or 0)

    def test_un_scope_declarado_sin_bloque_es_esqueleto(self) -> None:
        self.assertEqual(self._scope("Esqueleto.Sombra").cuerpo, lg_inv_scopes.CUERPO_AUSENTE)
        self.assertEqual(self._scope("Base.SinCita").cuerpo, lg_inv_scopes.CUERPO_AUSENTE)

    def test_un_bloque_sin_reglas_no_es_implementacion(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "src").mkdir(parents=True)
            (raiz / "src" / "m.catala_en.md").write_text(
                "> Module M\n\n```catala-metadata\ndeclaration scope Vacio:\n  output x content money\n```\n\n"
                "```catala\nscope Vacio:\n```\n",
                encoding="utf-8",
            )
            bloques = lg_inv_scopes._bloques_de(root=raiz, relpath="src/m.catala_en.md")
            self.assertEqual(bloques["Vacio"]["reglas"], [])
            self.assertIn("cuerpo", bloques["Vacio"])

    def test_un_cuerpo_sin_declaracion_se_detecta(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "src").mkdir(parents=True)
            (raiz / "src" / "m.catala_en.md").write_text(
                "> Module M\n\n```catala\nscope Suelto:\n  definition x equals 0\n```\n",
                encoding="utf-8",
            )
            bloques = lg_inv_scopes._bloques_de(root=raiz, relpath="src/m.catala_en.md")
            self.assertIsNone(bloques["Suelto"].get("declaracion"))


# ----------------------------------------------------------------- el cruce


class VinculoTests(FixtureTestCase):
    def test_el_vinculo_con_cita_cuerpo_y_validacion_existe(self) -> None:
        vinculo = self.vinculo("Base.Base", "LIRPF_35_2006#art-24.1.a")
        self.assertEqual(vinculo.nivel, "cita_cuerpo_validacion")
        self.assertTrue(vinculo.implementado)
        self.assertTrue(vinculo.validado)
        self.assertTrue(vinculo.tests)
        self.assertFalse(vinculo.review_required)
        self.assertEqual(vinculo.unidad.unit_path, ("1", "a"))

    def test_la_cita_resuelve_a_la_instantanea_y_agrupa_por_la_norma_base(self) -> None:
        vinculo = self.vinculo("Base.Base", "LIRPF_35_2006#art-24.1.a")
        self.assertEqual(vinculo.unidad.source_id, "LIRPF_35_2006_PRE2027_A")
        self.assertEqual(vinculo.unidad.norma, "LIRPF_35_2006")
        self.assertTrue(vinculo.unidad.instantanea)
        self.assertEqual(vinculo.unidad.commit, COMMIT_SNAPSHOT)

    def test_la_letra_del_apartado_viaja_en_el_unit_path(self) -> None:
        vinculo = self.vinculo("Base.Base", "LIRPF_35_2006#art-24.1.a")
        self.assertEqual(lg_inv_scopes.camino_de_apartado("art. 24.1.a", 1, "art-24"), ("1", "a"))

    def test_un_articulo_sin_apartado_deja_el_unit_path_vacio(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "docs").mkdir(parents=True)
            self.assertEqual(
                lg_inv_scopes.unidad_de(
                    {"from": "LEY#art-25"},
                    {"id": "LEY", "boe_id": "BOE-X", "tax_year": 2026, "commit": COMMIT_A},
                    (),
                ).clave_completa,
                "LEY#art-25",
            )

    def test_la_cita_sin_cuerpo_queda_en_el_nivel_cita(self) -> None:
        vinculo = self.vinculo("Esqueleto.Sombra", "LIRPF_35_2006#art-25.1")
        self.assertEqual(vinculo.nivel, "cita")
        self.assertFalse(vinculo.implementado)

    def test_la_validacion_solo_vale_por_la_fila_que_nombra_el_articulo(self) -> None:
        # El art. 24 tiene dos filas: `contrastado` y `auditado`; el 25 solo `contrastado`.
        vinculo = self.vinculo("Base.Reducciones", "LIRPF_35_2006#art-25.1")
        self.assertEqual(vinculo.estado_unidad, ("contrastado",))
        self.assertTrue(vinculo.validado)

    def test_un_articulo_sin_fila_no_hereda_la_del_modulo(self) -> None:
        # `Esqueleto` tiene fila de módulo (`pendiente`) y su tabla no nombra ningún artículo: la
        # unidad no se puede dar por cubierta con el estado del módulo.
        vinculo = self.vinculo("Esqueleto.Sombra", "LIRPF_35_2006#art-25.1")
        self.assertEqual(vinculo.estado_unidad, ())
        self.assertEqual(vinculo.estado_modulo, ("pendiente",))
        self.assertFalse(vinculo.validado)


class HuerfanoTests(FixtureTestCase):
    def test_un_scope_declarado_sin_cuerpo_es_huerfano(self) -> None:
        detalles = [entrada["scope"] for entrada in self.huerfanos("scope_sin_cuerpo")]
        self.assertIn("Base.SinCita", detalles)
        self.assertIn("Esqueleto.Sombra", detalles)

    def test_un_scope_declarado_fuera_del_indice_es_huerfano(self) -> None:
        detalles = [entrada["scope"] for entrada in self.huerfanos("scope_fuera_del_indice")]
        self.assertIn("Esqueleto.Sombra", detalles)
        self.assertIn("Dudoso.Base", detalles)
        self.assertNotIn("Base.Base", detalles)

    def test_un_scope_del_indice_que_el_codigo_no_declara_es_huerfano(self) -> None:
        detalles = [entrada["scope"] for entrada in self.huerfanos("scope_fantasma_en_el_indice")]
        self.assertEqual(detalles, ["Base.Fantasma"])

    def test_un_modulo_sin_registro_es_huerfano(self) -> None:
        detalles = {entrada["scope"] for entrada in self.huerfanos("modulo_sin_registro")}
        self.assertEqual(detalles, {"Esqueleto.Sombra"})

    def test_un_scope_sin_norma_es_huerfano(self) -> None:
        detalles = [entrada["scope"] for entrada in self.huerfanos("scope_sin_unidad")]
        self.assertIn("Base.SinCita", detalles)
        self.assertNotIn("Base.Base", detalles)

    def test_una_unidad_que_ningun_scope_cita_es_huerfana(self) -> None:
        entradas = self.huerfanos("unidad_sin_scope")
        claves = [entrada["unidad"].clave_completa for entrada in entradas]
        self.assertIn("LIRPF_35_2006#art-26", claves)
        self.assertNotIn("LIRPF_35_2006#art-24", claves)
        self.assertNotIn("LIRPF_35_2006#art-25", claves)

    def test_las_unidades_medidas_son_las_de_la_fuente_pedida(self) -> None:
        analisis = lg_inv_scopes.analizar(
            self.root, fuentes=("RIRPF_439_2007",), corpus=self.analisis.corpus, grafo=self.analisis.grafo
        )
        claves = {entrada["unidad"].norma for entrada in analisis.huerfanos if entrada["clase"] == "unidad_sin_scope"}
        self.assertEqual(claves, {"RIRPF_439_2007"})

    def test_una_fuente_inexistente_no_revienta(self) -> None:
        analisis = lg_inv_scopes.analizar(
            self.root, fuentes=("NO_EXISTE",), corpus=self.analisis.corpus, grafo=self.analisis.grafo
        )
        self.assertTrue(analisis.metricas["irpf"]["NO_EXISTE"]["ausente"])


class AmbiguoTests(FixtureTestCase):
    def test_una_cita_sin_norma_queda_ambigua_con_su_scope(self) -> None:
        entradas = self.ambiguos("cita_sin_resolver")
        self.assertTrue(entradas, "el fixture tiene una cita sin norma decidida")
        self.assertIn("Dudoso.Base", {entrada["scope"] for entrada in entradas})
        self.assertTrue(any("fuente_ambigua" in entrada["detalle"] for entrada in entradas))

    def test_la_misma_clave_en_dos_normas_se_informa(self) -> None:
        entradas = self.ambiguos("misma_clave_en_dos_normas")
        self.assertTrue(entradas)
        self.assertEqual(entradas[0]["scope"], "Dual.Base")
        self.assertIn("RIRPF_439_2007", entradas[0]["detalle"])
        self.assertIn("LIRPF_35_2006", entradas[0]["detalle"])

    def test_la_cobertura_que_se_contradice_se_informa(self) -> None:
        entradas = self.ambiguos("cobertura_divergente")
        self.assertTrue(entradas)
        self.assertIn("art-24", entradas[0]["detalle"])
        self.assertIn("contrastado", entradas[0]["detalle"])

    def test_una_cita_sin_resolver_en_un_test_no_es_ambiguedad_de_scope(self) -> None:
        # `lg_grafo` sí la deja sin resolver; el cruce no la atribuye a ningún scope.
        pendientes = [
            entrada
            for entrada in self.analisis.grafo.no_resueltos
            if entrada["origen"] == "src/lirpf/tests/test_suelto.catala_en.md"
        ]
        self.assertTrue(pendientes, "el test del fixture debía dejar una cita sin resolver")
        self.assertIn(pendientes[0]["motivo"], lg_inv_scopes.MOTIVOS_AMBIGUOS)
        self.assertFalse(
            [
                entrada
                for entrada in self.analisis.ambiguos
                if entrada["clase"] == "cita_sin_resolver" and "/tests/" in entrada["archivo"]
            ]
        )


class HerenciaTests(FixtureTestCase):
    def test_un_scope_agregador_hereda_las_unidades_de_sus_sub_scopes(self) -> None:
        heredadas = lg_inv_scopes.heredar_unidades(self.analisis.scopes, self.analisis.vinculos)
        self.assertIn("LIRPF_35_2006#art-24.1.a", heredadas["Agregado.Total"])
        self.assertIn("LIRPF_35_2006#art-25.1", heredadas["Agregado.Total"])

    def test_heredar_no_es_citar(self) -> None:
        self.assertFalse(
            [vinculo for vinculo in self.analisis.vinculos if vinculo.scope.cualificado == "Agregado.Total"]
        )

    def test_un_agregador_con_norma_heredada_no_es_huerfano_de_unidad(self) -> None:
        detalles = [entrada["scope"] for entrada in self.huerfanos("scope_sin_unidad")]
        self.assertNotIn("Agregado.Total", detalles)

    def test_un_ciclo_de_sub_scopes_no_cuelga_ni_inventa_unidades(self) -> None:
        heredadas = lg_inv_scopes.heredar_unidades(self.analisis.scopes, self.analisis.vinculos)
        self.assertNotIn("Agregado.Ciclo", heredadas)
        detalles = [entrada["scope"] for entrada in self.huerfanos("scope_sin_unidad")]
        self.assertIn("Agregado.Ciclo", detalles)
        self.assertIn("Agregado.Otro", detalles)

    def test_la_metrica_de_heredadas_no_se_mezcla_con_las_propias(self) -> None:
        codigo = self.analisis.metricas["codigo"]
        self.assertEqual(codigo["con_unidad_heredada"], 1)  # solo Agregado.Total
        self.assertEqual(
            codigo["con_unidad"] + codigo["con_unidad_heredada"] + codigo["sin_unidad"],
            codigo["scopes_declarados"],
        )


class MetricaTests(FixtureTestCase):
    def test_el_total_de_scopes_es_el_del_codigo(self) -> None:
        metricas = self.analisis.metricas
        self.assertEqual(metricas["codigo"]["scopes_declarados"], len(self.analisis.scopes))
        self.assertEqual(metricas["indice"]["scopes"], 5)

    def test_los_estados_de_cuerpo_se_cuentan_separados(self) -> None:
        por_cuerpo = self.analisis.metricas["codigo"]["por_cuerpo"]
        self.assertEqual(
            por_cuerpo[lg_inv_scopes.CUERPO_IMPLEMENTADO], 6
        )  # Base.Base, Base.Reducciones, Dual.Base, Agregado.Total, Agregado.Ciclo, Agregado.Otro
        self.assertEqual(
            por_cuerpo[lg_inv_scopes.CUERPO_AUSENTE], 3
        )  # Base.SinCita, Esqueleto.Sombra, Dudoso.Base

    def test_los_niveles_no_se_suman_entre_si(self) -> None:
        por_nivel = self.analisis.metricas["vinculos"]["por_nivel"]
        self.assertEqual(sum(por_nivel.values()), self.analisis.metricas["vinculos"]["total"])
        self.assertNotIn("cubierto", por_nivel)

    def test_las_metricas_de_irpf_separan_preceptos_y_vinculos(self) -> None:
        irpf = self.analisis.metricas["irpf"]["LIRPF_35_2006"]
        self.assertEqual(irpf["preceptos"], 3)  # art-24, art-25 y art-26
        self.assertEqual(irpf["preceptos_con_scope"] + irpf["preceptos_sin_scope"], irpf["preceptos"])
        self.assertEqual(irpf["preceptos_sin_scope"], 1)
        self.assertEqual(irpf["boe_id"], "BOE-A-2006-20764")
        self.assertEqual(irpf["commit"], COMMIT_A)
        self.assertEqual(irpf["instantaneas"], ["LIRPF_35_2006_PRE2027_A"])

    def test_las_citas_de_modulo_no_se_atribuyen_a_ningun_scope(self) -> None:
        metricas = self.analisis.metricas["vinculos"]
        self.assertEqual(metricas["citas_de_modulo"], len(self.analisis.citas_de_modulo))


# ---------------------------------------------------------------- contrato


class ContratoTests(FixtureTestCase):
    CAMPOS = {
        "kind",
        "boe_id",
        "article",
        "tax_year",
        "source_commit",
        "evidence",
        "review_required",
        "payload",
    }

    def test_cada_evento_tiene_los_ocho_campos(self) -> None:
        for evento in self.eventos():
            self.assertEqual(set(evento), self.CAMPOS, evento)

    def test_el_kind_es_inv_scopes(self) -> None:
        self.assertEqual({evento["kind"] for evento in self.eventos()}, {"inv_scopes"})

    def test_los_datos_que_faltan_van_a_null(self) -> None:
        for evento in self.eventos():
            for campo in ("boe_id", "article", "tax_year", "source_commit"):
                self.assertIn(
                    type(evento[campo]),
                    (str, int, type(None)),
                    f"{campo} de {evento['payload'].get('tipo')} no admite {type(evento[campo])}",
                )
            self.assertIsInstance(evento["review_required"], bool)
            self.assertIsInstance(evento["evidence"], list)
            self.assertIsInstance(evento["payload"], dict)

    def test_el_article_no_lleva_la_norma_y_el_unit_path_lleva_el_apartado(self) -> None:
        vinculo = [evento for evento in self.eventos_tipo("vinculo") if evento["payload"]["scope"] == "Base.Base"][0]
        self.assertEqual(vinculo["article"], "art-24")
        self.assertEqual(vinculo["payload"]["unit_path"], ["1", "a"])
        self.assertEqual(vinculo["payload"]["source_id"], "LIRPF_35_2006_PRE2027_A")
        self.assertEqual(vinculo["payload"]["norma"], "LIRPF_35_2006")
        self.assertEqual(vinculo["tax_year"], 2026)
        self.assertEqual(vinculo["source_commit"], COMMIT_SNAPSHOT)

    def test_la_evidencia_lleva_fichero_y_linea(self) -> None:
        vinculo = self.eventos_tipo("vinculo")[0]
        self.assertTrue(any(":" in evidencia for evidencia in vinculo["evidence"]), vinculo["evidence"])
        self.assertTrue(any("sources/" in evidencia for evidencia in vinculo["evidence"]), vinculo["evidence"])

    def test_los_tres_ejes_van_en_el_payload(self) -> None:
        vinculo = self.eventos_tipo("vinculo")[0]
        self.assertEqual(set(vinculo["payload"]) & {"cita", "implementacion", "validacion"}, {"cita", "implementacion", "validacion"})

    def test_el_resumen_cuenta_los_eventos_de_entrada(self) -> None:
        entrada = [{"kind": "inv_scopes", "boe_id": None, "article": None, "tax_year": None}]
        eventos = lg_inv_scopes.run(
            self.root, entrada, corpus=self.analisis.corpus, grafo=self.analisis.grafo
        )
        resumen = [evento for evento in eventos if evento["payload"]["tipo"] == "resumen"]
        self.assertEqual(len(resumen), 1)
        self.assertEqual(resumen[0]["payload"]["eventos_de_entrada"], 1)
        self.assertEqual(resumen[0]["payload"]["schema"], lg_inv_scopes.SCHEMA)

    def test_la_entrada_no_se_muta(self) -> None:
        entrada = [{"kind": "inv_scopes", "payload": {"tipo": "cambio"}}]
        copia = json.loads(json.dumps(entrada))
        lg_inv_scopes.run(self.root, entrada, corpus=self.analisis.corpus, grafo=self.analisis.grafo)
        self.assertEqual(entrada, copia)

    def test_la_salida_es_determinista(self) -> None:
        primero = self.eventos()
        segundo = self.eventos()
        self.assertEqual(json.dumps(primero, sort_keys=True), json.dumps(segundo, sort_keys=True))

    def test_hay_eventos_de_medicion_con_su_valor(self) -> None:
        medicion = self.eventos_tipo("medicion")
        self.assertTrue(medicion)
        self.assertTrue(all("metrica" in evento["payload"] for evento in medicion))

    def test_cada_tipo_tiene_su_evento(self) -> None:
        tipos = {evento["payload"]["tipo"] for evento in self.eventos()}
        self.assertEqual(tipos, {"vinculo", "huerfano", "ambiguo", "medicion", "resumen"})


# ------------------------------------------------------------------- CLI


class CliTests(FixtureTestCase):
    def _run(self, *argumentos: str) -> subprocess.CompletedProcess:
        script = Path(__file__).resolve().parents[2] / "scripts" / "lg_inv_scopes.py"
        return subprocess.run(
            [sys.executable, str(script), *argumentos],
            capture_output=True,
            text=True,
            timeout=180,
        )

    def test_medir_en_json_sale_cero(self) -> None:
        proceso = self._run("medir", "--root", str(self.root))
        self.assertEqual(proceso.returncode, 0, proceso.stderr)
        documento = json.loads(proceso.stdout)
        self.assertEqual(documento["schema"], lg_inv_scopes.SCHEMA)
        self.assertIn("metricas", documento)
        self.assertGreater(documento["eventos_por_tipo"]["vinculo"], 0)

    def test_medir_summary_es_markdown(self) -> None:
        proceso = self._run("medir", "--root", str(self.root), "--summary")
        self.assertEqual(proceso.returncode, 0, proceso.stderr)
        self.assertIn("## Scopes", proceso.stdout)
        self.assertIn("## Métricas IRPF", proceso.stdout)

    def test_cruzar_recorta_los_eventos_y_lo_dice(self) -> None:
        proceso = self._run("cruzar", "--root", str(self.root), "--max-events", "3")
        self.assertEqual(proceso.returncode, 0, proceso.stderr)
        documento = json.loads(proceso.stdout)
        self.assertEqual(len(documento["eventos"]), 3)
        self.assertTrue(documento["eventos_truncados"])
        self.assertGreater(documento["eventos_totales"], 3)

    def test_strict_sale_uno_con_huerfanos(self) -> None:
        proceso = self._run("cruzar", "--root", str(self.root), "--strict", "--max-events", "1")
        self.assertEqual(proceso.returncode, 1)

    def test_la_fuente_medida_se_puede_elegir(self) -> None:
        proceso = self._run("medir", "--root", str(self.root), "--fuente", "RIRPF_439_2007")
        self.assertEqual(proceso.returncode, 0, proceso.stderr)
        documento = json.loads(proceso.stdout)
        self.assertIn("RIRPF_439_2007", documento["metricas"]["irpf"])
        self.assertEqual(documento["metricas"]["unidades"]["medidas"], ["RIRPF_439_2007"])


if __name__ == "__main__":
    unittest.main()
