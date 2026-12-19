"""Tests de `scripts/lg_temporal.py` (LG19: versiones históricas y reformas simuladas).

Se ejecutan sin red y sin Catala. Cubren dos cosas a la vez:

1. **El contrato común de la familia `lg_*`**: `run(root, events) -> list[dict]` offline, evento
   con `kind`/`boe_id`/`article`/`tax_year`/`source_commit`/`evidence`/`review_required`/`payload`
   y `null` cuando falta el dato, además de la CLI JSON y sus códigos de salida.
2. **Los casos de referencia** sobre el corpus real (`sources/`): IRPF 2012 (art. 68.1), IRPF
   2026 con la instantánea `pre2027` (art. 24) y Cataluña (libro sexto, art. 684-2), más los
   casos sintéticos que no se pueden montar con el corpus fijado (retroactividad que obliga a
   revisar, `as_enacted`, huellas divergentes, preceptos sin índice).

El repo sintético reproduce la forma de los ficheros de legalize-es para no depender del corpus
real cuando hace falta mover una fecha.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

scripts_dir = Path(__file__).resolve().parents[2] / "scripts"
sys.path.insert(0, str(scripts_dir))

import lg_temporal  # noqa: E402
import normative_impact as ni  # noqa: E402

REAL_ROOT = Path(__file__).resolve().parents[2]
LIRPF = "BOE-A-2006-20764"
CATALUNA = "BOE-A-2024-6951"

CONTRACT_KEYS = {
    "kind",
    "boe_id",
    "article",
    "tax_year",
    "source_commit",
    "evidence",
    "review_required",
    "payload",
}


def _manifest(root: Path) -> dict:
    return json.loads((root / "sources" / "MANIFEST.json").read_text(encoding="utf-8"))


def _entry(root: Path, source_id: str) -> dict:
    for entrada in _manifest(root)["norms"]:
        if entrada["id"] == source_id:
            return entrada
    raise AssertionError(f"{source_id} no está en el MANIFEST de {root}")


def _payload(evento: dict) -> dict:
    return evento["payload"]


def _motivos(evento: dict) -> list[str]:
    return [laguna["motivo"] for laguna in _payload(evento)["lagunas"]]


FRONTMATTER = """---
title: "{title}"
identifier: "{identifier}"
publication_date: "{publication_date}"
last_updated: "{last_updated}"
entry_into_force: "{entry_into_force}"
status: "in_force"
official_journal: "Boletín Oficial del Estado"
source_notice: "Texto consolidado de carácter meramente informativo."
consolidation_status: "Finalizado"
---"""


def _documento(title: str, identifier: str, publication_date: str, last_updated: str,
               entry_into_force: str, cuerpo: str) -> str:
    return (
        FRONTMATTER.format(
            title=title,
            identifier=identifier,
            publication_date=publication_date,
            last_updated=last_updated,
            entry_into_force=entry_into_force,
        )
        + "\n\n# "
        + title
        + "\n\n"
        + cuerpo
    )


class RepoSintetico:
    """Árbol mínimo con la forma de `sources/`: MANIFEST + fuentes fijadas."""

    def __init__(self) -> None:
        self.root = Path(tempfile.mkdtemp(prefix="lg_temporal_"))
        (self.root / "sources").mkdir(parents=True, exist_ok=True)

    def escribir(self, relpath: str, contenido: str) -> Path:
        ruta = self.root / relpath
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(contenido, encoding="utf-8")
        return ruta

    def manifestar(self, entradas: list[dict], pinned_commit: str | None = None) -> None:
        for entrada in entradas:
            ruta = self.root / entrada["local_path"]
            entrada.setdefault("sha256", ni.sha256_bytes(ruta.read_bytes()))
            entrada.setdefault("bytes", len(ruta.read_bytes()))
        payload = {
            "source_repo": "https://github.com/legalize-dev/legalize-es",
            "pinned_commit": pinned_commit,
            "norms": entradas,
        }
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8"
        )

    def limpiar(self) -> None:
        shutil.rmtree(self.root, ignore_errors=True)


LEY_BASE = "sources/ley_prueba/2026/BOE-A-2099-0001.md"
LEY_PRE2027 = "sources/ley_prueba/2026/pre2027/BOE-A-2099-0001.pre2027-aaaaaaa.md"
LEY_2012 = "sources/ley_prueba/2012/BOE-A-2099-0001.pre2013-bbbbbbb.md"
NORM_SIN_INDICE = "sources/ley_prueba/2026/BOE-A-2099-9999.md"

CUERPO_BASE = """###### Artículo 10. Parentesco.

El rendimiento neto total no podrá ser inferior a la regla general.

> <small>Se modifica, con efectos desde el 1 de enero de 2027, por el art. 6.3.1 del Real Decreto-ley 29/2026, de 6 de octubre.</small>

###### Artículo 20-1. Obligación formal primera.

Texto de la obligación formal primera.

###### Artículo 20-2. Obligación formal segunda.

Texto de la obligación formal segunda, que sólo existe aquí.
"""

CUERPO_PRE2027 = """###### Artículo 10. Parentesco.

El rendimiento neto total no podrá ser inferior a la regla general, en su redacción de 2026.

> <small>Se modifica, con efectos desde el 1 de enero de 2027, por el art. 6.3.1 del Real Decreto-ley 29/2026, de 6 de octubre.</small>

###### Artículo 20-1. Obligación formal primera.

Texto de la obligación formal primera.

###### Artículo 20-2. Obligación formal segunda.

Texto de la obligación formal segunda, que sólo existe aquí.
"""

CUERPO_2012 = """###### Artículo 30. Deducción histórica.

Uno. La deducción histórica se calcula así.

> <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2011, por la disposición final 2.2.1 del Real Decreto-ley 20/2011, de 30 de diciembre.</small>
"""

CUERPO_CON_RETROACTIVIDAD = """###### Artículo 40. Regla retroactiva.

Dos. La regla se aplica con efectos anteriores a su publicación.

> <small>Se modifica el apartado 2, con efectos desde el 1 de enero de 2025, por la Ley 7/2025, de 30 de julio.</small>

> <small>Se modifican los apartados 6 y 7, con efectos desde el 1 de enero de 2025, por la Ley 8/2025, de 30 de julio.</small>
"""


def construir_repo() -> RepoSintetico:
    repo = RepoSintetico()
    repo.escribir(
        LEY_BASE,
        _documento(
            "Ley 1/2099, de prueba",
            "BOE-A-2099-0001",
            "2099-01-15",
            "2027-01-01",
            "2099-01-20",
            CUERPO_BASE + CUERPO_CON_RETROACTIVIDAD,
        ),
    )
    repo.escribir(
        LEY_PRE2027,
        _documento(
            "Ley 1/2099, de prueba",
            "BOE-A-2099-0001",
            "2099-01-15",
            "2025-01-01",
            "2099-01-20",
            CUERPO_PRE2027,
        ),
    )
    repo.escribir(
        LEY_2012,
        _documento(
            "Ley 1/2099, de prueba",
            "BOE-A-2099-0001",
            "2099-01-15",
            "2012-10-31",
            "2099-01-20",
            CUERPO_2012,
        ),
    )
    repo.escribir(
        NORM_SIN_INDICE,
        "---\ntitle: \"Norma foral sin encabezados\"\nidentifier: \"BOE-A-2099-9999\"\n"
        "publication_date: \"2020-01-01\"\nlast_updated: \"2020-02-01\"\n---\n\n"
        "Texto sin encabezados de precepto, extraído de un PDF.\n",
    )
    repo.manifestar(
        [
            {
                "id": "LEY_PRUEBA",
                "boe_id": "BOE-A-2099-0001",
                "tax_year": 2026,
                "local_path": LEY_BASE,
                "commit": "c" * 40,
                "source_effective_date": "2027-01-01",
            },
            {
                "id": "LEY_PRUEBA_PRE2027",
                "boe_id": "BOE-A-2099-0001",
                "tax_year": 2026,
                "local_path": LEY_PRE2027,
                "commit": "d" * 40,
                "source_effective_date": "2025-01-01",
                "snapshot_of": "LEY_PRUEBA",
                "use_for": ["Ley 1/2099 art. 10"],
                "reason": "Redacción vigente durante 2026 del artículo reformado con efectos 2027.",
            },
            {
                "id": "LEY_PRUEBA_2012",
                "boe_id": "BOE-A-2099-0001",
                "tax_year": 2012,
                "local_path": LEY_2012,
                "commit": "b" * 40,
                "source_effective_date": "2012-10-31",
                "historical_of": "LEY_PRUEBA",
                "use_for": ["Ley 1/2099 art. 30"],
                "reason": "Redacción de 2012.",
            },
            {
                "id": "NORMA_SIN_INDICE",
                "boe_id": "BOE-A-2099-9999",
                "tax_year": 2020,
                "local_path": NORM_SIN_INDICE,
                "commit": "e" * 40,
                "source_effective_date": "2020-02-01",
            },
        ]
    )
    return repo


class ContratoTests(unittest.TestCase):
    """El contrato común de la familia `lg_*`."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.repo = construir_repo()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.repo.limpiar()

    def setUp(self) -> None:
        lg_temporal.clear_cache()

    def test_run_devuelve_un_evento_por_consulta(self) -> None:
        eventos = [
            {"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 10", "tax_year": 2026},
            {"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 30", "tax_year": 2012},
        ]
        salida = lg_temporal.run(self.repo.root, eventos)
        self.assertEqual(len(salida), 2)
        self.assertIsInstance(salida, list)

    def test_evento_lleva_las_claves_del_contrato(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [{"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 10", "tax_year": 2026}],
        )
        self.assertEqual(set(salida[0]), CONTRACT_KEYS)
        self.assertEqual(salida[0]["kind"], "temporal")
        self.assertIsInstance(salida[0]["evidence"], list)
        self.assertIsInstance(salida[0]["review_required"], bool)
        self.assertIsInstance(salida[0]["payload"], dict)

    def test_falta_de_dato_es_null(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [{"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 10", "tax_year": None}],
        )
        evento = salida[0]
        self.assertIsNone(evento["tax_year"])
        self.assertIsNone(_payload(evento)["consulta"]["ejercicio"])
        self.assertIsNone(_payload(evento)["consulta"]["as_of"])

    def test_no_escribe_nada_en_el_arbol(self) -> None:
        antes = sorted(p.relative_to(self.repo.root).as_posix() for p in self.repo.root.rglob("*"))
        lg_temporal.run(
            self.repo.root,
            [{"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 10", "tax_year": 2026}],
        )
        despues = sorted(p.relative_to(self.repo.root).as_posix() for p in self.repo.root.rglob("*"))
        self.assertEqual(antes, despues)

    def test_determinista(self) -> None:
        eventos = lg_temporal.casos()
        primero = lg_temporal.run(REAL_ROOT, eventos)
        lg_temporal.clear_cache()
        segundo = lg_temporal.run(REAL_ROOT, eventos)
        self.assertEqual(json.dumps(primero, sort_keys=True), json.dumps(segundo, sort_keys=True))

    def test_evento_ilegible_pide_revision(self) -> None:
        salida = lg_temporal.run(self.repo.root, ["no soy un evento"])  # type: ignore[list-item]
        self.assertTrue(salida[0]["review_required"])
        self.assertEqual(_motivos(salida[0]), ["evento_ilegible"])

    def test_norma_no_fijada(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [{"kind": "temporal", "boe_id": "BOE-A-0000-0000", "article": "art. 1", "tax_year": 2026}],
        )
        self.assertTrue(salida[0]["review_required"])
        self.assertIsNone(salida[0]["source_commit"])
        self.assertIn("norma_no_fijada", _motivos(salida[0]))

    def test_precepto_no_interpretable(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [{"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "???", "tax_year": 2026}],
        )
        self.assertTrue(salida[0]["review_required"])
        self.assertIn("precepto_no_interpretable", _motivos(salida[0]))
        self.assertIsNone(salida[0]["source_commit"])

    def test_tax_year_no_interpretable(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [{"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 10", "tax_year": "dos mil"}],
        )
        self.assertTrue(salida[0]["review_required"])
        self.assertIsNone(salida[0]["tax_year"])
        self.assertIn("tax_year_no_interpretable", _motivos(salida[0]))

    def test_articulo_compuesto_no_se_confunde_con_su_vecino(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [
                {"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 20-1", "tax_year": 2026},
                {"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 20-2", "tax_year": 2026},
            ],
        )
        primero, segundo = salida
        self.assertEqual(_payload(primero)["consulta"]["precepto"]["key"], "art-20-1")
        self.assertEqual(_payload(segundo)["consulta"]["precepto"]["key"], "art-20-2")
        huella_1 = _payload(primero)["redaccion"]["precepto_en_el_texto"]["sha256"]
        huella_2 = _payload(segundo)["redaccion"]["precepto_en_el_texto"]["sha256"]
        self.assertNotEqual(huella_1, huella_2)

    def test_fuente_sin_encabezados_es_laguna(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [{"kind": "temporal", "boe_id": "BOE-A-2099-9999", "article": "art. 1", "tax_year": 2020}],
        )
        evento = salida[0]
        self.assertTrue(evento["review_required"])
        self.assertIn("precepto_no_indexado_en_ninguna_redaccion", _motivos(evento))
        motivos_aviso = [aviso["motivo"] for aviso in _payload(evento)["avisos"]]
        self.assertIn("fuente_sin_indice", motivos_aviso)


class FuentesSinteticasTests(unittest.TestCase):
    """Casos que el corpus real no cubre sin mover fechas."""

    def setUp(self) -> None:
        self.repo = construir_repo()
        lg_temporal.clear_cache()

    def tearDown(self) -> None:
        self.repo.limpiar()
        lg_temporal.clear_cache()

    def test_use_for_del_ejercicio_gana(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [{"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 10", "tax_year": 2026}],
        )
        redaccion = _payload(salida[0])["redaccion"]
        self.assertEqual(redaccion["source_id"], "LEY_PRUEBA_PRE2027")
        self.assertEqual(redaccion["rol"], "vigente_del_ejercicio")
        self.assertEqual(redaccion["cobertura"], "use_for_del_ejercicio")
        self.assertEqual(salida[0]["source_commit"], "d" * 40)
        self.assertEqual(redaccion["vigencia"]["hasta"], "2027-01-01")

    def test_ejercicio_sin_use_for_cae_en_la_vigencia_declarada(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [{"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 10", "tax_year": 2027}],
        )
        redaccion = _payload(salida[0])["redaccion"]
        self.assertEqual(redaccion["source_id"], "LEY_PRUEBA")
        self.assertEqual(redaccion["rol"], "vigente")
        self.assertEqual(redaccion["cobertura"], "vigencia_declarada")

    def test_retroactividad_que_toca_el_ejercicio_obliga_a_revisar(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [{"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 40", "tax_year": 2025}],
        )
        evento = salida[0]
        retro = _payload(evento)["retroactividad"]
        self.assertEqual(retro["clase"], "retroactiva")
        self.assertTrue(retro["review_required"])
        self.assertTrue(evento["review_required"])
        self.assertIn("reforma_retroactiva_en_el_periodo_consultado", _payload(evento)["revision"]["motivos"])

    def test_retroactividad_fuera_del_ejercicio_no_obliga_a_revisar(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [{"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 40", "tax_year": 2026}],
        )
        evento = salida[0]
        self.assertEqual(_payload(evento)["retroactividad"]["clase"], "retroactiva")
        self.assertFalse(_payload(evento)["retroactividad"]["review_required"])
        self.assertNotIn("reforma_retroactiva_en_el_periodo_consultado", _payload(evento)["revision"]["motivos"])

    def test_nota_de_otro_apartado_no_cuenta_para_el_pin(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [{"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 40.2", "tax_year": 2025}],
        )
        fechas = [efecto["fecha"] for efecto in _payload(salida[0])["redaccion"]["efectos"]]
        self.assertIn("2025-01-01", fechas)
        textos = [efecto["texto"] for efecto in _payload(salida[0])["redaccion"]["efectos"]]
        self.assertTrue(all("apartados 6 y 7" not in texto for texto in textos))

    def test_simulacion_reforma_retroactiva_sin_conocimiento(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [
                {
                    "kind": "temporal",
                    "boe_id": "BOE-A-2099-0001",
                    "article": "art. 10",
                    "tax_year": 2027,
                    "payload": {
                        "knowledge_date": "2026-12-31",
                        "reformas": [
                            {
                                "norma": "Ley 9/2099",
                                "publicacion": "2027-06-30",
                                "efectos_desde": "2027-01-01",
                                "preceptos": ["art. 10"],
                            }
                        ],
                    },
                }
            ],
        )
        simulacion = _payload(salida[0])["simulacion"][0]
        self.assertEqual(simulacion["clase"], "retroactiva")
        self.assertTrue(simulacion["aplica_al_ejercicio"])
        self.assertFalse(simulacion["conocida_en_la_fecha_de_conocimiento"])
        self.assertEqual(simulacion["consecuencia"], "aplicable_sin_conocimiento")
        self.assertTrue(simulacion["review_required"])

    def test_simulacion_reforma_posterior_al_ejercicio(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [
                {
                    "kind": "temporal",
                    "boe_id": "BOE-A-2099-0001",
                    "article": "art. 10",
                    "tax_year": 2026,
                    "payload": {
                        "knowledge_date": "2026-12-31",
                        "reformas": [
                            {
                                "norma": "Ley 9/2099",
                                "publicacion": "2026-10-06",
                                "efectos_desde": "2028-01-01",
                                "preceptos": ["art. 10"],
                            }
                        ],
                    },
                }
            ],
        )
        simulacion = _payload(salida[0])["simulacion"][0]
        self.assertFalse(simulacion["aplica_al_ejercicio"])
        self.assertEqual(simulacion["consecuencia"], "publicada_para_ejercicio_posterior")
        self.assertFalse(simulacion["review_required"])

    def test_simulacion_sin_fecha_de_efectos(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [
                {
                    "kind": "temporal",
                    "boe_id": "BOE-A-2099-0001",
                    "article": "art. 10",
                    "tax_year": 2026,
                    "payload": {"reformas": [{"norma": "Ley 9/2099", "publicacion": "2026-10-06"}]},
                }
            ],
        )
        simulacion = _payload(salida[0])["simulacion"][0]
        self.assertEqual(simulacion["consecuencia"], "sin_fecha_de_efectos")
        self.assertIsNone(simulacion["efectos_desde"])
        self.assertTrue(simulacion["review_required"])

    def test_as_enacted_no_esta_disponible(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [{"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 10", "tax_year": 2026}],
        )
        as_enacted = _payload(salida[0])["as_enacted"]
        self.assertFalse(as_enacted["disponible"])
        self.assertEqual(as_enacted["motivo"], "solo_texto_consolidado")
        self.assertTrue(any("source_notice" in linea for linea in as_enacted["evidencia"]))

    def test_pedir_as_enacted_obliga_a_revisar(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [
                {
                    "kind": "temporal",
                    "boe_id": "BOE-A-2099-0001",
                    "article": "art. 10",
                    "tax_year": 2026,
                    "payload": {"requiere_as_enacted": True},
                }
            ],
        )
        self.assertTrue(salida[0]["review_required"])
        self.assertIn("as_enacted_no_disponible", _payload(salida[0])["revision"]["motivos"])

    def test_huella_divergente_y_tax_year_que_no_casa(self) -> None:
        entradas = _manifest(self.repo.root)["norms"]
        for entrada in entradas:
            if entrada["id"] == "LEY_PRUEBA":
                entrada["sha256"] = "0" * 64
        (self.repo.root / "sources" / "MANIFEST.json").write_text(
            json.dumps({"norms": entradas}, ensure_ascii=False), encoding="utf-8"
        )
        lg_temporal.clear_cache()
        salida = lg_temporal.run(
            self.repo.root,
            [{"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 10", "tax_year": 2027}],
        )
        motivos = {aviso["motivo"] for aviso in _payload(salida[0])["avisos"]}
        self.assertIn("huella_divergente", motivos)
        self.assertIn("tax_year_no_casa_con_vigencia", motivos)

    def test_fase_sin_redaccion_por_cambio_sin_fecha(self) -> None:
        otra = RepoSintetico()
        try:
            otra.escribir(
                LEY_BASE,
                _documento(
                    "Ley 1/2099, de prueba",
                    "BOE-A-2099-0001",
                    "2099-01-15",
                    "2027-01-01",
                    "2099-01-20",
                    """###### Artículo 10. Parentesco.

Texto de 2027.

> <small>Se modifica por el art. 6.3.1 del Real Decreto-ley 29/2026, de 6 de octubre.</small>
""",
                ),
            )
            otra.escribir(
                LEY_PRE2027,
                _documento(
                    "Ley 1/2099, de prueba",
                    "BOE-A-2099-0001",
                    "2099-01-15",
                    "2025-01-01",
                    "2099-01-20",
                    """###### Artículo 10. Parentesco.

Texto de 2025, distinto del de 2027.

> <small>Se modifica por el art. 6.3.1 del Real Decreto-ley 26/2026, de 29 de septiembre.</small>
""",
                ),
            )
            otra.manifestar(
                [
                    {
                        "id": "LEY_PRUEBA",
                        "boe_id": "BOE-A-2099-0001",
                        "tax_year": 2026,
                        "local_path": LEY_BASE,
                        "commit": "c" * 40,
                        "source_effective_date": "2027-01-01",
                    },
                    {
                        "id": "LEY_PRUEBA_PRE2027",
                        "boe_id": "BOE-A-2099-0001",
                        "tax_year": 2026,
                        "local_path": LEY_PRE2027,
                        "commit": "d" * 40,
                        "source_effective_date": "2025-01-01",
                        "snapshot_of": "LEY_PRUEBA",
                        "use_for": ["Ley 1/2099 art. 10"],
                    },
                ]
            )
            lg_temporal.clear_cache()
            salida = lg_temporal.run(
                otra.root,
                [{"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 10", "tax_year": 2026}],
            )
            motivos = _motivos(salida[0])
            self.assertIn("cambio_de_redaccion_sin_fecha_declarada", motivos)
            avisos = {aviso["motivo"] for aviso in _payload(salida[0])["avisos"]}
            self.assertIn("nota_de_reforma_sin_fecha_de_efectos", avisos)
        finally:
            otra.limpiar()
            lg_temporal.clear_cache()

    def test_devengo_en_laguna_obliga_a_revisar(self) -> None:
        salida = lg_temporal.run(
            self.repo.root,
            [{"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 10", "tax_year": 2015}],
        )
        evento = salida[0]
        self.assertTrue(evento["review_required"])
        motivos = {laguna["motivo"] for laguna in _payload(evento)["lagunas"]}
        self.assertIn("devengo_en_periodo_sin_redaccion_fijada", motivos)


class Irpf2012Tests(unittest.TestCase):
    """Art. 68.1 LIRPF en el ejercicio 2012: la instantánea `pre2013` y su fecha de cierre."""

    @classmethod
    def setUpClass(cls) -> None:
        lg_temporal.clear_cache()
        cls.evento = lg_temporal.run(
            REAL_ROOT,
            [
                {
                    "kind": "temporal",
                    "boe_id": LIRPF,
                    "article": "art. 68.1",
                    "tax_year": 2012,
                    "payload": {"as_of": "2012-12-31", "knowledge_date": "2012-12-31"},
                }
            ],
        )[0]

    def test_selecciona_la_instantanea_historica(self) -> None:
        redaccion = _payload(self.evento)["redaccion"]
        self.assertEqual(redaccion["source_id"], "LIRPF_35_2006_PRE2013")
        self.assertEqual(redaccion["rol"], "vigente_del_ejercicio")
        self.assertEqual(redaccion["cobertura"], "use_for_del_ejercicio")
        self.assertEqual(self.evento["source_commit"], _entry(REAL_ROOT, "LIRPF_35_2006_PRE2013")["commit"])

    def test_publicacion_vigencia_y_efectos_no_se_mezclan(self) -> None:
        redaccion = _payload(self.evento)["redaccion"]
        self.assertEqual(redaccion["publicacion"]["fecha"], "2006-11-29")
        self.assertEqual(redaccion["vigencia"]["desde"], "2012-10-31")
        self.assertEqual(redaccion["vigencia"]["desde_evidencia"], "MANIFEST.source_effective_date")
        self.assertEqual(redaccion["vigencia"]["entry_into_force"], "2007-01-01")
        self.assertEqual(redaccion["vigencia"]["hasta"], "2013-01-01")

    def test_la_nota_de_la_ley_16_2012_situa_el_cambio(self) -> None:
        motivos = _motivos(self.evento)
        self.assertNotIn("devengo_en_periodo_sin_redaccion_fijada", motivos)
        fases = _payload(self.evento)["fases"]
        la_fase = [f for f in fases if f["source_id"] == "LIRPF_35_2006_PRE2013"][0]
        self.assertEqual(la_fase["desde"], "2012-10-31")
        self.assertEqual(la_fase["hasta"], "2013-01-01")
        self.assertEqual(la_fase["motivo"], "texto_anterior_al_cambio_fechado")

    def test_la_evidencia_cita_el_fichero_y_el_use_for(self) -> None:
        evidencia = "\n".join(self.evento["evidence"])
        self.assertIn("LIRPF_35_2006_PRE2013", evidencia)
        self.assertIn("use_for[0]", evidencia)
        self.assertIn("redacción vigente a 31-12-2012", evidencia)
        self.assertIn("sources/aux/2012/BOE-A-2006-20764.pre2013-898f5be7b355.md:1852", evidencia)

    def test_la_retroactividad_de_2011_no_ensucia_la_respuesta_de_2012(self) -> None:
        retro = _payload(self.evento)["retroactividad"]
        self.assertEqual(retro["clase"], "retroactiva")
        self.assertFalse(retro["review_required"])
        self.assertFalse(self.evento["review_required"])


class Irpf2026Tests(unittest.TestCase):
    """Art. 24 LIRPF: 2026 se lee en `pre2027`, 2027 en el fichero vigente."""

    @classmethod
    def setUpClass(cls) -> None:
        lg_temporal.clear_cache()
        cls.salida = lg_temporal.run(
            REAL_ROOT,
            [
                {
                    "kind": "temporal",
                    "boe_id": LIRPF,
                    "article": "art. 24",
                    "tax_year": 2026,
                    "payload": {"etiqueta": "lirpf-2026", "as_of": "2026-12-31"},
                },
                {
                    "kind": "temporal",
                    "boe_id": LIRPF,
                    "article": "art. 24",
                    "tax_year": 2027,
                    "payload": {"etiqueta": "lirpf-2027", "as_of": "2027-12-31"},
                },
            ],
        )

    def test_2026_usa_la_instantanea_pre2027(self) -> None:
        redaccion = _payload(self.salida[0])["redaccion"]
        self.assertEqual(redaccion["source_id"], "LIRPF_35_2006_PRE2027_A")
        self.assertEqual(redaccion["rol"], "vigente_del_ejercicio")
        self.assertEqual(redaccion["vigencia"]["hasta"], "2027-01-01")

    def test_2027_usa_la_redaccion_vigente(self) -> None:
        redaccion = _payload(self.salida[1])["redaccion"]
        self.assertEqual(redaccion["source_id"], "LIRPF_35_2006")
        self.assertEqual(redaccion["rol"], "vigente")
        self.assertEqual(redaccion["cobertura"], "vigencia_declarada")
        self.assertIsNone(redaccion["vigencia"]["hasta"])

    def test_el_texto_del_precepto_cambia_entre_las_dos(self) -> None:
        primera = _payload(self.salida[0])["redaccion"]["precepto_en_el_texto"]["sha256"]
        segunda = _payload(self.salida[1])["redaccion"]["precepto_en_el_texto"]["sha256"]
        self.assertNotEqual(primera, segunda)

    def test_aviso_de_tax_year_que_no_casa_con_la_vigencia(self) -> None:
        motivos = {
            aviso["motivo"]
            for evento in self.salida
            for aviso in _payload(evento)["avisos"]
        }
        self.assertIn("tax_year_no_casa_con_vigencia", motivos)

    def test_hueco_entre_2012_y_2026_es_laguna(self) -> None:
        motivos = _motivos(self.salida[0])
        self.assertIn("cambio_de_redaccion_sin_fecha_declarada", motivos)
        self.assertFalse(self.salida[0]["review_required"])

    def test_la_nota_de_2027_es_diferida(self) -> None:
        efectos = _payload(self.salida[1])["redaccion"]["efectos"]
        fechadas = [efecto for efecto in efectos if efecto["fecha"] == "2027-01-01"]
        self.assertTrue(fechadas)
        self.assertTrue(all(efecto["retroactividad"] == "diferida" for efecto in fechadas))

    def test_simulacion_del_rdl_29_2026(self) -> None:
        evento = lg_temporal.run(
            REAL_ROOT,
            [
                {
                    "kind": "temporal",
                    "boe_id": LIRPF,
                    "article": "art. 24",
                    "tax_year": 2027,
                    "payload": {
                        "knowledge_date": "2026-12-31",
                        "reformas": [
                            {
                                "norma": "Real Decreto-ley 29/2026",
                                "publicacion": "2026-10-06",
                                "efectos_desde": "2027-01-01",
                                "preceptos": ["art. 24"],
                            }
                        ],
                    },
                }
            ],
        )[0]
        simulacion = _payload(evento)["simulacion"][0]
        self.assertEqual(simulacion["clase"], "diferida")
        self.assertEqual(simulacion["consecuencia"], "aplicable_y_conocida")
        self.assertTrue(simulacion["incorporada_en_la_redaccion_seleccionada"])


class IrpfSinInstantaneaTests(unittest.TestCase):
    """Art. 68.1 en 2015: no hay redacción fijada; el módulo no la inventa."""

    def test_2015_cae_en_laguna_y_pide_revision(self) -> None:
        lg_temporal.clear_cache()
        evento = lg_temporal.run(
            REAL_ROOT,
            [{"kind": "temporal", "boe_id": LIRPF, "article": "art. 68.1", "tax_year": 2015}],
        )[0]
        self.assertTrue(evento["review_required"])
        motivos = {laguna["motivo"] for laguna in _payload(evento)["lagunas"]}
        self.assertIn("devengo_en_periodo_sin_redaccion_fijada", motivos)
        redaccion = _payload(evento)["redaccion"]
        self.assertEqual(redaccion["rol"], "sin_redaccion")
        self.assertEqual(redaccion["cobertura"], "sin_redaccion_vigente_fijada")
        self.assertIn("candidata más cercana", redaccion["motivo"])

    def test_2026_usa_la_consolidacion_pre2027_aunque_el_art_no_este_en_use_for(self) -> None:
        lg_temporal.clear_cache()
        evento = lg_temporal.run(
            REAL_ROOT,
            [{"kind": "temporal", "boe_id": LIRPF, "article": "art. 68.1", "tax_year": 2026}],
        )[0]
        redaccion = _payload(evento)["redaccion"]
        self.assertEqual(redaccion["source_id"], "LIRPF_35_2006_PRE2027_A")
        self.assertEqual(redaccion["cobertura"], "vigencia_declarada")
        self.assertFalse(evento["review_required"])


class CatalunaTests(unittest.TestCase):
    """Libro sexto del Código tributario de Catalunya: art. 684-2 en 2026 y 2027."""

    @classmethod
    def setUpClass(cls) -> None:
        lg_temporal.clear_cache()
        cls.salida = lg_temporal.run(
            REAL_ROOT,
            [
                {
                    "kind": "temporal",
                    "boe_id": CATALUNA,
                    "article": "art. 684-2",
                    "tax_year": 2026,
                    "payload": {"as_of": "2026-12-31"},
                },
                {
                    "kind": "temporal",
                    "boe_id": CATALUNA,
                    "article": "art. 684-2",
                    "tax_year": 2027,
                    "payload": {"as_of": "2027-12-31"},
                },
            ],
        )

    def test_2026_usa_la_instantanea_catalana(self) -> None:
        redaccion = _payload(self.salida[0])["redaccion"]
        self.assertEqual(redaccion["source_id"], "CCAA_CATALUNA_PRE2027_A")
        self.assertEqual(redaccion["rol"], "vigente_del_ejercicio")
        self.assertEqual(redaccion["vigencia"]["hasta"], "2027-02-01")
        self.assertFalse(redaccion["precepto_en_el_texto"]["derogado"])

    def test_2027_sale_derogado_y_pide_revision(self) -> None:
        evento = self.salida[1]
        redaccion = _payload(evento)["redaccion"]
        self.assertEqual(redaccion["source_id"], "CCAA_CATALUNA")
        self.assertEqual(redaccion["rol"], "derogada")
        self.assertTrue(redaccion["precepto_en_el_texto"]["derogado"])
        self.assertTrue(evento["review_required"])
        self.assertIn("precepto_derogado", _motivos(evento))
        self.assertIn("precepto_derogado_en_la_redaccion_seleccionada", _payload(evento)["revision"]["motivos"])

    def test_la_derogacion_es_diferida(self) -> None:
        retro = _payload(self.salida[1])["retroactividad"]
        self.assertEqual(retro["clase"], "diferida")
        derogacion = [efecto for efecto in retro["reformas"] if efecto["fecha"] == "2027-02-01"]
        self.assertTrue(derogacion)
        self.assertEqual(derogacion[0]["norma"]["nombre"], "Ley 11/2026")
        self.assertEqual(derogacion[0]["norma"]["fecha"], "2026-07-09")

    def test_tramo_anterior_a_la_instantanea_es_laguna(self) -> None:
        motivos = _motivos(self.salida[0])
        self.assertIn("sin_instantanea_fijada_antes_de_la_primera", motivos)

    def test_el_articulo_compuesto_convive_con_su_vecino(self) -> None:
        uno = lg_temporal.run(
            REAL_ROOT,
            [{"kind": "temporal", "boe_id": CATALUNA, "article": "art. 684-1", "tax_year": 2026}],
        )[0]
        self.assertEqual(_payload(uno)["consulta"]["precepto"]["key"], "art-684-1")
        self.assertNotEqual(
            _payload(uno)["redaccion"]["precepto_en_el_texto"]["sha256"],
            _payload(self.salida[0])["redaccion"]["precepto_en_el_texto"]["sha256"],
        )


class CliTests(unittest.TestCase):
    """La CLI JSON y sus códigos de salida."""

    SCRIPT = REAL_ROOT / "scripts" / "lg_temporal.py"

    def _ejecutar(self, *args: str, entrada: str | None = None) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(self.SCRIPT), "--root", str(REAL_ROOT), *args],
            capture_output=True,
            text=True,
            input=entrada,
            timeout=120,
        )

    def test_cases_emite_json_con_esquema(self) -> None:
        proceso = self._ejecutar("--cases")
        self.assertEqual(proceso.returncode, 0, proceso.stderr)
        documento = json.loads(proceso.stdout)
        self.assertEqual(documento["schema"], "quod.lg.temporal/1")
        self.assertEqual(documento["kind"], "temporal")
        self.assertEqual(len(documento["events"]), 6)
        self.assertEqual(documento["summary"]["eventos"], 6)

    def test_event_simple(self) -> None:
        proceso = self._ejecutar(
            "--event",
            json.dumps(
                {
                    "kind": "temporal",
                    "boe_id": LIRPF,
                    "article": "art. 24",
                    "tax_year": 2026,
                    "payload": {"as_of": "2026-12-31"},
                }
            ),
        )
        self.assertEqual(proceso.returncode, 0, proceso.stderr)
        evento = json.loads(proceso.stdout)["events"][0]
        self.assertEqual(set(evento), CONTRACT_KEYS)
        self.assertEqual(_payload(evento)["redaccion"]["source_id"], "LIRPF_35_2006_PRE2027_A")

    def test_check_sale_1_si_hay_revision(self) -> None:
        proceso = self._ejecutar(
            "--event",
            json.dumps({"kind": "temporal", "boe_id": "BOE-A-0000-0000", "article": "art. 1"}),
            "--check",
        )
        self.assertEqual(proceso.returncode, 1)
        self.assertEqual(json.loads(proceso.stdout)["summary"]["review_required"], 1)

    def test_check_sale_0_sin_revision(self) -> None:
        proceso = self._ejecutar(
            "--event",
            json.dumps(
                {"kind": "temporal", "boe_id": LIRPF, "article": "art. 24", "tax_year": 2026}
            ),
            "--check",
        )
        self.assertEqual(proceso.returncode, 0, proceso.stderr)

    def test_json_ilegible_sale_2(self) -> None:
        proceso = self._ejecutar("--event", "{oops")
        self.assertEqual(proceso.returncode, 2)
        self.assertIn("lg_temporal", proceso.stderr)

    def test_eventos_por_stdin(self) -> None:
        proceso = self._ejecutar(
            "--events",
            "-",
            entrada=json.dumps([{"kind": "temporal", "boe_id": CATALUNA, "article": "art. 684-2", "tax_year": 2026}]),
        )
        self.assertEqual(proceso.returncode, 0, proceso.stderr)
        self.assertEqual(len(json.loads(proceso.stdout)["events"]), 1)

    def test_pretty_es_json_valido(self) -> None:
        proceso = self._ejecutar("--event", json.dumps({"boe_id": LIRPF, "article": "art. 24", "tax_year": 2026}), "--pretty")
        self.assertEqual(proceso.returncode, 0, proceso.stderr)
        self.assertIn("\n  ", proceso.stdout)
        json.loads(proceso.stdout)


class PreceptoTests(unittest.TestCase):
    """Normalización de citas: el pin y el artículo compuesto."""

    def test_articulo_y_apartado(self) -> None:
        precepto = lg_temporal._normalizar_precepto("art. 68.1")
        self.assertEqual(precepto["key"], "art-68")
        self.assertEqual(precepto["pin"], "1")
        self.assertEqual(precepto["label"], "art. 68.1")

    def test_articulo_compuesto(self) -> None:
        precepto = lg_temporal._normalizar_precepto("Libro sexto CDCAT art. 684-2")
        self.assertEqual(precepto["key"], "art-684-2")
        self.assertEqual(precepto["label"], "art. 684-2")

    def test_disposicion_adicional(self) -> None:
        precepto = lg_temporal._normalizar_precepto("LIRPF DA 61.ª")
        self.assertEqual(precepto["key"], "da-61")

    def test_sin_cita(self) -> None:
        self.assertIsNone(lg_temporal._normalizar_precepto("el texto de la ley"))
        self.assertIsNone(lg_temporal._normalizar_precepto(None))

    def test_apartados_de_la_nota(self) -> None:
        self.assertTrue(lg_temporal._menciona_apartado("Se modifican los apartados 1.1 y 4.1 y 2", "1"))
        self.assertFalse(lg_temporal._menciona_apartado("Se añade el apartado 7", "1"))
        self.assertFalse(lg_temporal._menciona_apartado("Se modifican los apartados 6 y 7", "1"))
        self.assertTrue(lg_temporal._menciona_apartado("Se modifica el artículo", "1"))
        self.assertTrue(lg_temporal._menciona_apartado("Se modifica el apartado 2", ""))


if __name__ == "__main__":
    unittest.main()
