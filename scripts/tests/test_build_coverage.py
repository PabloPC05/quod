"""Tests unitarios de `scripts/build_coverage.py` y del extractor reforzado de `normative_impact.py`.

Cubre sin red ni Catala:
1. Parsing y matching de preceptos (simples, 4 dígitos, compuestos con guion, multiplicadores
   latinos, rangos, ordinales compuestos, cardinales en letra, `[sic]` y desambiguación `-pre`).
2. Cálculo determinista de barras de progreso y porcentajes (computacionales vs universo total,
   agregación conservadora multimódulo y adaptadores `composes_only`).
3. Detección estricta en `--check`: módulos sin asociar, `norm_id` o preceptos inexistentes,
   prefijos desconocidos, conflictos con `no_computacional` y artefactos desactualizados.
4. Clasificación `no_computacional` (reglas automáticas objetivas + entradas explícitas +
   excepciones) y enlace de instantáneas `snapshot_of`/`use_for` sin duplicar el denominador.
5. Normas `foral_official_pdf` sin encabezados Markdown (`indexed: false`, sin fingir índice vacío).
6. Preservación de tablas/notas existentes en `docs/COVERAGE.md`, idempotencia, salida `--json`
   y enganche en `scripts/check_repo.py`.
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
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import build_coverage  # noqa: E402
import check_repo  # noqa: E402
import normative_impact  # noqa: E402

COMMIT_1 = "1" * 40
COMMIT_2 = "2" * 40
COMMIT_3 = "3" * 40

STATE_LAW_MD = """---
title: "Ley 1/2026 de prueba estatal"
identifier: "BOE-A-2026-0001"
last_updated: "2026-01-01"
---

# Ley 1/2026 de prueba estatal

###### Artículo 1. Naturaleza del impuesto.

Cláusula declarativa general.

###### Artículo 2. Base imponible.

Regla de cálculo del artículo 2.

###### Artículo 3. Tipo de gravamen.

Regla de cálculo del artículo 3.

###### Artículo 4. Deducción suprimida.

**(Suprimido)**

> <small>Se suprime por la Ley 9/2025.</small>

###### Artículo 10. Cuota líquida.

Regla de cuota líquida.

###### Disposición adicional sexagésima primera. Deducción especial.

Regla adicional 61.

###### Disposición transitoria vigesimoprimera. Régimen transitorio.

Regla transitoria 21.

###### Disposición derogatoria.

Quedan derogadas las normas contrarias.

###### Disposición final única. Entrada en vigor.

Entrará en vigor mañana.
"""

STATE_LAW_PRE2027_MD = """---
title: "Ley 1/2026 de prueba estatal (pre2027)"
identifier: "BOE-A-2026-0001"
last_updated: "2025-12-31"
---

# Ley 1/2026 de prueba estatal

###### Artículo 2. Base imponible.

Redacción vigente en 2026 del artículo 2.
"""

CCAA_HYPHEN_MD = """---
title: "Código tributario autonómico de prueba"
identifier: "BOE-A-2024-9999"
last_updated: "2026-01-01"
---

# Decreto Legislativo 1/2024

###### Disposición adicional única. Remisión del decreto.

Texto del decreto aprobatorio.

### TEXTO REFUNDIDO

###### Artículo 612-1. Escala autonómica.

Tramos de la escala autonómica.

###### Artículo 612-2. Mínimo autonómico.

Cuantía del mínimo autonómico.

###### Artículo 612-2 sexies. Deducción especial.

Cuantía de la deducción sexies.

###### Disposición adicional única. Regla del texto refundido.

Texto del texto refundido.
"""

FORAL_PDF_MD = """NORMA FORAL 13/2013 DE PRUEBA (EXTRACCION PDF SIN ENCABEZADOS MARKDOWN)

Artículo 1. Objeto del impuesto.
Texto plano extraído con pdftotext sin encabezados Markdown.
"""

EXISTING_COVERAGE_MD = """# Matriz de cobertura normativa — Prueba

Estados: `pendiente` | `en_curso` | `contrastado` | `auditado` | `validado_aeat` | `no_computacional`

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W1-01 | `State_base` | `src/lirpf/2026/state_base.catala_en.md` | `auditado` |
| W1-02 | `State_rate` | `src/lirpf/2026/state_rate.catala_en.md` | `pendiente` |
| — (adaptador) | `State_adapter` | `src/lirpf/2026/state_adapter.catala_en.md` | `pendiente` |
| W2-CT-01 | `Ccaa_scale` | `src/ccaa/2026/cataluna/ccaa_scale.catala_en.md` | `auditado` |

Nota histórica que no debe perderse al sincronizar.
"""


def _write(root: Path, rel: str, content: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")
    return path


def _write_json(root: Path, rel: str, payload: object) -> Path:
    return _write(root, rel, json.dumps(payload, ensure_ascii=False, indent=2) + "\n")


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _catala_module(name: str, *, effective: bool = True) -> str:
    code = "```catala\nscope S:\n  definition x equals $0\n```\n" if effective else ""
    return f"> Module {name}\n\n```catala-metadata\ndeclaration scope S:\n  output x content money\n```\n\n{code}"


def _build_fixture_repo(root: Path) -> None:
    """Construye un repo mínimo con ley estatal, instantánea pre2027, CCAA con guiones y norma foral PDF."""
    _write(root, "sources/state/BOE-A-2026-0001.md", STATE_LAW_MD)
    _write(root, "sources/state/BOE-A-2026-0001.pre2027.md", STATE_LAW_PRE2027_MD)
    _write(root, "sources/ccaa/BOE-A-2024-9999.md", CCAA_HYPHEN_MD)
    _write(root, "sources/ccaa/foral.md", FORAL_PDF_MD)
    _write(root, "sources/ccaa/foral.pdf", "%PDF-1.4\n")

    _write_json(
        root,
        "sources/MANIFEST.json",
        {
            "source_repo": "https://github.com/legalize-dev/legalize-es",
            "pinned_commit": None,
            "norms": [
                {
                    "id": "STATE_LAW",
                    "boe_id": "BOE-A-2026-0001",
                    "legalize_path": "es/01/BOE-A-2026-0001.md",
                    "local_path": "sources/state/BOE-A-2026-0001.md",
                    "commit": COMMIT_1,
                    "sha256": _sha256(STATE_LAW_MD),
                    "tax_year": 2026,
                },
                {
                    "id": "STATE_LAW_PRE2027",
                    "boe_id": "BOE-A-2026-0001",
                    "legalize_path": "es/01/BOE-A-2026-0001.md",
                    "local_path": "sources/state/BOE-A-2026-0001.pre2027.md",
                    "commit": COMMIT_2,
                    "sha256": _sha256(STATE_LAW_PRE2027_MD),
                    "tax_year": 2026,
                    "snapshot_of": "STATE_LAW",
                    "use_for": ["STATE_LAW art. 2"],
                },
                {
                    "id": "CCAA_CATALUNA",
                    "boe_id": "BOE-A-2024-9999",
                    "ccaa": "cataluna",
                    "legalize_path": "es-ct/99/BOE-A-2024-9999.md",
                    "local_path": "sources/ccaa/BOE-A-2024-9999.md",
                    "commit": COMMIT_3,
                    "sha256": _sha256(CCAA_HYPHEN_MD),
                    "tax_year": 2026,
                },
                {
                    "id": "CCAA_BIZKAIA",
                    "ccaa": "bizkaia",
                    "tax_year": 2026,
                    "title": "Norma Foral 13/2013 de Bizkaia",
                    "source_kind": "foral_official_pdf",
                    "original_path": "sources/ccaa/foral.pdf",
                    "original_sha256": _sha256("%PDF-1.4\n"),
                    "local_path": "sources/ccaa/foral.md",
                    "sha256": _sha256(FORAL_PDF_MD),
                    "commit": None,
                },
            ],
        },
    )

    _write_json(
        root,
        "docs/NORMATIVE_COVERAGE_MAP.json",
        {
            "schema": "quod.normative.coverage_map/1",
            "norm_aliases": {
                "STATE": "STATE_LAW",
                "Cataluña": "CCAA_CATALUNA",
                "Bizkaia": "CCAA_BIZKAIA",
            },
            "non_norm_references": {
                "AEAT Modelo 100": "Modelo administrativo, no es una norma del MANIFEST."
            },
            "module_mappings": {
                "src/lirpf/2026/state_adapter.catala_en.md": {
                    "module_name": "State_adapter",
                    "wave": "1",
                    "role": "adapter",
                    "composes_only": True,
                    "norms": {"STATE_LAW": ["art-2"]},
                }
            },
            "module_overrides": {},
            "auto_non_computational": {
                "derogated_body": {"enabled": True, "category": "derogado", "reason": "Derogado."},
                "disposicion_derogatoria": {"enabled": True, "category": "disposicion_derogatoria", "reason": "Derogatoria."},
                "disposicion_final": {"enabled": True, "category": "disposicion_final", "reason": "Final."},
                "approving_decree_precepts": {"enabled": True, "category": "norma_aprobatoria", "reason": "Decreto aprobatorio."},
            },
            "non_computational_exceptions": {},
            "non_computational": {
                "STATE_LAW": [
                    {
                        "precept": "art-1",
                        "category": "declarativo",
                        "reason": "Naturaleza del impuesto, sin cálculo.",
                    }
                ]
            },
        },
    )

    _write_json(
        root,
        "docs/WAVE1_BACKLOG.json",
        {
            "wave": "Oleada 1 — Estatal",
            "tickets": [
                {
                    "id": "W1-01",
                    "module_name": "State_base",
                    "target_file": "src/lirpf/2026/state_base.catala_en.md",
                    "articles": ["STATE 2", "STATE DA61", "AEAT Modelo 100"],
                },
                {
                    "id": "W1-02",
                    "module_name": "State_rate",
                    "target_file": "src/lirpf/2026/state_rate.catala_en.md",
                    "articles": ["STATE 3", "STATE DT 21"],
                },
            ],
        },
    )
    _write_json(
        root,
        "docs/wave2_backlog/cataluna.json",
        {
            "wave": 2,
            "ccaa": "cataluna",
            "source_norm": "CCAA_CATALUNA",
            "tickets": [
                {
                    "id": "W2-CT-01",
                    "module_name": "Ccaa_scale",
                    "target_file": "src/ccaa/2026/cataluna/ccaa_scale.catala_en.md",
                    "articles": ["Cataluña 612-1", "Cataluña 612-2 sexies"],
                }
            ],
        },
    )
    _write_json(
        root,
        "docs/wave2_backlog/bizkaia.json",
        {
            "wave": 2,
            "ccaa": "bizkaia",
            "source_norm": "CCAA_BIZKAIA",
            "tickets": [
                {
                    "id": "W2-BI-01",
                    "module_name": "Bizkaia_scale",
                    "target_file": "src/ccaa/2026/bizkaia/bizkaia_scale.catala_en.md",
                    "articles": ["Bizkaia 1"],
                }
            ],
        },
    )

    _write(root, "src/lirpf/2026/state_base.catala_en.md", _catala_module("State_base", effective=True))
    _write(root, "src/lirpf/2026/state_rate.catala_en.md", _catala_module("State_rate", effective=True))
    _write(root, "src/lirpf/2026/state_adapter.catala_en.md", _catala_module("State_adapter", effective=True))
    _write(root, "src/ccaa/2026/cataluna/ccaa_scale.catala_en.md", _catala_module("Ccaa_scale", effective=True))
    # Los tests bajo src/**/tests/ no deben contarse como módulos.
    _write(root, "src/lirpf/tests/test_state_base.catala_en.md", "> Using State_base\n")

    _write_json(root, "docs/ticket_reports/W1-01__auditor.json", {"ticket_id": "W1-01", "role": "auditor"})
    _write_json(root, "docs/ticket_reports/W1-01__coder.json", {"ticket_id": "W1-01", "role": "coder"})
    _write_json(root, "docs/ticket_reports/W2-CT-01__coder.json", {"ticket_id": "W2-CT-01", "role": "coder"})

    _write(root, "docs/COVERAGE.md", EXISTING_COVERAGE_MD)


class PreceptParserTest(unittest.TestCase):
    """El extractor compartido de `normative_impact.py` cubre todas las formas del BOE sin duplicar parsers."""

    def test_parse_headings_varied_forms(self) -> None:
        cases = [
            ("Artículo", "1001.", "art-1001"),
            ("Artículo", "110-1. Escala autonómica.", "art-110-1"),
            ("Artículo", "641-5 bis. Regla especial.", "art-641-5-bis"),
            ("Artículo", "14 quindecies. Deducción.", "art-14-quindecies"),
            ("Artículo", "163 quinquiesdecies. Régimen.", "art-163-quinquiesdecies"),
            ("Artículo", "33-bis. Tipo.", "art-33-bis"),
            ("Artículo", "3 sexties. Deducción.", "art-3-sexties"),
            ("Artículo", "301 a 324.", "art-301-a-324"),
            ("Artículo", "cincuenta y dos.", "art-52"),
            ("Disposición", "adicional sexagésima primera. Deducción.", "da-61"),
            ("Disposición", "adicional centésima décima primera. Medida.", "da-111"),
            ("Disposición", "adicional vigésima bis. Regla.", "da-20-bis"),
            ("Disposición", "adicional sexta [sic]. Regla.", "da-6-sic"),
            ("Disposición", "transitoria vigesimoprimera. Cálculo.", "dt-21"),
            ("Disposición", "derogatoria.", "dd-unico"),
        ]
        for label, rest, expected in cases:
            with self.subTest(label=label, rest=rest):
                parsed = normative_impact.parse_precept_heading(label, rest)
                self.assertIsNotNone(parsed)
                self.assertEqual(parsed["key"], expected)

    def test_duplicate_heading_deduplication_keeps_last_as_canonical(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "dup.md"
            path.write_text(CCAA_HYPHEN_MD, encoding="utf-8")
            extraction = normative_impact.extract_source(path)
            keys = [p["key"] for p in extraction.precepts]
            self.assertEqual(len(keys), len(set(keys)))
            self.assertIn("da-unico-pre", keys)
            self.assertIn("da-unico", keys)
            pre = next(p for p in extraction.precepts if p["key"] == "da-unico-pre")
            canon = next(p for p in extraction.precepts if p["key"] == "da-unico")
            self.assertEqual(pre["duplicate_of"], "da-unico")
            self.assertIsNone(canon.get("duplicate_of"))
            self.assertLess(pre["line"], canon["line"])


class ProgressHelpersTest(unittest.TestCase):
    """Barras de progreso deterministas y porcentajes seguros ante denominador cero."""

    def test_progress_bar_edge_cases(self) -> None:
        self.assertEqual(build_coverage.progress_bar(0, 0, 0, width=10), "··········")
        self.assertEqual(build_coverage.progress_bar(0, 0, 10, width=10), "░░░░░░░░░░")
        self.assertEqual(build_coverage.progress_bar(10, 0, 10, width=10), "██████████")
        self.assertEqual(build_coverage.progress_bar(5, 3, 10, width=10), "█████▓▓▓░░")
        # Un avance positivo mínimo siempre muestra al menos 1 bloque visible.
        self.assertEqual(build_coverage.progress_bar(1, 0, 1000, width=10), "█░░░░░░░░░")
        self.assertIsNone(build_coverage.pct(1, 0))
        self.assertEqual(build_coverage.pct(1, 3), 33.3)


class BuildCoverageEndToEndTest(unittest.TestCase):
    """Pruebas integrales de `build_coverage.py` sobre un repo mínimo determinista."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        _build_fixture_repo(self.root)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_generate_check_idempotence_and_preserves_existing_coverage_md(self) -> None:
        report, errors = build_coverage.run(self.root, check=False, write=True)
        self.assertEqual(errors, [])

        # `--check` pasa inmediatamente después de generar
        _rep2, check_errors = build_coverage.run(self.root, check=True, write=False)
        self.assertEqual(check_errors, [])

        # Idempotencia byte a byte
        json_first = (self.root / "docs/NORMATIVE_COVERAGE.json").read_text(encoding="utf-8")
        md_first = (self.root / "docs/COVERAGE.md").read_text(encoding="utf-8")
        build_coverage.run(self.root, check=False, write=True)
        self.assertEqual((self.root / "docs/NORMATIVE_COVERAGE.json").read_text(encoding="utf-8"), json_first)
        self.assertEqual((self.root / "docs/COVERAGE.md").read_text(encoding="utf-8"), md_first)

        # Las tablas y notas previas de COVERAGE.md se conservan intactas
        self.assertIn("Nota histórica que no debe perderse al sincronizar.", md_first)
        self.assertIn("| W1-01 | `State_base` | `src/lirpf/2026/state_base.catala_en.md` | `auditado` |", md_first)
        self.assertIn(build_coverage.BEGIN_MARKER, md_first)
        self.assertIn(build_coverage.END_MARKER, md_first)

        # `--json` emite exactamente el mismo JSON que el artefacto en disco
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            code = build_coverage.main(["--root", str(self.root), "--json"])
        self.assertEqual(code, 0)
        self.assertEqual(stdout.getvalue(), json_first)

    def test_denominators_snapshots_non_computational_adapters_and_foral_pdf(self) -> None:
        report, errors = build_coverage.run(self.root, check=False, write=True)
        self.assertEqual(errors, [])

        summary = report["summary"]
        # 4 normas en MANIFEST: 3 primarias (STATE_LAW, CCAA_CATALUNA, CCAA_BIZKAIA) + 1 snapshot (STATE_LAW_PRE2027)
        self.assertEqual(summary["manifest_norms_total"], 4)
        self.assertEqual(summary["primary_norms_total"], 3)
        self.assertEqual(summary["snapshot_norms_total"], 1)
        self.assertEqual(summary["indexed_primary_norms"], 2)
        self.assertEqual(summary["unindexed_primary_norms"], ["CCAA_BIZKAIA"])

        # STATE_LAW tiene 9 preceptos:
        #   no_computacional (4): art-1 (explicit), art-4 (derogated), dd-unico (dd), df-unico (df)
        #   computacionales (5): art-2 (auditado; el adaptador composes_only NO lo rebaja),
        #     da-61 (auditado), art-3 (pendiente), dt-21 (pendiente), art-10 (pendiente sin módulo)
        state_norm = report["by_norm"]["STATE_LAW"]
        self.assertEqual(state_norm["counts"]["total"], 9)
        self.assertEqual(state_norm["counts"]["no_computacional"], 4)
        self.assertEqual(state_norm["counts"]["no_computacional_explicit"], 1)
        self.assertEqual(state_norm["counts"]["no_computacional_auto"], 3)
        self.assertEqual(state_norm["counts"]["computational"], 5)
        self.assertEqual(state_norm["counts"]["auditado"], 2)
        self.assertEqual(state_norm["counts"]["auditado_with_auditor_report"], 2)
        self.assertEqual(state_norm["counts"]["pendiente"], 3)
        self.assertEqual(state_norm["percentages"]["verified_of_computational"], 40.0)
        self.assertEqual(state_norm["percentages"]["verified_of_total"], 22.2)

        # La instantánea pre2027 está enlazada al art-2 en el índice inverso sin duplicar el denominador
        inv_state = report["inverse_index"]["es/01/BOE-A-2026-0001.md"]
        self.assertEqual(inv_state["norm_id"], "STATE_LAW")
        self.assertEqual(inv_state["commit"], COMMIT_1)
        art2 = inv_state["precepts"]["art-2"]
        self.assertEqual(art2["status"], "auditado")
        self.assertEqual(art2["effective_snapshot"]["norm_id"], "STATE_LAW_PRE2027")
        self.assertEqual(art2["effective_snapshot"]["commit"], COMMIT_2)
        # El adaptador composes_only sigue apareciendo en el índice inverso para impacto normativo
        self.assertEqual(
            [m["module_name"] for m in art2["modules"]],
            ["State_adapter", "State_base"],
        )

        # CCAA_CATALUNA: 5 preceptos (da-unico-pre auto no_comp, 4 computacionales, 2 auditados)
        cat_norm = report["by_norm"]["CCAA_CATALUNA"]
        self.assertEqual(cat_norm["counts"]["total"], 5)
        self.assertEqual(cat_norm["counts"]["no_computacional"], 1)
        self.assertEqual(cat_norm["counts"]["computational"], 4)
        self.assertEqual(cat_norm["counts"]["auditado"], 2)
        self.assertEqual(cat_norm["percentages"]["verified_of_computational"], 50.0)

        # CCAA_BIZKAIA (`foral_official_pdf`): tratada explícitamente sin fingir índice vacío
        biz_norm = report["by_norm"]["CCAA_BIZKAIA"]
        self.assertFalse(biz_norm["indexed"])
        self.assertEqual(biz_norm["structure"], "sin_encabezados")
        self.assertIsNone(biz_norm["counts"])
        self.assertIsNone(biz_norm["percentages"])
        self.assertEqual(biz_norm["planned_tickets_count"], 1)
        self.assertIn("foral_official_pdf", biz_norm["unindexed_reason"])
        md = (self.root / "docs/COVERAGE.md").read_text(encoding="utf-8")
        self.assertIn("*sin índice Markdown*", md)

    def test_detects_unassociated_module_in_src(self) -> None:
        _write(self.root, "src/lirpf/2026/orphan_mod.catala_en.md", _catala_module("Orphan_mod"))
        _report, errors = build_coverage.run(self.root, check=True, write=False)
        self.assertTrue(
            any("Módulo sin asociación normativa explícita" in err and "orphan_mod" in err for err in errors),
            errors,
        )

    def test_detects_nonexistent_article_in_backlog(self) -> None:
        backlog_path = self.root / "docs/WAVE1_BACKLOG.json"
        data = json.loads(backlog_path.read_text(encoding="utf-8"))
        data["tickets"][0]["articles"].append("STATE 999")
        backlog_path.write_text(json.dumps(data), encoding="utf-8")
        _report, errors = build_coverage.run(self.root, check=True, write=False)
        self.assertTrue(any("art-999" in err and "no existe" in err for err in errors), errors)

    def test_detects_nonexistent_norm_id_and_nonexistent_non_computational_article(self) -> None:
        map_path = self.root / "docs/NORMATIVE_COVERAGE_MAP.json"
        data = json.loads(map_path.read_text(encoding="utf-8"))
        data["norm_aliases"]["FAKE"] = "NORM_INEXISTENTE"
        data["non_computational"]["STATE_LAW"].append(
            {"precept": "art-888", "category": "declarativo", "reason": "No existe."}
        )
        map_path.write_text(json.dumps(data), encoding="utf-8")
        _report, errors = build_coverage.run(self.root, check=True, write=False)
        self.assertTrue(any("NORM_INEXISTENTE" in err for err in errors), errors)
        self.assertTrue(any("art-888" in err for err in errors), errors)

    def test_detects_conflict_between_formalized_module_and_non_computational(self) -> None:
        map_path = self.root / "docs/NORMATIVE_COVERAGE_MAP.json"
        data = json.loads(map_path.read_text(encoding="utf-8"))
        data["non_computational"]["STATE_LAW"].append(
            {"precept": "art-2", "category": "declarativo", "reason": "Conflicto adrede."}
        )
        map_path.write_text(json.dumps(data), encoding="utf-8")
        _report, errors = build_coverage.run(self.root, check=True, write=False)
        self.assertTrue(any("Conflicto de clasificación en STATE_LAW#art-2" in err for err in errors), errors)

    def test_detects_stale_json_and_stale_coverage_md(self) -> None:
        build_coverage.run(self.root, check=False, write=True)
        # Alterar el JSON generado
        (self.root / "docs/NORMATIVE_COVERAGE.json").write_text("{}\n", encoding="utf-8")
        _rep, errors = build_coverage.run(self.root, check=True, write=False)
        self.assertTrue(any("NORMATIVE_COVERAGE.json está desactualizado" in err for err in errors), errors)

        # Regenerar y alterar la sección sincronizada de COVERAGE.md
        build_coverage.run(self.root, check=False, write=True)
        md_path = self.root / "docs/COVERAGE.md"
        md_path.write_text(md_path.read_text(encoding="utf-8").replace("612-1", "612-X").replace("40.0%", "99.9%"), encoding="utf-8")
        _rep, errors2 = build_coverage.run(self.root, check=True, write=False)
        self.assertTrue(any("sección de progreso de docs/COVERAGE.md está desactualizada" in err for err in errors2), errors2)

    def test_multi_module_partial_status_aggregates_as_en_curso(self) -> None:
        # Añadir un segundo ticket pendiente que también cubre STATE 2 (que W1-01 tiene auditado)
        backlog_path = self.root / "docs/WAVE1_BACKLOG.json"
        data = json.loads(backlog_path.read_text(encoding="utf-8"))
        data["tickets"][1]["articles"].append("STATE 2")
        backlog_path.write_text(json.dumps(data), encoding="utf-8")
        report, errors = build_coverage.run(self.root, check=False, write=False)
        self.assertEqual(errors, [])
        self.assertEqual(report["inverse_index"]["es/01/BOE-A-2026-0001.md"]["precepts"]["art-2"]["status"], "en_curso")
        self.assertEqual(report["by_norm"]["STATE_LAW"]["counts"]["en_curso"], 1)

    def test_check_repo_main_enforces_coverage_by_default(self) -> None:
        # Sin generar los artefactos, check_repo.main() falla por cobertura normativa
        stubs = (
            mock.patch.object(check_repo, "ROOT", self.root),
            mock.patch.object(check_repo, "check_required_files", lambda root, errors: None),
            mock.patch.object(check_repo, "check_sources_manifest", lambda root, errors: None),
            mock.patch.object(check_repo, "check_catala_modules_and_duplicates", lambda root, errors: None),
            mock.patch.object(check_repo, "check_test_markers", lambda root, errors: None),
            mock.patch.object(check_repo, "check_backlogs", lambda root, errors, warnings: None),
            mock.patch.object(check_repo, "check_planner_fragments", lambda root, errors, warnings: None),
            mock.patch.object(check_repo, "check_legal_and_boundaries", lambda root, errors, warnings, **kw: None),
        )
        for s in stubs:
            s.start()
        try:
            err_buf = io.StringIO()
            with redirect_stderr(err_buf), redirect_stdout(io.StringIO()):
                code = check_repo.main(["--skip-symbol-index", "--skip-reports", "--skip-wave2-closures"])
            self.assertEqual(code, 1)
            self.assertIn("NORMATIVE_COVERAGE.json", err_buf.getvalue())

            # Tras generar, check_repo.main() pasa en verde
            build_coverage.run(self.root, check=False, write=True)
            err_buf2 = io.StringIO()
            with redirect_stderr(err_buf2), redirect_stdout(io.StringIO()):
                code2 = check_repo.main(["--skip-symbol-index", "--skip-reports", "--skip-wave2-closures"])
            self.assertEqual((code2, err_buf2.getvalue()), (0, ""))
        finally:
            for s in reversed(stubs):
                s.stop()


if __name__ == "__main__":
    unittest.main()
