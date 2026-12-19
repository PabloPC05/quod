"""Tests de `scripts/lg_grafo.py` (grafo de citas y remisiones de la línea LG19).

Sin red y sin Catala: el corpus es un repo mínimo de mentira (`sources/`, `src/`, `docs/ADR/`) con
la forma de los ficheros reales —frontmatter de legalize-es, encabezados `###### Artículo N.`,
marcadores de apartado `1\\.`, alias de norma en el título— para poder mover el corpus sin tocar
`sources/` ni `src/` del repo.

Lo que estos tests fijan:

1. **Una cita ambigua solo se resuelve con evidencia que coincida**: el apartado que existe en una
   sola norma, el precepto que el documento transcribe con su título, o la norma que la sección
   presenta *antes* de la cita. Si dos evidencias discrepan, la cita queda sin resolver con motivo
   `evidencia_en_conflicto`, y una norma nombrada *después* de la cita no decide nada.
2. **Los apartados viajan en el nodo** (`LEY_A#art-24.6`), se verifican contra los marcadores del
   texto y un apartado que el texto no trae no se convierte en un vínculo limpio.
3. **Las remisiones se extraen con su marcador**, la ley propia se etiqueta como convención
   (`ley_propia`) y la clausura de impacto termina aunque el texto tenga ciclos, dejando la
   procedencia de cada salto.
4. **El impacto llega a scopes, tests y ADR**, incluido el scope de otro módulo que usa el
   impactado, con profundidad y cadena.
5. **El contrato de eventos se respeta**: `kind`, `boe_id`, `article`, `tax_year`, `source_commit`,
   `evidence`, `review_required` y `payload`, con `null` donde falta el dato.
6. **La medición antes/después** cuenta ocurrencias de cita y desglosa qué modo nuevo resolvió qué.
"""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_grafo  # noqa: E402

COMMIT_A = "a" * 40
COMMIT_B = "b" * 40

#: La ley de referencia: art. 24 con apartados 1, 2, 6 y 7, y remisiones de varios tipos.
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

1\. En las adquisiciones gravadas por este impuesto, la base liquidable se obtendrá aplicando las
reducciones que, conforme a lo previsto en la Ley 21/2001, hayan sido aprobadas por la Comunidad.

2\. En las adquisiciones por título de donación, la base liquidable coincidirá con la imponible.

6\. En los casos de transmisión de participaciones se aplicará una reducción del 95 por 100.

7\. En los casos de transmisión de bienes del patrimonio histórico se aplicará una reducción del
95 por 100.

###### Artículo 25. Otro precepto.

El artículo 25 se remite al artículo 24 de esta Ley y al apartado 2 de este artículo.

###### Artículo 30. Escala.

1\. A efectos de lo dispuesto en el artículo 68.4 de esta Ley, la escala se aplicará conforme al
apartado 2 de este artículo.

2\. El tipo se determina según los artículos 51 y 53 de la Ley 1/2020.

###### Artículo 51. Mínimo personal.

El mínimo se fija en el artículo anterior de esta Ley.

###### Artículo 53. Mínimo familiar.

El tipo de este precepto se fija en el artículo 30.

###### Artículo 68. Deducciones.

4\. Deducción por inversión en vivienda habitual, según el artículo 30 de esta Ley.

###### Disposición adicional sexagésima primera. Deducción.

Texto de la disposición adicional, sin remisiones.

###### Disposición final única. Entrada en vigor.

La presente Ley entrará en vigor el día siguiente al de su publicación.
"""

#: La segunda ley: tiene art. 24 con otro título y solo los apartados 1 y 2 del art. 24.
LEY_B = r"""---
title: "Ley 2/2021, de 1 de enero, de prueba"
identifier: "BOE-A-2021-0002"
publication_date: "2021-01-10"
last_updated: "2026-03-27"
status: "in_force"
---

# Ley 2/2021, de 1 de enero, de prueba

###### Artículo 24. Otro precepto distinto.

1\. Texto del apartado uno de la Ley 2/2021, que no habla de reducciones.

2\. Texto del apartado dos de la Ley 2/2021.

###### Artículo 25. Precepto de la segunda ley.

Texto del artículo 25 de la segunda ley.
"""

#: Cita `art. 24.6`: el apartado 6 solo existe en la Ley 1/2020, así que lo decide el apartado.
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

#: El documento transcribe el precepto, con su título: eso decide la norma del `art. 24`.
MODULE_TRANSCRITO = """> Module Transcripcion

# Copiado de las dos leyes

Texto copiado de `sources/ley_a.md` y de `sources/ley_b.md`.

## Artículo 24. Base liquidable.

El art. 24 cuantifica la reducción de la base liquidable.

```catala-metadata
declaration scope Base:
  # Art. 24.
  output amount content money
```
"""

#: El fichero no menciona ninguna fuente: la norma la presenta la sección, antes de la cita.
MODULE_SECCION = """> Module Seccion

# Sin rutas a `sources/`

## La norma del ejercicio

La Ley 1/2020 regula la base liquidable del impuesto.

El art. 25 fija el mínimo del contribuyente.

```catala-metadata
declaration scope Base:
  # Art. 25.
  output minimo content money
```
"""

#: Dos evidencias que no coinciden: la sección presenta la Ley 2/2021 y el apartado 6 solo está
#: en la Ley 1/2020. Debe quedar sin resolver.
MODULE_CONFLICTO = """> Module Conflicto

# Copiado de las dos leyes

Texto copiado de `sources/ley_a.md` y de `sources/ley_b.md`.

## La Ley 2/2021

El art. 24.6 no existe en esta ley.

```catala-metadata
declaration scope Base:
  # Art. 24.6.
  output limit content money
```
"""

#: La norma se nombra *después* de la cita, y el apartado 5 no existe en ninguna de las dos: no
#: hay evidencia que decida, así que la cita queda sin resolver.
MODULE_TARDE = """> Module Tarde

# Copiado de las dos leyes

Texto copiado de `sources/ley_a.md` y de `sources/ley_b.md`.

## Notas

El art. 24.5 aplica al mínimo del contribuyente.

La Ley 2/2021 lo confirma en su articulado.
"""

#: Módulo que usa el scope del módulo anterior: el impacto tiene que llegar hasta él.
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

TEST_MODULO = """> Using Apartado

# Tests — `Apartado` (art. 24 Ley 1/2020)

Los casos de frontera del art. 24.6 se calculan a mano desde el BOE.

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
    """Repo mínimo: dos leyes con un art. 24 cada una, seis módulos, dos tests y un ADR."""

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
            "transcrito": MODULE_TRANSCRITO,
            "seccion": MODULE_SECCION,
            "conflicto": MODULE_CONFLICTO,
            "tarde": MODULE_TARDE,
            "consumidor": MODULE_CONSUMIDOR,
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

    def corpus(self) -> lg_grafo.Corpus:
        return lg_grafo.load_corpus(self.root)

    def grafo(self) -> lg_grafo.Grafo:
        return lg_grafo.construir_grafo(self.corpus())


class FixtureTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.fixture = Fixture(self.root)


# ------------------------------------------------------------------ utilidades


class UtilidadTests(unittest.TestCase):
    def test_apartado_de_toma_el_primer_segmento(self) -> None:
        self.assertEqual(lg_grafo.apartado_de(".6"), "6")
        self.assertEqual(lg_grafo.apartado_de(".1.a"), "1")
        self.assertEqual(lg_grafo.apartado_de(".101.11"), "101")
        self.assertIsNone(lg_grafo.apartado_de(""))

    def test_id_de_precepto_lleva_el_apartado(self) -> None:
        self.assertEqual(lg_grafo.id_de_precepto("LEY_A", "art-24"), "LEY_A#art-24")
        self.assertEqual(lg_grafo.id_de_precepto("LEY_A", "art-24", "6"), "LEY_A#art-24.6")
        self.assertEqual(
            lg_grafo.clave_de_articulo("LEY_A#art-24.6"), ("LEY_A", "art-24", "6")
        )

    def test_solapamiento_de_apartados(self) -> None:
        self.assertTrue(lg_grafo.se_solapan("A#art-24", "A#art-24.6"))
        self.assertTrue(lg_grafo.se_solapan("A#art-24.6", "A#art-24"))
        self.assertFalse(lg_grafo.se_solapan("A#art-24.1", "A#art-24.6"))
        self.assertFalse(lg_grafo.se_solapan("A#art-24", "A#art-240"))

    def test_marcador_de_apartado_en_el_texto(self) -> None:
        text = "###### Artículo 24. Base liquidable.\n\n1\\. Uno.\n\n6\\. Seis.\n\na) Letra.\n"
        self.assertEqual(lg_grafo.apartado_en_texto(text, "6"), lg_grafo.APARTADO_EXISTE)
        self.assertEqual(lg_grafo.apartado_en_texto(text, "9"), lg_grafo.APARTADO_NO_EXISTE)
        self.assertEqual(lg_grafo.apartado_en_texto(text, "a"), lg_grafo.APARTADO_EXISTE)
        # Sin texto no se puede saber nada: ni existe ni deja de existir.
        self.assertEqual(lg_grafo.apartado_en_texto(None, "6"), lg_grafo.APARTADO_INDETERMINADO)
        # Una mención dentro de un párrafo no es el marcador del apartado.
        self.assertEqual(
            lg_grafo.apartado_en_texto("conforme al apartado 6 de este artículo", "6"),
            lg_grafo.APARTADO_NO_EXISTE,
        )

    def test_secciones_de_un_documento(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "x.md"
            path.write_text("# Uno\n\ntexto\n\n## Dos\n\ntexto\n\ntexto\n### Tres\n\nfin\n", encoding="utf-8")
            sections = lg_grafo.secciones_de(path, "x.md")
            self.assertEqual([section.title for section in sections], ["Uno", "Dos", "Tres"])
            self.assertEqual(lg_grafo.seccion_de(sections, 9).title, "Dos")
            self.assertEqual(lg_grafo.seccion_de(sections, 4).title, "Uno")


# ------------------------------------------------------------------ resolución


class ResolucionTests(FixtureTestCase):
    def _cita(self, relpath: str, article: str) -> dict:
        """Evento de cita del artículo en ese fichero: el fichero va en la evidencia, no en `origen`."""
        for event in lg_grafo.eventos_de_citas(self.fixture.grafo()):
            if event["article"] != article:
                continue
            if any(item.startswith(f"{relpath}:") for item in event["evidence"]):
                return event
        return {}

    def test_el_apartado_decide_la_norma(self) -> None:
        event = self._cita("src/lirpf/2026/apartado.catala_en.md", "LEY_A#art-24.6")
        self.assertTrue(event, "la cita del art. 24.6 no se resolvió")
        self.assertEqual(event["payload"]["modo"], "apartado_en_el_texto")
        self.assertTrue(event["review_required"])
        self.assertEqual(event["boe_id"], "BOE-A-2020-0001")
        self.assertEqual(event["source_commit"], COMMIT_A)
        self.assertTrue(any("apartado 6" in item for item in event["evidence"]))

    def test_el_precepto_transcrito_decide_la_norma(self) -> None:
        event = self._cita("src/lirpf/2026/transcrito.catala_en.md", "LEY_A#art-24")
        self.assertTrue(event, "la cita del art. 24 no se resolvió por el precepto transcrito")
        self.assertEqual(event["payload"]["modo"], "precepto_transcrito")
        self.assertTrue(any("transcribe" in item for item in event["evidence"]))

    def test_la_seccion_presenta_la_norma_antes_de_la_cita(self) -> None:
        event = self._cita("src/lirpf/2026/seccion.catala_en.md", "LEY_A#art-25")
        self.assertTrue(event, "la cita del art. 25 no se resolvió por la sección")
        self.assertEqual(event["payload"]["modo"], "norma_en_la_seccion")
        self.assertTrue(any("presenta LEY_A" in item for item in event["evidence"]))

    def test_dos_evidencias_que_discrepan_no_se_resuelven(self) -> None:
        grafo = self.fixture.grafo()
        conflictos = [item for item in grafo.no_resueltos if item["motivo"] == "evidencia_en_conflicto"]
        self.assertTrue(conflictos, "el conflicto de evidencias debía quedar sin resolver")
        self.assertEqual(conflictos[0]["origen"], "src/lirpf/2026/conflicto.catala_en.md")
        self.assertIn("LEY_A", conflictos[0]["detalle"])
        self.assertIn("LEY_B", conflictos[0]["detalle"])
        # Y no aparece como vínculo resuelto.
        resueltas = [
            edge
            for edge in grafo.aristas
            if edge["kind"] == "cita" and edge["from"] == "LEY_A#art-24.6"
            and "conflicto.catala_en.md" in " ".join(edge["evidencia"])
        ]
        self.assertEqual(resueltas, [])

    def test_una_norma_nombrada_despues_de_la_cita_no_decide(self) -> None:
        grafo = self.fixture.grafo()
        pendientes = [
            item
            for item in grafo.no_resueltos
            if item["origen"] == "src/lirpf/2026/tarde.catala_en.md"
        ]
        self.assertTrue(pendientes, "la cita sin evidencia debía quedar sin resolver")
        self.assertEqual(pendientes[0]["motivo"], "fuente_ambigua")
        self.assertIn("art-24", pendientes[0]["key"] or "")

    def test_un_apartado_que_el_texto_no_trae_pide_revision(self) -> None:
        corpus = self.fixture.corpus()
        citation = {
            "raw": "art. 24.9",
            "key": "art-24",
            "line": 1,
            "scope": None,
            "field": None,
            "window": "art. 24.9",
            "pos": 0,
        }
        index = next(
            payload for relpath, payload in corpus.files.items() if relpath.endswith("apartado.catala_en.md")
        )
        resolved = lg_grafo.resolver_cita(
            corpus, index, "src/lirpf/2026/apartado.catala_en.md", citation, hit_cache={}
        )
        # El precepto existe en las dos leyes, y el apartado 9 en ninguna: sin evidencia, no se elige.
        self.assertIsNone(resolved.article_id)
        self.assertEqual(resolved.apartado, "9")

    def test_la_resolucion_del_prototipo_se_conserva(self) -> None:
        corpus = self.fixture.corpus()
        index = next(
            payload for relpath, payload in corpus.files.items() if relpath.endswith("apartado.catala_en.md")
        )
        citation = {
            "raw": "El art. 24.6 de la Ley 1/2020",
            "key": "art-24",
            "line": 1,
            "scope": "Base",
            "field": "Base.limit",
            "window": "El art. 24.6 de la Ley 1/2020",
            "pos": 3,
        }
        resolved = lg_grafo.resolver_cita(
            corpus, index, "src/lirpf/2026/apartado.catala_en.md", citation, hit_cache={}
        )
        # Con la norma en el párrafo manda el prototipo, y el apartado se conserva en el nodo.
        self.assertEqual(resolved.source_id, "LEY_A")
        self.assertEqual(resolved.confianza, "alias")
        self.assertEqual(resolved.article_id, "LEY_A#art-24.6")
        self.assertFalse(resolved.review_required)

    def test_los_candidatos_coinciden_con_los_del_prototipo(self) -> None:
        """El conjunto de candidatos de este script es el que el prototipo llama ambiguo."""
        corpus = self.fixture.corpus()
        index = next(
            payload for relpath, payload in corpus.files.items() if relpath.endswith("apartado.catala_en.md")
        )
        pairs = lg_grafo._pares_candidatos(corpus, index, "art-24")
        self.assertEqual([pair[1] for pair in pairs], ["LEY_A", "LEY_B"])


# ------------------------------------------------------------------ apartados


class ApartadoTests(FixtureTestCase):
    def test_el_apartado_va_en_el_nodo(self) -> None:
        grafo = self.fixture.grafo()
        nodos = {edge["from"] for edge in grafo.aristas if edge["kind"] == "cita"}
        self.assertIn("LEY_A#art-24.6", nodos)

    def test_el_apartado_se_verifica_contra_el_texto(self) -> None:
        corpus = self.fixture.corpus()
        self.assertEqual(
            lg_grafo.apartado_en_texto(corpus.cuerpo("LEY_A", "art-24"), "6"), lg_grafo.APARTADO_EXISTE
        )
        self.assertEqual(
            lg_grafo.apartado_en_texto(corpus.cuerpo("LEY_B", "art-24"), "6"), lg_grafo.APARTADO_NO_EXISTE
        )

    def test_un_cambio_por_apartado_alcanza_al_articulo_entero(self) -> None:
        self.assertTrue(lg_grafo.se_solapan("LEY_A#art-24", "LEY_A#art-24.6"))
        self.assertFalse(lg_grafo.se_solapan("LEY_A#art-24.1", "LEY_A#art-24.6"))


# ----------------------------------------------------------------- remisiones


class RemisionTests(FixtureTestCase):
    def _remisiones(self, key: str) -> list[lg_grafo.Remision]:
        return lg_grafo.extraer_remisiones(self.fixture.corpus(), "LEY_A", key)

    def test_remision_a_otro_articulo_con_marcador(self) -> None:
        remisiones = self._remisiones("art-30")
        destinos = {remision.destino for remision in remisiones}
        self.assertIn("LEY_A#art-68.4", destinos)
        primera = next(remision for remision in remisiones if remision.destino == "LEY_A#art-68.4")
        self.assertEqual(primera.confianza, "marcador_explicito")
        self.assertEqual(primera.tipo, "articulo")

    def test_remision_al_apartado_del_mismo_articulo(self) -> None:
        remisiones = self._remisiones("art-30")
        self.assertIn("LEY_A#art-30.2", {remision.destino for remision in remisiones})

    def test_lista_de_articulos_de_la_misma_ley(self) -> None:
        destinos = {remision.destino for remision in self._remisiones("art-30")}
        self.assertIn("LEY_A#art-51", destinos)
        self.assertIn("LEY_A#art-53", destinos)

    def test_articulo_anterior(self) -> None:
        remisiones = self._remisiones("art-51")
        self.assertIn("LEY_A#art-30", {remision.destino for remision in remisiones})

    def test_la_ley_propia_es_una_convencion_declarada(self) -> None:
        remisiones = self._remisiones("art-53")
        propia = next(remision for remision in remisiones if remision.destino == "LEY_A#art-30")
        self.assertEqual(propia.confianza, "ley_propia")

    def test_auto_referencia_no_genera_arista(self) -> None:
        remisiones = self._remisiones("art-25")
        self.assertIn("LEY_A#art-25.2", {remision.destino for remision in remisiones})
        grafo = self.fixture.grafo()
        auto = [edge for edge in grafo.aristas if edge["from"] == edge["to"]]
        self.assertEqual(auto, [])
        self.assertGreaterEqual(grafo.conteo.get("auto_referencias", 0), 1)

    def test_ciclo_de_remisiones(self) -> None:
        grafo = self.fixture.grafo()
        caminos = [ciclo["camino"] for ciclo in grafo.ciclos]
        self.assertTrue(
            any("LEY_A#art-30" in camino and "LEY_A#art-68" in camino for camino in caminos),
            f"no se detectó el ciclo 30 ↔ 68: {caminos}",
        )

    def test_la_clausura_termina_con_ciclos_y_deja_procedencia(self) -> None:
        grafo = self.fixture.grafo()
        impactados, _ = lg_grafo._clausura_remisiones(grafo, ["LEY_A#art-24"], max_depth=4)
        self.assertIn("LEY_A#art-25", impactados)
        self.assertEqual(impactados["LEY_A#art-25"].procedencia[0], "LEY_A#art-25")
        self.assertEqual(impactados["LEY_A#art-25"].procedencia[-1], "LEY_A#art-24")
        self.assertEqual(len(impactados["LEY_A#art-25"].marcadores), 1)
        # El ciclo 30 ↔ 68 no cuelga el recorrido: la clausura desde el 68 llega al 30 y para.
        desde_68, _ = lg_grafo._clausura_remisiones(grafo, ["LEY_A#art-68"], max_depth=6)
        self.assertIn("LEY_A#art-30", desde_68)
        self.assertLessEqual(max(item.profundidad for item in desde_68.values()), 6)

    def test_una_remision_sin_norma_no_se_atribuye(self) -> None:
        """Una referencia a un precepto de una norma no fijada no se convierte en vínculo."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sources").mkdir(parents=True)
            (root / "src").mkdir(parents=True)
            (root / "docs" / "ADR").mkdir(parents=True)
            (root / "sources" / "ley.md").write_text(
                "---\ntitle: \"Ley 9/1999, de 1 de enero\"\n---\n\n# Ley 9/1999\n\n"
                "###### Artículo 1. Uno.\n\nEl régimen se regula en el artículo 3 de la Ley 8/1998.\n",
                encoding="utf-8",
            )
            (root / "sources" / "MANIFEST.json").write_text(
                json.dumps(
                    {
                        "norms": [
                            {
                                "id": "LEY_9",
                                "title": "Ley 9/1999, de 1 de enero",
                                "local_path": "sources/ley.md",
                                "commit": COMMIT_A,
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            corpus = lg_grafo.load_corpus(root)
            remisiones = lg_grafo.extraer_remisiones(corpus, "LEY_9", "art-1")
            self.assertTrue(remisiones)
            self.assertIsNone(remisiones[0].destino, "una norma no fijada no se convierte en destino")
            self.assertEqual(remisiones[0].motivo, "remision_no_indexada")


# -------------------------------------------------------------------- impacto


class ImpactoTests(FixtureTestCase):
    def _filas(self, article: str = "LEY_A#art-24") -> list[dict]:
        return lg_grafo.calcular_impacto(self.fixture.grafo(), [article])

    def test_el_impacto_llega_a_la_regla(self) -> None:
        nodos = {fila["nodo"] for fila in self._filas()}
        self.assertIn("rule:Apartado.Base.limit", nodos)

    def test_el_impacto_llega_al_test(self) -> None:
        nodos = {fila["nodo"] for fila in self._filas()}
        self.assertIn("test:src/lirpf/tests/test_apartado.catala_en.md", nodos)

    def test_el_impacto_llega_al_adr(self) -> None:
        nodos = {fila["nodo"] for fila in self._filas()}
        self.assertIn("adr:001", nodos)

    def test_el_impacto_llega_al_scope_que_usa_el_impactado(self) -> None:
        filas = self._filas()
        consumidor = [fila for fila in filas if fila["nodo"] == "rule:Consumidor.Base"]
        self.assertTrue(consumidor, f"el scope consumidor no aparece: {[f['nodo'] for f in filas]}")
        self.assertTrue(consumidor[0]["review_required"])
        # La cadena dice por dónde pasa: del precepto al nodo citado y de ahí al scope que lo usa.
        self.assertIn("module:Apartado", consumidor[0]["procedencia"])
        tests = {fila["nodo"] for fila in filas}
        self.assertIn("test:src/lirpf/tests/test_consumidor.catala_en.md", tests)

    def test_el_impacto_es_transitivo_por_remision(self) -> None:
        filas = self._filas()
        desde_remision = [fila for fila in filas if fila["articulo"] == "LEY_A#art-25"]
        self.assertTrue(desde_remision, "el artículo que remite al 24 no aparece impactado")
        self.assertTrue(all(fila["profundidad"] >= 1 for fila in desde_remision))
        self.assertEqual(desde_remision[0]["procedencia"][-1], "LEY_A#art-24")

    def test_la_profundidad_limita_el_recorrido(self) -> None:
        grafo = self.fixture.grafo()
        corto = lg_grafo.calcular_impacto(grafo, ["LEY_A#art-24"], max_depth=0)
        largo = lg_grafo.calcular_impacto(grafo, ["LEY_A#art-24"], max_depth=4)
        self.assertEqual({fila["articulo"] for fila in corto}, {"LEY_A#art-24"})
        self.assertIn("LEY_A#art-25", {fila["articulo"] for fila in largo})

    def test_un_cambio_de_apartado_no_toca_al_hermano(self) -> None:
        """El apartado 7 no alcanza a quien cita el 6; sí a quien cita el artículo entero."""
        filas = lg_grafo.calcular_impacto(self.fixture.grafo(), ["LEY_A#art-24.7"])
        nodos = {fila["nodo"] for fila in filas}
        self.assertNotIn("rule:Apartado.Base.limit", nodos)
        enteros = lg_grafo.calcular_impacto(self.fixture.grafo(), ["LEY_A#art-24"])
        self.assertIn("rule:Apartado.Base.limit", {fila["nodo"] for fila in enteros})


# --------------------------------------------------------------------- eventos


class EventoTests(FixtureTestCase):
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

    def test_contrato_de_eventos(self) -> None:
        eventos = lg_grafo.run(self.root, [])
        self.assertTrue(eventos)
        for event in eventos:
            self.assertEqual(set(event), self.CAMPOS)
            self.assertEqual(event["kind"], "grafo")
            self.assertIsInstance(event["evidence"], list)
            self.assertIsInstance(event["review_required"], bool)
            self.assertIsInstance(event["payload"], dict)
            self.assertIn("tipo", event["payload"])
            self.assertTrue(
                event["tax_year"] is None or isinstance(event["tax_year"], int), event
            )
            self.assertTrue(event["boe_id"] is None or isinstance(event["boe_id"], str))
            self.assertTrue(event["source_commit"] is None or isinstance(event["source_commit"], str))

    def test_dato_ausente_es_null_y_no_cadena_vacia(self) -> None:
        eventos = lg_grafo.run(self.root, [])
        pendientes = [event for event in eventos if event["payload"]["tipo"] == "no_resuelto"]
        self.assertTrue(pendientes)
        for event in pendientes:
            self.assertIsNone(event["boe_id"])
            self.assertIsNone(event["article"])
            self.assertIsNone(event["tax_year"])
            self.assertIsNone(event["source_commit"])
            self.assertTrue(event["review_required"])
            self.assertIsNotNone(event["payload"]["motivo"])

    def test_run_es_determinista(self) -> None:
        primero = lg_grafo.run(self.root, [])
        segundo = lg_grafo.run(self.root, [])
        self.assertEqual(
            json.dumps(primero, ensure_ascii=False, sort_keys=True),
            json.dumps(segundo, ensure_ascii=False, sort_keys=True),
        )

    def test_eventos_de_remision_y_ciclo(self) -> None:
        eventos = lg_grafo.run(self.root, [])
        remisiones = [event for event in eventos if event["payload"]["tipo"] == "remision"]
        self.assertTrue(any(event["article"] == "LEY_A#art-68.4" for event in remisiones))
        ciclos = [event for event in eventos if event["payload"]["tipo"] == "ciclo"]
        self.assertTrue(ciclos)
        self.assertIn("camino", ciclos[0]["payload"])

    def test_un_cambio_de_entrada_añade_impacto(self) -> None:
        evento = {
            "kind": "grafo",
            "boe_id": None,
            "article": "LEY_A#art-24",
            "tax_year": None,
            "source_commit": None,
            "evidence": ["cambio de prueba"],
            "review_required": False,
            "payload": {"cambio": "modificacion"},
        }
        sin_cambio = lg_grafo.run(self.root, [])
        con_cambio = lg_grafo.run(self.root, [evento])
        self.assertFalse([item for item in sin_cambio if item["payload"]["tipo"] == "impacto"])
        impacto = [item for item in con_cambio if item["payload"]["tipo"] == "impacto"]
        self.assertTrue(impacto)
        self.assertTrue(all(item["payload"]["nodo"] for item in impacto))
        self.assertEqual(impacto[0]["boe_id"], "BOE-A-2020-0001")

    def test_un_evento_sin_cambio_no_genera_impacto(self) -> None:
        ruido = {"kind": "grafo", "article": "LEY_A#art-24", "payload": {}}
        self.assertEqual(lg_grafo.run(self.root, [ruido]), lg_grafo.run(self.root, []))


# ------------------------------------------------------------------- medición


class MedicionTests(FixtureTestCase):
    def test_la_medicion_compara_ocurrencias_y_desglosa_modos(self) -> None:
        report = lg_grafo.medir(self.root)
        self.assertIn("antes", report)
        self.assertIn("despues", report)
        self.assertGreater(report["antes"]["ocurrencias_de_cita"], 0)
        self.assertGreater(report["despues"]["ocurrencias_de_cita"], 0)
        modos = report["despues"]["resueltos_por_modo_nuevo"]
        self.assertIn("apartado_en_el_texto", modos)
        self.assertLess(
            report["despues"]["no_resueltos_por_motivo"].get("fuente_ambigua", 0),
            report["antes"]["no_resueltos_por_motivo"].get("fuente_ambigua", 0),
        )
        self.assertGreaterEqual(report["despues"]["ciclos"], 1)
        self.assertGreaterEqual(report["despues"]["apartados"]["verificados"], 1)

    def test_la_cache_reutiliza_la_extraccion(self) -> None:
        lg_grafo.load_corpus(self.root)
        corpus = lg_grafo.load_corpus(self.root)
        self.assertEqual(corpus.incremental.get("fuentes_extraidas"), 0)
        self.assertEqual(corpus.incremental.get("ficheros_analizados"), 0)
        self.assertGreater(corpus.incremental.get("ficheros_reutilizados", 0), 0)


# ------------------------------------------------------------------------ CLI


class CliTests(FixtureTestCase):
    def test_resolver_emite_json(self) -> None:
        code = lg_grafo.main(["--root", str(self.root), "resolver"])
        self.assertEqual(code, 0)

    def test_resolver_summary_en_texto(self) -> None:
        self.assertEqual(lg_grafo.main(["--root", str(self.root), "resolver", "--summary"]), 0)

    def test_impacto_con_cambio(self) -> None:
        code = lg_grafo.main(["--root", str(self.root), "impacto", "--cambio", "LEY_A#art-24"])
        self.assertEqual(code, 0)

    def test_impacto_sin_cambios_es_error_de_uso(self) -> None:
        self.assertEqual(lg_grafo.main(["--root", str(self.root), "impacto"]), 2)

    def test_medir_json(self) -> None:
        self.assertEqual(lg_grafo.main(["--root", str(self.root), "medir"]), 0)


if __name__ == "__main__":
    unittest.main()
