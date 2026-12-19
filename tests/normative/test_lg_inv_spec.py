"""Tests de `scripts/lg_inv_spec.py` (borradores de especificación por regla de la línea INV19).

Sin red y sin Catala. Dos corpus:

1. **Un repo de mentira** con la forma real de los ficheros (frontmatter de legalize-es, encabezados
   `###### Artículo N.`, marcadores `1\\.` / `a)`, notas `<small>`, `sources/MANIFEST.json`,
   fragmentos de oleada en `docs/wave4_backlog/`), para mover el artefacto congelado, los límites y
   las clases de entrada sin tocar `sources/` ni `src/` del repo.
2. **El repo de verdad**, para el ejemplo IRPF probado: `W4-PF-01` (RIRPF art. 110) y `W1-04`
   (LIRPF art. 24, identificador `art-24`, redacción 2026 de la instantánea `pre2027`).

Lo que estos tests fijan:

1. **El contrato de eventos** (`kind`, `boe_id`, `article` con el identificador completo, `tax_year`,
   `source_commit`, `evidence`, `review_required`, `payload` con `source_id` y `unit_path`).
2. **La descomposición por regla**: artículo, apartados y letras, con las notas `<small>` fuera del
   texto operativo y sin perder el artículo sin apartados.
3. **La vigencia**: la instantánea que el `MANIFEST` declara manda en el precepto, y una unidad que
   la instantánea no transcribe cita la entrada base y se declara escalada.
4. **La spec congelada**: huella recalculada frente a la declarada, y `no_arrancable` sin ella.
5. **Los límites**: los del ticket, con su artículo, y las fronteras derivadas (`u±0.01`); un umbral
   que no se puede derivar se declara así y no llega al Oracle como caso.
6. **Las clases de entrada**: lista cerrada de `check_boundaries`, y lo que no está en ella se
   nombra en vez de aceptarse.
7. **La ambigüedad no se simplifica**: la regla se transcribe entera, se escala y pide ADR.
8. **El Oracle es independiente**: lo que se le da no lleva ni un byte de `src/`.
9. **Nunca se aprueba**: ni un evento sale aprobado, y una promoción de entrada se rechaza.
10. **El ejemplo IRPF**: los dos tickets reales, con su commit fijado y su remisión.
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import backlog_fragments as bf  # noqa: E402
import lg_inv_spec as spec  # noqa: E402

COMMIT_BASE = "1" * 40
COMMIT_SNAP = "2" * 40
COMMIT_B = "3" * 40
SECRETO = "SUPER_SECRETO_DEL_CODER"

#: Ley de prueba con las formas que el módulo tiene que saber leer.
LEY_A = r"""---
title: "Ley 1/2020, de 1 de enero, de prueba"
identifier: "BOE-A-2020-0001"
last_updated: "2026-11-26"
---

# Ley 1/2020, de 1 de enero, de prueba

###### Artículo 13. Uno.

Texto del artículo trece.

###### Artículo 14. Dos.

Texto del artículo catorce.

###### Artículo 15. Tres.

Texto del artículo quince.

###### Artículo 16. Cuatro.

Texto del artículo dieciséis.

###### Artículo 24. Rendimiento en caso de parentesco.

Cuando el adquirente sea el cónyuge o un pariente del contribuyente, el rendimiento neto total no
podrá ser inferior al que resulte de las reglas del artículo 30 de esta ley.

> <small>Se modifica, con efectos desde 1 de enero de 2027, por el art. 6.3.1 de la Ley 9/2026.</small>

###### Artículo 25. Unidades.

Los rendimientos se determinan así:

1\. Regla general del apartado uno.

a) Primera letra del apartado uno.

b) Segunda letra del apartado uno.

2\. Regla del apartado dos.

3\. Regla del apartado tres.

###### Artículo 26. Unidades sin apartado nuevo.

Los importes se determinan así:

1\. Regla general del apartado uno.

a) Primera letra.

b) Segunda letra.

2\. Regla del apartado dos.

###### Artículo 30. Reglas de cálculo.

El rendimiento se obtendrá aplicando el 3 por ciento sobre el importe, en su caso, y podrá
reducirse a juicio de la Administración.
"""

#: Instantánea de 2026: sirve el art. 24 entero y solo el apartado 3 del art. 25.
LEY_A_PRE2027 = r"""---
title: "Ley 1/2020, de 1 de enero, de prueba"
identifier: "BOE-A-2020-0001"
last_updated: "2026-11-26"
---

# Ley 1/2020, de 1 de enero, de prueba (redacción de 2026)

###### Artículo 24. Rendimiento en caso de parentesco.

Cuando el adquirente sea el cónyuge o un pariente del contribuyente, el rendimiento neto total no
podrá ser inferior al que resulte de las reglas del artículo 30 de esta ley.

###### Artículo 25. Unidades.

3\. Regla del apartado tres, redacción de 2026.
"""

#: Otra ley fijada, para la remisión que sí nombra su norma.
LEY_B = r"""---
title: "Ley 2/2020, de 2 de febrero, de otra materia"
identifier: "BOE-A-2020-0002"
---

# Ley 2/2020, de 2 de febrero, de otra materia

###### Artículo 68. Deducciones.

1\. Deducción del 10 por ciento.

2\. Deducción del 20 por ciento.
"""

CATALA_METADATA = (
    "declaration scope DemoIncome:\n"
    "  # Art. 24: suelo del rendimiento neto.\n"
    "  input gross_income content money\n"
    "  internal net_before_floor content money\n"
    "  output net_income content money\n"
    "\n"
    "declaration scope DemoExpenses:\n"
    "  input deductible_expense content money\n"
    "  output total_expense content money\n"
)


def _write(root: Path, relative: str, content: str) -> Path:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def _manifest() -> str:
    return json.dumps(
        {
            "source_repo": "https://example.invalid/legalize-es",
            "pinned_commit": None,
            "norms": [
                {
                    "id": "LEY_A",
                    "boe_id": "BOE-A-2020-0001",
                    "legalize_path": "es/00/BOE-A-2020-0001.md",
                    "tax_year": 2026,
                    "local_path": "sources/ley_a/2026/BOE-A-2020-0001.md",
                    "sha256": "a" * 64,
                    "commit": COMMIT_BASE,
                },
                {
                    "id": "LEY_A_PRE2027_A",
                    "boe_id": "BOE-A-2020-0001",
                    "legalize_path": "es/00/BOE-A-2020-0001.md",
                    "tax_year": 2026,
                    "local_path": "sources/ley_a/2026/pre2027/BOE-A-2020-0001.pre2027-aaaa.md",
                    "sha256": "b" * 64,
                    "commit": COMMIT_SNAP,
                    "snapshot_of": "LEY_A",
                    "use_for": ["Ley 1/2020 art. 24", "Ley 1/2020 art. 25.3"],
                },
                {
                    "id": "LEY_B",
                    "boe_id": "BOE-A-2020-0002",
                    "legalize_path": "es/00/BOE-A-2020-0002.md",
                    "tax_year": 2026,
                    "local_path": "sources/ley_b/2026/BOE-A-2020-0002.md",
                    "sha256": "c" * 64,
                    "commit": COMMIT_B,
                },
            ],
        },
        ensure_ascii=False,
        indent=2,
    )


def _ticket(**overrides) -> dict:
    ticket = {
        "id": "T1",
        "wave": "4",
        "title": "Suelo del rendimiento neto",
        "module_name": "Demo_income",
        "target_file": "src/demo/2026/demo_income.catala_en.md",
        "test_file": "src/demo/tests/test_demo_income.catala_en.md",
        "oracle_test_file": "src/demo/tests/test_demo_income_oracle.catala_en.md",
        "articles": ["LEY_A 24"],
        "scopes": ["DemoIncome"],
        "boundary_thresholds": ["$10,000.00", "4 %"],
        "threshold_articles": {
            "$10,000.00": "art. 24, suelo del rendimiento neto",
            "4 %": "art. 30, porcentaje de cálculo",
        },
        "edge_classes": ["negative_money"],
        "edge_classes_strict": True,
        "zero_divisor_fields": [],
        "produces": [{"scope": "DemoIncome", "name": "net_income", "type": "money"}],
        "consumes": [
            {
                "scope": "DemoIncome",
                "name": "gross_income",
                "type": "money",
                "from": "T0",
                "from_scope": "DemoGross",
                "from_name": "gross_income",
            }
        ],
        "depends_on": ["T0"],
        "catala_metadata": CATALA_METADATA,
        "catala_metadata_sha256": bf.digest(CATALA_METADATA),
    }
    ticket.update(overrides)
    return ticket


def _fragment(tickets: list[dict], freeze: bool = True, digest: str | None = None) -> str:
    data: dict = {
        "wave": "4",
        "tax": "IRPF",
        "identifier": "demo",
        "source_norm": "LEY_A",
        "norm_ids": ["LEY_A"],
    }
    if freeze:
        data["planner_freeze"] = {
            "catala_metadata": CATALA_METADATA,
            "catala_metadata_sha256": digest or bf.digest(CATALA_METADATA),
            "frozen_at": "2026-12-12",
        }
    data["tickets"] = tickets
    return json.dumps(data, ensure_ascii=False, indent=2)


def build_repo(
    tmp: Path,
    tickets: list[dict] | None = None,
    freeze: bool = True,
    digest: str | None = None,
    legacy_tickets: list[dict] | None = None,
) -> Path:
    """Repo de mentira con fuentes fijadas, fragmento con spec congelada y módulos del Coder."""
    root = tmp
    _write(root, "sources/MANIFEST.json", _manifest())
    _write(root, "sources/ley_a/2026/BOE-A-2020-0001.md", LEY_A)
    _write(root, "sources/ley_a/2026/pre2027/BOE-A-2020-0001.pre2027-aaaa.md", LEY_A_PRE2027)
    _write(root, "sources/ley_b/2026/BOE-A-2020-0002.md", LEY_B)
    _write(root, "docs/wave4_backlog/demo.json", _fragment(tickets or [_ticket()], freeze, digest))
    if legacy_tickets is not None:
        _write(
            root,
            "docs/WAVE1_BACKLOG.json",
            json.dumps(
                {"wave": "1", "norm_ids": ["LEY_A"], "tickets": legacy_tickets},
                ensure_ascii=False,
                indent=2,
            ),
        )
    # La implementación del Coder: el Oracle no puede verla y el módulo no puede citarla.
    _write(
        root,
        "src/demo/2026/demo_income.catala_en.md",
        f"```catala\n> Module Demo_income\n# {SECRETO}\n```\n",
    )
    _write(
        root,
        "src/demo/tests/test_demo_income.catala_en.md",
        f"```catala\n> Module Test_demo_income\n# {SECRETO}\n```\n",
    )
    return root


def _by_rule(events: list[dict], rule_id: str) -> dict:
    for event in events:
        if (event.get("payload") or {}).get("rule_id") == rule_id:
            return event
    raise AssertionError(f"no hay borrador para {rule_id}")


class ContractTests(unittest.TestCase):
    """Contrato de eventos y forma del payload."""

    def test_contrato_del_evento(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            events = spec.run(root, [])
            self.assertTrue(events)
            for event in events:
                self.assertEqual(event["kind"], "inv_spec")
                for key in (
                    "kind",
                    "boe_id",
                    "article",
                    "tax_year",
                    "source_commit",
                    "evidence",
                    "review_required",
                    "payload",
                ):
                    self.assertIn(key, event)
                self.assertTrue(event["review_required"])
                self.assertIsInstance(event["evidence"], list)
                payload = event["payload"]
                self.assertIn("source_id", payload)
                self.assertIn("unit_path", payload)
                self.assertIsInstance(payload["unit_path"], list)
                self.assertTrue(all(isinstance(item, str) for item in payload["unit_path"]))

    def test_articulo_con_identificador_completo_y_unit_path_vacio(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            events = spec.run(root, [])
            event = _by_rule(events, "LEY_A#art-24")
            self.assertEqual(event["article"], "art-24")
            self.assertEqual(event["payload"]["unit_path"], [])
            # La instantánea declara el art. 24 entero: es la redacción que rige el ejercicio.
            self.assertEqual(event["payload"]["source_id"], "LEY_A_PRE2027_A")
            self.assertEqual(event["source_commit"], COMMIT_SNAP)
            self.assertEqual(event["boe_id"], "BOE-A-2020-0001")
            self.assertEqual(event["tax_year"], 2026)
            self.assertIn(
                "sources/ley_a/2026/pre2027/BOE-A-2020-0001.pre2027-aaaa.md",
                " ".join(event["evidence"]),
            )

    def test_evidencia_con_fichero_y_linea(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            events = spec.run(root, [])
            event = _by_rule(events, "LEY_A#art-24")
            span = event["payload"]["literal_span"]
            self.assertEqual(span["fichero"], "sources/ley_a/2026/pre2027/BOE-A-2020-0001.pre2027-aaaa.md")
            self.assertLess(span["line_start"], span["line_end"])
            for item in event["evidence"]:
                self.assertRegex(item, r"^[\w./-]+:\d+")

    def test_ticket_documentado_con_su_linea(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            events = spec.run(root, [])
            event = _by_rule(events, "LEY_A#art-24")
            linea = _line_of(root)
            self.assertTrue(
                any(item.startswith(f"docs/wave4_backlog/demo.json:{linea} ") for item in event["evidence"])
            )


def _line_of(root: Path) -> int:
    """Línea del fragmento donde vive el id del ticket `T1`."""
    lines = (root / "docs/wave4_backlog/demo.json").read_text(encoding="utf-8").splitlines()
    return next(number for number, text in enumerate(lines, start=1) if '"T1"' in text)


class UnitsTests(unittest.TestCase):
    """Descomposición del precepto en reglas."""

    def test_unidades_por_apartado_y_letra(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp), tickets=[_ticket(articles=["LEY_A 26"])], freeze=False)
            events = spec.run(root, [])
            paths = sorted(
                tuple(event["payload"]["unit_path"])
                for event in events
                if str(event["payload"].get("rule_id") or "").startswith("LEY_A#art-26")
            )
            # El preámbulo del artículo es una regla propia (`unit_path` vacío) y cada letra es otra.
            self.assertEqual(paths, [(), ("1",), ("1", "a"), ("1", "b"), ("2",)])

    def test_las_notas_no_son_texto_operativo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            events = spec.run(root, [])
            event = _by_rule(events, "LEY_A#art-24")
            self.assertNotIn("<small>", event["payload"]["literal"])
            notas = event["payload"]["notas"]
            # La nota de la reforma de 2027 vive en la entrada base y se cita con su línea: sin
            # ella, el Planner daría por cerrada una redacción que cambia el 1 de enero.
            self.assertEqual(len(notas), 1)
            self.assertEqual(notas[0]["entrada"], "LEY_A")
            self.assertIn("1 de enero de 2027", notas[0]["texto"])
            self.assertEqual(notas[0]["clase"], "reforma")
            self.assertIn("2027-01-01", notas[0]["fecha"])

    def test_articulo_sin_apartados_es_una_sola_regla(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp), freeze=False)
            events = [
                event
                for event in spec.run(root, [])
                if str(event["payload"].get("rule_id", "")).startswith("LEY_A#art-24")
            ]
            self.assertEqual(len(events), 1)
            self.assertEqual(events[0]["payload"]["unit_path"], [])


class VigenciaTests(unittest.TestCase):
    """La instantánea manda en el precepto; la unidad que no transcribe se declara."""

    def test_instantanea_por_precepto(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp), tickets=[_ticket(articles=["LEY_A 25"])])
            events = spec.run(root, [])
            unit3 = _by_rule(events, "LEY_A#art-25.3")
            self.assertEqual(unit3["payload"]["source_id"], "LEY_A_PRE2027_A")
            self.assertTrue(unit3["payload"]["transcrita_en_la_instantanea"])
            self.assertIn("redacción de 2026", unit3["payload"]["literal"])

    def test_unidad_que_la_instantanea_no_transcribe(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp), tickets=[_ticket(articles=["LEY_A 25"])])
            events = spec.run(root, [])
            unit1 = _by_rule(events, "LEY_A#art-25.1")
            self.assertFalse(unit1["payload"]["transcrita_en_la_instantanea"])
            # Cita la entrada base, no la instantánea: su commit es el de la base.
            self.assertEqual(unit1["payload"]["source_id"], "LEY_A")
            self.assertEqual(unit1["source_commit"], COMMIT_BASE)
            self.assertEqual(unit1["payload"]["estado"], spec.ESTADO_ESCALADO)
            self.assertIn(
                "no está transcrita en la instantánea",
                " ".join(unit1["payload"]["revision"]["motivos"]),
            )


class FreezeTests(unittest.TestCase):
    """Spec congelada: huella recalculada y `no_arrancable`."""

    def test_huella_verificada(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            events = spec.run(root, [])
            event = _by_rule(events, "LEY_A#art-24")
            freeze = event["payload"]["freeze"]
            self.assertEqual(freeze["fragmento"]["estado"], "congelada")
            self.assertTrue(freeze["fragmento"]["verificada"])
            self.assertEqual(freeze["ticket"]["estado"], "congelada")
            self.assertEqual(
                freeze["ticket"]["catala_metadata_sha256"],
                bf.digest(CATALA_METADATA),
            )
            bloques = freeze["ticket"]["bloques"]
            self.assertEqual([block["scope"] for block in bloques], ["DemoIncome"])
            self.assertIn("input gross_income content money", bloques[0]["texto"])
            # La metadata congelada viaja una sola vez (`freeze.ticket.bloques`) y solo con los
            # scopes del ticket; `freeze.ticket.scopes` es el inventario de la metadata entera.
            self.assertEqual(freeze["ticket"]["scopes"], ["DemoIncome", "DemoExpenses"])
            self.assertEqual([block["scope"] for block in bloques], ["DemoIncome"])
            self.assertNotIn("scopes", freeze)
            self.assertEqual(event["payload"]["estado"], spec.ESTADO_BORRADOR)

    def test_huella_que_no_casa(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp), digest="0" * 64)
            events = spec.run(root, [])
            event = _by_rule(events, "LEY_A#art-24")
            self.assertEqual(event["payload"]["freeze"]["fragmento"]["estado"], "huella_no_casa")
            self.assertFalse(event["payload"]["freeze"]["fragmento"]["verificada"])
            self.assertIn(
                "la huella de la spec congelada no casa",
                " ".join(event["payload"]["revision"]["motivos"]),
            )

    def test_sin_spec_congelada_no_arranca(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ticket = _ticket()
            ticket.pop("catala_metadata")
            ticket.pop("catala_metadata_sha256")
            root = build_repo(Path(tmp), tickets=[ticket], freeze=False)
            events = spec.run(root, [])
            event = _by_rule(events, "LEY_A#art-24")
            self.assertEqual(event["payload"]["estado"], spec.ESTADO_NO_ARRANCABLE)
            self.assertEqual(event["payload"]["freeze"]["fragmento"]["estado"], "ausente")
            self.assertEqual(event["payload"]["freeze"]["ticket"]["estado"], "ausente")
            self.assertIn(
                "sin spec congelada verificada",
                " ".join(event["payload"]["revision"]["motivos"]),
            )
            self.assertTrue(event["review_required"])


class LimitsTests(unittest.TestCase):
    """Límites del ticket y fronteras derivadas."""

    def test_fronteras_de_dinero_y_porcentaje(self) -> None:
        dinero = spec.fronteras("$10,000.00")
        self.assertEqual([item["valor"] for item in dinero], ["$9,999.99", "$10,000.00", "$10,000.01"])
        self.assertTrue(all(item["derivado"] for item in dinero))
        porcentaje = spec.fronteras("4 %")
        self.assertEqual([item["valor"] for item in porcentaje], ["3,99 %", "4,00 %", "4,01 %"])

    def test_umbral_cero_no_deriva_negativos(self) -> None:
        self.assertEqual([item["valor"] for item in spec.fronteras("$0")], ["$0.00", "$0.01"])

    def test_umbral_que_no_se_puede_derivar(self) -> None:
        puntos = spec.fronteras("veinte")
        self.assertEqual(len(puntos), 1)
        self.assertFalse(puntos[0]["derivado"])
        self.assertIn("no se derivan puntos", puntos[0]["motivo"])

    def test_limites_atribuidos_a_la_regla(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ticket = _ticket(
                articles=["LEY_A 25.1.a)"],
                boundary_thresholds=["$10,000.00", "4 %"],
                threshold_articles={
                    "$10,000.00": "art. 25.1.a), importe de la letra",
                    "4 %": "art. 30, porcentaje de otra regla",
                },
            )
            root = build_repo(Path(tmp), tickets=[ticket])
            events = spec.run(root, [])
            unit = _by_rule(events, "LEY_A#art-25.1.a")
            limits = {item["valor"]: item for item in unit["payload"]["limites"]}
            self.assertTrue(limits["$10,000.00"]["de_esta_unidad"])
            self.assertFalse(limits["4 %"]["de_esta_unidad"])
            # El umbral de otra regla no llega al Oracle como caso propio.
            valores = [case["valor"] for case in unit["payload"]["oracle"]["casos"]]
            self.assertIn("$10,000.00", valores)
            self.assertNotIn("4,00 %", valores)

    def test_sin_articulo_del_umbral_no_se_atribuye(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ticket = _ticket(threshold_articles={})
            root = build_repo(Path(tmp), tickets=[ticket])
            events = spec.run(root, [])
            unit = _by_rule(events, "LEY_A#art-24")
            self.assertTrue(all(item["de_esta_unidad"] is None for item in unit["payload"]["limites"]))


class EdgeClassTests(unittest.TestCase):
    """Clases de entrada y lista cerrada."""

    def test_clase_conocida_y_strict(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            events = spec.run(root, [])
            edges = _by_rule(events, "LEY_A#art-24")["payload"]["edge_classes"]
            self.assertEqual(edges["declaradas"], ["negative_money"])
            self.assertEqual(edges["conocidas"], ["negative_money"])
            self.assertTrue(edges["strict"])
            self.assertIn("negative_money", edges["lista_cerrada"])

    def test_clase_fuera_de_la_lista_cerrada(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ticket = _ticket(edge_classes=["negative_money", "inventada"])
            root = build_repo(Path(tmp), tickets=[ticket])
            events = spec.run(root, [])
            event = _by_rule(events, "LEY_A#art-24")
            edges = event["payload"]["edge_classes"]
            self.assertEqual(edges["desconocidas"], ["inventada"])
            self.assertIn("lista cerrada", " ".join(event["payload"]["revision"]["motivos"]))


class AmbiguityTests(unittest.TestCase):
    """Una regla ambigua no se simplifica ni se aprueba."""

    def test_regla_ambigua_se_escala_y_pide_adr(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ticket = _ticket(articles=["LEY_A 30"])
            root = build_repo(Path(tmp), tickets=[ticket])
            events = spec.run(root, [])
            unit = _by_rule(events, "LEY_A#art-30")
            marcadores = {item["marcador"] for item in unit["payload"]["ambiguedades"]}
            self.assertTrue({"en su caso", "podrá", "a juicio de"} <= marcadores)
            self.assertEqual(unit["payload"]["estado"], spec.ESTADO_ESCALADO)
            self.assertTrue(unit["payload"]["needs_adr"])
            self.assertFalse(unit["payload"]["simplificacion"]["permitida"])
            self.assertIn("ambigua", unit["payload"]["simplificacion"]["motivo"])
            # El literal entero sigue en el borrador: no se ha colapsado a una condición.
            self.assertIn("en su caso", unit["payload"]["borrador"])
            self.assertIn("a juicio de", unit["payload"]["borrador"])

    def test_regla_limpia_tampoco_se_autoriza(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp), tickets=[_ticket(articles=["LEY_A 25"])])
            events = spec.run(root, [])
            unit = _by_rule(events, "LEY_A#art-25.2")
            self.assertEqual(unit["payload"]["ambiguedades"], [])
            self.assertFalse(unit["payload"]["simplificacion"]["permitida"])
            self.assertIn("no autoriza", unit["payload"]["simplificacion"]["motivo"])
            self.assertFalse(unit["payload"]["aprobado"])


class OracleTests(unittest.TestCase):
    """El Oracle no ve la implementación."""

    def test_oracle_no_cita_el_codigo_del_coder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            events = spec.run(root, [])
            for event in events:
                self.assertNotIn(SECRETO, json.dumps(event, ensure_ascii=False))
                self.assertNotIn(SECRETO, event["payload"]["borrador"])
                self.assertFalse(
                    [item for item in event["evidence"] if item.startswith("src/")],
                    "la evidencia del borrador no puede salir de src/",
                )
                oracle = event["payload"].get("oracle") or {}
                self.assertNotIn(SECRETO, json.dumps(oracle.get("puede_ver"), ensure_ascii=False))
                self.assertNotIn("src/", json.dumps(oracle.get("puede_ver"), ensure_ascii=False))

    def test_oracle_nombra_lo_que_no_puede_ver(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            events = spec.run(root, [])
            oracle = _by_rule(events, "LEY_A#art-24")["payload"]["oracle"]
            self.assertIn("src/demo/2026/demo_income.catala_en.md", oracle["no_puede_ver"])
            self.assertIn("src/demo/tests/test_demo_income.catala_en.md", oracle["no_puede_ver"])
            self.assertEqual(
                oracle["fichero"], "src/demo/tests/test_demo_income_oracle.catala_en.md"
            )
            self.assertEqual(oracle["puede_ver"]["catala_metadata"], ["DemoIncome"])
            self.assertEqual(
                oracle["puede_ver"]["catala_metadata_texto"], "payload.freeze.ticket.bloques"
            )
            self.assertEqual(oracle["puede_ver"]["literal"], "payload.literal")

    def test_los_casos_del_oracle_salen_de_los_limites(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            events = spec.run(root, [])
            casos = _by_rule(events, "LEY_A#art-24")["payload"]["oracle"]["casos"]
            fronteras = [case["valor"] for case in casos if case["clase"] == "frontera"]
            self.assertEqual(fronteras, ["$9,999.99", "$10,000.00", "$10,000.01"])
            self.assertIn("negative_money", [case["valor"] for case in casos])


class NeverApproveTests(unittest.TestCase):
    """Ningún evento sale aprobado y una promoción de entrada se rechaza."""

    def test_todos_sin_aprobar(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            events = spec.run(root, [])
            for event in events:
                self.assertIs(event["payload"]["aprobado"], False)
                self.assertNotIn(
                    event["payload"]["estado"],
                    {"aprobado", "validado", "cerrado"},
                )
                self.assertTrue(event["payload"]["revision"]["requiere"])
                self.assertIn("sin aprobar", event["payload"]["borrador"])

    def test_promocion_de_entrada_rechazada(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            incoming = [
                {
                    "kind": "auditoria",
                    "article": "art-24",
                    "boe_id": "BOE-A-2020-0001",
                    "tax_year": 2026,
                    "source_commit": COMMIT_SNAP,
                    "evidence": ["docs/ticket_reports/T1__auditor.json:4 cierre"],
                    "review_required": False,
                    "payload": {"estado": "aprobado", "aprobado": True},
                }
            ]
            events = spec.run(root, incoming)
            event = _by_rule(events, "LEY_A#art-24")
            self.assertEqual(len(event["payload"]["promociones_rechazadas"]), 1)
            self.assertEqual(
                event["payload"]["promociones_rechazadas"][0]["estado_afirmado"], "aprobado"
            )
            self.assertIn("no se promociona", " ".join(event["evidence"]))
            self.assertFalse(event["payload"]["aprobado"])

    def test_evento_de_entrada_como_evidencia_previa(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            incoming = [
                {
                    "kind": "backlog",
                    "article": "art-24",
                    "boe_id": "BOE-A-2020-0001",
                    "tax_year": 2026,
                    "source_commit": COMMIT_SNAP,
                    "evidence": ["docs/WAVE1_BACKLOG.json:9 ticket previo"],
                    "review_required": True,
                    "payload": {"estado": "borrador"},
                }
            ]
            events = spec.run(root, incoming)
            event = _by_rule(events, "LEY_A#art-24")
            self.assertEqual(len(event["payload"]["evidencia_previa"]), 1)
            self.assertEqual(event["payload"]["evidencia_previa"][0]["kind"], "backlog")
            self.assertIn(
                "evidencia previa",
                " ".join(event["payload"]["revision"]["motivos"]),
            )
            self.assertEqual(event["payload"]["promociones_rechazadas"], [])


class DependencesTests(unittest.TestCase):
    """Dependencias declaradas y remisiones del literal."""

    def test_dependencias_del_ticket(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            events = spec.run(root, [])
            dependencias = _by_rule(events, "LEY_A#art-24")["payload"]["dependencias"]
            self.assertEqual(dependencias["depends_on"], ["T0"])
            self.assertEqual(dependencias["produces"][0]["name"], "net_income")
            self.assertEqual(dependencias["consumes"][0]["from"], "T0")

    def test_remision_a_la_propia_ley(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            events = spec.run(root, [])
            remisiones = _by_rule(events, "LEY_A#art-24")["payload"]["dependencias"]["remisiones"]
            self.assertEqual(len(remisiones), 1)
            self.assertEqual(remisiones[0]["precepto"], "art-30")
            self.assertEqual(remisiones[0]["norma"], "LEY_A")
            self.assertIn("propia norma", remisiones[0]["motivo"])

    def test_remision_que_nombra_otra_ley(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            ctx = spec.Context(root)
            resolved = ctx.resolve("LEY_A", "art-24")
            unit = spec.Unit(
                (),
                ((4, "El rendimiento se reduce conforme al artículo 68 de la Ley 2/2020."),),
            )
            remisiones = spec.remisiones(unit, resolved, ctx.aliases)
            self.assertEqual(remisiones[0]["precepto"], "art-68")
            self.assertEqual(remisiones[0]["norma"], "LEY_B")
            self.assertIn("nombra una única norma", remisiones[0]["motivo"])

    def test_remision_sin_norma_expresa(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            ctx = spec.Context(root)
            resolved = ctx.resolve("LEY_B", "art-68")
            unit = spec.Unit((), ((4, "El importe se remite al artículo 68 de la normativa aplicable."),))
            remisiones = spec.remisiones(unit, resolved, ctx.aliases)
            self.assertEqual(remisiones[0]["precepto"], "art-68")
            self.assertIsNone(remisiones[0]["norma"])
            self.assertIn("no nombra la norma", remisiones[0]["motivo"])


class SpecParsingTests(unittest.TestCase):
    """Especificaciones del ticket: letras, rangos y preceptos que no existen."""

    def test_letra_de_la_especificacion(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            ctx = spec.Context(root)
            refs, interpretation = spec._refs_for_spec(ctx, "LEY_A", "25.1.a)")
            self.assertIsNone(interpretation)
            self.assertEqual([(ref.id, ref.apartados) for ref in refs], [("art-25", ("1", "a"))])

    def test_rango_de_articulos(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = build_repo(Path(tmp))
            ticket = _ticket(articles=["LEY_A 13-16"])
            root = build_repo(Path(tmp), tickets=[ticket])
            events = spec.run(root, [])
            articulos = {
                event["article"] for event in events if event.get("article") in {"art-13", "art-14"}
            }
            self.assertEqual(articulos, {"art-13", "art-14"})
            self.assertIn(
                "rango_de_articulos",
                " ".join(_by_rule(events, "LEY_A#art-13")["payload"]["revision"]["motivos"]),
            )

    def test_precepto_que_la_fuente_no_trae(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ticket = _ticket(articles=["LEY_A 999"])
            root = build_repo(Path(tmp), tickets=[ticket])
            events = spec.run(root, [])
            event = [item for item in events if item["article"] == "art-999"]
            self.assertEqual(len(event), 1)
            self.assertEqual(event[0]["payload"]["estado"], spec.ESTADO_ESCALADO)
            self.assertTrue(event[0]["payload"]["needs_adr"])
            self.assertIn("no trae el precepto", " ".join(event[0]["payload"]["revision"]["motivos"]))

    def test_especificacion_sin_norma(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ticket = _ticket(articles=["Norma inexistente 4"])
            root = build_repo(Path(tmp), tickets=[ticket])
            events = spec.run(root, [])
            event = [item for item in events if item["article"] is None]
            self.assertEqual(len(event), 1)
            self.assertEqual(event[0]["payload"]["estado"], spec.ESTADO_ESCALADO)
            self.assertIn("sin norma atribuible", " ".join(event[0]["evidence"]))


class ExampleTests(unittest.TestCase):
    """El ejemplo IRPF probado, contra el repo de verdad."""

    repo = Path(__file__).resolve().parents[2]

    def test_ejemplo_declarado(self) -> None:
        tickets = {item["ticket"] for item in spec.ejemplos()}
        self.assertEqual(tickets, {"W4-PF-01", "W1-04"})

    def test_irpf_art_110_spec(self) -> None:
        events = spec.drafts(self.repo, tickets=["W4-PF-01"])
        unit = _by_rule(events, "RIRPF_439_2007#art-110.1.b")
        self.assertEqual(unit["article"], "art-110")
        self.assertEqual(unit["payload"]["unit_path"], ["1", "b"])
        self.assertEqual(unit["payload"]["source_id"], "RIRPF_439_2007_PRE2027_A")
        self.assertTrue(unit["source_commit"].startswith("42269705"))
        self.assertIn("el 4 por ciento de los rendimientos netos", unit["payload"]["literal"])
        self.assertTrue(unit["payload"]["freeze"]["fragmento"]["verificada"])
        self.assertTrue(unit["payload"]["freeze"]["ticket"]["verificada"])
        self.assertIn("PfObjectiveEstimationInstallment", unit["payload"]["freeze"]["ticket"]["scopes"])
        self.assertEqual(unit["payload"]["estado"], spec.ESTADO_BORRADOR)
        self.assertFalse(unit["payload"]["aprobado"])
        porcentajes = [
            item["valor"]
            for item in unit["payload"]["limites"]
            if item["de_esta_unidad"] and item["valor"].endswith("%")
        ]
        self.assertEqual(porcentajes, ["4 %", "3 %", "2 %"])
        self.assertIn("negative_money", unit["payload"]["edge_classes"]["conocidas"])
        self.assertIn("_oracle.catala_en.md", unit["payload"]["oracle"]["fichero"])

    def test_irpf_art_24_no_arrancable_y_con_remision(self) -> None:
        events = spec.drafts(self.repo, tickets=["W1-04"], articles=["art-24"])
        self.assertEqual(len(events), 1)
        unit = events[0]
        self.assertEqual(unit["article"], "art-24")
        self.assertEqual(unit["payload"]["unit_path"], [])
        self.assertEqual(unit["payload"]["source_id"], "LIRPF_35_2006_PRE2027_A")
        self.assertTrue(unit["source_commit"].startswith("dd330ae0"))
        self.assertIn("parentesco", unit["payload"]["precepto"]["title"])
        self.assertEqual(unit["payload"]["estado"], spec.ESTADO_NO_ARRANCABLE)
        self.assertFalse(unit["payload"]["aprobado"])
        remisiones = unit["payload"]["dependencias"]["remisiones"]
        self.assertEqual(remisiones[0]["precepto"], "art-85")
        self.assertEqual(remisiones[0]["norma"], "LIRPF_35_2006")
        notas = unit["payload"]["notas"]
        self.assertTrue(any(note["clase"] == "reforma" for note in notas))

    def test_run_completo_del_repo(self) -> None:
        events = spec.run(self.repo, [])
        self.assertGreater(len(events), 500)
        for event in events:
            self.assertEqual(event["kind"], "inv_spec")
            self.assertFalse(event["payload"]["aprobado"])
            self.assertTrue(event["review_required"])
        ids = {event["payload"].get("rule_id") for event in events}
        self.assertIn("LIRPF_35_2006#art-24", ids)
        self.assertIn("RIRPF_439_2007#art-110.1.b", ids)


class CliTests(unittest.TestCase):
    """La CLI emite el documento y marca lo que pide revisión."""

    repo = Path(__file__).resolve().parents[2]

    def test_summary_por_ticket(self) -> None:
        import io
        from contextlib import redirect_stdout

        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = spec.main(["--root", str(self.repo), "--ticket", "W4-PF-01", "--summary"])
        self.assertEqual(code, 0)
        texto = buffer.getvalue()
        self.assertIn("revisión obligatoria", texto)
        self.assertIn("0 aprobados", texto)

    def test_json_completo(self) -> None:
        import io
        from contextlib import redirect_stdout

        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = spec.main(["--root", str(self.repo), "--ticket", "W1-04", "--article", "art-24"])
        self.assertEqual(code, 0)
        document = json.loads(buffer.getvalue())
        self.assertEqual(document["schema"], spec.SCHEMA)
        self.assertEqual(document["kind"], "inv_spec")
        self.assertEqual(document["summary"]["aprobados"], 0)
        self.assertEqual(document["summary"]["tickets"], 1)
        self.assertEqual(len(document["events"]), 1)

    def test_check_sale_uno(self) -> None:
        code = spec.main(["--root", str(self.repo), "--ticket", "W1-04", "--article", "art-24", "--check"])
        self.assertEqual(code, 1)

    def test_sin_borrador(self) -> None:
        import io
        from contextlib import redirect_stdout

        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = spec.main(
                ["--root", str(self.repo), "--ticket", "W1-04", "--article", "art-24", "--sin-borrador"]
            )
        self.assertEqual(code, 0)
        document = json.loads(buffer.getvalue())
        self.assertEqual(len(document["events"]), 1)
        self.assertNotIn("borrador", document["events"][0]["payload"])

    def test_events_ilegibles(self) -> None:
        import io
        from contextlib import redirect_stderr

        buffer = io.StringIO()
        with redirect_stderr(buffer):
            code = spec.main(["--root", str(self.repo), "--events", "/no/existe.json"])
        self.assertEqual(code, 2)
        self.assertIn("lg_inv_spec:", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
