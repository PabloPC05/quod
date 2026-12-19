"""Tests de `scripts/lg_monitor.py` (LG19: monitor de cambios normativos frente al MANIFEST).

Se ejecutan sin red y sin Catala. El repo es de juguete —dos leyes, su instantánea `pre2027` y una
fuente foral sin encabezados— y las llamadas HTTP se inyectan con un transporte falso, así que los
tests fijan el comportamiento sin depender de GitHub ni de `sources/` de verdad.

Lo que fijan estos tests:

1. **El contrato del evento**: las ocho claves, `kind: "monitor"`, `null` donde falta el dato,
   `evidence` como lista de cadenas y `payload` como objeto con su `key` de identidad.
2. **La detección**: cambio de artículo (alta, baja, modificación), de commit, de vigencia, de
   publicación, de fichero foral, deriva local, alta/baja de fuente y ambigüedad de BOE ID.
3. **El descubrimiento**: filtros, paginación, caché con TTL, reintentos, modo offline, commit y
   blob del catálogo, y el área de candidatos con verificación de huellas.
4. **La preservación**: baseline incremental, instantáneas inmutables con `content_sha256` y las
   fuentes forales sin índice de preceptos.
5. **La CLI**: JSON por stdout, escritura solo en el estado derivado y códigos de salida.
"""

from __future__ import annotations

import hashlib
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_monitor  # noqa: E402
import normative_impact  # noqa: E402

COMMIT_A = "a" * 40
COMMIT_B = "b" * 40
COMMIT_C = "c" * 40
COMMIT_D = "d" * 40
COMMIT_E = "e" * 40

LEY_A = """---
title: "Ley 1/2020, de 1 de enero, de prueba"
identifier: "BOE-A-2020-0001"
publication_date: "2020-01-10"
last_updated: "2027-01-01"
entry_into_force: "2020-01-11"
status: "in_force"
---

# Ley 1/2020, de 1 de enero, de prueba

###### Artículo 24. Parentesco.

El rendimiento neto total no podrá ser inferior al 10 por ciento del valor catastral.

> <small>Se modifica por el artículo 2.1 del Real Decreto-ley 9/2026. Esta modificación surte efectos desde el 1 de enero de 2027.</small>

###### Artículo 25. Otro precepto.

Texto del artículo 25, sin notas de consolidación.
"""

LEY_A_PRE2027 = """---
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
"""

FORAL = """---
title: "Norma Foral 13/2013, de 5 de diciembre, de prueba"
last_updated: "2026-11-11"
status: "in_force"
---

# Norma Foral 13/2013, de 5 de diciembre, de prueba

Texto consolidado extraído de un PDF oficial, sin encabezados de precepto.

La base imponible se reduce en 1.000 euros.
"""

NEW_NOTE = (
    "> <small>Se modifica por el artículo 3 del Real Decreto-ley 77/2028. "
    "Esta modificación surte efectos desde el 1 de enero de 2029.</small>\n"
)


def digest_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def digest(path: Path) -> str:
    return digest_bytes(path.read_bytes())


class Fixture:
    """Repo mínimo: dos leyes (con su instantánea pre2027) y una fuente foral sin BOE ID."""

    def __init__(self, root: Path) -> None:
        self.root = root
        (root / "sources").mkdir(parents=True)
        (root / "sources" / "ley_a.md").write_text(LEY_A, encoding="utf-8")
        (root / "sources" / "ley_a_pre2027.md").write_text(LEY_A_PRE2027, encoding="utf-8")
        (root / "sources" / "foral.md").write_text(FORAL, encoding="utf-8")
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
                    "sha256": digest(self.root / "sources" / "ley_a.md"),
                    "bytes": (self.root / "sources" / "ley_a.md").stat().st_size,
                    "source_updated_at": "2026-11-25T11:55:41Z",
                    "source_effective_date": "2027-01-01",
                },
                {
                    "id": "LEY_A_PRE2027",
                    "boe_id": "BOE-A-2020-0001",
                    "title": "Ley 1/2020, de 1 de enero, de prueba",
                    "tax_year": 2026,
                    "local_path": "sources/ley_a_pre2027.md",
                    "commit": COMMIT_B,
                    "sha256": digest(self.root / "sources" / "ley_a_pre2027.md"),
                    "bytes": (self.root / "sources" / "ley_a_pre2027.md").stat().st_size,
                    "source_effective_date": "2026-11-26",
                    "snapshot_of": "LEY_A",
                    "use_for": ["Ley 1/2020 art. 24"],
                },
                {
                    "id": "FORAL_13_2013",
                    "title": "Norma Foral 13/2013, de 5 de diciembre, de prueba",
                    "tax_year": 2026,
                    "local_path": "sources/foral.md",
                    "commit": COMMIT_C,
                    "sha256": digest(self.root / "sources" / "foral.md"),
                    "bytes": (self.root / "sources" / "foral.md").stat().st_size,
                    "source_kind": "foral_official_pdf",
                },
            ],
        }

    def write_manifest(self, manifest: dict | None = None) -> None:
        payload = manifest if manifest is not None else self.manifest()
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    def paths(self, state: str = "state") -> lg_monitor.Paths:
        return lg_monitor.resolve_paths(self.root, state)

    def edit(self, name: str, old: str, new: str) -> None:
        path = self.root / "sources" / name
        text = path.read_text(encoding="utf-8")
        assert old in text, f"no está en {name}: {old!r}"
        path.write_text(text.replace(old, new, 1), encoding="utf-8")
        self.write_manifest()

    def write_baseline(self, label: str = "base", state: str = "state") -> dict:
        paths = self.paths(state)
        manifest = lg_monitor.load_manifest(self.root)
        document = lg_monitor.build_view(self.root, manifest, label)
        lg_monitor.write_baseline(paths, document)
        return document

    def run(self, events: list[dict] | None = None, state: str = "state") -> list[dict]:
        return lg_monitor.run(self.root, events or [], state_dir=self.paths(state).state)


class FakeTransport:
    """Transporte HTTP falso: rutas por subcadena y una cola de fallos previstos."""

    def __init__(self, routes: dict | None = None, failures: list | None = None) -> None:
        self.routes = routes or {}
        self.failures = list(failures or [])
        self.calls: list[str] = []

    def __call__(self, url: str, headers: dict, timeout: float) -> tuple[int, bytes]:
        self.calls.append(url)
        if self.failures:
            return self.failures.pop(0)
        for needle, response in self.routes.items():
            if needle in url:
                status, body = response
                return status, body if isinstance(body, bytes) else json.dumps(body).encode("utf-8")
        return 404, b""


def codes(events: list[dict]) -> list[str]:
    return [event["payload"]["code"] for event in events]


def by_code(events: list[dict], code: str) -> list[dict]:
    return [event for event in events if event["payload"]["code"] == code]


class MonitorTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.fixture = Fixture(self.root)

    def client(self, **kwargs) -> lg_monitor.HttpClient:
        options = {
            "cache_dir": self.fixture.paths().http_cache,
            "transport": FakeTransport(),
            "retries": 2,
            "backoff": 0.0,
            "sleep": lambda _seconds: None,
            "now": lambda: 1000.0,
        }
        options.update(kwargs)
        return lg_monitor.HttpClient(**options)


# ------------------------------------------------------------------- contrato


class ContractTests(MonitorTestCase):
    def test_los_eventos_cumplen_el_contrato(self) -> None:
        events = self.fixture.run()
        self.assertTrue(events)
        for event in events:
            self.assertEqual(lg_monitor.validate_event(event), [], event)
            self.assertEqual(event["kind"], "monitor")
            self.assertTrue(event["evidence"])
            self.assertIn("key", event["payload"])
        self.assertTrue(by_code(events, "cobertura"))

    def test_run_es_offline_y_no_escribe(self) -> None:
        before = {path.name: digest(path) for path in (self.root / "sources").glob("*.md")}
        events = self.fixture.run()
        after = {path.name: digest(path) for path in (self.root / "sources").glob("*.md")}
        self.assertEqual(before, after)
        self.assertFalse(self.fixture.paths().state.exists())
        self.assertTrue(events)

    def test_run_no_muta_la_lista_de_entrada(self) -> None:
        previous = [{"payload": {"key": "x"}}]
        snapshot = json.loads(json.dumps(previous))
        self.fixture.run(previous)
        self.assertEqual(previous, snapshot)

    def test_deduplica_por_identidad(self) -> None:
        first = self.fixture.run()
        second = self.fixture.run(first)
        self.assertEqual(second, [])

    def test_ignora_eventos_previos_mal_formados(self) -> None:
        events = self.fixture.run([{"sin": "claves"}, {"payload": {"key": 7}}])
        self.assertTrue(events)
        for event in events:
            self.assertEqual(lg_monitor.validate_event(event), [])

    def test_el_orden_es_estable(self) -> None:
        self.fixture.write_baseline()
        self.fixture.edit("ley_a.md", "10 por ciento", "11 por ciento")
        self.fixture.edit("ley_a.md", "Texto del artículo 25", "Texto nuevo del artículo 25")
        first = self.fixture.run()
        order = [(item["payload"]["code"], item["article"] or "") for item in first]
        self.assertEqual(order, sorted(order))
        self.assertEqual(lg_monitor.run(self.root, [], state_dir=self.fixture.paths().state), first)


# ------------------------------------------------------------ baseline y foto


class BaselineTests(MonitorTestCase):
    def test_sin_baseline_solo_deja_constancia(self) -> None:
        events = self.fixture.run()
        self.assertEqual(sorted(set(codes(events))), ["cobertura", "manifiesto_sin_pin"])
        coverage = sorted(event["payload"]["coverage"] for event in by_code(events, "cobertura"))
        self.assertEqual(coverage, ["sin_baseline", "sin_catalogo"])
        for event in by_code(events, "cobertura"):
            self.assertFalse(event["review_required"])
            self.assertIsNone(event["boe_id"])

    def test_el_baseline_preserva_las_fuentes_forales(self) -> None:
        document = self.fixture.write_baseline()
        self.assertEqual(document["manifest"]["forales"], ["FORAL_13_2013"])
        self.assertEqual(document["manifest"]["normas"], 3)
        foral = document["sources"]["FORAL_13_2013"]
        self.assertIsNone(foral["boe_id"])
        self.assertEqual(foral["estructura"], "sin_encabezados")
        self.assertEqual(foral["preceptos"], [])
        self.assertEqual(
            [aviso["motivo"] for aviso in foral["avisos"]], ["sin_indice_de_preceptos"]
        )

    def test_el_baseline_lleva_su_huella_y_se_verifica(self) -> None:
        document = self.fixture.write_baseline()
        self.assertEqual(document["content_sha256"], normative_impact.snapshot_digest(document))
        stored = json.loads(self.fixture.paths().baseline.read_text(encoding="utf-8"))
        self.assertEqual(stored["content_sha256"], document["content_sha256"])
        stored["sources"] = {}
        self.fixture.paths().baseline.write_text(json.dumps(stored), encoding="utf-8")
        with self.assertRaises(lg_monitor.MonitorError):
            lg_monitor.load_baseline(self.fixture.paths())

    def test_el_baseline_es_incremental(self) -> None:
        manifest = lg_monitor.load_manifest(self.root)
        first = lg_monitor.build_view(self.root, manifest, "uno")
        self.assertEqual(first["incremental"], {"fuentes_reutilizadas": 0, "fuentes_extraidas": 3})
        second = lg_monitor.build_view(self.root, manifest, "dos", previous=first)
        self.assertEqual(second["incremental"], {"fuentes_reutilizadas": 3, "fuentes_extraidas": 0})
        self.assertEqual(first["sources"], second["sources"])

    def test_una_fuente_ausente_se_declara_y_no_desaparece(self) -> None:
        (self.root / "sources" / "foral.md").unlink()
        document = self.fixture.write_baseline()
        self.assertEqual(
            document["missing"], [{"id": "FORAL_13_2013", "motivo": "fichero_ausente", "local_path": "sources/foral.md"}]
        )

    def test_sin_cambios_tras_el_baseline(self) -> None:
        self.fixture.write_baseline()
        events = self.fixture.run()
        self.assertEqual(by_code(events, "cambio_articulo"), [])
        self.assertEqual(by_code(events, "cambio_fichero"), [])


# ------------------------------------------------------------------ artículos


class ArticleChangeTests(MonitorTestCase):
    def test_articulo_modificado(self) -> None:
        self.fixture.write_baseline()
        self.fixture.edit("ley_a.md", "10 por ciento", "12 por ciento")
        events = self.fixture.run()
        changes = by_code(events, "cambio_articulo")
        self.assertEqual(len(changes), 1)
        event = changes[0]
        self.assertEqual(event["article"], "art-24")
        self.assertEqual(event["boe_id"], "BOE-A-2020-0001")
        self.assertEqual(event["tax_year"], 2026)
        self.assertEqual(event["source_commit"], COMMIT_A)
        self.assertTrue(event["review_required"])
        self.assertEqual(event["payload"]["change"], "modificacion")
        self.assertEqual(event["payload"]["scope"], "manifiesto")
        self.assertIn("publicacion", event["payload"]["clasificaciones"])
        self.assertTrue(any("sha256 del precepto" in line for line in event["evidence"]))
        self.assertTrue(any("sources/MANIFEST.json" in line for line in event["evidence"]))

    def test_articulo_con_nota_de_efectos_nueva(self) -> None:
        self.fixture.write_baseline()
        self.fixture.edit("ley_a.md", "10 por ciento", "12 por ciento")
        self.fixture.edit(
            "ley_a.md",
            "Texto del artículo 25, sin notas de consolidación.",
            "Texto del artículo 25, sin notas de consolidación.\n\n" + NEW_NOTE.strip(),
        )
        events = self.fixture.run()
        art25 = [item for item in by_code(events, "cambio_articulo") if item["article"] == "art-25"]
        self.assertEqual(len(art25), 1)
        self.assertIn("efectos", art25[0]["payload"]["clasificaciones"])
        self.assertEqual(art25[0]["payload"]["efectos_con_fecha"], ["2029-01-01"])
        self.assertTrue(any("efectos con fecha: 2029-01-01" in line for line in art25[0]["evidence"]))

    def test_articulo_nuevo_y_articulo_eliminado(self) -> None:
        self.fixture.write_baseline()
        self.fixture.edit(
            "ley_a.md",
            "###### Artículo 25. Otro precepto.\n\nTexto del artículo 25, sin notas de consolidación.",
            "###### Artículo 26. Nuevo precepto.\n\nTexto del artículo 26.",
        )
        events = self.fixture.run()
        changes = {item["article"]: item["payload"]["change"] for item in by_code(events, "cambio_articulo")}
        self.assertEqual(changes.get("art-25"), "baja")
        self.assertEqual(changes.get("art-26"), "alta")

    def test_cambio_fuera_de_precepto_se_informa_a_nivel_de_fichero(self) -> None:
        self.fixture.write_baseline()
        self.fixture.edit(
            "ley_a.md",
            "# Ley 1/2020, de 1 de enero, de prueba\n",
            "# Ley 1/2020, de 1 de enero, de prueba\n\nPárrafo nuevo en la presentación.\n",
        )
        events = self.fixture.run()
        self.assertEqual(by_code(events, "cambio_articulo"), [])
        files = by_code(events, "cambio_fichero")
        self.assertEqual(len(files), 1)
        self.assertIsNone(files[0]["article"])
        self.assertEqual(files[0]["payload"]["structure"], "con_encabezados")

    def test_nota_de_efectos_fuera_de_precepto(self) -> None:
        self.fixture.write_baseline()
        self.fixture.edit(
            "ley_a.md",
            "# Ley 1/2020, de 1 de enero, de prueba\n",
            "# Ley 1/2020, de 1 de enero, de prueba\n\n> <small>Téngase en cuenta la disposición transitoria.</small>\n",
        )
        events = self.fixture.run()
        notes = by_code(events, "nota_efectos")
        self.assertEqual(len(notes), 1)
        self.assertIsNone(notes[0]["article"])
        self.assertIsNone(notes[0]["payload"]["notes"][0]["fecha"])


# --------------------------------------------------- commit, vigencia y foral


class MetadataChangeTests(MonitorTestCase):
    def test_cambio_de_commit_sin_cambio_de_texto(self) -> None:
        self.fixture.write_baseline()
        self.fixture.write_manifest(
            {
                **(self.fixture.manifest()),
                "norms": [
                    {**entry, "commit": COMMIT_D} if entry["id"] == "LEY_A" else entry
                    for entry in self.fixture.manifest()["norms"]
                ],
            }
        )
        events = self.fixture.run()
        self.assertEqual(by_code(events, "cambio_articulo"), [])
        commits = by_code(events, "cambio_commit")
        self.assertEqual(len(commits), 1)
        self.assertEqual(commits[0]["payload"]["commit_before"], COMMIT_A)
        self.assertEqual(commits[0]["payload"]["commit_after"], COMMIT_D)
        self.assertEqual(commits[0]["source_commit"], COMMIT_D)
        self.assertEqual(by_code(events, "cambio_publicacion"), [])

    def test_cambio_de_vigencia(self) -> None:
        self.fixture.write_baseline()
        self.fixture.write_manifest(
            {
                **(self.fixture.manifest()),
                "norms": [
                    {**entry, "source_effective_date": "2028-01-01"} if entry["id"] == "LEY_A" else entry
                    for entry in self.fixture.manifest()["norms"]
                ],
            }
        )
        events = self.fixture.run()
        vigencia = by_code(events, "cambio_vigencia")
        self.assertEqual(len(vigencia), 1)
        self.assertIsNone(vigencia[0]["article"])
        self.assertTrue(vigencia[0]["payload"]["fields"])
        self.assertEqual(vigencia[0]["payload"]["fields"][0]["despues"], "2028-01-01")

    def test_cambio_de_publicacion(self) -> None:
        self.fixture.write_baseline()
        self.fixture.edit("ley_a.md", 'publication_date: "2020-01-10"', 'publication_date: "2020-01-11"')
        events = self.fixture.run()
        publication = by_code(events, "cambio_publicacion")
        self.assertEqual(len(publication), 1)
        self.assertEqual(publication[0]["payload"]["fields"][0]["despues"], "2020-01-11")

    def test_foral_cambia_a_nivel_de_fichero(self) -> None:
        self.fixture.write_baseline()
        self.fixture.edit("foral.md", "1.000 euros", "2.000 euros")
        events = self.fixture.run()
        files = by_code(events, "cambio_fichero")
        self.assertEqual(len(files), 1)
        event = files[0]
        self.assertIsNone(event["boe_id"])
        self.assertIsNone(event["article"])
        self.assertTrue(event["review_required"])
        self.assertEqual(event["payload"]["structure"], "sin_encabezados")
        self.assertTrue(any("extracción de PDF foral" in line for line in event["evidence"]))

    def test_deriva_local(self) -> None:
        manifest = self.fixture.manifest()
        manifest["norms"][0]["sha256"] = "0" * 64
        self.fixture.write_manifest(manifest)
        self.fixture.write_baseline()
        events = self.fixture.run()
        drift = by_code(events, "deriva_local")
        self.assertEqual(len(drift), 1)
        self.assertEqual(drift[0]["payload"]["declared_sha256"], "0" * 64)
        self.assertEqual(drift[0]["payload"]["local_sha256"], digest(self.root / "sources" / "ley_a.md"))

    def test_alta_y_baja_de_fuente(self) -> None:
        self.fixture.write_baseline()
        manifest = self.fixture.manifest()
        manifest["norms"] = [entry for entry in manifest["norms"] if entry["id"] != "FORAL_13_2013"]
        manifest["norms"].append(
            {
                "id": "LEY_E",
                "boe_id": "BOE-A-2024-0005",
                "title": "Ley 5/2024, de prueba",
                "tax_year": 2026,
                "local_path": "sources/ley_e.md",
                "commit": COMMIT_E,
            }
        )
        (self.root / "sources" / "ley_e.md").write_text(LEY_A.replace("1/2020", "5/2024"), encoding="utf-8")
        manifest["norms"][-1]["sha256"] = digest(self.root / "sources" / "ley_e.md")
        self.fixture.write_manifest(manifest)
        events = self.fixture.run()
        altas = by_code(events, "alta_fuente")
        bajas = by_code(events, "baja_fuente")
        self.assertEqual([item["payload"]["entry_id"] for item in altas], ["LEY_E"])
        self.assertEqual(altas[0]["boe_id"], "BOE-A-2024-0005")
        self.assertEqual([item["payload"]["entry_id"] for item in bajas], ["FORAL_13_2013"])
        self.assertIsNone(bajas[0]["boe_id"])

    def test_ambiguedad_de_boe_id(self) -> None:
        manifest = self.fixture.manifest()
        manifest["norms"].append(
            {
                "id": "LEY_A_COPIA",
                "boe_id": "BOE-A-2020-0001",
                "title": "Ley 1/2020 (copia sin snapshot_of)",
                "tax_year": 2026,
                "local_path": "sources/ley_a.md",
                "commit": COMMIT_A,
            }
        )
        self.fixture.write_manifest(manifest)
        events = self.fixture.run()
        ambiguedades = by_code(events, "ambiguedad_fuente")
        self.assertTrue(ambiguedades)
        self.assertTrue(
            any(item["payload"]["reason"] == "varias_fuentes_principales" for item in ambiguedades)
        )
        # La instantánea declarada no genera ambigüedad: el repo de juguete ya tiene una.
        self.assertFalse(
            any(item["payload"]["entry_id"] == "LEY_A_PRE2027" for item in ambiguedades)
        )

    def test_instantanea_que_declara_un_principal_inexistente(self) -> None:
        manifest = self.fixture.manifest()
        manifest["norms"][1]["snapshot_of"] = "NO_EXISTE"
        self.fixture.write_manifest(manifest)
        events = self.fixture.run()
        self.assertTrue(
            any(
                item["payload"]["reason"] == "instantanea_sin_principal"
                for item in by_code(events, "ambiguedad_fuente")
            )
        )


# ---------------------------------------------------------------- catálogo


class CatalogTests(MonitorTestCase):
    def test_filtros(self) -> None:
        entries = [
            {"boe_id": "BOE-A-2020-0001", "path": "es/7f/BOE-A-2020-0001.md", "prefix": "es"},
            {"boe_id": "BON-n-2008-90013", "path": "es-nc/4c/BON-n-2008-90013.md", "prefix": "es-nc"},
        ]
        self.assertEqual(len(lg_monitor.filter_catalog(entries, lg_monitor.CatalogFilters())), 2)
        solo_boe_a = lg_monitor.CatalogFilters(boe_id_prefixes=("BOE-A-",))
        self.assertEqual(len(lg_monitor.filter_catalog(entries, solo_boe_a)), 1)
        solo_navarra = lg_monitor.CatalogFilters(prefixes=("es-nc",))
        self.assertEqual([item["boe_id"] for item in lg_monitor.filter_catalog(entries, solo_navarra)], [
            "BON-n-2008-90013"
        ])
        con_regex = lg_monitor.CatalogFilters(include_regex=r"^es/[0-9a-f]{2}/BOE-A-")
        self.assertEqual(len(lg_monitor.filter_catalog(entries, con_regex)), 1)
        excluyente = lg_monitor.CatalogFilters(exclude_regex="BON-")
        self.assertEqual(len(lg_monitor.filter_catalog(entries, excluyente)), 1)

    def test_filtro_con_regex_invalida(self) -> None:
        with self.assertRaises(lg_monitor.MonitorError):
            lg_monitor.CatalogFilters.from_config({"filters": {"include_regex": "([a-"}})

    def test_paginacion(self) -> None:
        base = lg_monitor._api_url("legalize-dev/legalize-es", "es")
        routes = {
            f"{base}?ref=main&per_page=2&page=1": (200, [{"type": "file", "name": "a.md"}] * 2),
            f"{base}?ref=main&per_page=2&page=2": (200, [{"type": "file", "name": "b.md"}] * 2),
            f"{base}?ref=main&per_page=2&page=3": (200, [{"type": "file", "name": "c.md"}]),
        }
        client = self.client(transport=FakeTransport(routes))
        entries, pages, truncated = lg_monitor.list_directory(
            client, "legalize-dev/legalize-es", "es", "main", page_size=2, max_pages=5
        )
        self.assertEqual(len(entries), 5)
        self.assertEqual(pages, 3)
        self.assertFalse(truncated)

    def test_paginacion_truncada(self) -> None:
        base = lg_monitor._api_url("legalize-dev/legalize-es", "es")
        routes = {
            f"{base}?ref=main&per_page=2&page=1": (200, [{"type": "file", "name": "a.md"}] * 2),
            f"{base}?ref=main&per_page=2&page=2": (200, [{"type": "file", "name": "b.md"}] * 2),
        }
        client = self.client(transport=FakeTransport(routes))
        entries, pages, truncated = lg_monitor.list_directory(
            client, "legalize-dev/legalize-es", "es", "main", page_size=2, max_pages=2
        )
        self.assertEqual(len(entries), 4)
        self.assertEqual(pages, 2)
        self.assertTrue(truncated)

    def test_cache_evita_la_segunda_peticion(self) -> None:
        transport = FakeTransport({"contents/es": (200, [{"type": "dir", "path": "es/7f"}])})
        client = self.client(transport=transport)
        url = lg_monitor._api_url("legalize-dev/legalize-es", "es") + "?ref=main&per_page=100&page=1"
        client.get_json(url)
        client.get_json(url)
        self.assertEqual(len(transport.calls), 1)

    def test_cache_caducada_se_vuelve_a_pedir(self) -> None:
        clock = {"now": 1000.0}
        transport = FakeTransport({"contents/es": (200, [{"type": "dir", "path": "es/7f"}])})
        client = self.client(transport=transport, now=lambda: clock["now"], cache_ttl=10.0)
        url = lg_monitor._api_url("legalize-dev/legalize-es", "es") + "?ref=main&per_page=100&page=1"
        client.get_json(url)
        clock["now"] = 1020.0
        client.get_json(url)
        self.assertEqual(len(transport.calls), 2)

    def test_offline_usa_la_cache_caducada(self) -> None:
        clock = {"now": 1000.0}
        transport = FakeTransport({"contents/es": (200, [{"type": "dir", "path": "es/7f"}])})
        client = self.client(transport=transport, now=lambda: clock["now"], cache_ttl=10.0)
        url = lg_monitor._api_url("legalize-dev/legalize-es", "es") + "?ref=main&per_page=100&page=1"
        client.get_json(url)
        clock["now"] = 2000.0
        offline = self.client(offline=True, transport=FakeTransport(), now=lambda: clock["now"])
        self.assertEqual(offline.get_json(url), [{"type": "dir", "path": "es/7f"}])

    def test_offline_sin_cache_falla(self) -> None:
        client = self.client(offline=True)
        with self.assertRaises(lg_monitor.OfflineError):
            client.get_bytes("https://api.github.com/repos/x/y/contents/es")

    def test_reintentos_ante_5xx(self) -> None:
        transport = FakeTransport(failures=[(503, b""), (502, b""), (200, b'{"ok": true}')])
        client = self.client(transport=transport)
        self.assertEqual(client.get_json("https://api.github.com/repos/x/y"), {"ok": True})
        self.assertEqual(len(transport.calls), 3)

    def test_404_no_se_reintenta(self) -> None:
        transport = FakeTransport(failures=[(404, b"")])
        client = self.client(transport=transport)
        with self.assertRaises(lg_monitor.CatalogError):
            client.get_bytes("https://api.github.com/repos/x/y")
        self.assertEqual(len(transport.calls), 1)

    def test_reintentos_agotados(self) -> None:
        transport = FakeTransport(failures=[(500, b""), (500, b""), (500, b"")])
        client = self.client(transport=transport, retries=2)
        with self.assertRaises(lg_monitor.CatalogError):
            client.get_bytes("https://api.github.com/repos/x/y")
        self.assertEqual(len(transport.calls), 3)

    def test_fetch_catalog_pagina_y_filtra(self) -> None:
        repo = "legalize-dev/legalize-es"
        routes = {
            f"/repos/{repo}/commits/main": (200, {"sha": COMMIT_D}),
            lg_monitor._api_url(repo, "es") + "?ref=main&per_page=100&page=1": (
                200,
                [{"type": "dir", "path": "es/7f", "name": "7f"}],
            ),
            lg_monitor._api_url(repo, "es/7f") + "?ref=main&per_page=100&page=1": (
                200,
                [
                    {"type": "file", "name": "BOE-A-2020-0001.md", "path": "es/7f/BOE-A-2020-0001.md", "sha": "blob1", "size": 10},
                    {"type": "file", "name": "LEEME.txt", "path": "es/7f/LEEME.txt", "sha": "blob2", "size": 1},
                ],
            ),
            lg_monitor._api_url(repo, "es-nc") + "?ref=main&per_page=100&page=1": (
                200,
                [{"type": "dir", "path": "es-nc/4c", "name": "4c"}],
            ),
            lg_monitor._api_url(repo, "es-nc/4c") + "?ref=main&per_page=100&page=1": (
                200,
                [{"type": "file", "name": "BON-n-2008-90013.md", "path": "es-nc/4c/BON-n-2008-90013.md", "sha": "blob3", "size": 20}],
            ),
        }
        config = lg_monitor._deep_merge(
            lg_monitor.DEFAULT_CONFIG,
            {"catalog": {"prefixes": ["es", "es-nc"]}, "filters": {"boe_id_prefixes": ["BOE-A-"]}},
        )
        client = self.client(transport=FakeTransport(routes))
        catalog = lg_monitor.fetch_catalog(
            self.root, self.fixture.paths(), config, client, repo=repo, ref="main"
        )
        self.assertEqual([entry["boe_id"] for entry in catalog["entries"]], ["BOE-A-2020-0001"])
        self.assertEqual(catalog["entries"][0]["raw_url"], f"{lg_monitor.RAW}/{repo}/{COMMIT_D}/es/7f/BOE-A-2020-0001.md")
        self.assertEqual(catalog["source_commit"], COMMIT_D)
        self.assertEqual(catalog["filters"]["boe_id_prefixes"], ["BOE-A-"])
        self.assertEqual(catalog["pages"], 4)
        self.assertFalse(catalog["truncated"])

    def test_fetch_catalog_con_limite(self) -> None:
        repo = "legalize-dev/legalize-es"
        routes = {
            f"/repos/{repo}/commits/main": (200, {"sha": COMMIT_D}),
            lg_monitor._api_url(repo, "es") + "?ref=main&per_page=100&page=1": (
                200,
                [{"type": "dir", "path": "es/7f", "name": "7f"}],
            ),
            lg_monitor._api_url(repo, "es/7f") + "?ref=main&per_page=100&page=1": (
                200,
                [
                    {"type": "file", "name": "BOE-A-2020-0001.md", "path": "es/7f/BOE-A-2020-0001.md", "sha": "b1"},
                    {"type": "file", "name": "BOE-A-2020-0002.md", "path": "es/7f/BOE-A-2020-0002.md", "sha": "b2"},
                ],
            ),
        }
        client = self.client(transport=FakeTransport(routes))
        catalog = lg_monitor.fetch_catalog(
            self.root, self.fixture.paths(), lg_monitor.DEFAULT_CONFIG, client, repo=repo, ref="main", limit=1
        )
        self.assertEqual(len(catalog["entries"]), 1)
        self.assertTrue(catalog["truncated"])


# ------------------------------------------------------- eventos de catálogo


class CatalogEventTests(MonitorTestCase):
    def write_catalog(self, entries: list[dict], commit: str = COMMIT_D) -> None:
        paths = self.fixture.paths()
        lg_monitor.write_catalog(
            paths,
            {
                "schema": lg_monitor.SCHEMA,
                "kind": "catalog",
                "repo": "legalize-dev/legalize-es",
                "ref": "main",
                "source_commit": commit,
                "fetched_at": "2026-12-19T03:15:00Z",
                "filters": lg_monitor.CatalogFilters().as_dict(),
                "entries": entries,
            },
        )

    def test_descubrimiento_de_norma_nueva(self) -> None:
        self.write_catalog(
            [
                {
                    "boe_id": "BOE-A-2099-9999",
                    "path": "es/00/BOE-A-2099-9999.md",
                    "prefix": "es",
                    "blob_sha": "blob9",
                    "size": 100,
                    "raw_url": "https://raw.githubusercontent.com/x/y/main/es/00/BOE-A-2099-9999.md",
                }
            ]
        )
        events = self.fixture.run()
        discoveries = by_code(events, "descubrimiento")
        self.assertEqual(len(discoveries), 1)
        event = discoveries[0]
        self.assertEqual(event["boe_id"], "BOE-A-2099-9999")
        self.assertIsNone(event["article"])
        self.assertIsNone(event["tax_year"])
        self.assertEqual(event["source_commit"], COMMIT_D)
        self.assertTrue(event["review_required"])
        self.assertEqual(event["payload"]["catalog_path"], "es/00/BOE-A-2099-9999.md")

    def test_catalogo_commit_divergente(self) -> None:
        self.write_catalog(
            [
                {
                    "boe_id": "BOE-A-2020-0001",
                    "path": "es/7f/BOE-A-2020-0001.md",
                    "prefix": "es",
                    "blob_sha": lg_monitor.git_blob_sha((self.root / "sources" / "ley_a.md").read_bytes()),
                    "commit": COMMIT_D,
                }
            ]
        )
        events = self.fixture.run()
        commits = by_code(events, "catalogo_commit")
        self.assertEqual(len(commits), 1)
        self.assertEqual(commits[0]["payload"]["manifest_commit"], COMMIT_A)
        self.assertEqual(commits[0]["payload"]["catalog_commit"], COMMIT_D)
        self.assertEqual(by_code(events, "catalogo_contenido"), [])

    def test_catalogo_contenido_divergente(self) -> None:
        self.write_catalog(
            [
                {
                    "boe_id": "BOE-A-2020-0001",
                    "path": "es/7f/BOE-A-2020-0001.md",
                    "prefix": "es",
                    "blob_sha": "0" * 40,
                }
            ]
        )
        events = self.fixture.run()
        content = by_code(events, "catalogo_contenido")
        self.assertEqual(len(content), 1)
        self.assertEqual(content[0]["payload"]["catalog_blob_sha"], "0" * 40)
        local = lg_monitor.git_blob_sha((self.root / "sources" / "ley_a.md").read_bytes())
        self.assertEqual(content[0]["payload"]["local_blob_sha"], local)
        self.assertTrue(any("SHA-1 de blob" in line for line in content[0]["evidence"]))

    def test_catalogo_coincidente_no_emite_nada(self) -> None:
        self.write_catalog(
            [
                {
                    "boe_id": "BOE-A-2020-0001",
                    "path": "es/7f/BOE-A-2020-0001.md",
                    "prefix": "es",
                    "blob_sha": lg_monitor.git_blob_sha((self.root / "sources" / "ley_a.md").read_bytes()),
                }
            ]
        )
        events = self.fixture.run()
        self.assertEqual(
            [code for code in codes(events) if code.startswith("catalogo")], []
        )


# --------------------------------------------------------------- candidatos


class CandidateTests(MonitorTestCase):
    NEW_CONTENT = LEY_A.replace("10 por ciento", "20 por ciento")

    def catalog_entry(self, content: str, commit: str = COMMIT_D) -> dict:
        return {
            "boe_id": "BOE-A-2020-0001",
            "path": "es/7f/BOE-A-2020-0001.md",
            "prefix": "es",
            "blob_sha": lg_monitor.git_blob_sha(content.encode("utf-8")),
            "size": len(content.encode("utf-8")),
            "raw_url": "https://raw.githubusercontent.com/x/y/main/es/7f/BOE-A-2020-0001.md",
            "commit": commit,
        }

    def write_catalog(self, entry: dict, commit: str = COMMIT_D) -> None:
        lg_monitor.write_catalog(
            self.fixture.paths(),
            {
                "schema": lg_monitor.SCHEMA,
                "kind": "catalog",
                "repo": "legalize-dev/legalize-es",
                "ref": "main",
                "source_commit": commit,
                "entries": [entry],
            },
        )

    def test_descarga_verificada(self) -> None:
        self.write_catalog(self.catalog_entry(self.NEW_CONTENT))
        transport = FakeTransport({self.catalog_entry(self.NEW_CONTENT)["raw_url"]: (200, self.NEW_CONTENT.encode("utf-8"))})
        summary = lg_monitor.download_candidates(
            self.root,
            self.fixture.paths(),
            lg_monitor.DEFAULT_CONFIG,
            self.client(transport=transport),
        )
        self.assertEqual(len(summary["written"]), 1)
        self.assertEqual(summary["errors"], [])
        record = summary["written"][0]
        self.assertEqual(record["sha256"], lg_monitor.sha256_bytes(self.NEW_CONTENT.encode("utf-8")))
        written = self.fixture.paths().state / record["path"]
        self.assertTrue(written.is_file())
        index = json.loads(self.fixture.paths().candidates_index.read_text(encoding="utf-8"))
        self.assertIn("BOE-A-2020-0001", index["entries"])
        # La fuente fijada no se toca.
        self.assertEqual(digest(self.root / "sources" / "ley_a.md"), lg_monitor.sha256_text(LEY_A))

    def test_descarga_con_blob_divergente_no_escribe(self) -> None:
        entry = self.catalog_entry(self.NEW_CONTENT)
        entry["blob_sha"] = "0" * 40
        self.write_catalog(entry)
        transport = FakeTransport({entry["raw_url"]: (200, self.NEW_CONTENT.encode("utf-8"))})
        summary = lg_monitor.download_candidates(
            self.root,
            self.fixture.paths(),
            lg_monitor.DEFAULT_CONFIG,
            self.client(transport=transport),
        )
        self.assertEqual(summary["written"], [])
        self.assertEqual(summary["errors"][0]["motivo"], "blob_sha_divergente")
        self.assertFalse(self.fixture.paths().candidates.exists())

    def test_descarga_sin_cambios_no_escribe(self) -> None:
        entry = self.catalog_entry(LEY_A)
        self.write_catalog(entry)
        transport = FakeTransport({entry["raw_url"]: (200, LEY_A.encode("utf-8"))})
        summary = lg_monitor.download_candidates(
            self.root,
            self.fixture.paths(),
            lg_monitor.DEFAULT_CONFIG,
            self.client(transport=transport),
            only=["BOE-A-2020-0001"],
        )
        self.assertEqual(summary["written"], [])
        self.assertEqual(summary["skipped"][0]["motivo"], "sin_cambios")

    def test_dry_run_no_escribe(self) -> None:
        entry = self.catalog_entry(self.NEW_CONTENT)
        self.write_catalog(entry)
        transport = FakeTransport({entry["raw_url"]: (200, self.NEW_CONTENT.encode("utf-8"))})
        summary = lg_monitor.download_candidates(
            self.root,
            self.fixture.paths(),
            lg_monitor.DEFAULT_CONFIG,
            self.client(transport=transport),
            dry_run=True,
        )
        self.assertEqual(summary["written"], [])
        self.assertEqual(summary["skipped"][0]["motivo"], "se_descargaria")
        self.assertFalse(self.fixture.paths().candidates.exists())

    def test_sin_catalogo_la_descarga_falla(self) -> None:
        with self.assertRaises(lg_monitor.CatalogError):
            lg_monitor.download_candidates(
                self.root, self.fixture.paths(), lg_monitor.DEFAULT_CONFIG, self.client()
            )

    def test_el_candidato_genera_eventos_por_articulo(self) -> None:
        entry = self.catalog_entry(self.NEW_CONTENT)
        self.write_catalog(entry)
        transport = FakeTransport({entry["raw_url"]: (200, self.NEW_CONTENT.encode("utf-8"))})
        lg_monitor.download_candidates(
            self.root, self.fixture.paths(), lg_monitor.DEFAULT_CONFIG, self.client(transport=transport)
        )
        events = self.fixture.run()
        candidates = [item for item in by_code(events, "cambio_articulo") if item["payload"]["scope"] == "candidato"]
        self.assertEqual(len(candidates), 1)
        self.assertEqual(candidates[0]["article"], "art-24")
        self.assertTrue(any("candidato" in line for line in candidates[0]["evidence"]))

    def test_indice_con_traversal_se_ignora(self) -> None:
        paths = self.fixture.paths()
        (self.root / "evil.md").write_text(self.NEW_CONTENT, encoding="utf-8")
        normative_impact.write_json(
            paths.candidates_index,
            {
                "schema": lg_monitor.SCHEMA,
                "entries": {
                    "BOE-A-2020-0001": {
                        "boe_id": "BOE-A-2020-0001",
                        "path": "../evil.md",
                        "sha256": lg_monitor.sha256_text(self.NEW_CONTENT),
                    }
                },
            },
        )
        events = self.fixture.run()
        self.assertEqual(by_code(events, "cambio_articulo"), [])


# -------------------------------------------------------------- instantáneas


class SnapshotTests(MonitorTestCase):
    def test_instantanea_inmutable_y_verificable(self) -> None:
        paths = self.fixture.paths()
        document = self.fixture.write_baseline()
        first = lg_monitor.write_snapshot(paths, "2026-12-19", document)
        self.assertTrue(first.is_file())
        with self.assertRaises(lg_monitor.MonitorError):
            lg_monitor.write_snapshot(paths, "2026-12-19", document)
        lg_monitor.write_snapshot(paths, "2026-12-19", document, force=True)
        rows = lg_monitor.list_snapshots(paths)
        self.assertEqual([row["label"] for row in rows], ["2026-12-19"])
        self.assertTrue(rows[0]["integro"])

    def test_una_instantanea_manipulada_no_se_da_por_buena(self) -> None:
        paths = self.fixture.paths()
        document = self.fixture.write_baseline()
        lg_monitor.write_snapshot(paths, "base", document)
        path = paths.snapshots / "base.json"
        payload = json.loads(path.read_text(encoding="utf-8"))
        payload["sources"] = {}
        path.write_text(json.dumps(payload), encoding="utf-8")
        rows = lg_monitor.list_snapshots(paths)
        self.assertFalse(rows[0]["integro"])

    def test_la_etiqueta_no_puede_salir_del_estado(self) -> None:
        paths = self.fixture.paths()
        document = self.fixture.write_baseline()
        with self.assertRaises(SystemExit):
            lg_monitor.write_snapshot(paths, "../fuera", document)
        self.assertFalse((self.root / "fuera.json").exists())

    def test_las_instantaneas_antiguas_se_conservan(self) -> None:
        paths = self.fixture.paths()
        document = self.fixture.write_baseline()
        lg_monitor.write_snapshot(paths, "uno", document)
        lg_monitor.write_snapshot(paths, "dos", document)
        self.assertEqual([row["label"] for row in lg_monitor.list_snapshots(paths)], ["dos", "uno"])


# ---------------------------------------------------------------------- CLI


class CliTests(MonitorTestCase):
    def scan_args(self, *extra: str) -> list[str]:
        return [
            "--root",
            str(self.root),
            "--state-dir",
            str(self.fixture.paths().state),
            "scan",
            *extra,
        ]

    def run_cli(self, argv: list[str]) -> tuple[int, dict, str]:
        buffer = io.StringIO()
        with redirect_stdout(buffer), redirect_stderr(io.StringIO()):
            code = lg_monitor.main(argv)
        text = buffer.getvalue()
        try:
            payload = json.loads(text) if text.strip() else {}
        except json.JSONDecodeError:
            payload = {}
        return code, payload, text

    def test_scan_escribe_estado_y_emite_json(self) -> None:
        code, payload, _ = self.run_cli(self.scan_args())
        self.assertEqual(code, 0)
        self.assertEqual(payload["kind"], "scan")
        self.assertTrue(payload["offline"])
        self.assertTrue(self.fixture.paths().baseline.is_file())
        coberturas = [
            event["payload"].get("coverage") for event in payload["events"] if event["payload"]["code"] == "cobertura"
        ]
        self.assertIn("sin_baseline", coberturas)
        self.assertEqual(payload["summary"]["review_required"], 0)

    def test_segunda_pasada_sin_eventos(self) -> None:
        self.run_cli(self.scan_args())
        code, payload, _ = self.run_cli(self.scan_args())
        self.assertEqual(code, 0)
        self.assertEqual(payload["events"], [])

    def test_fail_on_review(self) -> None:
        self.run_cli(self.scan_args())
        self.fixture.edit("ley_a.md", "10 por ciento", "13 por ciento")
        code, payload, _ = self.run_cli(self.scan_args("--fail-on-review"))
        self.assertEqual(code, 1)
        self.assertEqual(payload["summary"]["por_code"]["cambio_articulo"], 1)

    def test_no_write_no_escribe_nada(self) -> None:
        code, payload, _ = self.run_cli(self.scan_args("--no-write"))
        self.assertEqual(code, 0)
        self.assertTrue(payload["events"])
        self.assertIsNone(payload["written"]["baseline"])
        self.assertFalse(self.fixture.paths().state.exists())

    def test_label_archiva_y_no_pisa_sin_force(self) -> None:
        code, payload, _ = self.run_cli(self.scan_args("--label", "2026-12-19"))
        self.assertEqual(code, 0)
        snapshot = Path(payload["written"]["snapshot"])
        self.assertTrue(snapshot.is_file())
        code, _, _ = self.run_cli(self.scan_args("--label", "2026-12-19"))
        self.assertEqual(code, 2)
        code, _, _ = self.run_cli(self.scan_args("--label", "2026-12-19", "--force"))
        self.assertEqual(code, 0)

    def test_snapshots_verify_detecta_manipulacion(self) -> None:
        self.run_cli(self.scan_args("--label", "base"))
        argv = [
            "--root",
            str(self.root),
            "--state-dir",
            str(self.fixture.paths().state),
            "snapshots",
            "--verify",
        ]
        code, payload, _ = self.run_cli(argv)
        self.assertEqual(code, 0)
        self.assertEqual(payload["total"], 1)
        path = self.fixture.paths().snapshots / "base.json"
        stored = json.loads(path.read_text(encoding="utf-8"))
        stored["sources"] = {}
        path.write_text(json.dumps(stored), encoding="utf-8")
        code, payload, _ = self.run_cli(argv)
        self.assertEqual(code, 1)
        self.assertEqual(payload["rotas"], ["base"])

    def test_catalog_offline_sin_cache_sale_2(self) -> None:
        code, _, text = self.run_cli(
            ["--root", str(self.root), "--state-dir", str(self.fixture.paths().state), "--offline", "catalog"]
        )
        self.assertEqual(code, 2)
        self.assertEqual(text.strip(), "")

    def test_catalog_y_download_por_cli(self) -> None:
        repo = "legalize-dev/legalize-es"
        content = CandidateTests.NEW_CONTENT.encode("utf-8")
        entry = {
            "type": "file",
            "name": "BOE-A-2020-0001.md",
            "path": "es/7f/BOE-A-2020-0001.md",
            "sha": lg_monitor.git_blob_sha(content),
            "size": len(content),
        }
        routes = {
            f"/repos/{repo}/commits/main": (200, {"sha": COMMIT_D}),
            lg_monitor._api_url(repo, "es") + "?ref=main&per_page=100&page=1": (
                200,
                [{"type": "dir", "path": "es/7f", "name": "7f"}],
            ),
            lg_monitor._api_url(repo, "es/7f") + "?ref=main&per_page=100&page=1": (200, [entry]),
            f"{lg_monitor.RAW}/{repo}/{COMMIT_D}/es/7f/BOE-A-2020-0001.md": (200, content),
        }
        paths = self.fixture.paths()
        client = self.client(transport=FakeTransport(routes))
        catalog = lg_monitor.fetch_catalog(
            self.root, paths, lg_monitor.DEFAULT_CONFIG, client, repo=repo, ref="main"
        )
        lg_monitor.write_catalog(paths, catalog)
        summary = lg_monitor.download_candidates(
            self.root, paths, lg_monitor.DEFAULT_CONFIG, client
        )
        self.assertEqual(len(summary["written"]), 1)
        # El comando `download` del CLI lee el catálogo del estado, no la red.
        argv = [
            "--root",
            str(self.root),
            "--state-dir",
            str(paths.state),
            "--offline",
            "download",
            "--boe-id",
            "BOE-A-2020-0001",
        ]
        code, payload, _ = self.run_cli(argv)
        self.assertEqual(code, 0)
        self.assertEqual(payload["kind"], "download")
        self.assertEqual(payload["offline"], True)
        code, payload, _ = self.run_cli(
            ["--root", str(self.root), "--state-dir", str(paths.state), "cron"]
        )
        self.assertEqual(code, 0)

    def test_cron_no_instala_nada(self) -> None:
        code, _, text = self.run_cli(
            ["--root", str(self.root), "--state-dir", str(self.fixture.paths().state), "cron"]
        )
        self.assertEqual(code, 0)
        self.assertIn("lg_monitor.py scan", text)
        self.assertFalse(self.fixture.paths().state.exists())


if __name__ == "__main__":
    unittest.main()
