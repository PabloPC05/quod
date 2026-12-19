"""Tests de `scripts/lg_inv_clasifica.py` (clasificación por unidad de la línea INV19).

Sin red, sin Catala y sin tocar `sources/` ni `src/` del repositorio: el corpus de la mayoría de
los casos es un repo mínimo de mentira (`sources/MANIFEST.json` + fuentes con la forma de
legalize-es), y solo la muestra IRPF y su medición se evalúan sobre la LIRPF fijada de verdad.

Lo que estos tests fijan:

1. **Una unidad, no un precepto.** El cuerpo se parte en artículo, apartado, letra y ordinal;
   `unit_path` es la ruta (`[]`, `["1"]`, `["2","c","1"]`), el texto previo al primer apartado es el
   artículo y las notas de consolidación (`> <small>…`) no se clasifican.
2. **Etiquetas acumulativas con evidencia literal.** Una unidad lleva todas las etiquetas que su
   texto sostiene, cada una con `fichero:línea «fragmento»`, y el fragmento es texto literal del
   fichero.
3. **Abstención con motivo.** Fuente ausente, fuente sin índice, precepto sin texto, precepto no
   indexado y unidad inexistente se responden con una abstención y nunca con una unidad inventada.
4. **Contrato de eventos LG19.** Las ocho claves del sobre, `kind` con el nombre del módulo,
   `article` como clave del registro y el `payload` con `source_id` y `unit_path`; los eventos pasan
   el contrato de `lg_integracion` y la validación de `lg_cola` cuando tienen artículo.
5. **Muestra IRPF medida y publicada.** La coincidencia de la muestra se mide, la discrepancia
   conocida se publica (no se ajusta la expectativa) y las dos etiquetas nuevas se cuentan.
6. **Determinismo y silencio.** Dos ejecuciones dan lo mismo y el módulo no escribe en el repo.
"""

from __future__ import annotations

import io
import json
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_cola  # noqa: E402  (validación real de eventos de la línea)
import lg_integracion  # noqa: E402  (contrato común de los `scripts/lg_*.py`)
import lg_inv_clasifica as inv  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
COMMIT = "a" * 40
COMMIT_SNAPSHOT = "b" * 40
COMMIT_SIN_INDICE = "c" * 40
COMMIT_AUSENTE = "d" * 40

#: Fuente de prueba con la forma del texto consolidado: encabezados de legalize-es, apartados con
#: el punto escapado (`1\.`), letras `a)`, ordinales `1.ª` y notas `> <small>`.
LEY_A = """---
title: "Ley 1/2020, de 1 de enero, de prueba"
identifier: "BOE-A-2020-0001"
---

# Ley 1/2020, de 1 de enero, de prueba

###### Artículo 1. Objeto.

Se considerarán rentas las que se enumeran en el artículo 2 de esta Ley.

###### Artículo 2. Base.

Texto previo al primer apartado, a los efectos de esta ley.

1\\. El importe del rendimiento se obtendrá multiplicando por 100 el cociente.

2\\. Cuando el contribuyente sea el cónyuge, se aplicará lo siguiente:

a) Con el límite de 1.500 euros anuales.

b) Salvo que proceda otra cosa.

c) Las siguientes prestaciones:

1.ª Si la suma no supera 1.500 euros anuales.

> <small>Se modifica, con efectos desde 1 de enero de 2027, por el art. 3 de la Ley 2/2021.</small>

###### Artículo 3. Obligación de declarar.

Los contribuyentes estarán obligados a presentar declaración en el plazo que reglamentariamente se
establezca, sin perjuicio de lo dispuesto en el artículo 2 de esta Ley.

###### Artículo 4. Derogado.

> <small>Se deroga por la Ley 2/2021.</small>

###### Artículo 5. Cita transcrita.

> «Uno. El importe se obtendrá multiplicando por 100 el cociente.»

> <small>Se modifica por el art. 3 de la Ley 2/2021.</small>
"""

#: Norma sin encabezados de precepto: la abstención `fuente_sin_indice` de una norma foral de PDF.
SIN_INDICE = "Texto plano de una norma foral, sin encabezados markdown.\n"

MANIFEST = {
    "source_repo": "https://example.invalid/quod",
    "pinned_commit": COMMIT,
    "pinned_commit_note": "corpus sintético de los tests",
    "norms": [
        {
            "id": "LEY_A",
            "boe_id": "BOE-A-2020-0001",
            "tax_year": 2026,
            "commit": COMMIT,
            "sha256": "0" * 64,
            "local_path": "sources/ley_a.md",
        },
        {
            "id": "LEY_A_PRE2027",
            "boe_id": "BOE-A-2020-0001",
            "tax_year": 2026,
            "commit": COMMIT_SNAPSHOT,
            "sha256": "1" * 64,
            "local_path": "sources/ley_a.md",
            "snapshot_of": "LEY_A",
            "use_for": ["art. 2"],
        },
        {
            "id": "LEY_B",
            "boe_id": "BOE-A-2020-0002",
            "tax_year": 2026,
            "commit": COMMIT_SIN_INDICE,
            "sha256": "2" * 64,
            "local_path": "sources/sin_indice.md",
        },
        {
            "id": "LEY_C",
            "boe_id": "BOE-A-2020-0003",
            "tax_year": 2026,
            "commit": COMMIT_AUSENTE,
            "sha256": "3" * 64,
            "local_path": "sources/no_existe.md",
        },
    ],
}


def build_repo(base: Path) -> Path:
    """Repo mínimo con la forma del real: manifest, una fuente indexable y una sin índice."""
    (base / "sources").mkdir(parents=True, exist_ok=True)
    (base / "sources" / "ley_a.md").write_text(LEY_A, encoding="utf-8")
    (base / "sources" / "sin_indice.md").write_text(SIN_INDICE, encoding="utf-8")
    (base / "sources" / "MANIFEST.json").write_text(
        json.dumps(MANIFEST, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    return base


class FixtureCase(unittest.TestCase):
    """Cada clase levanta su propio repo de mentira y lo borra al terminar."""

    root: Path

    @classmethod
    def setUpClass(cls) -> None:
        cls.tmp = Path(tempfile.mkdtemp(prefix="lg_inv_clasifica_"))
        cls.root = build_repo(cls.tmp)
        cls.events = inv.run(cls.root)

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls.tmp, ignore_errors=True)

    # -- ayudas ---------------------------------------------------------------------
    def event_for(self, article: str, unit_path: tuple[str, ...] = ()) -> dict:
        for event in self.events:
            if event["article"] != article:
                continue
            if tuple(event["payload"].get("unit_path") or ()) == unit_path:
                return event
        self.fail(f"no hay evento para {article} {unit_path}")

    def events_of(self, article: str) -> list[dict]:
        return [event for event in self.events if event["article"] == article]

    def source_lines(self, name: str = "ley_a.md") -> list[str]:
        return (self.root / "sources" / name).read_text(encoding="utf-8").splitlines()


class ContratoTests(FixtureCase):
    """El sobre de cada evento cumple el contrato común de la línea LG19."""

    def test_las_ocho_claves_del_sobre(self) -> None:
        claves = {
            "kind",
            "boe_id",
            "article",
            "tax_year",
            "source_commit",
            "evidence",
            "review_required",
            "payload",
        }
        for event in self.events:
            self.assertEqual(set(event), claves)

    def test_kind_es_el_nombre_del_modulo(self) -> None:
        event = self.event_for("art-3")
        self.assertEqual(event["kind"], inv.EVENT_KIND)
        self.assertEqual(event["kind"], "inv_clasifica")
        # La cola de la línea acepta el nombre del módulo sin el prefijo `lg_`.
        self.assertEqual(lg_cola.normalise_kind(event["kind"]), "inv_clasifica")

    def test_article_es_la_clave_del_registro(self) -> None:
        for event in self.events:
            if event["article"] is None:
                continue
            self.assertRegex(event["article"], r"^(art|da|dt|dd|df)-[a-z0-9]+$")
            self.assertEqual(lg_cola.normalise_article(event["article"]), event["article"])

    def test_la_fuente_viene_del_manifest(self) -> None:
        event = self.event_for("art-1")
        self.assertEqual(event["boe_id"], "BOE-A-2020-0001")
        self.assertEqual(event["tax_year"], 2026)
        self.assertEqual(event["source_commit"], COMMIT)

    def test_payload_lleva_source_id_y_unit_path(self) -> None:
        for event in self.events:
            payload = event["payload"]
            self.assertIn(payload["source_id"], ("LEY_A", "LEY_B", "LEY_C"))
            self.assertIsInstance(payload["unit_path"], list)
            self.assertIn(payload["tipo"], ("unidad", "abstencion"))
            self.assertEqual(payload["clasifica"], inv.SCHEMA)
            if payload["tipo"] == "unidad":
                self.assertEqual(payload["source_id"], "LEY_A")

    def test_el_contrato_de_lg_integracion_no_da_errores(self) -> None:
        issues = lg_integracion.validate_events(self.events, allowed=(inv.EVENT_KIND,))
        errores = [issue.render() for issue in issues if issue.level == lg_integracion.ERROR]
        self.assertEqual(errores, [])

    def test_la_cola_valida_los_eventos_con_articulo(self) -> None:
        manifest = lg_cola.read_manifest(self.root)
        for event in self.events:
            if event["article"] is None:
                continue
            result = lg_cola.validate_event(self.root, event, manifest)
            self.assertTrue(result["ok"], f"{event['article']}: {result['motivos']}")

    def test_la_cola_bloquea_la_abstencion_de_fuente_sin_articulo(self) -> None:
        # Es un límite declarado: una fuente ilegible no tiene artículo y la cola no inventa uno.
        manifest = lg_cola.read_manifest(self.root)
        abstencion = next(
            event
            for event in self.events
            if event["payload"].get("motivo") == "fuente_sin_indice"
        )
        result = lg_cola.validate_event(self.root, abstencion, manifest)
        self.assertFalse(result["ok"])
        self.assertTrue(any("articulo_no_interpretable" in motivo for motivo in result["motivos"]))


class SegmentacionTests(FixtureCase):
    """El cuerpo del precepto se parte en unidades con su ruta y su texto."""

    def test_unidad_del_articulo_entero(self) -> None:
        event = self.event_for("art-1")
        self.assertEqual(event["payload"]["unit_path"], [])
        self.assertEqual(event["payload"]["unidad"], "art-1")

    def test_apartado_letra_y_ordinal_anidan(self) -> None:
        rutas = {
            tuple(event["payload"]["unit_path"]) for event in self.events_of("art-2")
        }
        self.assertEqual(
            rutas,
            {
                (),
                ("1",),
                ("2",),
                ("2", "a"),
                ("2", "b"),
                ("2", "c"),
                ("2", "c", "1"),
            },
        )

    def test_el_texto_previo_al_primer_apartado_es_el_articulo(self) -> None:
        corpus = inv.load_corpus(self.root, norms=["LEY_A"])
        unit = next(
            unit for unit in corpus.units if unit.precepto_id == "art-2" and not unit.unit_path
        )
        self.assertEqual(
            unit.text, "Texto previo al primer apartado, a los efectos de esta ley."
        )
        self.assertNotIn("1\\.", unit.text)

    def test_las_lineas_son_absolutas_y_apuntan_al_texto(self) -> None:
        lines = self.source_lines()
        for event in self.events:
            payload = event["payload"]
            if payload["tipo"] != "unidad":
                continue
            inicio, fin = payload["lineas"]
            self.assertEqual(payload["linea"], inicio)
            self.assertTrue(1 <= inicio <= fin <= len(lines))
            # La línea que el evento declara es texto del precepto, no su encabezado.
            self.assertNotIn("######", lines[inicio - 1])

    def test_las_notas_de_consolidacion_se_excluyen(self) -> None:
        self.assertEqual(self.event_for("art-2", ("1",))["payload"]["notas_excluidas"], 1)
        for event in self.events:
            if event["payload"]["tipo"] != "unidad":
                continue
            for item in event["evidence"]:
                self.assertNotIn("Se modifica, con efectos", item)
                self.assertNotIn("<small>", item)
        # La cita del art. 3 y de la Ley 2/2021 vive en la nota: no etiqueta de remisión al artículo.
        self.assertNotIn("remision", self.event_for("art-2", ("1",))["payload"]["etiquetas"])

    def test_el_bloque_de_cita_se_clasifica_y_la_nota_no(self) -> None:
        evento = self.event_for("art-5")
        self.assertEqual(evento["payload"]["unit_path"], [])
        self.assertIn("calculo", evento["payload"]["etiquetas"])
        self.assertEqual(evento["payload"]["notas_excluidas"], 1)
        # La cita del art. 3 vive en la nota y no etiqueta el artículo de remisión.
        self.assertNotIn("remision", evento["payload"]["etiquetas"])

    def test_un_precepto_sin_marcadores_es_una_sola_unidad(self) -> None:
        unidades = [event for event in self.events_of("art-3") if event["payload"]["tipo"] == "unidad"]
        self.assertEqual(len(unidades), 1)
        self.assertEqual(unidades[0]["payload"]["unit_path"], [])


class EtiquetasTests(FixtureCase):
    """Las etiquetas se suman: no hay etiqueta ganadora."""

    def test_una_unidad_lleva_varias_etiquetas(self) -> None:
        etiquetas = self.event_for("art-3")["payload"]["etiquetas"]
        self.assertEqual(
            etiquetas, ["excepcion", "tramite", "remision", "revision"]
        )
        self.assertTrue(self.event_for("art-3")["payload"]["etiquetas_multiples"])
        self.assertTrue(self.event_for("art-3")["review_required"])

    def test_las_siete_etiquetas_se_emiten(self) -> None:
        vistas = {
            label
            for event in self.events
            if event["payload"]["tipo"] == "unidad"
            for label in event["payload"]["etiquetas"]
        }
        self.assertEqual(vistas, set(inv.LABELS))

    def test_cada_etiqueta_tiene_su_senal(self) -> None:
        casos = {
            "calculo": "El importe se obtendrá multiplicando por 100 el cociente.",
            "definicion": "Tendrán la consideración de rentas las siguientes.",
            "condicion": "Cuando el contribuyente sea el cónyuge, se aplicará la regla.",
            "excepcion": "Se aplicará salvo que proceda otra cosa.",
            "tramite": "El contribuyente presentará una solicitud en el plazo de un mes.",
            "remision": "Lo dispuesto en el artículo 2 de esta Ley.",
            "revision": "En la forma que reglamentariamente se establezca.",
        }
        for label, texto in casos.items():
            evidencia, _ = inv.classify_text([(1, texto)], precepto_id="art-99")
            self.assertIn(label, [hit.label for hit in evidencia[label]], label)

    def test_orden_de_etiquetas_estable(self) -> None:
        for event in self.events:
            etiquetas = event["payload"].get("etiquetas") or []
            self.assertEqual(etiquetas, [label for label in inv.LABELS if label in etiquetas])
            if etiquetas:
                self.assertEqual(event["payload"]["orden_etiquetas"], list(inv.LABELS))

    def test_unidad_sin_senal_queda_sin_etiqueta(self) -> None:
        event = self.event_for("art-2", ("2", "c"))
        self.assertEqual(event["payload"]["etiquetas"], [])
        self.assertTrue(event["payload"]["sin_etiqueta"])
        self.assertFalse(event["review_required"])
        self.assertIsNone(event["payload"].get("motivo"))

    def test_ocurrencias_cuentan_las_coincidencias(self) -> None:
        event = self.event_for("art-3")
        self.assertEqual(event["payload"]["ocurrencias"]["revision"], 1)
        self.assertEqual(event["payload"]["ocurrencias"]["remision"], 1)


class EvidenciaTests(FixtureCase):
    """Cada etiqueta viaja con `fichero:línea «fragmento»` y el fragmento es literal."""

    def test_formato_de_la_evidencia(self) -> None:
        for event in self.events:
            for item in event["evidence"]:
                self.assertRegex(item, r"^[^:]+(:\d+)? «")

    def test_el_fragmento_es_literal_del_fichero(self) -> None:
        lines = self.source_lines()
        for event in self.events:
            if event["payload"]["tipo"] != "unidad":
                continue
            if event["payload"].get("sin_etiqueta"):
                continue
            for item in event["evidence"]:
                path, resto = item.split(":", 1)
                numero, fragmento = resto.split(" «", 1)
                texto = fragmento[:-1]  # quita la comilla de cierre
                self.assertTrue(path.endswith("ley_a.md"))
                self.assertIn(texto.rstrip("…"), lines[int(numero) - 1])

    def test_evidencia_por_etiqueta(self) -> None:
        payload = self.event_for("art-3")["payload"]
        for etiqueta in payload["etiquetas"]:
            self.assertIn(etiqueta, payload["evidencia_por_etiqueta"])
            self.assertTrue(payload["evidencia_por_etiqueta"][etiqueta])

    def test_tope_de_evidencia_por_etiqueta(self) -> None:
        evidencia, ocurrencias = inv.classify_text(
            [(1, "El cociente primero."), (2, "El cociente segundo."),
             (3, "El cociente tercero."), (4, "El cociente cuarto.")],
            precepto_id="art-99",
        )
        self.assertEqual(len(evidencia["calculo"]), inv.MAX_EVIDENCE_PER_LABEL)
        self.assertEqual(ocurrencias["calculo"], 4)

    def test_la_evidencia_del_sobre_no_rebasa_el_tope(self) -> None:
        for event in self.events:
            self.assertLessEqual(len(event["evidence"]), inv.MAX_EVIDENCE_ENVELOPE)
            self.assertTrue(event["evidence"])


class AbstencionTests(FixtureCase):
    """Cuando no se puede leer, se dice por qué y no se inventa la unidad."""

    def test_fuente_ausente(self) -> None:
        motivo = [
            event["payload"]["motivo"]
            for event in self.events
            if event["payload"].get("source_id") == "LEY_C"
        ]
        self.assertEqual(motivo, ["fuente_ausente"])

    def test_fuente_sin_indice(self) -> None:
        evento = next(
            event
            for event in self.events
            if event["payload"].get("source_id") == "LEY_B"
        )
        self.assertEqual(evento["payload"]["motivo"], "fuente_sin_indice")
        self.assertEqual(evento["boe_id"], "BOE-A-2020-0002")
        self.assertIsNone(evento["article"])
        self.assertTrue(evento["review_required"])

    def test_precepto_sin_texto(self) -> None:
        evento = self.event_for("art-4")
        self.assertEqual(evento["payload"]["motivo"], "sin_texto")
        self.assertEqual(evento["payload"]["etiquetas"], [])
        self.assertTrue(evento["review_required"])

    def test_precepto_no_indexado(self) -> None:
        eventos = inv.run(
            self.root,
            [
                {
                    "kind": "grafo",
                    "boe_id": "BOE-A-2020-0001",
                    "article": "art-99",
                    "tax_year": 2026,
                    "source_commit": COMMIT,
                    "evidence": ["sources/ley_a.md:1 «cita»"],
                    "review_required": False,
                    "payload": {},
                }
            ],
        )
        self.assertEqual(len(eventos), 1)
        self.assertEqual(eventos[0]["payload"]["motivo"], "precepto_no_indexado")
        self.assertEqual(eventos[0]["article"], "art-99")
        self.assertTrue(eventos[0]["review_required"])

    def test_unidad_no_existe(self) -> None:
        eventos = inv.run(
            self.root,
            [
                {
                    "kind": "grafo",
                    "boe_id": "BOE-A-2020-0001",
                    "article": "art-2",
                    "tax_year": 2026,
                    "source_commit": COMMIT,
                    "evidence": ["sources/ley_a.md:1 «cita»"],
                    "review_required": False,
                    "payload": {"unit_path": ["7", "z"]},
                }
            ],
        )
        self.assertEqual(eventos[0]["payload"]["motivo"], "unidad_no_existe")
        self.assertEqual(eventos[0]["payload"]["unit_path"], ["7", "z"])

    def test_la_abstencion_no_trae_etiquetas_ni_unidad(self) -> None:
        for event in self.events:
            if event["payload"]["tipo"] != "abstencion":
                continue
            self.assertEqual(event["payload"]["etiquetas"], [])
            self.assertEqual(event["payload"]["unit_path"], [])
            self.assertIn(event["payload"]["motivo"], inv.ABSTENTION_REASONS)

    def test_la_abstencion_no_cuenta_como_unidad_sin_etiqueta(self) -> None:
        clasificacion = inv.Classification(abstencion="sin_texto")
        self.assertFalse(clasificacion.sin_etiqueta)
        self.assertTrue(clasificacion.review_required)


class EntradaTests(FixtureCase):
    """Los eventos de otros módulos piden unidades concretas y suman su evidencia."""

    def incoming(self, **overrides) -> dict:
        base = {
            "kind": "backlog",
            "boe_id": "BOE-A-2020-0001",
            "article": "art-3",
            "tax_year": 2026,
            "source_commit": COMMIT,
            "evidence": ["sources/ley_a.md:1 «prueba»"],
            "review_required": False,
            "payload": {},
        }
        base.update(overrides)
        return base

    def test_limita_a_la_unidad_pedida(self) -> None:
        eventos = inv.run(
            self.root, [self.incoming(article="art-2", payload={"unit_path": ["1"]})]
        )
        self.assertEqual(len(eventos), 1)
        self.assertEqual(eventos[0]["article"], "art-2")
        self.assertEqual(eventos[0]["payload"]["unit_path"], ["1"])

    def test_la_evidencia_entrante_se_conserva(self) -> None:
        eventos = inv.run(self.root, [self.incoming()])
        self.assertEqual(
            eventos[0]["payload"]["evidencia_entrante"], ["sources/ley_a.md:1 «prueba»"]
        )
        self.assertIn("sources/ley_a.md:1 «prueba»", eventos[0]["evidence"])

    def test_la_revision_entrante_se_conserva_sin_inventar_etiquetas(self) -> None:
        eventos = inv.run(
            self.root,
            [self.incoming(article="art-2", payload={"unit_path": ["1"]}, review_required=True)],
        )
        self.assertTrue(eventos[0]["review_required"])
        self.assertNotIn(inv.LABEL_REVISION, eventos[0]["payload"]["etiquetas"])

    def test_eventos_repetidos_no_duplican_salida(self) -> None:
        uno = self.incoming(payload={"unit_path": ["1"]})
        self.assertEqual(len(inv.run(self.root, [uno])), 1)
        self.assertEqual(len(inv.run(self.root, [uno, dict(uno)])), 1)

    def test_source_id_declarado_resuelve_la_fuente(self) -> None:
        entrante = self.incoming(boe_id=None, payload={"source_id": "LEY_A"})
        eventos = inv.run(self.root, [entrante])
        self.assertEqual(eventos[0]["payload"]["source_id"], "LEY_A")
        self.assertNotIn("motivo", eventos[0]["payload"])

    def test_un_evento_sin_articulo_no_genera_nada(self) -> None:
        self.assertEqual(inv.run(self.root, [self.incoming(article=None)]), [])


class DeterminismoTests(FixtureCase):
    """Mismas fuentes, mismos eventos; y el repositorio no se toca."""

    def test_dos_ejecuciones_iguales(self) -> None:
        self.assertEqual(inv.run(self.root), self.events)

    def test_no_escribe_en_el_repositorio(self) -> None:
        antes = {
            path.relative_to(self.root).as_posix(): path.read_bytes()
            for path in sorted(self.root.rglob("*"))
            if path.is_file()
        }
        inv.run(self.root)
        inv.load_corpus(self.root)
        despues = {
            path.relative_to(self.root).as_posix(): path.read_bytes()
            for path in sorted(self.root.rglob("*"))
            if path.is_file()
        }
        self.assertEqual(antes, despues)

    def test_las_instantaneas_no_duplican_unidades(self) -> None:
        unit = [event for event in self.events if event["payload"]["tipo"] == "unidad"]
        self.assertEqual(
            len(unit), len({(event["article"], tuple(event["payload"]["unit_path"])) for event in unit})
        )
        self.assertNotIn("LEY_A_PRE2027", {event["payload"]["source_id"] for event in self.events})


class MuestraIrpfTests(unittest.TestCase):
    """La muestra identificable de la LIRPF se mide sobre el texto fijado, no se ajusta a ojo."""

    report: dict

    @classmethod
    def setUpClass(cls) -> None:
        cls.report = inv.evaluate(ROOT)

    def test_acuerdo_de_la_muestra(self) -> None:
        muestra = self.report["muestra"]
        self.assertTrue(muestra["identificable"])
        self.assertEqual(muestra["norma"], "LIRPF_35_2006")
        self.assertGreaterEqual(muestra["acuerdo"], muestra["umbral"])
        self.assertGreaterEqual(muestra["acuerdo"], 0.9)

    def test_la_discrepancia_conocida_se_publica(self) -> None:
        discrepancias = [
            row for row in self.report["muestra"]["unidades_evaluadas"] if not row["coincide"]
        ]
        self.assertEqual(len(discrepancias), 1)
        self.assertEqual(discrepancias[0]["article"], "art-24")
        self.assertEqual(discrepancias[0]["sobran"], ["tramite"])
        self.assertEqual(discrepancias[0]["faltan"], [])

    def test_cobertura_de_cada_etiqueta_en_la_muestra(self) -> None:
        for label, metricas in self.report["muestra"]["etiquetas"].items():
            if metricas["esperadas"] == 0:
                continue
            self.assertEqual(metricas["cobertura"], 1.0, label)

    def test_la_muestra_usa_las_siete_etiquetas(self) -> None:
        esperadas = {
            label
            for row in self.report["muestra"]["unidades_evaluadas"]
            for label in row["esperado"]
        }
        self.assertEqual(esperadas, set(inv.LABELS))

    def test_medicion_cuadra(self) -> None:
        medicion = self.report["medicion"]
        unidades = medicion["unidades"]
        self.assertGreater(unidades, 0)
        self.assertEqual(
            sum(medicion["etiquetas_por_unidad"].values()),
            unidades - medicion["abstenciones"],
        )
        self.assertEqual(
            sum(medicion["por_granularidad"].values()),
            unidades - medicion["abstenciones"],
        )
        self.assertEqual(
            medicion["etiquetadas"] + medicion["sin_etiqueta"] + medicion["abstenciones"], unidades
        )

    def test_las_dos_etiquetas_nuevas_se_cuentan(self) -> None:
        etiquetas = self.report["medicion"]["etiquetas_nuevas"]
        self.assertEqual(set(etiquetas), set(inv.SIN_EJE_EN_BACKLOG))
        for label, total in etiquetas.items():
            self.assertGreater(total, 0, label)

    def test_los_ejes_del_precepto_no_quedan_sin_unidad(self) -> None:
        medicion = self.report["medicion"]
        for label, con_eje in medicion["preceptos_con_eje"].items():
            sin_unidad = medicion["ejes_sin_unidad"][label]["preceptos"]
            self.assertGreater(con_eje, 0, label)
            self.assertLess(sin_unidad, con_eje, label)

    def test_la_cita_de_una_nota_no_formaliza_el_articulo(self) -> None:
        # `lg_backlog` marca `remision` en art-19 por la cita de su nota de consolidación; la
        # clasificación por unidad no la hereda y el hueco se publica en vez de taparse.
        self.assertIn("art-19", self.report["medicion"]["ejes_sin_unidad"]["remision"]["muestra"])


class CliTests(FixtureCase):
    """La CLI devuelve JSON y los códigos de salida que documenta."""

    def call(self, argv: list[str]) -> tuple[int, str]:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = inv.main(argv)
        return code, buffer.getvalue()

    def test_run_devuelve_json(self) -> None:
        code, salida = self.call(["run", "--root", str(self.root)])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(salida), self.events)

    def test_unidades_es_run_sin_abstenciones(self) -> None:
        _, desde_run = self.call(["run", "--root", str(self.root)])
        _, desde_unidades = self.call(["unidades", "--root", str(self.root)])
        unidades = [
            event
            for event in json.loads(desde_run)
            if event["payload"]["tipo"] == "unidad"
        ]
        self.assertEqual(json.loads(desde_unidades), unidades)

    def test_solo_etiquetadas(self) -> None:
        _, salida = self.call(["run", "--root", str(self.root), "--solo-etiquetadas"])
        eventos = json.loads(salida)
        self.assertTrue(eventos)
        for event in eventos:
            self.assertEqual(event["payload"]["tipo"], "unidad")
            self.assertTrue(event["payload"]["etiquetas"])

    def test_fail_on_review(self) -> None:
        code, _ = self.call(["run", "--root", str(self.root), "--fail-on-review"])
        self.assertEqual(code, 1)

    def test_raiz_inexistente(self) -> None:
        code, _ = self.call(["run", "--root", str(self.root / "no-existe")])
        self.assertEqual(code, 2)

    def test_events_ilegibles(self) -> None:
        path = self.root / "eventos_rotos.json"
        path.write_text("{no es json", encoding="utf-8")
        code, _ = self.call(["run", "--root", str(self.root), "--events", str(path)])
        self.assertEqual(code, 2)

    def test_evalua_strict_en_verde(self) -> None:
        code = inv.main(["evalua", "--strict", "--root", str(ROOT)])
        self.assertEqual(code, 0)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
