"""Tests de `scripts/lg_inv_remisiones.py` (remisiones entre leyes por unidad, línea INV19).

Sin red y sin Catala: el corpus es un repo mínimo de mentira (`sources/`, `src/`, `docs/ADR/`) con
la forma de los ficheros reales —frontmatter de legalize-es, encabezados `###### Artículo N.`,
marcadores de apartado `1\\.`, alias de norma en el texto— para poder mover el grafo sin tocar
`sources/` ni `src/` del repo.

Lo que estos tests fijan:

1. **El grano es la unidad**: cada evento trae `payload.source_id`, `payload.unit_path` (lista de
   apartado/letra, vacía en el artículo) y `article` como clave del registro (`art-24`), no como
   identificador completo: el nodo con la unidad dentro (`art-24.1`) viaja en el `payload`.
2. **Las remisiones entre leyes se separan**: el cruce exige marcador explícito (`ley_propia` no
   puede cruzar de norma) y se agrega por par ordenado de leyes, con las internas fuera del par.
3. **El cierre de dependencias es transitivo y termina**: profundidad, camino y marcador por salto,
   sin repetir lo que la arista ya dice y sin colgarse en un ciclo.
4. **Los ciclos se detectan entre apartados**, y se marcan los que desaparecen al proyectar al
   artículo (lo que `lg_grafo` no puede ver porque a ese grano es una auto-referencia).
5. **Las referencias ambiguas salen con sus candidatas**, sin resolverlas aquí: el dato que
   decidiría se publica, la decisión no se toma.
6. **Un cambio se identifica y se ven sus efectos en reglas y pruebas**, o se dice por qué no se
   pudo identificar; un evento que se contradice se rechaza.
"""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_inv_remisiones  # noqa: E402

COMMIT_A = "a" * 40
COMMIT_B = "b" * 40

LEY_A = r"""---
title: "Ley 1/2020, de 1 de enero, de prueba"
identifier: "BOE-A-2020-0001"
publication_date: "2020-01-10"
last_updated: "2026-11-26"
entry_into_force: "2020-01-11"
status: "in_force"
official_journal: "Boletín Oficial del Estado"
---

# Ley 1/2020, de 1 de enero, de prueba

###### Artículo 24. Base liquidable.

Las reducciones de este artículo se aplican según el apartado 1 de este artículo.

1\. La base se obtiene aplicando la reducción del artículo 30 de esta Ley.

2\. En las adquisiciones por título de donación, la base coincide con la del artículo 25 de la Ley 2/2021.

6\. En los casos de transmisión de participaciones se aplicará una reducción del 95 por 100, según el artículo 25.

###### Artículo 25. Mínimo del contribuyente.

El mínimo se fija en el artículo anterior de esta Ley.

###### Artículo 30. Escala.

1\. A efectos de lo dispuesto en el artículo 68.4 de esta Ley, la escala se aplicará conforme al apartado 2 de este artículo.

2\. El tipo se determina aplicando la escala del apartado anterior.

###### Artículo 51. Mínimo familiar.

El mínimo familiar se fija en el artículo 30 de esta Ley.

###### Artículo 68. Deducciones.

4\. Deducción por inversión en vivienda habitual, según el artículo 30.1 de esta Ley.
"""

LEY_B = r"""---
title: "Ley 2/2021, de 1 de enero, de prueba"
identifier: "BOE-A-2021-0002"
publication_date: "2021-01-10"
last_updated: "2026-03-27"
status: "in_force"
---

# Ley 2/2021, de 1 de enero, de prueba

###### Artículo 24. Otro precepto distinto.

1\. El tipo de este precepto se fija en el artículo 25 de esta Ley.

2\. Texto del apartado dos de la Ley 2/2021.

###### Artículo 25. Mínimo de la segunda ley.

El mínimo se fija en el artículo anterior de esta Ley.
"""

MODULE_APARTADO = """> Module Apartado

# Copiado de las dos leyes

Texto copiado de `sources/ley_a.md` y de `sources/ley_b.md`, cada uno con su commit.

El art. 24.6 fija el límite de la reducción de la donación.

```catala-metadata
declaration scope Base:
  # Art. 24.6.
  output limit content money
```

```catala
scope Base:
  definition limit equals 0
```
"""

MODULE_CONSUMIDOR = """> Module Consumidor

# Consume el scope del módulo `Apartado`

```catala-metadata
declaration scope Base:
  # Art. 24.6: el límite lo publica `Apartado.Base`.
  input limite content money
```

```catala
scope Base:
  definition limite equals Apartado.Base.limit
```
"""

#: El fichero nombra las dos fuentes y el precepto está en las dos: no hay evidencia que decida.
MODULE_AMBIGUO = """> Module Ambiguo

# Copiado de las dos leyes

Texto copiado de `sources/ley_a.md` y de `sources/ley_b.md`.

El art. 25 fija el mínimo del contribuyente.
"""

#: El precepto no está indexado en la norma que el fichero nombra.
MODULE_AUSENTE = """> Module Ausente

# Copiado de `sources/ley_a.md`

El art. 99 no está transcrito en la norma fijada.
"""

TEST_MODULO = """> Using Apartado

# Tests — `Apartado` (art. 24 Ley 1/2020)

```catala
#[test]
declaration scope Test_Limit:
  output money scope Apartado.Base
```
"""

TEST_CONSUMIDOR = """> Using Consumidor

# Tests — `Consumidor`

```catala
#[test]
declaration scope Test_Consumo:
  output money scope Consumidor.Base
```
"""

ADR_ONE = """# ADR 001 — Límite de la reducción

Decisión sobre el art. 24 Ley 1/2020: el límite se aplica al valor de adquisición.
"""


def _digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Fixture:
    """Repo mínimo: dos leyes con art. 24, una remisión entre leyes y un ciclo de apartados."""

    def __init__(self, root: Path) -> None:
        self.root = root
        (root / "sources").mkdir(parents=True)
        (root / "src" / "lirpf" / "2026").mkdir(parents=True)
        (root / "src" / "lirpf" / "tests").mkdir(parents=True)
        (root / "docs" / "ADR").mkdir(parents=True)
        (root / "sources" / "ley_a.md").write_text(LEY_A, encoding="utf-8")
        (root / "sources" / "ley_b.md").write_text(LEY_B, encoding="utf-8")
        modules = {
            "apartado": MODULE_APARTADO,
            "consumidor": MODULE_CONSUMIDOR,
            "ambiguo": MODULE_AMBIGUO,
            "ausente": MODULE_AUSENTE,
        }
        for name, text in modules.items():
            (root / "src" / "lirpf" / "2026" / f"{name}.catala_en.md").write_text(text, encoding="utf-8")
        (root / "src" / "lirpf" / "tests" / "test_apartado.catala_en.md").write_text(
            TEST_MODULO, encoding="utf-8"
        )
        (root / "src" / "lirpf" / "tests" / "test_consumidor.catala_en.md").write_text(
            TEST_CONSUMIDOR, encoding="utf-8"
        )
        (root / "docs" / "ADR" / "001-limite.md").write_text(ADR_ONE, encoding="utf-8")
        self.write_manifest()

    def manifest(self) -> dict:
        return {
            "source_repo": "https://example.invalid/legalize-es",
            "pinned_commit": None,
            "norms": [
                {
                    "id": "LEY_A",
                    "boe_id": "BOE-A-2020-0001",
                    "title": "Ley 1/2020, de 1 de enero, de prueba",
                    "tax_year": 2026,
                    "local_path": "sources/ley_a.md",
                    "commit": COMMIT_A,
                    "sha256": _digest(self.root / "sources" / "ley_a.md"),
                    "bytes": (self.root / "sources" / "ley_a.md").stat().st_size,
                    "source_updated_at": "2026-11-25T11:55:41Z",
                    "source_effective_date": "2026-11-26",
                },
                {
                    "id": "LEY_B",
                    "boe_id": "BOE-A-2021-0002",
                    "title": "Ley 2/2021, de 1 de enero, de prueba",
                    "tax_year": 2026,
                    "local_path": "sources/ley_b.md",
                    "commit": COMMIT_B,
                    "sha256": _digest(self.root / "sources" / "ley_b.md"),
                    "bytes": (self.root / "sources" / "ley_b.md").stat().st_size,
                    "source_effective_date": "2026-03-27",
                },
            ],
        }

    def write_manifest(self) -> None:
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(self.manifest(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    def eventos(self, entrada: list[dict] | None = None) -> list[dict]:
        return lg_inv_remisiones.run(self.root, entrada or [], cache=False)

    def de_tipo(self, tipo: str, entrada: list[dict] | None = None) -> list[dict]:
        return [item for item in self.eventos(entrada) if item["payload"]["tipo"] == tipo]


class FixtureTestCase(unittest.TestCase):
    """Un repo de mentira por test: ningún test escribe en `sources/` ni en `src/` del proyecto."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.fixture = Fixture(self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def eventos(self, entrada: list[dict] | None = None) -> list[dict]:
        return self.fixture.eventos(entrada)

    def de_tipo(self, tipo: str, entrada: list[dict] | None = None) -> list[dict]:
        return self.fixture.de_tipo(tipo, entrada)


# ------------------------------------------------------------------ contrato


class ContratoTests(FixtureTestCase):
    CAMPOS = (
        "kind",
        "boe_id",
        "article",
        "tax_year",
        "source_commit",
        "evidence",
        "review_required",
        "payload",
    )

    def test_todo_evento_cumple_el_contrato(self) -> None:
        eventos = self.eventos()
        self.assertTrue(eventos)
        for evento in eventos:
            for campo in self.CAMPOS:
                self.assertIn(campo, evento)
            self.assertEqual(evento["kind"], "inv_remisiones")
            self.assertIsInstance(evento["evidence"], list)
            self.assertIsInstance(evento["review_required"], bool)
            self.assertIn("source_id", evento["payload"])
            self.assertIsInstance(evento["payload"]["unit_path"], list)

    def test_el_article_es_la_clave_y_la_unidad_va_en_el_camino(self) -> None:
        """`article` es la clave del registro y la unidad va en `payload.unit_path`.

        La clave no se come la unidad (`art-24.1`) ni la unidad se cuela en la clave: el nodo del
        `payload` es el que dice las dos cosas juntas, y `unit_path_de` tiene que descomponerlo
        igual que el evento lo publica.
        """
        for evento in self.eventos():
            article = evento["article"]
            unit_path = evento["payload"]["unit_path"]
            if article is None:
                self.assertEqual(unit_path, [])
                continue
            self.assertNotIn(".", article, f"la unidad no puede ir dentro de la clave: {article!r}")
            payload = evento["payload"]
            if payload["tipo"] != "remision":
                continue
            self.assertEqual(article, payload["origen"].split("#", 1)[1].split(".")[0])
            self.assertEqual(unit_path, lg_inv_remisiones.unit_path_de(payload["origen"]))

    def test_el_nodo_lleva_la_norma_y_el_grano_de_la_unidad(self) -> None:
        nodo = lg_inv_remisiones.nodo_de("LEY_A", "art-24", ["1", "a"])
        self.assertEqual(nodo, "LEY_A#art-24.1.a")
        self.assertEqual(lg_inv_remisiones.nodo_de("LEY_A", "art-24"), "LEY_A#art-24")
        self.assertEqual(lg_inv_remisiones.unit_path_de(nodo), ["1", "a"])
        self.assertEqual(lg_inv_remisiones.unit_path_de("LEY_A#art-24"), [])

    def test_dos_pasadas_dan_el_mismo_resultado(self) -> None:
        self.assertEqual(self.eventos(), self.eventos())

    def test_sin_eventos_de_entrada_no_hay_efectos_ni_cambios(self) -> None:
        tipos = {evento["payload"]["tipo"] for evento in self.eventos()}
        self.assertNotIn("efecto", tipos)
        self.assertNotIn("cambio", tipos)

    def test_el_anio_y_el_commit_salen_de_la_fuente(self) -> None:
        remisiones = self.de_tipo("remision")
        self.assertTrue(remisiones)
        for evento in remisiones:
            if evento["payload"]["ley_origen"] == "LEY_A":
                self.assertEqual(evento["boe_id"], "BOE-A-2020-0001")
                self.assertEqual(evento["tax_year"], 2026)
                self.assertEqual(evento["source_commit"], COMMIT_A)


# -------------------------------------------------------------- remisiones


class RemisionEntreLeyesTests(FixtureTestCase):
    def test_la_remision_a_otra_ley_se_marca_como_cruce(self) -> None:
        cruces = [
            evento
            for evento in self.de_tipo("remision")
            if evento["payload"]["entre_leyes"]
        ]
        self.assertTrue(cruces)
        destinos = {evento["payload"]["destino"] for evento in cruces}
        self.assertIn("LEY_B#art-25", destinos)
        cruce = next(item for item in cruces if item["payload"]["destino"] == "LEY_B#art-25")
        self.assertEqual(cruce["payload"]["ley_origen"], "LEY_A")
        self.assertEqual(cruce["payload"]["ley_destino"], "LEY_B")
        self.assertEqual(cruce["payload"]["confianza"], "marcador_explicito")
        # LG19 escribe el origen en el precepto: la unidad está en el destino del cruce.
        self.assertEqual(cruce["payload"]["origen_unidad"], [])
        self.assertEqual(cruce["payload"]["destino_unidad"], [])
        self.assertEqual(cruce["article"], "art-24")
        self.assertFalse(cruce["review_required"])
        self.assertEqual(cruce["boe_id"], "BOE-A-2020-0001")

    def test_una_remision_interna_no_es_un_cruce(self) -> None:
        internas = [
            evento for evento in self.de_tipo("remision") if not evento["payload"]["entre_leyes"]
        ]
        self.assertTrue(internas)
        for evento in internas:
            self.assertEqual(evento["payload"]["ley_origen"], evento["payload"]["ley_destino"])

    def test_el_par_de_leyes_se_agrega_sin_repetir_la_arista(self) -> None:
        pares = {
            (evento["payload"]["ley_origen"], evento["payload"]["ley_destino"]): evento
            for evento in self.de_tipo("ley")
        }
        self.assertIn(("LEY_A", "LEY_B"), pares)
        par = pares[("LEY_A", "LEY_B")]
        self.assertGreaterEqual(par["payload"]["remisiones"], 1)
        self.assertEqual(par["payload"]["boe_destino"], "BOE-A-2021-0002")
        self.assertIn("marcador_explicito", par["payload"]["confianza"])
        self.assertTrue(par["payload"]["muestras"])
        # Un par interno no se publica: el evento `ley` es solo del cruce.
        self.assertNotIn(("LEY_A", "LEY_A"), pares)

    def test_la_convencion_ley_propia_se_marca_para_revision(self) -> None:
        """Una remisión sin norma nombrada es de la ley que se transcribe: convención, no prueba."""
        propias = [
            evento
            for evento in self.de_tipo("remision")
            if evento["payload"]["confianza"] == "ley_propia"
        ]
        self.assertTrue(propias)
        for evento in propias:
            self.assertTrue(evento["review_required"])
            self.assertFalse(evento["payload"]["entre_leyes"])


# ----------------------------------------------------------- dependencias


class DependenciaTests(FixtureTestCase):
    def test_el_cierre_es_transitivo_y_conserva_el_camino(self) -> None:
        _, _, unidades = lg_inv_remisiones.construir(self.root, cache=False)
        filas, truncado = lg_inv_remisiones.dependencias(unidades, "LEY_A#art-51")
        self.assertFalse(truncado)
        por_nodo = {fila["nodo"]: fila for fila in filas}
        self.assertEqual(por_nodo["LEY_A#art-30"]["profundidad"], 1)
        self.assertEqual(por_nodo["LEY_A#art-68.4"]["profundidad"], 2)
        self.assertEqual(por_nodo["LEY_A#art-30.2"]["profundidad"], 2)
        self.assertEqual(por_nodo["LEY_A#art-30.1"]["profundidad"], 3)
        self.assertEqual(por_nodo["LEY_A#art-68.4"]["procedencia"], ["LEY_A#art-51", "LEY_A#art-30", "LEY_A#art-68.4"])
        self.assertTrue(por_nodo["LEY_A#art-68.4"]["marcadores"][-1])

    def test_un_ciclo_no_cuelga_el_cierre(self) -> None:
        _, _, unidades = lg_inv_remisiones.construir(self.root, cache=False)
        filas, _ = lg_inv_remisiones.dependencias(unidades, "LEY_A#art-24.1", max_depth=8)
        nodos = {fila["nodo"] for fila in filas}
        self.assertIn("LEY_A#art-24", nodos)
        self.assertLessEqual(len(filas), len(nodos))

    def test_el_cierre_de_vuelta_son_las_unidades_que_dependen(self) -> None:
        _, _, unidades = lg_inv_remisiones.construir(self.root, cache=False)
        filas, truncado = lg_inv_remisiones.dependientes(unidades, "LEY_A#art-30.1")
        self.assertFalse(truncado)
        nodos = {fila["nodo"] for fila in filas}
        # El art. 68 remite al apartado 30.1: es el que depende de él, no el artículo 30.
        self.assertIn("LEY_A#art-68", nodos)
        # Una remisión al artículo entero alcanza a sus apartados: la del art. 51 llega al 30.1.
        self.assertIn("LEY_A#art-51", nodos)
        self.assertNotIn("LEY_A#art-30.1", nodos)

    def test_un_evento_por_unidad_con_lo_que_la_arista_no_dice(self) -> None:
        """El evento es la unidad; su `payload.dependencias` es el cierre transitivo."""
        dependencias = self.de_tipo("dependencia")
        self.assertTrue(dependencias)
        self.assertEqual(len(dependencias), len({evento["payload"]["desde"] for evento in dependencias}))
        for evento in dependencias:
            items = evento["payload"]["dependencias"]
            self.assertEqual(len(items), evento["payload"]["publicadas"])
            self.assertFalse(evento["payload"]["truncado"])
            for item in items:
                self.assertGreaterEqual(item["profundidad"], 2)
                self.assertNotEqual(item["nodo"], evento["payload"]["desde"])
                self.assertNotEqual(item["via"], item["nodo"])
            self.assertNotIn(
                evento["payload"]["desde"],
                {item["nodo"] for item in items},
            )

    def test_la_cadena_completa_se_pide_por_unidad(self) -> None:
        """El flujo de eventos lleva `via`; la cadena entera y el marcador, en la consulta."""
        _, _, unidades = lg_inv_remisiones.construir(self.root, cache=False)
        filas, _ = lg_inv_remisiones.dependencias(unidades, "LEY_A#art-51")
        for fila in filas:
            self.assertEqual(fila["procedencia"][0], "LEY_A#art-51")
            self.assertEqual(fila["procedencia"][-1], fila["nodo"])
            self.assertEqual(len(fila["procedencia"]), fila["profundidad"] + 1)
            self.assertTrue(fila["evidencia"])

    def test_la_profundidad_se_respeta(self) -> None:
        _, _, unidades = lg_inv_remisiones.construir(self.root, cache=False)
        filas, _ = lg_inv_remisiones.dependencias(unidades, "LEY_A#art-51", max_depth=2)
        self.assertTrue(all(fila["profundidad"] <= 2 for fila in filas))
        self.assertNotIn("LEY_A#art-30.1", {fila["nodo"] for fila in filas})


# ----------------------------------------------------------------- ciclos


class CicloTests(FixtureTestCase):
    def test_todo_ciclo_cierra_el_camino_y_declara_su_longitud(self) -> None:
        ciclos = self.de_tipo("ciclo")
        self.assertTrue(ciclos)
        for ciclo in ciclos:
            camino = ciclo["payload"]["camino"]
            self.assertEqual(camino[0], camino[-1])
            self.assertEqual(len(camino) - 1, ciclo["payload"]["longitud"])
            self.assertEqual(len(set(camino[:-1])), len(camino) - 1)
            self.assertEqual(ciclo["payload"]["proyeccion"][0], camino[0].split(".")[0])
            self.assertFalse(ciclo["review_required"])

    def test_un_ciclo_que_necesita_la_unidad_se_marca(self) -> None:
        """El art. 30 remite al 68.4 y el 68 al 30.1: el bucle se cierra entre apartados."""
        unitarios = [item for item in self.de_tipo("ciclo") if item["payload"]["solo_en_la_unidad"]]
        self.assertTrue(unitarios)
        ciclo = unitarios[0]
        nodos = ciclo["payload"]["camino"][:-1]
        self.assertTrue(any(lg_inv_remisiones.unit_path_de(nodo) for nodo in nodos))
        # Al proyectar al artículo, los dos saltos se convierten en el mismo par.
        self.assertNotIn(".", " ".join(ciclo["payload"]["proyeccion"]).replace("LEY_A#", ""))

    def test_un_ciclo_de_articulos_enteros_no_necesita_la_unidad(self) -> None:
        articulos = [
            item for item in self.de_tipo("ciclo") if not item["payload"]["solo_en_la_unidad"]
        ]
        self.assertTrue(articulos)
        for ciclo in articulos:
            for nodo in ciclo["payload"]["camino"]:
                self.assertEqual(lg_inv_remisiones.unit_path_de(nodo), [])

    def test_los_ciclos_que_exigen_la_unidad_se_publican_primero(self) -> None:
        marcas = [item["payload"]["solo_en_la_unidad"] for item in self.de_tipo("ciclo")]
        self.assertEqual(marcas, sorted(marcas, reverse=True))


# ------------------------------------------------------------ referencias


class ReferenciaTests(FixtureTestCase):
    def test_una_referencia_ambigua_sale_con_sus_candidatas_sin_resolver(self) -> None:
        ambiguas = self.de_tipo("referencia_ambigua")
        self.assertTrue(ambiguas)
        con_candidatas = [item for item in ambiguas if len(item["payload"]["candidatos"]) > 1]
        self.assertTrue(con_candidatas)
        evento = con_candidatas[0]
        candidatas = {candidato["source_id"] for candidato in evento["payload"]["candidatos"]}
        self.assertIn("LEY_A", candidatas)
        self.assertIn("LEY_B", candidatas)
        self.assertIn(evento["payload"]["motivo"], lg_inv_remisiones.MOTIVOS_AMBIGUOS)
        self.assertEqual(evento["payload"]["clase"], "ambigua")
        self.assertTrue(evento["review_required"])

    def test_una_referencia_ausente_no_se_confunde_con_una_ambigua(self) -> None:
        ausentes = self.de_tipo("referencia_ausente")
        self.assertTrue(ausentes)
        motivos = {item["payload"]["motivo"] for item in ausentes}
        self.assertTrue(motivos & set(lg_inv_remisiones.MOTIVOS_AUSENTES))
        for evento in ausentes:
            self.assertEqual(evento["payload"]["clase"], "ausente")
            self.assertTrue(evento["review_required"])

    def test_la_candidata_dice_si_lleva_el_apartado_citado(self) -> None:
        """El dato que decide: si el apartado existe en cada candidata, no se elige a dedo."""
        ambiguas = self.de_tipo("referencia_ambigua")
        con_apartado = [
            item
            for item in ambiguas
            if any(candidato["apartado"] for candidato in item["payload"]["candidatos"])
        ]
        for evento in con_apartado:
            for candidato in evento["payload"]["candidatos"]:
                self.assertIn(
                    candidato["apartado"],
                    (
                        lg_inv_remisiones.lg_grafo.APARTADO_EXISTE,
                        lg_inv_remisiones.lg_grafo.APARTADO_NO_EXISTE,
                        lg_inv_remisiones.lg_grafo.APARTADO_INDETERMINADO,
                        None,
                    ),
                )


class IdentificadorDeReferenciaTests(FixtureTestCase):
    """Una cita sin resolver no puede afirmar una unidad: su norma es justo la que no se conoce.

    El defecto que fijan estos tests: la cita escrita en un fichero que **no** es una norma fijada
    (un módulo, un test, un ADR) publicaba el precepto citado como `article` del evento, con
    `payload.source_id: null`. Eso dejaba eventos afirmando una unidad que ninguna norma sostiene
    (la regla `payload_sin_source_id` del adversario, 4 492 en el corpus fijado) y colapsaba en la
    misma clave de identificador las citas de ficheros distintos.
    """

    def referencias(self) -> list[dict]:
        return [
            evento
            for evento in self.eventos()
            if str(evento["payload"]["tipo"]).startswith("referencia_")
        ]

    def test_una_referencia_de_un_fichero_sin_norma_no_afirma_unidad(self) -> None:
        sin_norma = [item for item in self.referencias() if item["payload"]["ley_origen"] is None]
        self.assertTrue(sin_norma)
        for evento in sin_norma:
            payload = evento["payload"]
            self.assertIsNone(evento["article"])
            self.assertEqual(payload["unit_path"], [])
            self.assertIsNone(payload["source_id"])
            self.assertIsNone(evento["boe_id"])
            self.assertIsNone(evento["tax_year"])
            # Nada se borra: la cita sigue dicha donde el corpus la deja.
            self.assertTrue(payload["clave"])
            self.assertTrue(str(payload["origen"]).endswith(".catala_en.md") or "/ADR/" in str(payload["origen"]))
            self.assertIsInstance(payload["linea"], int)

    def test_ningun_evento_afirma_una_unidad_sin_norma(self) -> None:
        """La invariante que sostiene el identificador: unidad afirmada ⇒ norma declarada."""
        for evento in self.eventos():
            payload = evento["payload"]
            if evento["article"] is None and not payload["unit_path"]:
                continue
            self.assertTrue(
                payload["source_id"],
                f"unidad sin norma en {payload['tipo']}: {evento['article']!r}",
            )

    def test_una_referencia_de_una_fuente_fijada_conserva_su_norma_y_su_unidad(self) -> None:
        """La cita que vive en el texto de una norma fijada sí es una unidad suya: no se toca."""
        ley = self.root / "sources" / "ley_a.md"
        ley.write_text(
            LEY_A + "\n6\\. Texto que se remite al artículo 99 de esta Ley.\n", encoding="utf-8"
        )
        self.fixture.write_manifest()
        en_la_fuente = [
            item for item in self.referencias() if item["payload"]["origen"] == "sources/ley_a.md"
        ]
        self.assertTrue(en_la_fuente)
        for evento in en_la_fuente:
            payload = evento["payload"]
            self.assertEqual(payload["ley_origen"], "LEY_A")
            self.assertEqual(payload["source_id"], "LEY_A")
            self.assertEqual(evento["boe_id"], "BOE-A-2020-0001")
            self.assertEqual(evento["source_commit"], COMMIT_A)
            self.assertIsNotNone(evento["article"])
            self.assertEqual(evento["article"], payload["clave"])

    def test_dos_ficheros_que_citan_el_mismo_precepto_no_comparten_identificador(self) -> None:
        """La misma cita desde dos ficheros son dos hechos: el identificador no los funde."""
        for nombre in ("primero", "segundo"):
            (self.root / "src" / "lirpf" / "2026" / f"cita_{nombre}.catala_en.md").write_text(
                f"""> Module Cita{nombre.title()}

# Copiado de `sources/ley_a.md`

El art. 98 no está transcrito en ninguna norma fijada.
""",
                encoding="utf-8",
            )
        self.fixture.write_manifest()
        citas = [
            item
            for item in self.referencias()
            if item["payload"]["clave"] == "art-98"
        ]
        self.assertEqual(len(citas), 2)
        self.assertEqual(len({item["payload"]["origen"] for item in citas}), 2)
        for evento in citas:
            self.assertIsNone(evento["article"])
            self.assertEqual(evento["payload"]["unit_path"], [])
            self.assertIsNone(evento["payload"]["source_id"])
            self.assertEqual(evento["payload"]["tipo"], "referencia_ausente")
            self.assertTrue(evento["review_required"])


# --------------------------------------------------------------- cambios


def evento_de_cambio(article: str, clase: str = "modificacion", **extra) -> dict:
    payload = {"cambio": clase, **(extra.pop("payload", {}) or {})}
    return {
        "kind": "inv_remisiones",
        "boe_id": extra.pop("boe_id", None),
        "article": article,
        "tax_year": None,
        "source_commit": None,
        "evidence": ["cambio de prueba"],
        "review_required": False,
        "payload": payload,
    }


class CambioTests(FixtureTestCase):
    def test_el_cambio_se_identifica_por_el_boe_y_trae_sus_dependientes(self) -> None:
        eventos = self.eventos(
            [evento_de_cambio("art-30.1", boe_id="BOE-A-2020-0001")]
        )
        cambios = [item for item in eventos if item["payload"]["tipo"] == "cambio"]
        self.assertEqual(len(cambios), 1)
        cambio = cambios[0]
        self.assertEqual(cambio["payload"]["nodo"], "LEY_A#art-30.1")
        self.assertEqual(cambio["payload"]["identidad"], "boe_id")
        self.assertEqual(cambio["article"], "art-30")
        self.assertEqual(cambio["payload"]["unit_path"], ["1"])
        self.assertEqual(cambio["payload"]["clase"], "modificacion")
        dependientes = {item["nodo"] for item in cambio["payload"]["dependientes"]}
        # El art. 68 remite al 30.1: la unidad dependiente se nombra en el artículo que la escribe.
        self.assertIn("LEY_A#art-68", dependientes)
        self.assertGreaterEqual(cambio["payload"]["dependientes_total"], 1)

    def test_el_cambio_llega_a_las_reglas_y_a_las_pruebas(self) -> None:
        eventos = self.eventos(
            [evento_de_cambio("art-24", boe_id="BOE-A-2020-0001")]
        )
        efectos = [item for item in eventos if item["payload"]["tipo"] == "efecto"]
        self.assertTrue(efectos)
        por_tipo = {}
        for efecto in efectos:
            por_tipo.setdefault(efecto["payload"]["tipo_nodo"], []).append(efecto)
        self.assertIn("regla", por_tipo)
        self.assertIn("test", por_tipo)
        self.assertIn("adr", por_tipo)
        regla = por_tipo["regla"][0]
        self.assertTrue(regla["payload"]["nodo"].startswith("rule:"))
        self.assertTrue(regla["payload"]["procedencia"])
        self.assertEqual(regla["payload"]["unidad_cambiada"], "LEY_A#art-24")
        self.assertEqual(regla["boe_id"], "BOE-A-2020-0001")
        self.assertEqual(regla["payload"]["source_id"], "LEY_A")

    def test_la_fuente_declarada_manda_sobre_el_boe(self) -> None:
        eventos = self.eventos(
            [
                evento_de_cambio(
                    "art-25", payload={"source_id": "LEY_B"}, boe_id="BOE-A-2020-0001"
                )
            ]
        )
        cambio = next(item for item in eventos if item["payload"]["tipo"] == "cambio")
        self.assertEqual(cambio["payload"]["nodo"], "LEY_B#art-25")
        self.assertEqual(cambio["payload"]["identidad"], "source_id")
        self.assertEqual(cambio["boe_id"], "BOE-A-2021-0002")

    def test_un_precepto_que_no_esta_no_se_impacta_pero_se_dice(self) -> None:
        eventos = self.eventos([evento_de_cambio("art-99", payload={"source_id": "LEY_A"})])
        fallos = [item for item in eventos if item["payload"]["tipo"] == "cambio_no_resuelto"]
        self.assertEqual(len(fallos), 1)
        self.assertEqual(fallos[0]["payload"]["motivo"], "precepto_no_indexado")
        self.assertTrue(fallos[0]["review_required"])
        self.assertFalse([item for item in eventos if item["payload"]["tipo"] == "efecto"])

    def test_un_precepto_que_esta_en_dos_leyes_queda_ambiguo(self) -> None:
        eventos = self.eventos([evento_de_cambio("art-25")])
        fallo = next(item for item in eventos if item["payload"]["tipo"] == "cambio_no_resuelto")
        self.assertEqual(fallo["payload"]["motivo"], "precepto_ambiguo")

    def test_una_fuente_que_no_esta_se_dice(self) -> None:
        eventos = self.eventos([evento_de_cambio("art-24", payload={"source_id": "LEY_Z"})])
        fallo = next(item for item in eventos if item["payload"]["tipo"] == "cambio_no_resuelto")
        self.assertEqual(fallo["payload"]["motivo"], "fuente_desconocida")

    def test_un_cambio_sin_clase_no_genera_efectos(self) -> None:
        ruido = evento_de_cambio("art-24")
        ruido["payload"] = {}
        sin_cambio = self.eventos()
        con_ruido = self.eventos([ruido])
        self.assertEqual(
            [item for item in con_ruido if item["payload"]["tipo"].startswith("cambio")],
            [],
        )
        self.assertEqual(sin_cambio, con_ruido)

    def test_un_evento_que_se_contradice_se_rechaza(self) -> None:
        contradictorio = evento_de_cambio("art-24")
        contradictorio["payload"] = {"cambio": "alta", "change": "baja"}
        with self.assertRaises(lg_inv_remisiones.RemisionError):
            self.eventos([contradictorio])

    def test_la_clase_anterior_se_sigue_leyendo(self) -> None:
        antiguo = evento_de_cambio("art-24")
        antiguo["payload"] = {"change": "baja", "source_id": "LEY_A"}
        eventos = self.eventos([antiguo])
        cambio = next(item for item in eventos if item["payload"]["tipo"] == "cambio")
        self.assertEqual(cambio["payload"]["clase"], "baja")

    def test_un_cambio_en_un_apartado_que_el_texto_no_trae_pide_revision(self) -> None:
        eventos = self.eventos(
            [evento_de_cambio("art-24.9", payload={"source_id": "LEY_A"})]
        )
        cambio = next(item for item in eventos if item["payload"]["tipo"] == "cambio")
        self.assertEqual(
            cambio["payload"]["apartado_estado"], lg_inv_remisiones.lg_grafo.APARTADO_NO_EXISTE
        )
        self.assertTrue(cambio["review_required"])


# ------------------------------------------------------------------- CLI


class CliTests(FixtureTestCase):
    def test_resolver_summary(self) -> None:
        self.assertEqual(
            lg_inv_remisiones.main(["--root", str(self.root), "resolver", "--summary"]), 0
        )

    def test_resolver_json(self) -> None:
        self.assertEqual(lg_inv_remisiones.main(["--root", str(self.root), "resolver"]), 0)

    def test_dependencias_de_una_unidad(self) -> None:
        self.assertEqual(
            lg_inv_remisiones.main(
                ["--root", str(self.root), "dependencias", "--unidad", "LEY_A#art-51", "--summary"]
            ),
            0,
        )

    def test_dependencias_sin_norma_es_error_de_uso(self) -> None:
        self.assertEqual(
            lg_inv_remisiones.main(
                ["--root", str(self.root), "dependencias", "--unidad", "art-51"]
            ),
            2,
        )

    def test_ciclos_solo_unidad(self) -> None:
        self.assertEqual(
            lg_inv_remisiones.main(["--root", str(self.root), "ciclos", "--solo-unidad", "--summary"]), 0
        )

    def test_ambiguas_summary(self) -> None:
        self.assertEqual(
            lg_inv_remisiones.main(["--root", str(self.root), "ambiguas", "--summary"]), 0
        )

    def test_impacto_con_un_cambio(self) -> None:
        self.assertEqual(
            lg_inv_remisiones.main(
                ["--root", str(self.root), "impacto", "--cambio", "LEY_A#art-24", "--summary"]
            ),
            0,
        )

    def test_impacto_sin_cambios_es_error_de_uso(self) -> None:
        self.assertEqual(lg_inv_remisiones.main(["--root", str(self.root), "impacto"]), 2)

    def test_impacto_con_evento_contradictorio_sale_con_error(self) -> None:
        camino = self.root / "eventos.json"
        camino.write_text(
            json.dumps([{"article": "art-24", "payload": {"cambio": "alta", "change": "baja"}}]),
            encoding="utf-8",
        )
        self.assertEqual(
            lg_inv_remisiones.main(
                ["--root", str(self.root), "impacto", "--events", str(camino)]
            ),
            2,
        )


if __name__ == "__main__":
    unittest.main()
