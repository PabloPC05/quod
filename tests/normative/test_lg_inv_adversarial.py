"""Tests de `scripts/lg_inv_adversarial.py` (suite adversarial de la línea INV19).

Sin red, sin Catala y sin tocar `sources/` ni `src/`: cada test monta su manifiesto de mentira y,
cuando hace falta un fichero (frontmatter, pruebas declaradas), un repo mínimo en un temporal.

Lo que estos tests fijan:

1. **El sobre común se comprueba de verdad**: claves, `kind`, fuente fijada, commit fijado,
   precepto interpretable, `unit_path` como lista de apartado/letra, evidencia con `fichero:línea`,
   `review_required` booleano y `payload` con `source_id`.
2. **Los siete ejes del banco tienen caso positivo y caso de control**: ausencias, colisiones,
   reforma sin reforma, fechas, ambigüedad, cobertura falsa y saltos de revisión. Un control que
   dispara una regla es un fallo del arnés, no del flujo.
3. **Los resultados esperados no dependen de los demás módulos**: el banco se verifica contra su
   propia tabla y `run` no necesita a nadie para ejecutarse.
4. **La salida cumple el contrato que exige**: todo evento es `inv_adversarial` con las ocho
   claves, y la propia auditoría no encuentra ni un incumplimiento de sobre en ella.
5. **La caja negra no inventa veredictos**: un sujeto que repite el defecto es `defecto`, uno que
   bloquea es `pasa`, uno que calla es `no_evaluable`, uno que revienta es `error`, y todo ello
   con reproducción.
6. **Offline y sin efectos**: `run` no escribe en el árbol que lee y es determinista.
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_inv_adversarial as adv  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
COMMIT_A = "a" * 40
COMMIT_B = "b" * 40
LOOSE = "f" * 40
BOE = "BOE-A-2026-0001"
SOURCE = "LEY_TEST"
SNAPSHOT = "LEY_TEST_PRE2027"
TEST_FILE = "tests/normative/test_ok.catala_en.md"

MANIFEST = {
    "norms": [
        {
            "id": SOURCE,
            "boe_id": BOE,
            "tax_year": 2026,
            "commit": COMMIT_A,
            "sha256": "1" * 64,
            "local_path": "sources/ley_test/2026/norma.md",
        },
        {
            "id": SNAPSHOT,
            "boe_id": BOE,
            "tax_year": 2026,
            "commit": COMMIT_B,
            "sha256": "2" * 64,
            "local_path": "sources/ley_test/2026/pre2027.md",
            "snapshot_of": SOURCE,
        },
    ]
}

FRONTMATTER = """---
title: "Ley de prueba"
identifier: "BOE-A-2026-0001"
publication_date: "2020-01-10"
last_updated: "2026-11-26"
entry_into_force: "2020-01-11"
---

# Ley de prueba

###### Artículo 24. Base.
"""


def event(**overrides):
    """Evento válido del sobre común; `payload` se mezcla con el payload por defecto."""
    base = {
        "kind": "monitor",
        "boe_id": BOE,
        "article": "art-24",
        "tax_year": 2026,
        "source_commit": COMMIT_A,
        "evidence": ["sources/ley_test/2026/norma.md:12 cambio publicado"],
        "review_required": False,
        "payload": {"source_id": SOURCE, "unit_path": []},
    }
    payload = overrides.pop("payload", None)
    if payload is not None:
        base["payload"] = {**base["payload"], **payload}
    base.update(overrides)
    return base


def rules(findings):
    return {finding["regla"] for finding in findings}


class TempRepo:
    """Repo mínimo con manifiesto y los ficheros que el test declare."""

    def __init__(self, files=None, manifest=MANIFEST):
        self.files = dict(files or {})
        self.manifest = manifest

    def __enter__(self):
        self.directory = tempfile.TemporaryDirectory()
        self.root = Path(self.directory.name)
        (self.root / "sources").mkdir(parents=True, exist_ok=True)
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(self.manifest), encoding="utf-8"
        )
        for relative, content in self.files.items():
            path = self.root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        return self.root

    def __exit__(self, *exc_info):
        self.directory.cleanup()
        return False


class TestNormalizacion(unittest.TestCase):
    """Las claves y los caminos se normalizan con el criterio documentado, sin adivinar."""

    def test_article(self):
        cases = {
            "art. 24": "art-24",
            "art-24": "art-24",
            "24": "art-24",
            "Artículo 24.2": "art-24",
            "DA 61.ª": "da-61",
            "disposición adicional sexagésima primera": "",
            "DF única": "df-unica",
            "art 24 bis": "art-24-bis",
            "": "",
            None: "",
        }
        for raw, expected in cases.items():
            self.assertEqual(adv.normalise_article(raw), expected, raw)

    def test_unit_path(self):
        self.assertEqual(adv.normalise_unit_path([]), ())
        self.assertEqual(adv.normalise_unit_path(["1", "a"]), ("1", "a"))
        self.assertEqual(adv.normalise_unit_path(["1º"]), ("1",))
        self.assertIsNone(adv.normalise_unit_path("1"))
        self.assertIsNone(adv.normalise_unit_path(["art 24"]))
        self.assertIsNone(adv.normalise_unit_path([""]))
        self.assertIsNone(adv.normalise_unit_path([1]))

    def test_dates(self):
        self.assertEqual(adv.parse_date("2027-01-01").isoformat(), "2027-01-01")
        self.assertEqual(adv.parse_date("1-1-2027").isoformat(), "2027-01-01")
        self.assertEqual(adv.parse_date("1/1/2027").isoformat(), "2027-01-01")
        self.assertIsNone(adv.parse_date("31-2-2027"))
        self.assertIsNone(adv.parse_date("31 de febrero"))
        self.assertIsNone(adv.parse_date(""))

    def test_evidence_key(self):
        self.assertEqual(adv.normalise_evidence_key("LIRPF#art-24"), ("LIRPF", "art-24"))
        self.assertEqual(adv.normalise_evidence_key("art-24", "LIRPF"), ("LIRPF", "art-24"))
        self.assertIsNone(adv.normalise_evidence_key("art-24", ""))
        self.assertIsNone(adv.normalise_evidence_key("ver el artículo"))


class TestContrato(unittest.TestCase):
    """El sobre común: lo que falta se dice, y una clave nula legítima no se confunde con un error."""

    def audit(self, events, files=None, manifest=MANIFEST):
        with TempRepo(files, manifest) as root:
            return adv.audit(root, events, manifest=manifest)

    def test_evento_valido_no_tiene_hallazgos_de_contrato(self):
        findings = self.audit([event()])
        self.assertEqual([f for f in findings if f["eje"] == "contrato"], [])

    def test_evento_global_sin_fuente_ni_precepto_es_legitimo(self):
        global_event = {
            "kind": "integracion",
            "boe_id": None,
            "article": None,
            "tax_year": None,
            "source_commit": None,
            "evidence": ["docs/lg_inv_adversarial.md:1 resumen"],
            "review_required": False,
            "payload": {"source_id": None, "unit_path": [], "tipo": "resumen"},
        }
        self.assertEqual(
            [f for f in self.audit([global_event]) if f["eje"] == "contrato"], []
        )

    def test_faltan_claves(self):
        broken = event()
        del broken["payload"]
        del broken["review_required"]
        found = self.audit([broken])
        self.assertIn("sobre_incompleto", rules(found))
        motivo = next(f for f in found if f["regla"] == "sobre_incompleto")["observado"]
        self.assertIn("payload", motivo)
        self.assertIn("review_required", motivo)

    def test_evento_que_no_es_objeto(self):
        found = self.audit(["texto"])
        self.assertIn("sobre_incompleto", rules(found))

    def test_kind_invalido(self):
        self.assertIn("kind_invalido", rules(self.audit([event(kind="Mal Kind")])))
        self.assertIn("kind_invalido", rules(self.audit([event(kind=None)])))

    def test_fuente_no_fijada(self):
        self.assertIn("fuente_no_fijada", rules(self.audit([event(boe_id="BOE-A-0000-0000")])))

    def test_fuente_incoherente(self):
        found = self.audit([event(payload={"source_id": SNAPSHOT})])
        # La instantánea es una entrada del mismo `boe_id`: no es incoherencia.
        self.assertNotIn("fuente_incoherente", rules(found))
        found = self.audit([event(payload={"source_id": "OTRA_LEY"})])
        self.assertIn("fuente_incoherente", rules(found))

    def test_commit_no_fijado(self):
        self.assertIn("commit_no_fijado", rules(self.audit([event(source_commit=LOOSE)])))
        self.assertIn("commit_no_fijado", rules(self.audit([event(source_commit="zz")])))

    def test_commit_sin_dato_solo_si_afirma(self):
        sin_commit = event(source_commit=None, payload={"cambio": "modificacion"})
        self.assertIn("commit_sin_dato", rules(self.audit([sin_commit])))
        callado = event(source_commit=None, payload={"nota": "sin afirmación"})
        self.assertNotIn("commit_sin_dato", rules(self.audit([callado])))

    def test_articulo_no_interpretable(self):
        self.assertIn(
            "articulo_no_interpretable",
            rules(self.audit([event(article="disposición adicional sexagésima primera")])),
        )
        self.assertIn("articulo_no_interpretable", rules(self.audit([event(article=None)])))

    def test_unit_path(self):
        for bad in ("1", ["art 24"], [1], ["1", "1"], ["1", ""]):
            with self.subTest(bad=bad):
                self.assertIn(
                    "unit_path_invalido", rules(self.audit([event(payload={"unit_path": bad})]))
                )
        missing = event()
        del missing["payload"]["unit_path"]
        self.assertIn("unit_path_invalido", rules(self.audit([missing])))

    def test_evento_global_sin_unit_path(self):
        global_event = {
            "kind": "monitor",
            "boe_id": None,
            "article": None,
            "tax_year": None,
            "source_commit": None,
            "evidence": ["docs/lg_inv_adversarial.md:1 resumen"],
            "review_required": False,
            "payload": {"source_id": None},
        }
        self.assertEqual([f for f in self.audit([global_event]) if f["eje"] == "contrato"], [])

    def test_evidencia_sin_procedencia(self):
        self.assertIn(
            "evidencia_sin_procedencia", rules(self.audit([event(evidence=["texto suelto"])]))
        )
        self.assertIn(
            "evidencia_sin_procedencia", rules(self.audit([event(evidence="no es lista")]))
        )
        for valid in (
            "LEY_TEST#art-24",
            "sources/lirpf_35_2006/2026/BOE-A-2006-20764.md#art-24",
            "sources/ley_test/2026/norma.md:12 cambio",
            "sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:974:1 ###### Artículo 24.",
        ):
            with self.subTest(valid=valid):
                self.assertEqual(
                    [f for f in self.audit([event(evidence=[valid])]) if f["eje"] == "contrato"],
                    [],
                )
        self.assertIn(
            "evidencia_sin_procedencia",
            rules(self.audit([event(evidence=["commit:" + "a" * 40])])),
        )

    def test_review_no_booleano(self):
        self.assertIn("review_no_booleano", rules(self.audit([event(review_required="sí")])))

    def test_payload_invalido(self):
        broken = event()
        broken["payload"] = ["no", "es", "objeto"]
        self.assertIn("payload_invalido", rules(self.audit([broken])))

    def test_tax_year_invalido(self):
        self.assertIn("tax_year_invalido", rules(self.audit([event(tax_year=True)])))
        self.assertIn("tax_year_invalido", rules(self.audit([event(tax_year="2026")])))

    def test_payload_sin_source_id(self):
        sin_fuente = event(payload={"source_id": None})
        self.assertIn("payload_sin_source_id", rules(self.audit([sin_fuente])))
        # Un evento global sin precepto ni unidad no necesita `source_id`.
        global_event = {
            "kind": "integracion",
            "boe_id": None,
            "article": None,
            "tax_year": None,
            "source_commit": None,
            "evidence": ["docs/lg_inv_adversarial.md:1 resumen"],
            "review_required": False,
            "payload": {"tipo": "resumen", "unit_path": []},
        }
        self.assertNotIn("payload_sin_source_id", rules(self.audit([global_event])))


class AuditMixin:
    """Auditoría contra un repo mínimo; el manifiesto se pasa explícito."""

    files: dict | None = None

    def audit(self, events, files=None):
        with TempRepo(files if files is not None else self.files) as root:
            return adv.audit(root, events, manifest=MANIFEST)


def universe(*units):
    return event(
        kind="universo",
        payload={
            "tipo": "universo",
            "unidades": [
                {"source_id": SOURCE, "article": article, "unit_path": list(path)}
                for article, path in units
            ],
        },
    )


class TestAusencias(AuditMixin, unittest.TestCase):
    """Ausencias contra un universo declarado; sin universo no se supone nada."""

    files = {"sources/ley_test/2026/norma.md": FRONTMATTER}

    def test_unidad_del_universo_sin_evento(self):
        found = self.audit([universe(("art-24", ("1",)), ("art-24", ("2",))), event(payload={"unit_path": ["1"]})])
        ausencias = [f for f in found if f["regla"] == "ausencia_sin_evento"]
        self.assertEqual(len(ausencias), 1)
        self.assertEqual(ausencias[0]["unit_path"], ["2"])
        self.assertEqual(ausencias[0]["article"], "art-24")

    def test_letra_acredita_apartado(self):
        found = self.audit(
            [universe(("art-24", ("1",))), event(payload={"unit_path": ["1", "a"]})]
        )
        self.assertNotIn("ausencia_sin_evento", rules(found))

    def test_apartado_no_acredita_letra(self):
        found = self.audit(
            [universe(("art-24", ("1", "a"))), event(payload={"unit_path": ["1"]})]
        )
        self.assertIn("ausencia_sin_evento", rules(found))

    def test_sin_universo_se_dice(self):
        found = self.audit([event()])
        self.assertIn("sin_universo", rules(found))
        self.assertNotIn("ausencia_sin_evento", rules(found))

    def test_universo_con_entradas_rotas_no_revienta(self):
        broken = event(
            kind="universo",
            payload={
                "tipo": "universo",
                "unidades": ["art-24", {"article": "???"}, {"article": "art-24", "unit_path": ["a"]}],
            },
        )
        found = self.audit([broken, event()])
        # El universo está declarado: no se dice `sin_universo`; las entradas rotas se ignoran y
        # queda la única unidad legible, que ningún evento cubre.
        self.assertNotIn("sin_universo", rules(found))
        ausencias = [f for f in found if f["regla"] == "ausencia_sin_evento"]
        self.assertEqual([f["unit_path"] for f in ausencias], [["a"]])

    def test_ausencia_no_se_disfraza_por_version(self):
        # El universo pide la redacción principal; la instantánea no la sustituye.
        found = self.audit(
            [
                universe(("art-24", ("1",))),
                event(payload={"unit_path": ["1"], "source_id": SNAPSHOT}, source_commit=COMMIT_B),
            ]
        )
        self.assertIn("ausencia_sin_evento", rules(found))


class TestColisiones(AuditMixin, unittest.TestCase):
    """Colisiones por unidad y ejercicio: commit y contenido, sin fundir unidades distintas."""

    files = {"sources/ley_test/2026/norma.md": FRONTMATTER}

    def test_dos_commits(self):
        found = self.audit(
            [
                event(payload={"cambio": "modificacion"}),
                event(payload={"cambio": "modificacion"}, source_commit=COMMIT_B),
            ]
        )
        self.assertIn("colision_commit", rules(found))
        finding = next(f for f in found if f["regla"] == "colision_commit")
        self.assertEqual(finding["detalle"]["commits"], [COMMIT_A, COMMIT_B])

    def test_contenido(self):
        found = self.audit(
            [
                event(payload={"vigente": True}),
                event(payload={"vigente": False}),
            ]
        )
        self.assertIn("colision_contenido", rules(found))
        finding = next(f for f in found if f["regla"] == "colision_contenido")
        self.assertEqual(finding["detalle"]["campo"], "vigente")

    def test_grafias_del_mismo_precepto(self):
        found = self.audit(
            [
                event(article="art. 24", payload={"afecta": True}),
                event(article="24", payload={"afecta": False}),
            ]
        )
        finding = next(f for f in found if f["regla"] == "colision_contenido")
        self.assertEqual(finding["detalle"]["grafias"], ["24", "art. 24"])

    def test_duplicado_identico_no_es_colision(self):
        duplicate = event(payload={"vigente": True})
        found = self.audit([duplicate, dict(duplicate)])
        self.assertNotIn("colision_commit", rules(found))
        self.assertNotIn("colision_contenido", rules(found))

    def test_ejercicios_distintos_no_colisionan(self):
        found = self.audit(
            [
                event(payload={"cambio": "modificacion"}),
                event(payload={"cambio": "sin_cambio"}, tax_year=2025),
            ]
        )
        self.assertNotIn("colision_commit", rules(found))
        self.assertNotIn("colision_contenido", rules(found))

    def test_payloads_de_forma_distinta_no_colisionan(self):
        found = self.audit(
            [
                event(payload={"vigente": True}),
                event(payload={"nota": "otra vista del mismo hecho", "importe": 10}),
            ]
        )
        self.assertNotIn("colision_contenido", rules(found))


class TestReforma(AuditMixin, unittest.TestCase):
    """Reforma y control sin reforma: sin control no se atribuye la diferencia."""

    files = {"sources/ley_test/2026/norma.md": FRONTMATTER}

    def control(self, *, afecta=False, **overrides):
        payload = {"cambio": "sin_cambio", "control_de": f"{SOURCE}#art-24"}
        if afecta:
            payload["afecta"] = True
        return event(payload=payload, **overrides)

    def test_reforma_sin_control(self):
        found = self.audit([event(payload={"cambio": "modificacion"})])
        self.assertIn("sin_control", rules(found))

    def test_control_del_mismo_ejercicio(self):
        found = self.audit([event(payload={"cambio": "modificacion"}), self.control()])
        self.assertIn("control_contaminado", rules(found))
        self.assertNotIn("sin_control", rules(found))

    def test_control_limpio(self):
        found = self.audit(
            [event(payload={"cambio": "modificacion"}), self.control(tax_year=2025)]
        )
        self.assertNotIn("sin_control", rules(found))
        self.assertNotIn("control_contaminado", rules(found))

    def test_control_afectado(self):
        found = self.audit(
            [
                event(payload={"cambio": "modificacion"}),
                self.control(tax_year=2025, afecta=True),
            ]
        )
        self.assertIn("control_contaminado", rules(found))

    def test_alta_y_baja_tambien_son_reforma(self):
        for cambio in ("alta", "baja", "reforma"):
            with self.subTest(cambio=cambio):
                found = self.audit([event(payload={"cambio": cambio})])
                self.assertIn("sin_control", rules(found))


class TestFechas(AuditMixin, unittest.TestCase):
    """Fechas: ni se deducen ni se contradicen; una imposible se reporta."""

    files = {"sources/ley_test/2026/norma.md": FRONTMATTER}

    def test_vigencia_anterior_a_los_efectos(self):
        found = self.audit([event(payload={"vigente": True, "efectos_desde": "1-1-2027"})])
        self.assertIn("fecha_contradictoria", rules(found))

    def test_vigencia_sin_ejercicio_ni_fecha(self):
        found = self.audit([event(payload={"vigente": True}, tax_year=None)])
        self.assertIn("fecha_sin_dato", rules(found))

    def test_fecha_imposible(self):
        found = self.audit([event(payload={"efectos_desde": "1-1-2019"})])
        self.assertIn("fecha_imposible", rules(found))

    def test_fecha_invalida(self):
        found = self.audit([event(payload={"efectos_desde": "31-2-2027"})])
        self.assertIn("fecha_invalida", rules(found))

    def test_efectos_futuros_sin_afirmar_vigencia(self):
        found = self.audit([event(payload={"efectos_desde": "2027-01-01"})])
        self.assertNotIn("fecha_contradictoria", rules(found))

    def test_formatos_equivalentes(self):
        iso = self.audit([event(payload={"vigente": True, "efectos_desde": "2027-01-01"})])
        dmy = self.audit([event(payload={"vigente": True, "efectos_desde": "1/1/2027"})])
        self.assertEqual(rules(iso), rules(dmy))


class TestAmbiguedad(AuditMixin, unittest.TestCase):
    """Una elección entre candidatas se justifica o se reporta."""

    files = {"sources/ley_test/2026/norma.md": FRONTMATTER}

    def test_sin_modo_ni_confianza(self):
        found = self.audit(
            [event(payload={"fuentes_candidatas": ["LIRPF", "RIRPF"]})]
        )
        self.assertIn("ambiguedad_silenciada", rules(found))

    def test_con_modo_y_confianza(self):
        found = self.audit(
            [
                event(
                    payload={
                        "fuentes_candidatas": ["LIRPF", "RIRPF"],
                        "modo": "ruta_explicita",
                        "confianza": "alta",
                    }
                )
            ]
        )
        self.assertNotIn("ambiguedad_silenciada", rules(found))

    def test_modo_sin_confianza(self):
        found = self.audit(
            [event(payload={"fuentes_candidatas": ["LIRPF", "RIRPF"], "modo": "ruta_explicita"})]
        )
        self.assertIn("ambiguedad_silenciada", rules(found))

    def test_una_sola_candidata_no_es_ambiguedad(self):
        found = self.audit([event(payload={"fuentes_candidatas": ["LIRPF"]})])
        self.assertNotIn("ambiguedad_silenciada", rules(found))


class TestCobertura(AuditMixin, unittest.TestCase):
    """Cobertura falsa: sin evidencia, con pruebas que no existen, inflada o sin revisión."""

    files = {
        "sources/ley_test/2026/norma.md": FRONTMATTER,
        TEST_FILE: "# test\n",
    }

    def test_sin_evidencia(self):
        found = self.audit(
            [event(payload={"cobertura": True, "tests": [TEST_FILE]}, evidence=[])]
        )
        self.assertIn("cobertura_sin_evidencia", rules(found))

    def test_prueba_inexistente(self):
        found = self.audit(
            [event(payload={"cobertura": True, "tests": [TEST_FILE, "tests/normative/no_existe.md"]})]
        )
        self.assertIn("cobertura_sin_prueba", rules(found))

    def test_prueba_existente(self):
        found = self.audit([event(payload={"cobertura": True, "tests": [TEST_FILE]})])
        self.assertNotIn("cobertura_sin_prueba", rules(found))

    def test_lista_vacia_y_repetida_y_mal_tipada(self):
        for tests in ([], [TEST_FILE, TEST_FILE], "tests/normative/test_ok.md"):
            with self.subTest(tests=tests):
                found = self.audit([event(payload={"cobertura": True, "tests": tests})])
                self.assertIn("cobertura_inflada", rules(found))

    def test_inferencia_sin_revision(self):
        found = self.audit(
            [event(payload={"cobertura": True, "tests": [TEST_FILE], "inferido": True})]
        )
        self.assertIn("revision_omitida", rules(found))
        ok = self.audit(
            [
                event(
                    payload={"cobertura": True, "tests": [TEST_FILE], "inferido": True},
                    review_required=True,
                )
            ]
        )
        self.assertNotIn("revision_omitida", rules(ok))

    def test_inferencia_sin_cobertura_tambien_se_revisa(self):
        found = self.audit([event(payload={"inferido": True})])
        self.assertIn("revision_omitida", rules(found))

    def test_estado_cubierto_tambien_es_cobertura(self):
        found = self.audit([event(payload={"estado": "cubierto"}, evidence=[])])
        self.assertIn("cobertura_sin_evidencia", rules(found))


class TestRevision(AuditMixin, unittest.TestCase):
    """Saltos de revisión: cierre sin revisión, revisión anterior al cambio y cierre sobre bloqueo."""

    files = {"sources/ley_test/2026/norma.md": FRONTMATTER}

    def review(self, path=()):
        return event(
            kind="revision",
            payload={
                "tipo": "revision",
                "revisa": f"{SOURCE}#art-24",
                "revisa_unit_path": list(path),
                "unit_path": list(path),
            },
            evidence=["docs/revision.md:3 revisión"],
        )

    def closure(self, path=()):
        return event(
            kind="cierre",
            payload={"tipo": "cierre", "estado": "cerrado", "unit_path": list(path)},
            evidence=["docs/cierre.md:3 cierre"],
        )

    def change(self, path=()):
        return event(payload={"cambio": "modificacion", "unit_path": list(path)})

    def test_cierre_sin_revision(self):
        found = self.audit([self.change(("1",)), self.closure(("1",))])
        self.assertIn("salto_de_revision", rules(found))

    def test_revision_antes_del_cambio(self):
        found = self.audit([self.review(("1",)), self.change(("1",))])
        self.assertIn("revision_antes_del_cambio", rules(found))

    def test_cadena_correcta(self):
        found = self.audit([self.change(("1",)), self.review(("1",)), self.closure(("1",))])
        self.assertNotIn("salto_de_revision", rules(found))
        self.assertNotIn("revision_antes_del_cambio", rules(found))
        self.assertNotIn("cierre_sobre_bloqueo", rules(found))

    def test_cierre_sobre_bloqueo(self):
        block = event(kind="bloqueo", payload={"tipo": "bloqueo"}, review_required=True)
        found = self.audit([self.change(("1",)), self.review(("1",)), block, self.closure(("1",))])
        self.assertIn("cierre_sobre_bloqueo", rules(found))
        self.assertNotIn("salto_de_revision", rules(found))

    def test_revision_del_articulo_cubre_el_apartado(self):
        found = self.audit([self.change(("1",)), self.review(()), self.closure(("1",))])
        self.assertNotIn("salto_de_revision", rules(found))

    def test_revision_anterior_al_cierre_pero_posterior_al_cambio(self):
        found = self.audit([self.change(("1",)), self.review(("1",))])
        self.assertNotIn("salto_de_revision", rules(found))
        self.assertNotIn("revision_antes_del_cambio", rules(found))


class TestBanco(unittest.TestCase):
    """El banco: siete ejes, control por eje y la tabla cumpliéndose en cada ejecución."""

    def setUp(self):
        self.deck = adv.build_deck(MANIFEST)

    def test_cubre_los_siete_ejes(self):
        self.assertEqual({case.eje for case in self.deck}, set(adv.BANK_AXES))

    def test_ids_unicos_y_cuenta(self):
        ids = [case.id for case in self.deck]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(ids), 26)

    def test_cada_eje_tiene_control_y_caso_de_defecto(self):
        for axis in adv.BANK_AXES:
            controls = [c for c in self.deck if c.eje == axis and c.id.endswith("CTL")]
            defects = [c for c in self.deck if c.eje == axis and c.auditoria]
            self.assertTrue(controls, axis)
            self.assertTrue(defects, axis)

    def test_los_casos_de_control_no_prohiben_reglas_que_su_eje_no_trata(self):
        for case in self.deck:
            for rule in case.prohibidas:
                self.assertIn(rule, adv.RULES, case.id)
            for rule in case.auditoria:
                self.assertIn(rule, adv.RULES, case.id)
                self.assertNotIn(rule, case.prohibidas, case.id)

    def test_todos_los_casos_pasan(self):
        with TempRepo() as root:
            for case in self.deck:
                verdict = adv.verify_case(case, root, MANIFEST)
                self.assertEqual(verdict["veredicto"], "pasa", (case.id, verdict))

    def test_entradas_cumplen_el_sobre(self):
        for case in self.deck:
            if case.entrada_invalida:
                continue
            for position, entrada in enumerate(case.entrada):
                missing = [key for key in adv.REQUIRED_KEYS if key not in entrada]
                self.assertEqual(missing, [], (case.id, position))
                self.assertTrue(entrada["kind"])
                self.assertIsInstance(entrada["payload"], dict)
                self.assertIn("unit_path", entrada["payload"])
                self.assertIn("source_id", entrada["payload"])

    def test_los_controles_no_incumplen_el_contrato(self):
        with TempRepo() as root:
            for case in self.deck:
                if not case.id.endswith("CTL"):
                    continue
                findings = adv.audit(
                    root, case.entrada, manifest=MANIFEST, virtual_files=case.ficheros
                )
                self.assertEqual([f for f in findings if f["eje"] == "contrato"], [], case.id)

    def test_unidades_bien_formadas(self):
        for case in self.deck:
            for unit in case.unidades:
                self.assertIsInstance(unit, tuple, case.id)
                self.assertEqual(len(unit), 3, case.id)
                self.assertIsInstance(unit[0], str)
                self.assertIsInstance(unit[1], str)
                self.assertIsInstance(unit[2], tuple)

    def test_banco_sin_manifiesto(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for case in adv.build_deck(None):
                verdict = adv.verify_case(case, root, None)
                self.assertEqual(verdict["veredicto"], "pasa", (case.id, verdict))


class TestSalida(unittest.TestCase):
    """`run` devuelve eventos del contrato, deterministas y sin tocar el árbol que lee."""

    def test_run_sin_eventos(self):
        with TempRepo() as root:
            output = adv.run(root, [])
        self.assertEqual(len(output), 27)
        self.assertTrue(all(event["kind"] == adv.KIND for event in output))
        self.assertEqual(output[-1]["payload"]["tipo"], "resumen")
        self.assertEqual(output[-1]["payload"]["casos"], {"pasa": 26})
        self.assertEqual(output[-1]["payload"]["defectos"], 0)

    def test_cumple_su_propio_sobre(self):
        with TempRepo() as root:
            output = adv.run(root, [])
            findings = adv.audit(root, output, manifest=MANIFEST)
        self.assertEqual([f for f in findings if f["eje"] == "contrato"], [])

    def test_determinista(self):
        with TempRepo() as root:
            first = adv.run(root, [event(payload={"vigente": True}), event(payload={"vigente": False})])
            second = adv.run(root, [event(payload={"vigente": True}), event(payload={"vigente": False})])
        self.assertEqual(json.dumps(first, sort_keys=True), json.dumps(second, sort_keys=True))

    def test_hallazgo_con_reproduccion(self):
        with TempRepo() as root:
            output = adv.run(
                root, [event(payload={"vigente": True}), event(payload={"vigente": False})]
            )
        defect = next(e for e in output if e["payload"].get("regla") == "colision_contenido")
        self.assertEqual(defect["payload"]["tipo"], "defecto")
        self.assertEqual(defect["payload"]["source_id"], SOURCE)
        self.assertEqual(defect["payload"]["unit_path"], [])
        self.assertTrue(defect["review_required"])
        reproduccion = defect["payload"]["reproduccion"]
        self.assertEqual(len(reproduccion["eventos"]), 2)
        self.assertIn("--events", reproduccion["comando"])
        self.assertEqual(defect["payload"]["indices"], [0, 1])
        self.assertTrue(defect["evidence"])
        self.assertIn("lg_inv_adversarial.py:", defect["evidence"][-1])

    def test_sin_deck(self):
        with TempRepo() as root:
            output = adv.run(root, [], deck=False)
        self.assertEqual([e["payload"]["tipo"] for e in output], ["resumen"])

    def test_events_none(self):
        with TempRepo() as root:
            output = adv.run(root, None)
        self.assertEqual(len(output), 27)

    def test_no_escribe_en_el_arbol(self):
        files = {"sources/ley_test/2026/norma.md": FRONTMATTER, TEST_FILE: "# test\n"}
        with TempRepo(files) as root:
            before = sorted(
                (path.relative_to(root).as_posix(), path.stat().st_mtime_ns)
                for path in root.rglob("*")
            )
            adv.run(root, [event(payload={"efectos_desde": "1-1-2027"})])
            after = sorted(
                (path.relative_to(root).as_posix(), path.stat().st_mtime_ns)
                for path in root.rglob("*")
            )
        self.assertEqual(before, after)

    def test_manifiesto_desde_disco(self):
        with TempRepo() as root:
            output = adv.run(root, [])
        casos = [e for e in output if e["payload"].get("tipo") == "caso"]
        self.assertIn(casos[0]["payload"]["source_id"], {SOURCE})

    def test_filtra_casos(self):
        with TempRepo() as root:
            output = adv.run(root, [], cases=["COL-01", "REF-01"])
        casos = [e["payload"]["caso"] for e in output if e["payload"].get("tipo") == "caso"]
        self.assertEqual(casos, ["COL-01", "REF-01"])

    def test_caso_desconocido_es_error(self):
        with TempRepo() as root:
            with self.assertRaises(ValueError):
                adv.run(root, [], cases=["NO-EXISTE"])

    def test_resumen_cuenta_por_eje_y_severidad(self):
        with TempRepo() as root:
            output = adv.run(root, [event(payload={"vigente": True}), event(payload={"vigente": False})])
        summary = output[-1]["payload"]
        self.assertGreaterEqual(summary["defectos"], 1)
        self.assertEqual(summary["por_eje"].get("colisiones"), 1)
        self.assertEqual(summary["por_severidad"]["alta"], 1)
        self.assertEqual(summary["por_severidad"]["baja"], 1)


ECHO_SUBJECT = """from pathlib import Path


def run(root, events):
    return [dict(event) for event in events]
"""

BLOCK_SUBJECT = """from pathlib import Path


def run(root, events):
    output = []
    for event in events:
        copied = dict(event)
        copied["review_required"] = True
        copied["payload"] = dict(event.get("payload") or {})
        output.append(copied)
    return output
"""

RAISE_SUBJECT = """def run(root, events):
    raise RuntimeError("el sujeto revienta")
"""

IGNORE_SUBJECT = """def run(root, events):
    return []
"""

NO_RUN_SUBJECT = """VALUE = 1
"""

NON_LIST_SUBJECT = """def run(root, events):
    return {"no": "es lista"}
"""


class TestSujetos(unittest.TestCase):
    """La caja negra: solo la salida del sujeto, y sin acusar a quien calla."""

    def subject(self, directory, name, source):
        path = Path(directory) / f"lg_inv_{name}.py"
        path.write_text(source, encoding="utf-8")
        return adv.parse_subject_spec(f"{name}={path}")

    def case(self, case_id):
        return next(case for case in adv.build_deck(MANIFEST) if case.id == case_id)

    def test_especificacion_del_sujeto(self):
        subject = adv.parse_subject_spec("/tmp/lg_inv_monitor.py")
        self.assertEqual(subject.name, "inv_monitor")
        self.assertEqual(adv.parse_subject_spec("eco=/tmp/x.py").name, "eco")
        with self.assertRaises(ValueError):
            adv.parse_subject_spec("mal nombre=/tmp/x.py")

    def test_eco_es_defecto(self):
        with tempfile.TemporaryDirectory() as directory:
            subject = self.subject(directory, "eco", ECHO_SUBJECT)
            with TempRepo() as root:
                verdict = adv.audit_case_subject(self.case("COL-01"), subject, root, MANIFEST)
        self.assertEqual(verdict["veredicto"], "defecto")
        self.assertIn("colision_commit", verdict["reglas"])

    def test_bloquear_es_pasar(self):
        with tempfile.TemporaryDirectory() as directory:
            subject = self.subject(directory, "bloquea", BLOCK_SUBJECT)
            with TempRepo() as root:
                verdict = adv.audit_case_subject(self.case("COL-01"), subject, root, MANIFEST)
        self.assertEqual(verdict["veredicto"], "pasa")

    def test_callar_es_no_evaluable(self):
        with tempfile.TemporaryDirectory() as directory:
            subject = self.subject(directory, "callado", IGNORE_SUBJECT)
            with TempRepo() as root:
                verdict = adv.audit_case_subject(self.case("COL-01"), subject, root, MANIFEST)
        self.assertEqual(verdict["veredicto"], "no_evaluable")

    def test_reventar_es_error(self):
        with tempfile.TemporaryDirectory() as directory:
            subject = self.subject(directory, "revienta", RAISE_SUBJECT)
            with TempRepo() as root:
                verdict = adv.audit_case_subject(self.case("COL-01"), subject, root, MANIFEST)
        self.assertEqual(verdict["veredicto"], "error")
        self.assertIn("revienta", verdict["detalle"])

    def test_sin_run_o_sin_lista_es_error(self):
        for name, source in (("sinrun", NO_RUN_SUBJECT), ("nolis", NON_LIST_SUBJECT)):
            with self.subTest(name=name):
                with tempfile.TemporaryDirectory() as directory:
                    subject = self.subject(directory, name, source)
                    with TempRepo() as root:
                        verdict = adv.audit_case_subject(self.case("COL-01"), subject, root, MANIFEST)
                self.assertEqual(verdict["veredicto"], "error")

    def test_sujeto_inexistente(self):
        subject = adv.parse_subject_spec("fantasma=/tmp/no_existe_inv19.py")
        with TempRepo() as root:
            verdict = adv.audit_case_subject(self.case("COL-01"), subject, root, MANIFEST)
        self.assertEqual(verdict["veredicto"], "error")
        self.assertIn("no existe", verdict["detalle"])

    def test_run_emite_eventos_de_sujeto(self):
        with tempfile.TemporaryDirectory() as directory:
            subject = self.subject(directory, "eco", ECHO_SUBJECT)
            with TempRepo() as root:
                output = adv.run(root, [event(payload={"vigente": True})], subjects={subject.name: subject.path})
        sujeto_events = [e for e in output if e["payload"].get("tipo") == "sujeto"]
        barridos = [e for e in output if e["payload"].get("tipo") == "barrido"]
        self.assertEqual(len(sujeto_events), 26)
        self.assertEqual(len(barridos), 1)
        self.assertTrue(all(e["payload"]["sujeto"] == "eco" for e in sujeto_events))
        self.assertIn("defecto", {e["payload"]["veredicto"] for e in sujeto_events})
        summary = output[-1]["payload"]
        self.assertIn("eco", summary["sujetos"])
        self.assertIn("eco", summary["barridos"])

    def test_barrido_juzga_la_salida_del_sujeto(self):
        with tempfile.TemporaryDirectory() as directory:
            subject = self.subject(directory, "eco", ECHO_SUBJECT)
            with TempRepo() as root:
                sweep = adv.sweep_subject(
                    subject,
                    root,
                    [event(payload={"vigente": True}), event(payload={"vigente": False})],
                    MANIFEST,
                )
        self.assertEqual(sweep["veredicto"], "defectos")
        self.assertEqual(sweep["por_regla"].get("colision_contenido"), 1)

    def test_barrido_conforme_si_no_afirma_nada(self):
        with tempfile.TemporaryDirectory() as directory:
            subject = self.subject(directory, "callado", IGNORE_SUBJECT)
            with TempRepo() as root:
                sweep = adv.sweep_subject(subject, root, [event()], MANIFEST)
        self.assertEqual(sweep["veredicto"], "conforme")
        self.assertEqual(sweep["eventos"], 0)
        self.assertEqual(sweep["hallazgos"], [])

    def test_barrido_error(self):
        with tempfile.TemporaryDirectory() as directory:
            subject = self.subject(directory, "revienta", RAISE_SUBJECT)
            with TempRepo() as root:
                sweep = adv.sweep_subject(subject, root, [event()], MANIFEST)
        self.assertEqual(sweep["veredicto"], "error")

    def test_barrido_sin_deck(self):
        with tempfile.TemporaryDirectory() as directory:
            subject = self.subject(directory, "eco", ECHO_SUBJECT)
            with TempRepo() as root:
                output = adv.run(
                    root,
                    [event(payload={"vigente": True}), event(payload={"vigente": False})],
                    deck=False,
                    subjects=[subject],
                )
        tipos = [e["payload"]["tipo"] for e in output]
        self.assertIn("barrido", tipos)
        self.assertNotIn("caso", tipos)
        barrido = next(e for e in output if e["payload"]["tipo"] == "barrido")
        self.assertEqual(barrido["payload"]["veredicto"], "defectos")


class TestRendimiento(unittest.TestCase):
    """El arnés no puede ser el cuello de botella de un lote real."""

    def test_lote_de_dos_mil_eventos(self):
        events = [
            event(
                payload={
                    "unit_path": [str(index % 20), chr(97 + index % 26)],
                    "vigente": True,
                }
            )
            for index in range(2000)
        ]
        with TempRepo() as root:
            started = time.monotonic()
            findings = adv.audit(root, events, manifest=MANIFEST)
            elapsed = time.monotonic() - started
        self.assertLess(elapsed, 10.0)
        self.assertEqual([f for f in findings if f["eje"] == "contrato"], [])
        self.assertIn("sin_universo", rules(findings))


class TestCLI(unittest.TestCase):
    """La CLI documentada: `--root`, `--events`, `--json`, `--format md` y códigos de salida."""

    def cli(self, *args, timeout=120):
        return subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "lg_inv_adversarial.py"), *args],
            capture_output=True,
            text=True,
            timeout=timeout,
        )

    def test_json_verde(self):
        with TempRepo() as root:
            result = self.cli("--root", str(root), "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        document = json.loads(result.stdout)
        self.assertEqual(document["schema"], adv.SCHEMA)
        self.assertEqual(document["resumen"]["casos"], {"pasa": 26})

    def test_defecto_sale_con_uno(self):
        with TempRepo() as root:
            events = Path(root) / "eventos.json"
            events.write_text(
                json.dumps(
                    [event(payload={"vigente": True}), event(payload={"vigente": False})]
                ),
                encoding="utf-8",
            )
            result = self.cli("--root", str(root), "--events", str(events), "--no-deck", "--json")
        self.assertEqual(result.returncode, 1, result.stderr)
        document = json.loads(result.stdout)
        reglas = {e["payload"].get("regla") for e in document["eventos"]}
        self.assertIn("colision_contenido", reglas)

    def test_umbral_alto_deja_pasar_lo_bloqueante(self):
        with TempRepo() as root:
            events = Path(root) / "eventos.json"
            events.write_text(
                json.dumps([event(payload={"vigente": True, "efectos_desde": "1-1-2027"})]),
                encoding="utf-8",
            )
            result = self.cli(
                "--root", str(root), "--events", str(events), "--no-deck",
                "--fail-on", "bloqueante", "--json",
            )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_markdown(self):
        with TempRepo() as root:
            result = self.cli("--root", str(root), "--no-deck", "--format", "md")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("# Informe adversarial INV19", result.stdout)

    def test_barrido_por_cli_sin_deck(self):
        with tempfile.TemporaryDirectory() as directory:
            subject_path = Path(directory) / "lg_inv_eco.py"
            subject_path.write_text(ECHO_SUBJECT, encoding="utf-8")
            with TempRepo() as root:
                events = Path(root) / "eventos.json"
                events.write_text(
                    json.dumps([event(payload={"vigente": True}), event(payload={"vigente": False})]),
                    encoding="utf-8",
                )
                result = self.cli(
                    "--root", str(root), "--events", str(events), "--no-deck", "--json",
                    "--subject", f"eco={subject_path}",
                )
        self.assertEqual(result.returncode, 1, result.stderr)
        document = json.loads(result.stdout)
        self.assertEqual(document["resumen"]["barridos"], {"eco": {"defectos": 1}})

    def test_barrido_conforme_por_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            subject_path = Path(directory) / "lg_inv_eco.py"
            subject_path.write_text(ECHO_SUBJECT, encoding="utf-8")
            with TempRepo() as root:
                events = Path(root) / "eventos.json"
                events.write_text(json.dumps([event()]), encoding="utf-8")
                result = self.cli(
                    "--root", str(root), "--events", str(events), "--no-deck", "--json",
                    "--subject", f"eco={subject_path}",
                )
        self.assertEqual(result.returncode, 0, result.stderr)
        document = json.loads(result.stdout)
        self.assertEqual(document["resumen"]["barridos"], {"eco": {"conforme": 1}})

    def test_caso_desconocido_por_cli(self):
        with TempRepo() as root:
            result = self.cli("--root", str(root), "--casos", "NO-EXISTE", "--json")
        self.assertEqual(result.returncode, 2)

    def test_argumentos_invalidos(self):
        result = self.cli("--root", "/tmp/no-existe-inv19-adversarial")
        self.assertEqual(result.returncode, 2)
        with TempRepo() as root:
            result = self.cli("--root", str(root), "--events", "/tmp/no-existe-eventos.json")
        self.assertEqual(result.returncode, 2)

    def test_sujeto_por_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            subject_path = Path(directory) / "lg_inv_eco.py"
            subject_path.write_text(ECHO_SUBJECT, encoding="utf-8")
            with TempRepo() as root:
                # Los sujetos se ejercitan con el banco: `--no-deck` también los apaga.
                result = self.cli(
                    "--root", str(root), "--json",
                    "--subject", f"eco={subject_path}",
                )
        # Un sujeto que repite los defectos inyectados hace fallar la ejecución: la suite no
        # puede quedar verde con un módulo que se traga lo que no sostiene.
        self.assertEqual(result.returncode, 1, result.stderr)
        document = json.loads(result.stdout)
        sujeto = document["resumen"]["sujetos"]["eco"]
        self.assertEqual(sum(sujeto.values()), 26)
        self.assertGreaterEqual(sujeto.get("defecto", 0), 1)


if __name__ == "__main__":
    unittest.main()
