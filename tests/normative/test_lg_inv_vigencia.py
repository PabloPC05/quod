"""Tests de `scripts/lg_inv_vigencia.py` (INV19: vigencia por ejercicio y fecha de conocimiento).

Se ejecutan sin red y sin Catala. Cubren tres cosas:

1. **El contrato de eventos de INV19**: `run(root, events) -> list[dict]` offline, evento con
   `kind`/`boe_id`/`article`/`tax_year`/`source_commit`/`evidence`/`review_required`/`payload`,
   `payload.source_id`, `payload.unit_path` y `null` cuando falta el dato, además de la CLI JSON y
   sus códigos de salida.
2. **Que no duplica LG19**: la respuesta se contrasta con `lg_temporal.resolve` sobre la misma
   consulta traducida; el adaptador solo añade el identificador, el grano y los bloqueos.
3. **Los casos de referencia** sobre el corpus real (`sources/`): IRPF `pre2027` (art. 24 en 2026),
   IRPF 2012 (art. 68.1), el artículo compuesto catalán y los efectos retroactivos reales; más los
   casos sintéticos que el corpus fijado no permite montar (ambigüedad de instantáneas, huella sin
   fecha, versiones desconocidas del consumidor).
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

import lg_inv_vigencia as vigencia  # noqa: E402
import lg_temporal  # noqa: E402
import normative_impact as ni  # noqa: E402

REAL_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = scripts_dir / "lg_inv_vigencia.py"
LIRPF = "BOE-A-2006-20764"
CATALUNA = "BOE-A-2024-6951"
BOE_SINTETICO = "BOE-A-2099-0001"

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

BLOQUEO_KEYS = {"motivo", "origen", "detalle"}


def _manifest(root: Path) -> dict:
    return json.loads((root / "sources" / "MANIFEST.json").read_text(encoding="utf-8"))


def _entry(root: Path, source_id: str) -> dict:
    for entrada in _manifest(root)["norms"]:
        if entrada["id"] == source_id:
            return entrada
    raise AssertionError(f"{source_id} no está en el MANIFEST de {root}")


def consultar(root: Path, **campos) -> dict:
    """Un evento INV19 resuelto; `payload` se pasa como lista de claves del payload."""
    payload = campos.pop("payload", None)
    evento = {
        "kind": vigencia.KIND,
        "boe_id": LIRPF,
        "article": "art-24",
        "tax_year": 2026,
        "source_commit": None,
        "evidence": [],
        "review_required": False,
        "payload": payload or {},
    }
    evento.update(campos)
    return vigencia.run(root, [evento])[0]


def motivo(evento: dict) -> list[str]:
    return evento["payload"]["revision"]["motivos"]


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


def _documento(
    cuerpo: str,
    *,
    last_updated: str,
    publication_date: str = "2099-01-15",
    entry_into_force: str = "2099-01-20",
    title: str = "Ley 1/2099, de prueba",
    identifier: str = "BOE-A-2099-0001",
) -> str:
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
        self.root = Path(tempfile.mkdtemp(prefix="lg_inv_vigencia_"))
        (self.root / "sources").mkdir(parents=True, exist_ok=True)

    def escribir(self, relpath: str, contenido: str) -> Path:
        ruta = self.root / relpath
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(contenido, encoding="utf-8")
        return ruta

    def manifestar(self, entradas: list[dict]) -> None:
        for entrada in entradas:
            ruta = self.root / entrada["local_path"]
            entrada.setdefault("sha256", ni.sha256_bytes(ruta.read_bytes()))
            entrada.setdefault("bytes", len(ruta.read_bytes()))
        payload = {
            "source_repo": "https://github.com/legalize-dev/legalize-es",
            "pinned_commit": "0" * 40,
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

CUERPO_BASE = """###### Artículo 10. Parentesco.

El rendimiento neto total no podrá ser inferior a la regla general.

> <small>Se modifica, con efectos desde el 1 de enero de 2027, por el art. 6.3.1 del Real Decreto-ley 29/2026, de 6 de octubre.</small>

###### Disposición adicional tercera. Regla de cierre.

La regla de cierre se aplica en todo caso.
"""

CUERPO_PRE2027 = """###### Artículo 10. Parentesco.

El rendimiento neto total no podrá ser inferior a la regla general, en su redacción de 2026.

> <small>Se modifica, con efectos desde el 1 de enero de 2027, por el art. 6.3.1 del Real Decreto-ley 29/2026, de 6 de octubre.</small>

###### Disposición adicional tercera. Regla de cierre.

La regla de cierre se aplica en todo caso.
"""

CUERPO_2012 = """###### Artículo 30. Deducción histórica.

Uno. La deducción histórica se calcula así.

> <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2011, por la disposición final 2.2.1 del Real Decreto-ley 20/2011, de 30 de diciembre.</small>
"""


def _entrada_base(**extra) -> dict:
    entrada = {
        "id": "LEY_PRUEBA",
        "boe_id": "BOE-A-2099-0001",
        "tax_year": 2026,
        "local_path": LEY_BASE,
        "commit": "c" * 40,
        "source_effective_date": "2027-01-01",
    }
    entrada.update(extra)
    return entrada


def _entrada_pre2027(**extra) -> dict:
    entrada = {
        "id": "LEY_PRUEBA_PRE2027",
        "boe_id": "BOE-A-2099-0001",
        "tax_year": 2026,
        "local_path": LEY_PRE2027,
        "commit": "d" * 40,
        "source_effective_date": "2025-01-01",
        "snapshot_of": "LEY_PRUEBA",
        "use_for": ["Ley 1/2099 art. 10"],
        "reason": "Redacción vigente durante 2026 del artículo reformado con efectos 2027.",
    }
    entrada.update(extra)
    return entrada


def _entrada_2012(**extra) -> dict:
    entrada = {
        "id": "LEY_PRUEBA_2012",
        "boe_id": "BOE-A-2099-0001",
        "tax_year": 2012,
        "local_path": LEY_2012,
        "commit": "b" * 40,
        "source_effective_date": "2012-10-31",
        "historical_of": "LEY_PRUEBA",
        "use_for": ["Ley 1/2099 art. 30.1"],
    }
    entrada.update(extra)
    return entrada


class RepoBase(unittest.TestCase):
    """Repositorio sintético con las tres redacciones fijadas de la ley de prueba."""

    @classmethod
    def setUpClass(cls) -> None:
        lg_temporal.clear_cache()
        cls.repo = RepoSintetico()
        cls.repo.escribir(LEY_BASE, _documento(CUERPO_BASE, last_updated="2027-01-01"))
        cls.repo.escribir(LEY_PRE2027, _documento(CUERPO_PRE2027, last_updated="2025-01-01"))
        cls.repo.escribir(LEY_2012, _documento(CUERPO_2012, last_updated="2012-10-31"))
        cls.repo.manifestar([_entrada_base(), _entrada_pre2027(), _entrada_2012()])

    @classmethod
    def tearDownClass(cls) -> None:
        cls.repo.limpiar()
        lg_temporal.clear_cache()

    def setUp(self) -> None:
        lg_temporal.clear_cache()

    def consultar(self, **campos) -> dict:
        campos.setdefault("boe_id", BOE_SINTETICO)
        return consultar(self.repo.root, **campos)


# --------------------------------------------------------------------- contrato


class ContratoTests(RepoBase):
    """El contrato de eventos de INV19 sobre un árbol sintético."""

    def test_run_devuelve_un_evento_por_consulta(self) -> None:
        salida = vigencia.run(
            self.repo.root,
            [
                {"kind": vigencia.KIND, "boe_id": "BOE-A-2099-0001", "article": "art-10", "tax_year": 2026},
                {"kind": vigencia.KIND, "boe_id": "BOE-A-2099-0001", "article": "art-30", "tax_year": 2012},
            ],
        )
        self.assertEqual(len(salida), 2)
        self.assertEqual([evento["article"] for evento in salida], ["art-10", "art-30"])

    def test_evento_lleva_las_claves_del_contrato(self) -> None:
        evento = self.consultar(article="art-10")
        self.assertEqual(set(evento), CONTRACT_KEYS)
        self.assertEqual(evento["kind"], "inv_vigencia")

    def test_payload_lleva_source_id_y_unit_path(self) -> None:
        payload = self.consultar(article="art-10")["payload"]
        for clave in (
            "estado",
            "source_id",
            "unit_path",
            "precepto",
            "consulta",
            "norma",
            "vigencia",
            "fases",
            "retroactividad",
            "conocimiento",
            "versiones",
            "versiones_desconocidas",
            "lagunas",
            "avisos",
            "bloqueos",
            "revision",
        ):
            self.assertIn(clave, payload)
        self.assertEqual(payload["source_id"], "LEY_PRUEBA_PRE2027")
        self.assertEqual(payload["unit_path"], [])

    def test_falta_de_dato_es_null(self) -> None:
        payload = self.consultar(article="art-10")["payload"]
        self.assertIsNone(payload["consulta"]["knowledge_date"])
        self.assertIsNone(payload["conocimiento"]["fecha"])
        self.assertIsNone(payload["conocimiento"]["conocida"])
        self.assertIsNone(payload["precepto"]["sufijo"])
        self.assertIsNone(payload["precepto"]["cualificador"])

    def test_no_escribe_nada_en_el_arbol(self) -> None:
        antes = {
            ruta.relative_to(self.repo.root).as_posix(): (ruta.stat().st_size, ruta.stat().st_mtime_ns)
            for ruta in sorted(self.repo.root.rglob("*"))
            if ruta.is_file()
        }
        self.consultar(article="art-10")
        self.consultar(article="art-10", payload={"unit_path": ["1"], "known_source_ids": []})
        despues = {
            ruta.relative_to(self.repo.root).as_posix(): (ruta.stat().st_size, ruta.stat().st_mtime_ns)
            for ruta in sorted(self.repo.root.rglob("*"))
            if ruta.is_file()
        }
        self.assertEqual(antes, despues)

    def test_determinista(self) -> None:
        primera = self.consultar(article="art-10", tax_year=2027)
        segunda = self.consultar(article="art-10", tax_year=2027)
        self.assertEqual(
            json.dumps(primera, sort_keys=True, ensure_ascii=False),
            json.dumps(segunda, sort_keys=True, ensure_ascii=False),
        )

    def test_evento_ilegible_pide_revision(self) -> None:
        evento = vigencia.run(self.repo.root, [42])[0]
        self.assertTrue(evento["review_required"])
        self.assertEqual(evento["payload"]["estado"], "bloqueado")
        self.assertEqual(evento["payload"]["revision"]["motivos"], ["evento_ilegible"])
        self.assertIsNone(evento["payload"]["source_id"])
        self.assertEqual(evento["payload"]["unit_path"], [])

    def test_el_payload_ilegible_tiene_las_mismas_claves(self) -> None:
        ilegible = vigencia.run(self.repo.root, [42])[0]["payload"]
        resuelto = self.consultar(article="art-10")["payload"]
        self.assertEqual(set(ilegible), set(resuelto))
        self.assertEqual(set(ilegible["retroactividad"]), set(resuelto["retroactividad"]))
        self.assertEqual(set(ilegible["conocimiento"]), set(resuelto["conocimiento"]))

    def test_norma_no_fijada(self) -> None:
        evento = self.consultar(article="art-10", boe_id="BOE-A-0000-0000")
        self.assertTrue(evento["review_required"])
        self.assertIn("norma_no_fijada", motivo(evento))
        self.assertIsNone(evento["payload"]["source_id"])
        self.assertIsNone(evento["source_commit"])

    def test_los_bloqueos_declaran_su_origen(self) -> None:
        evento = self.consultar(article="art. 10")
        for bloqueo in evento["payload"]["bloqueos"]:
            self.assertEqual(set(bloqueo), BLOQUEO_KEYS)
            self.assertIn(bloqueo["origen"], {"inv19", "lg19_temporal"})
            self.assertTrue(bloqueo["detalle"])


class NoDuplicaTemporalTests(RepoBase):
    """La resolución es la de LG19: el adaptador no vuelve a decidir la vigencia."""

    def test_source_id_y_fases_son_las_de_lg19(self) -> None:
        evento = self.consultar(article="art-10", tax_year=2026)
        traducida = lg_temporal.resolve(
            self.repo.root,
            {"kind": "temporal", "boe_id": "BOE-A-2099-0001", "article": "art. 10", "tax_year": 2026},
        )
        self.assertEqual(evento["payload"]["source_id"], traducida["payload"]["redaccion"]["source_id"])
        self.assertEqual(evento["source_commit"], traducida["source_commit"])
        self.assertEqual(
            [(fase["desde"], fase["hasta"], fase["source_id"]) for fase in evento["payload"]["fases"]],
            [
                (fase["desde"], fase["hasta"], fase["source_id"])
                for fase in traducida["payload"]["fases"]
            ],
        )
        self.assertEqual(
            evento["payload"]["retroactividad"]["clase"],
            traducida["payload"]["retroactividad"]["clase"],
        )

    def test_evidencia_de_lg19_se_conserva(self) -> None:
        evento = self.consultar(article="art-10")
        evidencia = "\n".join(evento["evidence"])
        self.assertIn("LEY_PRUEBA_PRE2027", evidencia)
        self.assertIn("use_for[0]", evidencia)
        self.assertIn("sources/MANIFEST.json › LEY_PRUEBA_PRE2027 › source_effective_date", evidencia)

    def test_el_adaptador_deja_su_rastro_en_la_evidencia(self) -> None:
        evidencia = "\n".join(self.consultar(article="art-10", payload={"unit_path": ["1"]})["evidence"])
        self.assertIn("article › art-10 → cita LG19 «art. 10.1»", evidencia)


# ------------------------------------------------------------------ identificador


class IdentificadorTests(RepoBase):
    """El identificador completo de INV19 y su traducción a la cita de LG19."""

    def test_identificador_simple(self) -> None:
        self.assertEqual(
            vigencia._identificador("art-24"),
            {
                "identifier": "art-24",
                "key": "art-24",
                "kind": "art",
                "numero": 24,
                "sufijo": None,
                "cualificador": None,
            },
        )

    def test_identificador_compuesto_y_cualificado(self) -> None:
        compuesto = vigencia._identificador("art-684-2")
        self.assertEqual((compuesto["numero"], compuesto["sufijo"]), (684, "2"))
        cualificado = vigencia._identificador("art-10-bis")
        self.assertEqual((cualificado["numero"], cualificado["cualificador"]), (10, "bis"))

    def test_identificadores_de_disposiciones(self) -> None:
        for identificador, kind, cita in (
            ("da-3", "da", "DA 3.ª"),
            ("dt-2", "dt", "DT 2.ª"),
            ("dd-1", "dd", "DD 1.ª"),
            ("df-8", "df", "DF 8.ª"),
        ):
            piezas = vigencia._identificador(identificador)
            self.assertEqual(piezas["kind"], kind)
            self.assertEqual(vigencia._cita(piezas, ""), cita)

    def test_formas_que_no_son_identificador(self) -> None:
        for texto in ("art. 10", "art-", "art-10.1", "artículo 10", "", None, 10):
            self.assertIsNone(vigencia._identificador(texto), texto)

    def test_articulo_con_punto_se_bloquea(self) -> None:
        evento = self.consultar(article="art. 10")
        self.assertEqual(evento["payload"]["estado"], "bloqueado")
        self.assertIn("articulo_no_interpretable", motivo(evento))
        self.assertIsNone(evento["payload"]["precepto"])

    def test_disposicion_adicional_se_resuelve(self) -> None:
        evento = self.consultar(article="da-3")
        self.assertEqual(evento["payload"]["estado"], "resuelto")
        self.assertEqual(evento["payload"]["source_id"], "LEY_PRUEBA_PRE2027")
        self.assertEqual(evento["payload"]["precepto"]["cita_lg19"], "DA 3.ª")

    def test_articulo_que_no_esta_en_ninguna_redaccion(self) -> None:
        evento = self.consultar(article="art-99")
        self.assertEqual(evento["payload"]["estado"], "bloqueado")
        self.assertIn("precepto_no_indexado_en_ninguna_redaccion", motivo(evento))
        self.assertIsNone(evento["payload"]["source_id"])

    def test_el_compuesto_catalan_se_resuelve_con_su_sufijo(self) -> None:
        evento = consultar(REAL_ROOT, boe_id=CATALUNA, article="art-684-2", tax_year=2026)
        payload = evento["payload"]
        self.assertEqual(payload["estado"], "resuelto")
        self.assertEqual(payload["precepto"]["key"], "art-684-2")
        self.assertEqual(payload["precepto"]["sufijo"], "2")
        self.assertEqual(payload["source_id"], "CCAA_CATALUNA_PRE2027_A")


class UnidadTests(RepoBase):
    """`unit_path`: qué grano se resuelve y cuándo el caso se bloquea."""

    def test_articulo_entero(self) -> None:
        payload = self.consultar(article="art-10", payload={"unit_path": []})["payload"]
        self.assertEqual(payload["unit_path"], [])
        self.assertEqual(payload["precepto"]["grano"], "precepto")
        self.assertEqual(payload["precepto"]["cita_lg19"], "art. 10")

    def test_unit_path_ausente_es_el_articulo(self) -> None:
        payload = self.consultar(article="art-10")["payload"]
        self.assertEqual(payload["unit_path"], [])
        self.assertEqual(payload["precepto"]["grano"], "precepto")

    def test_apartado_se_resuelve(self) -> None:
        payload = self.consultar(article="art-10", payload={"unit_path": ["1"]})["payload"]
        self.assertEqual(payload["unit_path"], ["1"])
        self.assertEqual(payload["precepto"]["grano"], "apartado")
        self.assertEqual(payload["precepto"]["pin"], "1")
        self.assertEqual(payload["precepto"]["cita_lg19"], "art. 10.1")
        self.assertEqual(payload["estado"], "resuelto")

    def test_letra_se_bloquea_y_devuelve_el_apartado(self) -> None:
        payload = self.consultar(article="art-10", payload={"unit_path": ["1", "a"]})["payload"]
        self.assertEqual(payload["estado"], "bloqueado")
        self.assertIn("unidad_mas_fina_que_el_apartado", motivo(self.consultar(
            article="art-10", payload={"unit_path": ["1", "a"]}
        )))
        self.assertEqual(payload["unit_path"], ["1", "a"])
        self.assertEqual(payload["precepto"]["pin"], "1")
        self.assertEqual(payload["source_id"], "LEY_PRUEBA_PRE2027")

    def test_apartado_anidado_se_bloquea(self) -> None:
        evento = self.consultar(article="art-10", payload={"unit_path": ["1", "2"]})
        self.assertIn("unidad_mas_fina_que_el_apartado", motivo(evento))
        self.assertEqual(evento["payload"]["precepto"]["pin"], "1")

    def test_ruta_sin_apartado_se_bloquea(self) -> None:
        for ruta in (["a"], ["1", ""], "1", [1], [None]):
            evento = self.consultar(article="art-10", payload={"unit_path": ruta})
            self.assertIn("unit_path_no_interpretable", motivo(evento), ruta)


# ------------------------------------------------------------------- conocimiento


class ConocimientoTests(RepoBase):
    """La fecha de conocimiento decide si el texto aplicable se podía leer."""

    def test_sin_fecha_de_conocimiento_no_se_bloquea(self) -> None:
        payload = self.consultar(article="art-10")["payload"]
        self.assertEqual(payload["conocimiento"]["motivo"], "sin_fecha_de_conocimiento")
        self.assertEqual(payload["estado"], "resuelto")

    def test_texto_publicado_antes_de_la_fecha_de_conocimiento(self) -> None:
        evento = self.consultar(
            article="art-10", payload={"knowledge_date": "2027-12-31"}
        )
        conocimiento = evento["payload"]["conocimiento"]
        self.assertTrue(conocimiento["conocida"])
        self.assertEqual(conocimiento["ancla"]["fecha"], "2026-10-06")
        self.assertEqual(conocimiento["ancla"]["norma"], "Real Decreto-ley 29/2026")
        self.assertEqual(conocimiento["motivo"], "texto_publicado_antes_de_la_fecha_de_conocimiento")
        self.assertEqual(evento["payload"]["estado"], "resuelto")

    def test_reforma_publicada_despues_de_la_fecha_de_conocimiento_bloquea(self) -> None:
        evento = self.consultar(
            article="art-10", payload={"knowledge_date": "2026-06-01"}
        )
        conocimiento = evento["payload"]["conocimiento"]
        self.assertFalse(conocimiento["conocida"])
        self.assertEqual(conocimiento["ancla"]["fecha"], "2026-10-06")
        self.assertIn("vigencia_no_conocida_en_la_fecha_de_conocimiento", motivo(evento))
        self.assertEqual(evento["payload"]["estado"], "bloqueado")
        reformas = conocimiento["reformas_posteriores"]
        self.assertEqual([reforma["fecha_de_la_norma"] for reforma in reformas], ["2026-10-06"])

    def test_el_ancla_es_la_norma_mas_reciente_de_las_notas(self) -> None:
        payload = self.consultar(
            article="art-30", tax_year=2012, payload={"knowledge_date": "2020-01-01"}
        )["payload"]
        self.assertEqual(payload["conocimiento"]["ancla"]["fecha"], "2011-12-30")
        self.assertEqual(payload["conocimiento"]["ancla"]["norma"], "Real Decreto-ley 20/2011")
        self.assertTrue(payload["conocimiento"]["conocida"])

    def test_fecha_de_conocimiento_ilegible(self) -> None:
        evento = self.consultar(article="art-10", payload={"knowledge_date": "31-12-2026"})
        self.assertIn("fecha_de_conocimiento_ilegible", motivo(evento))
        self.assertIsNone(evento["payload"]["conocimiento"]["fecha"])

    def test_fecha_de_consulta_ilegible(self) -> None:
        evento = self.consultar(article="art-10", payload={"as_of": "2026-13-45"})
        self.assertIn("fecha_de_consulta_ilegible", motivo(evento))

    def test_la_fecha_de_conocimiento_no_cambia_la_redaccion(self) -> None:
        una = self.consultar(article="art-10", payload={"knowledge_date": "2026-01-01"})["payload"]
        otra = self.consultar(article="art-10", payload={"knowledge_date": "2027-12-31"})["payload"]
        self.assertEqual(una["source_id"], otra["source_id"])
        self.assertNotEqual(una["conocimiento"]["conocida"], otra["conocimiento"]["conocida"])


# ---------------------------------------------------------------------- versiones


class VersionesTests(RepoBase):
    """Versiones desconocidas para el consumidor y versión esperada."""

    def test_sin_declaracion_no_hay_versiones_desconocidas(self) -> None:
        payload = self.consultar(article="art-10")["payload"]
        self.assertEqual(payload["versiones_desconocidas"], [])

    def test_version_aplicable_no_declarada_bloquea(self) -> None:
        evento = self.consultar(
            article="art-10",
            payload={"known_source_ids": ["LEY_PRUEBA", "LEY_PRUEBA_2012"]},
        )
        desconocidas = evento["payload"]["versiones_desconocidas"]
        self.assertEqual([item["source_id"] for item in desconocidas], ["LEY_PRUEBA_PRE2027"])
        self.assertTrue(desconocidas[0]["es_la_aplicable"])
        self.assertTrue(desconocidas[0]["fijada_en_el_manifest"])
        self.assertTrue(desconocidas[0]["tramos"])
        self.assertIn("version_aplicable_no_declarada", motivo(evento))

    def test_todas_declaradas_no_bloquea(self) -> None:
        evento = self.consultar(
            article="art-10",
            payload={
                "known_source_ids": ["LEY_PRUEBA", "LEY_PRUEBA_PRE2027", "LEY_PRUEBA_2012"]
            },
        )
        self.assertEqual(evento["payload"]["versiones_desconocidas"], [])
        self.assertEqual(evento["payload"]["estado"], "resuelto")

    def test_versiones_declaradas_ilegibles(self) -> None:
        evento = self.consultar(article="art-10", payload={"known_source_ids": 7})
        self.assertIn("versiones_declaradas_ilegibles", motivo(evento))

    def test_version_esperada_distinta_bloquea(self) -> None:
        evento = self.consultar(article="art-10", payload={"expected_source_id": "LEY_PRUEBA"})
        self.assertIn("version_esperada_no_coincide", motivo(evento))
        self.assertEqual(evento["payload"]["source_id"], "LEY_PRUEBA_PRE2027")

    def test_version_esperada_inexistente_bloquea(self) -> None:
        evento = self.consultar(article="art-10", payload={"expected_source_id": "NO_EXISTE"})
        self.assertIn("version_esperada_no_fijada_en_el_manifest", motivo(evento))

    def test_version_esperada_coincidente_no_bloquea(self) -> None:
        evento = self.consultar(
            article="art-10", payload={"expected_source_id": "LEY_PRUEBA_PRE2027"}
        )
        self.assertEqual(evento["payload"]["estado"], "resuelto")


class AmbiguedadTests(unittest.TestCase):
    """Casos que el corpus sintético sí puede montar: dos instantáneas que compiten."""

    def setUp(self) -> None:
        lg_temporal.clear_cache()
        self.addCleanup(lg_temporal.clear_cache)

    def _repo(
        self,
        entradas: list[dict],
        extra: list[tuple[str, str, str]] | None = None,
        cuerpo_base: str = CUERPO_BASE,
        cuerpo_pre: str = CUERPO_PRE2027,
    ) -> RepoSintetico:
        repo = RepoSintetico()
        self.addCleanup(repo.limpiar)
        repo.escribir(LEY_BASE, _documento(cuerpo_base, last_updated="2027-01-01"))
        repo.escribir(LEY_PRE2027, _documento(cuerpo_pre, last_updated="2025-01-01"))
        for relpath, cuerpo, last_updated in extra or []:
            repo.escribir(relpath, _documento(cuerpo, last_updated=last_updated))
        repo.manifestar(entradas)
        return repo

    def consultar(self, root: Path, **campos) -> dict:
        campos.setdefault("boe_id", BOE_SINTETICO)
        return consultar(root, **campos)

    def test_use_for_duplicado_para_el_mismo_ejercicio(self) -> None:
        repo = self._repo(
            [
                _entrada_base(),
                _entrada_pre2027(id="LEY_PRUEBA_PRE2027", source_effective_date="2025-01-01"),
                _entrada_pre2027(
                    id="LEY_PRUEBA_PRE2027_B",
                    local_path="sources/ley_prueba/2026/pre2027/otra-copia.md",
                    commit="e" * 40,
                    source_effective_date="2025-06-01",
                ),
            ],
            extra=[("sources/ley_prueba/2026/pre2027/otra-copia.md", CUERPO_PRE2027, "2025-06-01")],
        )
        evento = self.consultar(repo.root, article="art-10")
        self.assertIn("vigencia_ambigua_por_use_for_duplicado", motivo(evento))
        self.assertEqual(evento["payload"]["estado"], "bloqueado")

    def test_dos_redacciones_con_la_misma_fecha_de_vigencia(self) -> None:
        repo = self._repo(
            [
                _entrada_base(),
                _entrada_pre2027(source_effective_date="2026-06-01"),
                _entrada_pre2027(
                    id="LEY_PRUEBA_GEMELA",
                    local_path="sources/ley_prueba/2026/pre2027/gemela.md",
                    commit="f" * 40,
                    use_for=[],
                    source_effective_date="2026-06-01",
                ),
            ],
            extra=[("sources/ley_prueba/2026/pre2027/gemela.md", CUERPO_PRE2027, "2026-06-01")],
        )
        evento = self.consultar(repo.root, article="art-10", payload={"as_of": "2026-12-31"})
        self.assertIn("vigencia_ambigua_por_misma_fecha_de_vigencia", motivo(evento))

    def test_devengo_en_laguna_bloquea_con_el_motivo_de_lg19(self) -> None:
        repo = self._repo([_entrada_base(), _entrada_pre2027()])
        evento = self.consultar(repo.root, article="art-10", tax_year=2015)
        self.assertEqual(evento["payload"]["estado"], "bloqueado")
        motivos = motivo(evento)
        self.assertIn("devengo_en_periodo_sin_redaccion_fijada", motivos)
        origenes = {bloqueo["motivo"]: bloqueo["origen"] for bloqueo in evento["payload"]["bloqueos"]}
        self.assertEqual(origenes["devengo_en_periodo_sin_redaccion_fijada"], "lg19_temporal")

    def test_consulta_sin_ejercicio_ni_fecha(self) -> None:
        repo = self._repo([_entrada_base(), _entrada_pre2027()])
        evento = self.consultar(repo.root, article="art-10", tax_year=None)
        self.assertIn("consulta_sin_ejercicio_ni_fecha", motivo(evento))
        self.assertEqual(evento["payload"]["estado"], "bloqueado")

    def test_retroactividad_que_toca_el_ejercicio_bloquea(self) -> None:
        cuerpo = """###### Artículo 40. Regla retroactiva.

Dos. La regla se aplica con efectos anteriores a su publicación.

> <small>Se modifica el apartado 2, con efectos desde el 1 de enero de 2025, por la Ley 7/2025, de 30 de julio.</small>
"""
        repo = self._repo([_entrada_base(source_effective_date="2020-01-01")], cuerpo_base=cuerpo)
        dentro = self.consultar(repo.root, article="art-40", tax_year=2025)
        self.assertEqual(dentro["payload"]["retroactividad"]["clase"], "retroactiva")
        self.assertTrue(dentro["payload"]["retroactividad"]["afecta_al_ejercicio"])
        self.assertIn("reforma_retroactiva_en_el_periodo_consultado", motivo(dentro))
        self.assertEqual(dentro["payload"]["estado"], "bloqueado")
        fuera = self.consultar(repo.root, article="art-40", tax_year=2026)
        self.assertFalse(fuera["payload"]["retroactividad"]["review_required"])
        self.assertEqual(fuera["payload"]["retroactividad"]["clase"], "retroactiva")
        self.assertEqual(fuera["payload"]["estado"], "resuelto")

    def test_huella_divergente_se_informa_como_aviso(self) -> None:
        repo = self._repo([_entrada_base(sha256="0" * 64)])
        evento = self.consultar(repo.root, article="art-10")
        avisos = {aviso["motivo"] for aviso in evento["payload"]["avisos"]}
        self.assertIn("huella_divergente", avisos)


# ------------------------------------------------------------------ corpus real


class Irpf2026Pre2027Tests(unittest.TestCase):
    """IRPF art. 24 en 2026: la instantánea `pre2027` y su fecha de cierre."""

    @classmethod
    def setUpClass(cls) -> None:
        lg_temporal.clear_cache()
        cls.evento = consultar(
            REAL_ROOT,
            article="art-24",
            tax_year=2026,
            payload={"as_of": "2026-12-31", "knowledge_date": "2026-12-31"},
        )

    def test_usa_la_instantanea_pre2027(self) -> None:
        payload = self.evento["payload"]
        self.assertEqual(payload["source_id"], "LIRPF_35_2006_PRE2027_A")
        self.assertEqual(payload["estado"], "resuelto")
        self.assertEqual(payload["precepto"]["cita_lg19"], "art. 24")
        self.assertEqual(payload["precepto"]["etiqueta"], "art. 24")
        self.assertEqual(
            self.evento["source_commit"], _entry(REAL_ROOT, "LIRPF_35_2006_PRE2027_A")["commit"]
        )

    def test_vigencia_del_ejercicio(self) -> None:
        vigencia_del_art = self.evento["payload"]["vigencia"]
        self.assertEqual(vigencia_del_art["desde"], "2026-11-26")
        self.assertEqual(vigencia_del_art["hasta"], "2027-01-01")
        self.assertEqual(vigencia_del_art["rol"], "vigente_del_ejercicio")
        self.assertEqual(vigencia_del_art["cobertura"], "use_for_del_ejercicio")
        self.assertEqual(vigencia_del_art["desde_evidencia"], "MANIFEST.source_effective_date")

    def test_la_fase_del_devengo_es_la_de_la_instantanea(self) -> None:
        fases = self.evento["payload"]["fases"]
        del_devengo = [fase for fase in fases if fase["es_la_del_devengo"]]
        self.assertEqual(len(del_devengo), 1)
        self.assertEqual(del_devengo[0]["source_id"], "LIRPF_35_2006_PRE2027_A")
        self.assertEqual(del_devengo[0]["desde"], "2026-11-26")
        self.assertEqual(del_devengo[0]["hasta"], "2027-01-01")

    def test_las_lagunas_fuera_del_devengo_no_bloquean(self) -> None:
        payload = self.evento["payload"]
        motivos = {laguna["motivo"] for laguna in payload["lagunas"]}
        self.assertIn("cambio_de_redaccion_sin_fecha_declarada", motivos)
        self.assertEqual(payload["bloqueos"], [])
        self.assertFalse(self.evento["review_required"])

    def test_los_efectos_de_2027_son_diferidos(self) -> None:
        efectos = self.evento["payload"]["retroactividad"]["efectos"]
        de_2027 = [efecto for efecto in efectos if efecto["fecha_de_efectos"] == "2027-01-01"]
        self.assertTrue(de_2027)
        self.assertTrue(all(efecto["clase"] == "diferida" for efecto in de_2027))
        self.assertEqual(self.evento["payload"]["retroactividad"]["clase"], "mixta")

    def test_el_conocimiento_apunta_a_la_norma_de_la_nota(self) -> None:
        conocimiento = self.evento["payload"]["conocimiento"]
        self.assertTrue(conocimiento["conocida"])
        self.assertEqual(conocimiento["ancla"]["fecha"], "2026-09-29")
        self.assertEqual(conocimiento["ancla"]["norma"], "Real Decreto-ley 26/2026")
        self.assertEqual(conocimiento["reformas_posteriores"], [])

    def test_la_evidencia_cita_el_fichero_real(self) -> None:
        evidencia = "\n".join(self.evento["evidence"])
        self.assertIn("BOE-A-2006-20764.pre2027-dd330ae0614f.md:974", evidencia)
        self.assertIn("use_for[0] = «LIRPF art. 24»", evidencia)


class Irpf2027Tests(unittest.TestCase):
    """IRPF art. 24 en 2027: la redacción vigente, y su conocimiento."""

    @classmethod
    def setUpClass(cls) -> None:
        lg_temporal.clear_cache()
        cls.evento = consultar(
            REAL_ROOT, article="art-24", tax_year=2027, payload={"as_of": "2027-12-31"}
        )

    def test_usa_la_redaccion_vigente(self) -> None:
        payload = self.evento["payload"]
        self.assertEqual(payload["source_id"], "LIRPF_35_2006")
        self.assertEqual(payload["vigencia"]["rol"], "vigente")
        self.assertEqual(payload["vigencia"]["cobertura"], "vigencia_declarada")
        self.assertIsNone(payload["vigencia"]["hasta"])
        self.assertEqual(payload["estado"], "resuelto")

    def test_conocimiento_anterior_a_la_publicacion_de_la_reforma(self) -> None:
        evento = consultar(
            REAL_ROOT,
            article="art-24",
            tax_year=2027,
            payload={"as_of": "2027-12-31", "knowledge_date": "2026-06-01"},
        )
        self.assertFalse(evento["payload"]["conocimiento"]["conocida"])
        self.assertEqual(evento["payload"]["conocimiento"]["ancla"]["fecha"], "2026-10-06")
        self.assertIn("vigencia_no_conocida_en_la_fecha_de_conocimiento", motivo(evento))
        self.assertEqual(evento["payload"]["source_id"], "LIRPF_35_2006")

    def test_conocimiento_posterior_a_la_publicacion(self) -> None:
        evento = consultar(
            REAL_ROOT,
            article="art-24",
            tax_year=2027,
            payload={"as_of": "2027-12-31", "knowledge_date": "2026-12-31"},
        )
        self.assertTrue(evento["payload"]["conocimiento"]["conocida"])
        self.assertEqual(evento["payload"]["estado"], "resuelto")


class Irpf2012Tests(unittest.TestCase):
    """IRPF art. 68.1 en 2012: la instantánea histórica y la retroactividad informada."""

    @classmethod
    def setUpClass(cls) -> None:
        lg_temporal.clear_cache()
        cls.evento = consultar(
            REAL_ROOT,
            article="art-68",
            tax_year=2012,
            payload={"unit_path": ["1"], "as_of": "2012-12-31"},
        )

    def test_usa_la_instantanea_historica(self) -> None:
        payload = self.evento["payload"]
        self.assertEqual(payload["source_id"], "LIRPF_35_2006_PRE2013")
        self.assertEqual(payload["estado"], "resuelto")
        self.assertEqual(payload["precepto"]["etiqueta"], "art. 68.1")
        self.assertEqual(payload["precepto"]["cita_lg19"], "art. 68.1")
        self.assertEqual(payload["precepto"]["pin"], "1")

    def test_vigencia_y_cierre_por_la_nota(self) -> None:
        vigencia_del_art = self.evento["payload"]["vigencia"]
        self.assertEqual(vigencia_del_art["desde"], "2012-10-31")
        self.assertEqual(vigencia_del_art["hasta"], "2013-01-01")
        self.assertEqual(vigencia_del_art["rol"], "vigente_del_ejercicio")
        fase = [
            fase
            for fase in self.evento["payload"]["fases"]
            if fase["source_id"] == "LIRPF_35_2006_PRE2013"
        ][0]
        self.assertEqual(fase["hasta"], "2013-01-01")
        self.assertEqual(fase["motivo"], "texto_anterior_al_cambio_fechado")

    def test_la_retroactividad_de_2011_se_informa_sin_bloquear(self) -> None:
        retro = self.evento["payload"]["retroactividad"]
        self.assertEqual(retro["clase"], "retroactiva")
        self.assertFalse(retro["review_required"])
        self.assertEqual(retro["afecta_al_ejercicio"], [])
        retroactivas = [efecto for efecto in retro["efectos"] if efecto["clase"] == "retroactiva"]
        self.assertEqual(retroactivas[0]["norma"], "Real Decreto-ley 20/2011")
        self.assertEqual(retroactivas[0]["fecha_de_efectos"], "2011-01-01")
        self.assertEqual(retroactivas[0]["fecha_de_la_norma"], "2011-12-30")
        self.assertEqual(self.evento["payload"]["bloqueos"], [])

    def test_la_retroactividad_de_2011_no_ensucia_2026(self) -> None:
        evento = consultar(REAL_ROOT, article="art-68", tax_year=2026, payload={"unit_path": ["1"]})
        self.assertEqual(evento["payload"]["source_id"], "LIRPF_35_2006_PRE2027_A")
        self.assertEqual(evento["payload"]["retroactividad"]["clase"], "retroactiva")
        self.assertFalse(evento["payload"]["retroactividad"]["review_required"])
        self.assertEqual(evento["payload"]["estado"], "resuelto")

    def test_sin_fecha_de_conocimiento_el_conocimiento_es_null(self) -> None:
        self.assertIsNone(self.evento["payload"]["conocimiento"]["fecha"])
        self.assertIsNone(self.evento["payload"]["conocimiento"]["conocida"])


class EjercicioSinInstantaneaTests(unittest.TestCase):
    """Un ejercicio sin redacción fijada no se rellena por parecido."""

    def test_2015_bloquea_y_deja_la_candidata(self) -> None:
        lg_temporal.clear_cache()
        evento = consultar(REAL_ROOT, article="art-68", tax_year=2015, payload={"unit_path": ["1"]})
        self.assertEqual(evento["payload"]["estado"], "bloqueado")
        self.assertIn("devengo_en_periodo_sin_redaccion_fijada", motivo(evento))
        self.assertEqual(evento["payload"]["vigencia"]["rol"], "sin_redaccion")
        self.assertEqual(evento["payload"]["vigencia"]["cobertura"], "sin_redaccion_vigente_fijada")
        self.assertEqual(evento["payload"]["source_id"], "LIRPF_35_2006_PRE2013")

    def test_disposicion_adicional_con_retroactividad_real(self) -> None:
        lg_temporal.clear_cache()
        evento = consultar(REAL_ROOT, article="da-61", tax_year=2026)
        self.assertEqual(evento["payload"]["precepto"]["cita_lg19"], "DA 61.ª")
        self.assertEqual(evento["payload"]["retroactividad"]["clase"], "retroactiva")
        self.assertTrue(evento["payload"]["retroactividad"]["afecta_al_ejercicio"])
        self.assertIn("reforma_retroactiva_en_el_periodo_consultado", motivo(evento))


class CatalunaDerogacionTests(unittest.TestCase):
    """El artículo compuesto catalán: 2026 vigente, 2027 derogado."""

    def test_2026_vigente(self) -> None:
        lg_temporal.clear_cache()
        evento = consultar(REAL_ROOT, boe_id=CATALUNA, article="art-684-2", tax_year=2026)
        self.assertEqual(evento["payload"]["estado"], "resuelto")
        self.assertEqual(evento["payload"]["vigencia"]["hasta"], "2027-02-01")

    def test_2027_derogado_bloquea(self) -> None:
        lg_temporal.clear_cache()
        evento = consultar(REAL_ROOT, boe_id=CATALUNA, article="art-684-2", tax_year=2027)
        self.assertEqual(evento["payload"]["estado"], "bloqueado")
        self.assertEqual(evento["payload"]["vigencia"]["rol"], "derogada")
        self.assertIn("precepto_derogado", motivo(evento))
        self.assertEqual(evento["payload"]["source_id"], "CCAA_CATALUNA")


# ------------------------------------------------------------------------- CLI


class CliTests(unittest.TestCase):
    """La CLI escribe el JSON por stdout y usa los códigos de salida de la familia."""

    def _ejecutar(self, *argumentos: str, entrada: str | None = None) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(REAL_ROOT), *argumentos],
            capture_output=True,
            text=True,
            input=entrada,
            timeout=300,
        )

    def test_cases_emite_json_con_esquema(self) -> None:
        proceso = self._ejecutar("--cases")
        self.assertEqual(proceso.returncode, 0, proceso.stderr)
        documento = json.loads(proceso.stdout)
        self.assertEqual(documento["schema"], "quod.inv.vigencia/1")
        self.assertEqual(documento["kind"], "inv_vigencia")
        self.assertEqual(documento["summary"]["eventos"], 6)
        self.assertEqual(
            documento["summary"]["bloqueados"] + documento["summary"]["resueltos"], 6
        )
        self.assertEqual(documento["summary"]["bloqueados"], 4)
        for evento in documento["events"]:
            self.assertEqual(set(evento), CONTRACT_KEYS)

    def test_cases_pre2027_y_2012(self) -> None:
        documento = json.loads(self._ejecutar("--cases").stdout)
        por_etiqueta = {
            evento["payload"]["consulta"]["etiqueta"]: evento for evento in documento["events"]
        }
        self.assertEqual(
            por_etiqueta["irpf-2026-pre2027"]["payload"]["source_id"], "LIRPF_35_2006_PRE2027_A"
        )
        self.assertEqual(por_etiqueta["irpf-2012-vivienda"]["payload"]["source_id"], "LIRPF_35_2006_PRE2013")
        self.assertEqual(por_etiqueta["irpf-2012-vivienda"]["payload"]["precepto"]["etiqueta"], "art. 68.1")

    def test_event_simple(self) -> None:
        proceso = self._ejecutar(
            "--event",
            json.dumps(
                {
                    "kind": "inv_vigencia",
                    "boe_id": LIRPF,
                    "article": "art-24",
                    "tax_year": 2026,
                    "payload": {"unit_path": []},
                }
            ),
        )
        self.assertEqual(proceso.returncode, 0, proceso.stderr)
        documento = json.loads(proceso.stdout)
        self.assertEqual(len(documento["events"]), 1)
        self.assertEqual(documento["events"][0]["payload"]["source_id"], "LIRPF_35_2006_PRE2027_A")

    def test_check_sale_1_si_hay_bloqueos(self) -> None:
        proceso = self._ejecutar(
            "--event",
            json.dumps(
                {
                    "kind": "inv_vigencia",
                    "boe_id": LIRPF,
                    "article": "art-24",
                    "tax_year": 2026,
                    "payload": {"unit_path": ["1", "a"]},
                }
            ),
            "--check",
        )
        self.assertEqual(proceso.returncode, 1)

    def test_check_sale_0_sin_bloqueos(self) -> None:
        proceso = self._ejecutar("--cases", "--check")
        self.assertEqual(proceso.returncode, 1)
        proceso = self._ejecutar(
            "--event",
            json.dumps(
                {
                    "kind": "inv_vigencia",
                    "boe_id": LIRPF,
                    "article": "art-24",
                    "tax_year": 2026,
                }
            ),
            "--check",
        )
        self.assertEqual(proceso.returncode, 0)

    def test_json_ilegible_sale_2(self) -> None:
        self.assertEqual(self._ejecutar("--event", "{no es json").returncode, 2)
        self.assertEqual(self._ejecutar("--events", "/no/existe.json").returncode, 2)

    def test_eventos_por_stdin(self) -> None:
        entrada = json.dumps(
            [
                {
                    "kind": "inv_vigencia",
                    "boe_id": LIRPF,
                    "article": "art-68",
                    "tax_year": 2012,
                    "payload": {"unit_path": ["1"]},
                }
            ]
        )
        proceso = self._ejecutar("--events", "-", entrada=entrada)
        self.assertEqual(proceso.returncode, 0, proceso.stderr)
        documento = json.loads(proceso.stdout)
        self.assertEqual(documento["events"][0]["payload"]["source_id"], "LIRPF_35_2006_PRE2013")

    def test_pretty_es_json_valido(self) -> None:
        proceso = self._ejecutar("--cases", "--pretty")
        self.assertIn("\n  ", proceso.stdout)
        json.loads(proceso.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
