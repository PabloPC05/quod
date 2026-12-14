"""Tests de `scripts/normative_impact.py` (registro normativo versionado y grafo de impacto).

Se ejecutan sin red y sin Catala: el registro se construye sobre un repo mínimo de mentira
(`sources/`, `src/` y `docs/ADR/` de juguete) que reproduce la forma de los ficheros reales
—frontmatter de legalize-es, encabezados `###### Artículo N.`, notas `<small>` con fecha— y
sobre el que se puede cambiar el corpus sin tocar `sources/` ni `src/` del repo.

Lo que estos tests fijan:

1. **Publicación, vigencia y efectos no se mezclan**, y ninguna fecha se deduce: solo se lee la
   que está escrita (ISO, larga en castellano o corta con guiones) y, si no hay, el campo queda
   en `null` con su evidencia. `retrieved_at` y `source_updated_at` no son fechas de vigencia.
2. **El grafo resuelve lo que puede demostrar**: ruta explícita, alias de la norma, `use_for` de
   las instantáneas, fuente única del módulo y ámbito territorial; y **lo que no puede, lo dice**
   con motivo (`fuente_ambigua`, `precepto_no_indexado`, `sin_fuente`, `ordinal_no_interpretable`).
3. **El diff clasifica el cambio de cada precepto** (publicación / vigencia / efectos) y enlaza
   las reglas, tests y ADR que lo citan.
4. **El registro es incremental**: un segundo `build` reutiliza las extracciones.
"""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import normative_impact  # noqa: E402

COMMIT_A = "a" * 40
COMMIT_B = "b" * 40
COMMIT_C = "c" * 40

FRONTMATTER_A = """---
title: "Ley 1/2020, de 1 de enero, de prueba"
identifier: "BOE-A-2020-0001"
publication_date: "2020-01-10"
last_updated: "2027-01-01"
entry_into_force: "2020-01-11"
status: "in_force"
official_journal: "Boletín Oficial del Estado"
---

# Ley 1/2020, de 1 de enero, de prueba

##### PREÁMBULO

Texto del preámbulo que no es de ningún precepto.

###### Artículo 24. Parentesco.

El rendimiento neto total no podrá ser inferior al 10 por ciento del valor catastral.

> <small>Se modifica por el artículo 2.1 del Real Decreto-ley 9/2026, de 30 de septiembre. Esta modificación surte efectos desde el 1 de enero de 2027.</small>

###### Artículo 25. Otro precepto.

Texto del artículo 25, sin notas de consolidación.

###### Disposición adicional primera. Algo.

Texto de la disposición adicional primera.

###### Disposición final única. Entrada en vigor.

La presente Ley entrará en vigor el día siguiente al de su publicación.
"""

# La instantánea pre2027 conserva la redacción de 2026 del art. 24 y no lleva la nota de 2027.
FRONTMATTER_A_PRE2027 = """---
title: "Ley 1/2020, de 1 de enero, de prueba"
identifier: "BOE-A-2020-0001"
publication_date: "2020-01-10"
last_updated: "2026-11-26"
entry_into_force: "2020-01-11"
status: "in_force"
---

# Ley 1/2020, de 1 de enero, de prueba

###### Artículo 24. Parentesco.

El rendimiento neto total no podrá ser inferior al 5 por ciento del valor catastral.

###### Artículo 25. Otro precepto.

Texto del artículo 25, sin notas de consolidación.

###### Disposición adicional primera. Algo.

Texto de la disposición adicional primera.

###### Disposición final única. Entrada en vigor.

La presente Ley entrará en vigor el día siguiente al de su publicación.
"""

FRONTMATTER_B = """---
title: "Ley 2/2021, de 1 de enero, de prueba"
identifier: "BOE-A-2021-0002"
publication_date: "2021-01-10"
last_updated: "2026-03-27"
status: "in_force"
---

# Ley 2/2021, de 1 de enero, de prueba

###### Artículo 24. Parentesco (segunda ley).

El rendimiento neto total no podrá ser inferior al 20 por ciento del valor catastral.
"""

MODULE_MAIN = """> Module Modulo

# Ley 1/2020 — arts. 24 y 25

Texto literal copiado de `sources/ley_a.md` (Ley 1/2020), fijado en `sources/MANIFEST.json`.

```catala-metadata
declaration scope Base:
  # Art. 24 Ley 1/2020: límite del rendimiento neto.
  input limit content money
  # Art. 25.
  output other content money
```

```catala
scope Base:
  definition other equals limit
```
"""

MODULE_PATH = """> Module Ruta

# Ruta explícita

El art. 25 se copia de `sources/ley_a.md` con su commit fijado.
"""

MODULE_AMBIGUOUS = """> Module Ambiguo

# Dos normas citadas

Texto copiado de `sources/ley_a.md` y de `sources/ley_b.md`.

El art. 24 fija un límite distinto en cada una de las dos leyes.
"""

MODULE_EMPTY = """> Module Vacio

# Sin fuente fijada

El art. 5 de una norma que no está en `sources/` no se puede atribuir.
"""

MODULE_MISSING_PRECEPT = """> Module Inexistente

# Precepto que no existe

Texto copiado de `sources/ley_a.md`.

El art. 999 de la Ley 1/2020 no existe en la fuente fijada.
"""

TEST_MAIN = """> Using Modulo

# Tests — `Modulo` (art. 24 Ley 1/2020)

Los casos de frontera del art. 24 se calculan a mano desde el BOE.

```catala
#[test]
declaration scope Test_Limit:
  output money scope Modulo.Base
```
"""

ADR_ONE = """# ADR 001 — Límite del rendimiento neto

Decisión sobre el art. 24 Ley 1/2020: el límite se aplica al rendimiento neto total.
"""


def _digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Fixture:
    """Repo mínimo con dos leyes, su instantánea pre2027, un módulo, un test y un ADR."""

    def __init__(self, root: Path) -> None:
        self.root = root
        (root / "sources").mkdir(parents=True)
        (root / "src" / "lirpf" / "2026").mkdir(parents=True)
        (root / "src" / "lirpf" / "tests").mkdir(parents=True)
        (root / "docs" / "ADR").mkdir(parents=True)
        (root / "sources" / "ley_a.md").write_text(FRONTMATTER_A, encoding="utf-8")
        (root / "sources" / "ley_a_pre2027.md").write_text(FRONTMATTER_A_PRE2027, encoding="utf-8")
        (root / "sources" / "ley_b.md").write_text(FRONTMATTER_B, encoding="utf-8")
        (root / "src" / "lirpf" / "2026" / "modulo.catala_en.md").write_text(MODULE_MAIN, encoding="utf-8")
        (root / "src" / "lirpf" / "2026" / "ruta.catala_en.md").write_text(MODULE_PATH, encoding="utf-8")
        (root / "src" / "lirpf" / "2026" / "ambiguo.catala_en.md").write_text(MODULE_AMBIGUOUS, encoding="utf-8")
        (root / "src" / "lirpf" / "2026" / "vacio.catala_en.md").write_text(MODULE_EMPTY, encoding="utf-8")
        (root / "src" / "lirpf" / "2026" / "inexistente.catala_en.md").write_text(
            MODULE_MISSING_PRECEPT, encoding="utf-8"
        )
        (root / "src" / "lirpf" / "tests" / "test_modulo.catala_en.md").write_text(TEST_MAIN, encoding="utf-8")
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
                    "source_effective_date": "2027-01-01",
                    "retrieved_at": "2026-12-10T08:00:00Z",
                },
                {
                    "id": "LEY_A_PRE2027",
                    "boe_id": "BOE-A-2020-0001",
                    "title": "Ley 1/2020, de 1 de enero, de prueba",
                    "tax_year": 2026,
                    "local_path": "sources/ley_a_pre2027.md",
                    "commit": COMMIT_B,
                    "sha256": _digest(self.root / "sources" / "ley_a_pre2027.md"),
                    "bytes": (self.root / "sources" / "ley_a_pre2027.md").stat().st_size,
                    "source_effective_date": "2026-11-26",
                    "snapshot_of": "LEY_A",
                    "use_for": ["Ley 1/2020 art. 24"],
                },
                {
                    "id": "LEY_B",
                    "boe_id": "BOE-A-2021-0002",
                    "title": "Ley 2/2021, de 1 de enero, de prueba",
                    "tax_year": 2026,
                    "local_path": "sources/ley_b.md",
                    "commit": COMMIT_C,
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

    def registry(self) -> normative_impact.Registry:
        return normative_impact.Registry(self.root / "_reg")

    def build(self, label: str) -> dict:
        registry = self.registry()
        snapshot = normative_impact.build_snapshot(self.root, label, registry)
        normative_impact.write_json(registry.snapshot_path(label), snapshot)
        registry.save_cache()
        return snapshot

    def edit_source(self, name: str, old: str, new: str) -> None:
        path = self.root / "sources" / name
        text = path.read_text(encoding="utf-8")
        assert old in text, f"no está en {name}: {old!r}"
        path.write_text(text.replace(old, new, 1), encoding="utf-8")
        self.write_manifest()


class RegistryTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.fixture = Fixture(self.root)


# ------------------------------------------------------------------ fechas


class DateTests(unittest.TestCase):
    """Ninguna fecha se deduce: se lee la que está escrita, en las formas que usa el BOE."""

    def test_iso_dates(self) -> None:
        found = normative_impact.find_dates("surte efectos desde 2027-01-01.")
        self.assertEqual([item["fecha"] for item in found], ["2027-01-01"])

    def test_long_dates(self) -> None:
        found = normative_impact.find_dates("con efectos desde el 1 de enero de 2027")
        self.assertEqual([item["fecha"] for item in found], ["2027-01-01"])
        self.assertEqual(found[0]["texto"], "1 de enero de 2027")

    def test_short_dates(self) -> None:
        found = normative_impact.find_dates("redacción vigente a 31-12-2012")
        self.assertEqual([item["fecha"] for item in found], ["2012-12-31"])

    def test_impossible_dates_are_rejected(self) -> None:
        self.assertEqual(normative_impact.find_dates("31 de febrero de 2027"), [])
        self.assertEqual(normative_impact.find_dates("31-02-2027"), [])

    def test_iso_parse_requires_a_real_date(self) -> None:
        self.assertEqual(normative_impact.parse_iso_date("2027-01-01"), "2027-01-01")
        self.assertIsNone(normative_impact.parse_iso_date("2027-13-01"))
        self.assertIsNone(normative_impact.parse_iso_date("1 de enero de 2027"))
        self.assertIsNone(normative_impact.parse_iso_date(None))


# -------------------------------------------------------------- preceptos


class PreceptIndexTests(RegistryTestCase):
    def test_index_recognises_articles_and_provisions(self) -> None:
        extraction = normative_impact.extract_source(self.root / "sources" / "ley_a.md")
        keys = [precept["key"] for precept in extraction.precepts]
        self.assertEqual(keys, ["art-24", "art-25", "da-1", "df-unico"])

    def test_article_title_is_not_part_of_the_key(self) -> None:
        extraction = normative_impact.extract_source(self.root / "sources" / "ley_a.md")
        article = extraction.precepts[0]
        self.assertEqual(article["title"], "Parentesco.")
        self.assertEqual(normative_impact.precept_citation_label(article), "art. 24")

    def test_written_ordinals(self) -> None:
        self.assertEqual(normative_impact.parse_ordinal_words(["sexagesima", "primera"]), 61)
        self.assertEqual(normative_impact.parse_ordinal_words(["unica"]), 1)
        self.assertIsNone(normative_impact.parse_ordinal_words(["decimoctava", "rara"]))

    def test_source_without_headings_is_reported_as_such(self) -> None:
        flat = self.root / "sources" / "plano.md"
        flat.write_text("Texto sin encabezados, extraído de un PDF.\n", encoding="utf-8")
        extraction = normative_impact.extract_source(flat)
        self.assertEqual(extraction.structure, "sin_encabezados")
        self.assertEqual(extraction.precepts, [])
        motives = [warning["motivo"] for warning in extraction.warnings]
        self.assertIn("sin_indice_de_preceptos", motives)
        self.assertIn("sin_frontmatter", motives)

    def test_money_is_not_a_precept(self) -> None:
        citations = normative_impact.parse_citations("la cuantía de 150,00 euros del art. 24", 1)
        self.assertEqual([citation.key for citation in citations], ["art-24"])

    def test_article_lists_are_expanded(self) -> None:
        citations = normative_impact.parse_citations("arts. 24, 25 y 26", 1)
        self.assertEqual([citation.key for citation in citations], ["art-24", "art-25", "art-26"])

    def test_ranges_are_expanded(self) -> None:
        citations = normative_impact.parse_citations("arts. 24 a 26", 1)
        self.assertEqual([citation.key for citation in citations], ["art-24", "art-25", "art-26"])

    def test_provision_citations(self) -> None:
        citations = normative_impact.parse_citations("disposición adicional primera y DA 61.ª", 1)
        self.assertEqual([citation.key for citation in citations], ["da-1", "da-61"])


# ------------------------------------------------- publicación y vigencia


class PublicationVigenciaTests(RegistryTestCase):
    def test_publication_vigencia_and_effects_are_separate(self) -> None:
        snapshot = self.fixture.build("base")
        source = snapshot["sources"]["LEY_A"]
        self.assertEqual(source["publicacion"]["fecha"], "2020-01-10")
        self.assertEqual(source["publicacion"]["evidencia"], "frontmatter.publication_date")
        self.assertEqual(source["publicacion"]["enactment_date"], None)
        self.assertEqual(source["vigencia"]["fecha"], "2027-01-01")
        self.assertEqual(source["vigencia"]["evidencia"], "MANIFEST.source_effective_date")
        self.assertEqual(source["vigencia"]["entry_into_force"], "2020-01-11")
        self.assertEqual(source["notas"][0]["fecha"], "2027-01-01")
        self.assertEqual(source["notas"][0]["evidencia"], "fecha_en_la_nota")

    def test_retrieved_at_is_context_not_vigencia(self) -> None:
        snapshot = self.fixture.build("base")
        source = snapshot["sources"]["LEY_A"]
        self.assertEqual(source["contexto"]["retrieved_at"], "2026-12-10T08:00:00Z")
        self.assertNotIn("retrieved_at", source["vigencia"])
        self.assertNotIn("2026-12-10", json.dumps(source["vigencia"]))

    def test_note_without_date_is_not_dated(self) -> None:
        self.fixture.edit_source(
            "ley_a.md",
            "Esta modificación surte efectos desde el 1 de enero de 2027.",
            "Esta modificación surtirá efectos cuando se apruebe el reglamento.",
        )
        snapshot = self.fixture.build("sin-fecha")
        note = snapshot["sources"]["LEY_A"]["notas"][0]
        self.assertIsNone(note["fecha"])
        self.assertEqual(note["evidencia"], "nota_sin_fecha")

    def test_missing_dates_stay_null(self) -> None:
        self.fixture.edit_source("ley_a.md", 'last_updated: "2027-01-01"\n', "")
        manifestation = self.fixture.manifest()
        for entry in manifestation["norms"]:
            if entry["id"] == "LEY_A":
                entry.pop("source_effective_date", None)
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(manifestation, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        snapshot = self.fixture.build("sin-datos")
        source = snapshot["sources"]["LEY_A"]
        self.assertIsNone(source["vigencia"]["fecha"])
        self.assertEqual(source["vigencia"]["evidencia"], "sin_dato")

    def test_diverging_effective_dates_are_a_warning(self) -> None:
        manifestation = self.fixture.manifest()
        for entry in manifestation["norms"]:
            if entry["id"] == "LEY_A":
                entry["source_effective_date"] = "2026-01-01"
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(manifestation, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        snapshot = self.fixture.build("divergente")
        motives = [warning["motivo"] for warning in snapshot["sources"]["LEY_A"]["avisos"]]
        self.assertIn("vigencia_divergente", motives)


# ------------------------------------------------------------------ grafo


class GraphTests(RegistryTestCase):
    def edges(self, snapshot: dict) -> list[dict]:
        return snapshot["graph"]["edges"]

    def test_explicit_path_resolves_to_its_source(self) -> None:
        snapshot = self.fixture.build("base")
        keys = {(edge["from"], edge["to"], edge["confidence"]) for edge in self.edges(snapshot)}
        self.assertIn(("LEY_A#art-25", "module:Ruta", "ruta_explicita"), keys)

    def test_use_for_wins_over_the_main_entry(self) -> None:
        snapshot = self.fixture.build("base")
        keys = {(edge["from"], edge["confidence"]) for edge in self.edges(snapshot)}
        self.assertIn(("LEY_A_PRE2027#art-24", "use_for"), keys)
        self.assertNotIn(("LEY_A#art-24", "use_for"), keys)

    def test_field_comment_links_the_rule_not_just_the_module(self) -> None:
        snapshot = self.fixture.build("base")
        targets = {edge["to"] for edge in self.edges(snapshot) if edge["from"] == "LEY_A_PRE2027#art-24"}
        self.assertIn("rule:Modulo.Base.limit", targets)

    def test_test_file_links_its_citation_and_covers_the_scope(self) -> None:
        snapshot = self.fixture.build("base")
        edges = self.edges(snapshot)
        self.assertTrue(
            any(
                edge["from"] == "LEY_A_PRE2027#art-24"
                and edge["to"] == "test:src/lirpf/tests/test_modulo.catala_en.md"
                for edge in edges
            )
        )
        self.assertTrue(
            any(
                edge["kind"] == "cubre"
                and edge["from"] == "test:src/lirpf/tests/test_modulo.catala_en.md"
                and edge["to"] == "rule:Modulo.Base"
                for edge in edges
            )
        )

    def test_adr_links_the_article_it_documents(self) -> None:
        snapshot = self.fixture.build("base")
        self.assertTrue(
            any(
                edge["kind"] == "documenta"
                and edge["from"] == "adr:001"
                and edge["to"] == "LEY_A_PRE2027#art-24"
                for edge in self.edges(snapshot)
            )
        )

    def test_ambiguous_citation_is_explicit(self) -> None:
        snapshot = self.fixture.build("base")
        unresolved = snapshot["graph"]["unresolved"]
        ambiguous = [entry for entry in unresolved if entry["motivo"] == "fuente_ambigua"]
        self.assertTrue(ambiguous)
        self.assertTrue(all(entry["origen"].endswith("ambiguo.catala_en.md") for entry in ambiguous))
        self.assertIn("LEY_A", ambiguous[0]["detalle"])
        self.assertIn("LEY_B", ambiguous[0]["detalle"])

    def test_missing_source_is_explicit(self) -> None:
        snapshot = self.fixture.build("base")
        motives = {entry["motivo"] for entry in snapshot["graph"]["unresolved"]}
        self.assertIn("sin_fuente", motives)

    def test_precept_not_in_the_source_is_explicit(self) -> None:
        snapshot = self.fixture.build("base")
        missing = [
            entry
            for entry in snapshot["graph"]["unresolved"]
            if entry["motivo"] == "precepto_no_indexado" and entry["cita"] == "art. 999"
        ]
        self.assertEqual(len(missing), 1)
        self.assertIn("art-999", missing[0]["detalle"])

    def test_unresolved_entries_carry_evidence(self) -> None:
        snapshot = self.fixture.build("base")
        for entry in snapshot["graph"]["unresolved"]:
            self.assertTrue(entry["origen"])
            self.assertGreater(entry["linea"], 0)
            self.assertTrue(entry["cita"] is None or isinstance(entry["cita"], str))
            self.assertIn(
                entry["motivo"],
                {
                    "sin_fuente",
                    "fuente_ambigua",
                    "precepto_no_indexado",
                    "fuente_sin_indice",
                    "fuente_no_fijada",
                    "ordinal_no_interpretable",
                },
            )


# ------------------------------------------------------------------- diff


def apply_reform(fixture: Fixture) -> None:
    """Cambia el art. 24 publicado, su nota de efectos y la vigencia: una reforma de verdad."""
    fixture.edit_source(
        "ley_a.md",
        "El rendimiento neto total no podrá ser inferior al 10 por ciento del valor catastral.",
        "El rendimiento neto total no podrá ser inferior al 15 por ciento del valor catastral.",
    )
    fixture.edit_source(
        "ley_a.md",
        "Se modifica por el artículo 2.1 del Real Decreto-ley 9/2026",
        "Se modifica por el artículo 2.4 del Real Decreto-ley 11/2026, de 20 de diciembre.",
    )
    manifestation = fixture.manifest()
    for entry in manifestation["norms"]:
        if entry["id"] == "LEY_A":
            entry["source_effective_date"] = "2028-01-01"
            entry["commit"] = "d" * 40
            entry["source_updated_at"] = "2026-12-20T09:30:00Z"
    (fixture.root / "sources" / "MANIFEST.json").write_text(
        json.dumps(manifestation, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


class DiffTests(RegistryTestCase):
    def change_corpus(self) -> None:
        apply_reform(self.fixture)

    def test_identical_snapshots_have_no_changes(self) -> None:
        base = self.fixture.build("base")
        head = self.fixture.build("head")
        report = normative_impact.diff_snapshots(base, head)
        self.assertEqual(report["resumen"]["preceptos_modificados"], 0)
        self.assertEqual(report["resumen"]["fuentes_modificadas"], 0)
        self.assertEqual(report["efectos"], [])

    def test_changed_article_is_classified_in_the_three_buckets(self) -> None:
        base = self.fixture.build("base")
        self.change_corpus()
        head = self.fixture.build("head")
        report = normative_impact.diff_snapshots(base, head)

        changed = [item for item in report["preceptos"] if item["cambio"] == "modificacion"]
        self.assertEqual([item["precepto"] for item in changed], ["art-24"])
        self.assertEqual(changed[0]["clasificaciones"], ["vigencia", "efectos", "publicacion"])

        self.assertTrue(any(item["campo"] == "publicacion.commit" for item in report["publicacion"]))
        self.assertTrue(any(item["campo"] == "vigencia.fecha" for item in report["vigencia"]))
        effects = [item for item in report["efectos"] if item["cambio"] == "alta"]
        self.assertEqual(len(effects), 1)
        self.assertEqual(effects[0]["fecha"], "2027-01-01")
        self.assertEqual(effects[0]["precepto"], "art-24")
        self.assertEqual(effects[0]["evidencia"], "fecha_en_la_nota")

    def test_impact_lists_rules_tests_and_adr(self) -> None:
        base = self.fixture.build("base")
        self.change_corpus()
        head = self.fixture.build("head")
        report = normative_impact.diff_snapshots(base, head)
        rows = {row["articulo"]: row for row in report["impacto"]}
        self.assertIn("LEY_A#art-24", rows)
        self.assertIn("LEY_A_PRE2027#art-24", rows["LEY_A#art-24"]["articulos_equivalentes"])
        nodes = {link["nodo"] for link in rows["LEY_A#art-24"]["vinculos"]}
        self.assertIn("rule:Modulo.Base.limit", nodes)
        self.assertIn("test:src/lirpf/tests/test_modulo.catala_en.md", nodes)
        self.assertIn("adr:001", nodes)
        for link in rows["LEY_A#art-24"]["vinculos"]:
            self.assertIn("file", link["evidencia"])
            self.assertGreater(link["evidencia"]["line"], 0)

    def test_report_markdown_has_the_expected_sections(self) -> None:
        base = self.fixture.build("base")
        self.change_corpus()
        head = self.fixture.build("head")
        text = normative_impact.format_report_markdown(normative_impact.diff_snapshots(base, head))
        for heading in (
            "## 1. Publicación",
            "## 2. Vigencia",
            "## 3. Efectos",
            "## 4. Impacto posible",
            "## 5. Vínculos no resueltos",
        ):
            self.assertIn(heading, text)
        self.assertIn("`LEY_A#art-24`", text)
        self.assertIn("2027-01-01", text)
        self.assertIn("Ninguna fecha", text)

    def test_unresolved_links_are_present_in_the_report(self) -> None:
        base = self.fixture.build("base")
        self.change_corpus()
        head = self.fixture.build("head")
        report = normative_impact.diff_snapshots(base, head)
        self.assertGreater(report["vinculos_no_resueltos"]["total"], 0)
        self.assertIn("fuente_ambigua", report["vinculos_no_resueltos"]["por_motivo"])
        self.assertEqual(
            report["vinculos_no_resueltos"]["total"],
            len(report["vinculos_no_resueltos"]["entradas"]),
        )


# ------------------------------------------------------- incremental y CLI


class IncrementalAndCliTests(RegistryTestCase):
    def test_second_build_reuses_extractions(self) -> None:
        first = self.fixture.build("uno")
        self.assertEqual(first["incremental"]["fuentes_extraidas"], 3)
        self.assertEqual(first["incremental"]["fuentes_reutilizadas"], 0)
        second = self.fixture.build("dos")
        self.assertEqual(second["incremental"]["fuentes_extraidas"], 0)
        self.assertEqual(second["incremental"]["fuentes_reutilizadas"], 3)
        self.assertEqual(second["incremental"]["ficheros_analizados"], 0)
        self.assertEqual(first["graph"], second["graph"])

    def test_only_the_changed_source_is_extracted_again(self) -> None:
        self.fixture.build("uno")
        self.fixture.edit_source("ley_b.md", "20 por ciento", "25 por ciento")
        second = self.fixture.build("dos")
        self.assertEqual(second["incremental"]["fuentes_extraidas"], 1)
        self.assertEqual(second["incremental"]["fuentes_reutilizadas"], 2)

    def test_cli_build_refuses_to_overwrite(self) -> None:
        args = ["--root", str(self.root), "--registry-dir", str(self.root / "_reg"), "build", "--label", "uno"]
        self.assertEqual(normative_impact.main(args), 0)
        self.assertEqual(normative_impact.main(args), 2)
        self.assertEqual(normative_impact.main([*args, "--force"]), 0)

    def test_cli_diff_fail_on_impact(self) -> None:
        self.fixture.build("base")
        self.change_and_build("head")
        base_args = ["--root", str(self.root), "--registry-dir", str(self.root / "_reg"), "diff",
                     "--base", "base", "--head", "head", "--format", "json"]
        self.assertEqual(normative_impact.main(base_args), 0)
        self.assertEqual(normative_impact.main([*base_args, "--fail-on-impact"]), 1)

    def change_and_build(self, label: str) -> None:
        apply_reform(self.fixture)
        self.fixture.build(label)

    def test_cli_verify_detects_drift(self) -> None:
        self.fixture.build("base")
        verify = ["--root", str(self.root), "--registry-dir", str(self.root / "_reg"), "verify", "--snapshot", "base"]
        self.assertEqual(normative_impact.main(verify), 0)
        path = self.root / "sources" / "ley_b.md"
        path.write_text(path.read_text(encoding="utf-8") + "\nUn párrafo nuevo.\n", encoding="utf-8")
        self.assertEqual(normative_impact.main(verify), 1)

    def test_cli_show_article(self) -> None:
        self.fixture.build("base")
        args = [
            "--root", str(self.root), "--registry-dir", str(self.root / "_reg"), "show",
            "--snapshot", "base", "--article", "LEY_A_PRE2027#art-24", "--json",
        ]
        self.assertEqual(normative_impact.main(args), 0)

    def test_cli_list(self) -> None:
        self.fixture.build("base")
        args = ["--root", str(self.root), "--registry-dir", str(self.root / "_reg"), "list", "--json"]
        self.assertEqual(normative_impact.main(args), 0)


class SnapshotIntegrityTests(RegistryTestCase):
    """Etiqueta sin traversal, escritura atómica y huella del propio contenido."""

    def test_una_etiqueta_con_ruta_se_rechaza(self) -> None:
        for label in ("../fuera", "/tmp/fuera", "a/b", "..", "", ".oculto"):
            with self.subTest(label=label):
                with self.assertRaises(SystemExit):
                    normative_impact.validate_label(label)

    def test_la_etiqueta_valida_no_sale_del_registro(self) -> None:
        registry = normative_impact.Registry(self.root / "_reg")
        path = registry.snapshot_path("2026-12-14")
        self.assertEqual(path.parent, self.root / "_reg" / "snapshots")
        with self.assertRaises(SystemExit):
            registry.snapshot_path("../../escritura")

    def test_cli_build_rechaza_la_etiqueta_con_traversal(self) -> None:
        args = ["--root", str(self.root), "--registry-dir", str(self.root / "_reg"), "build",
                "--label", "../fuera"]
        with self.assertRaises(SystemExit) as caught:
            normative_impact.main(args)
        self.assertNotEqual(caught.exception.code, 0)
        self.assertFalse((self.root / "fuera.json").exists())

    def test_la_instantanea_lleva_su_huella_y_se_verifica(self) -> None:
        snapshot = self.fixture.build("base")
        self.assertEqual(snapshot["content_sha256"], normative_impact.snapshot_digest(snapshot))
        path = self.root / "_reg" / "snapshots" / "base.json"
        stored = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(stored["content_sha256"], snapshot["content_sha256"])

    def test_un_fichero_editado_no_carga(self) -> None:
        snapshot = self.fixture.build("base")
        path = self.root / "_reg" / "snapshots" / "base.json"
        payload = json.loads(path.read_text(encoding="utf-8"))
        payload["sources"] = {}
        path.write_text(json.dumps(payload), encoding="utf-8")
        registry = normative_impact.Registry(self.root / "_reg")
        with self.assertRaises(SystemExit) as caught:
            registry.load("base")
        self.assertIn("huella", str(caught.exception))

    def test_la_escritura_es_atomica(self) -> None:
        target = self.root / "atomico.json"
        normative_impact.write_json(target, {"a": 1})
        self.assertEqual(json.loads(target.read_text(encoding="utf-8")), {"a": 1})
        # No queda ningún temporal al lado del fichero.
        leftovers = [p.name for p in target.parent.iterdir() if p.name.endswith(".tmp")]
        self.assertEqual(leftovers, [])

    def test_una_escritura_fallida_no_deja_temporal(self) -> None:
        target = self.root / "fallo.json"
        with self.assertRaises(TypeError):
            normative_impact.write_json(target, {"a": {1, 2}})  # un `set` no es serializable
        leftovers = [p.name for p in target.parent.iterdir() if p.name.endswith(".tmp")]
        self.assertEqual(leftovers, [])
        self.assertFalse(target.exists())


if __name__ == "__main__":
    unittest.main()
