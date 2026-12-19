"""Pruebas de integración QFAST19: normalización compartida, contrato (evidencia+origen), guardia RSS e idempotencia.

Se ejecutan offline, sin red, sin Catala, sin servicios y con memoria acotada (sin lanzar el piloto
completo de 44 normas, que corre aparte bajo `scripts/lg_inv_guard.py`).
"""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_ci_r2  # noqa: E402
import lg_grafo  # noqa: E402
import lg_inv_adversarial as adv  # noqa: E402
import lg_inv_guard as guard  # noqa: E402
import lg_inv_integra as inv  # noqa: E402
import lg_inv_remisiones as rem  # noqa: E402
import lg_inv_scheduler as sched  # noqa: E402
import lg_inv_unidad as unidad  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
COMMIT_A = "1111111111111111111111111111111111111111"
COMMIT_B = "2222222222222222222222222222222222222222"
COMMIT_C = "3333333333333333333333333333333333333333"

LEY_A_TEXT = r"""---
title: "Ley 1/2020, de 1 de enero, del Impuesto Alfa"
identifier: "BOE-A-2020-0001"
publication_date: "2020-01-10"
last_updated: "2026-11-26"
entry_into_force: "2020-01-11"
status: "in_force"
official_journal: "Boletín Oficial del Estado"
---

# Ley 1/2020, de 1 de enero, del Impuesto Alfa

###### Artículo 14. Imputación temporal.

1\. Regla general de imputación conforme al apartado 2 de este artículo.

2\. El cálculo se determina aplicando la regla del apartado anterior. También se estará a lo dispuesto en el artículo 24.1 de la Ley 2/2020.

3\. Regla especial distinta del apartado 2.

###### Artículo 7.º Escala con ordinal.

La escala se aplica conforme al artículo 14.2 de esta Ley.
"""

LEY_B_TEXT = r"""---
title: "Ley 2/2020, de 2 de enero, del Impuesto Beta"
identifier: "BOE-A-2020-0002"
publication_date: "2020-01-12"
last_updated: "2026-11-26"
entry_into_force: "2020-01-13"
status: "in_force"
official_journal: "Boletín Oficial del Estado"
---

# Ley 2/2020, de 2 de enero, del Impuesto Beta

###### Artículo 14. Regla homónima en otra ley.

2\. Mismo número de artículo y apartado en distinta norma.

###### Artículo 24. Base liquidable Beta.

1\. Base liquidable de referencia conforme al artículo 14.2 de esta Ley.
"""

CITA_NO_NORMA = """\
> Module EjemploCita

# Módulo de ejemplo (no es fuente fijada del MANIFEST)

Texto copiado de `sources/ley_a.md` y `sources/ley_b.md`.

Aplica el art. 14.2 y también el art. 99.2.
"""

STUB_MULTI = '''\
"""Stub multi-norma para pruebas de integración QFAST19."""

from __future__ import annotations

import json
from pathlib import Path

STAGE = "@STAGE@"


def run(root: Path, events: list[dict]) -> list[dict]:
    manifest = json.loads((Path(root) / "sources" / "MANIFEST.json").read_text(encoding="utf-8"))
    selected = {
        (ev.get("payload") or {}).get("source_id")
        for ev in events
        if isinstance(ev, dict) and (ev.get("payload") or {}).get("source_id")
    }
    norms = manifest.get("norms", [])
    if selected:
        norms = [n for n in norms if n["id"] in selected]
    out: list[dict] = []
    for norm in norms:
        sid = norm["id"]
        local_path = norm["local_path"]
        out.append(
            {
                "kind": f"inv_{STAGE}",
                "boe_id": norm["boe_id"],
                "article": "art-1",
                "tax_year": norm["tax_year"],
                "source_commit": norm["commit"],
                "evidence": [f"{local_path}:1"],
                "review_required": False,
                "payload": {
                    "source_id": sid,
                    "unit_path": ["1"],
                    "stage": STAGE,
                    "data": {"norma": sid},
                },
            }
        )
    return out
'''


def _make_multi_norm_repo(tmp: Path) -> Path:
    root = tmp / "repo"
    (root / "sources").mkdir(parents=True, exist_ok=True)
    (root / "scripts").mkdir(parents=True, exist_ok=True)
    specs = [
        ("NORM_A_2026", "BOE-A-2026-00001", "sources/norm_a.md", COMMIT_A, "###### Artículo 1. Norma A.\n1. Remite a NORM_B_2026.\n"),
        ("NORM_B_2026", "BOE-A-2026-00002", "sources/norm_b.md", COMMIT_B, "###### Artículo 1. Norma B.\n1. Remite a NORM_C_2026.\n"),
        ("NORM_C_2026", "BOE-A-2026-00003", "sources/norm_c.md", COMMIT_C, "###### Artículo 1. Norma C.\n1. Regla base.\n"),
    ]
    norms = []
    for sid, boe_id, rel, commit, text in specs:
        (root / rel).write_text(text, encoding="utf-8")
        norms.append(
            {
                "id": sid,
                "boe_id": boe_id,
                "local_path": rel,
                "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
                "commit": commit,
                "tax_year": 2026,
            }
        )
    (root / "sources" / "MANIFEST.json").write_text(
        json.dumps({"source_repo": "https://example.invalid/legalize-es", "norms": norms}, ensure_ascii=False),
        encoding="utf-8",
    )
    for stage in inv.STAGES:
        (root / "scripts" / f"inv_{stage}.py").write_text(
            STUB_MULTI.replace("@STAGE@", stage),
            encoding="utf-8",
        )
    return root


def _make_remisiones_fixture(tmp: Path) -> Path:
    """Repo con dos normas fijadas (LEY_A, LEY_B) y un módulo Catala no-norma."""
    root = tmp / "rem_repo"
    (root / "sources").mkdir(parents=True, exist_ok=True)
    (root / "src" / "lirpf" / "2026").mkdir(parents=True, exist_ok=True)
    (root / "sources" / "ley_a.md").write_text(LEY_A_TEXT, encoding="utf-8")
    (root / "sources" / "ley_b.md").write_text(LEY_B_TEXT, encoding="utf-8")
    (root / "src" / "lirpf" / "2026" / "ejemplo_cita.catala_en.md").write_text(
        CITA_NO_NORMA, encoding="utf-8"
    )
    manifest = {
        "source_repo": "https://example.invalid/legalize-es",
        "pinned_commit": None,
        "norms": [
            {
                "id": "LEY_A",
                "boe_id": "BOE-A-2020-0001",
                "local_path": "sources/ley_a.md",
                "sha256": hashlib.sha256(LEY_A_TEXT.encode("utf-8")).hexdigest(),
                "commit": COMMIT_A,
                "tax_year": 2026,
            },
            {
                "id": "LEY_B",
                "boe_id": "BOE-A-2020-0002",
                "local_path": "sources/ley_b.md",
                "sha256": hashlib.sha256(LEY_B_TEXT.encode("utf-8")).hexdigest(),
                "commit": COMMIT_B,
                "tax_year": 2026,
            },
        ],
    }
    (root / "sources" / "MANIFEST.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return root


class QFast19ContractAndScopeTests(unittest.TestCase):
    """Invariantes de contrato y alcance CI de la línea INV19."""

    def test_scope_inv19_acepta_archivos_de_linea_y_rechaza_fuera_de_patron(self) -> None:
        ok_paths = [
            "scripts/lg_inv_integra.py",
            "scripts/lg_inv_remisiones.py",
            "scripts/lg_inv_guard.py",
            "tests/normative/test_lg_inv_qfast19_integracion.py",
            "tests/normative/test_lg_inv_lotes.py",
            "docs/lg_inv_integra.md",
        ]
        rec = lg_ci_r2.receipt(ok_paths, line="inv19")
        self.assertTrue(rec["ok"], rec["inesperados"])

        bad_paths = [
            "tests/normative/test_qnext19_evidencia.py",
            "sources/MANIFEST.json",
            "src/lirpf/base.catala_en.md",
        ]
        rec_bad = lg_ci_r2.receipt(bad_paths, line="inv19")
        self.assertFalse(rec_bad["ok"])
        self.assertEqual(len(rec_bad["inesperados"]), len(bad_paths))

    def test_evento_sin_norma_no_inventa_source_id_ni_afirma_unidad(self) -> None:
        ev = {
            "kind": "inv_remisiones",
            "boe_id": None,
            "article": None,
            "tax_year": None,
            "source_commit": None,
            "evidence": ["src/lirpf/ejemplo.catala_en.md:12"],
            "review_required": True,
            "payload": {
                "source_id": None,
                "unit_path": [],
                "origen": "src/lirpf/ejemplo.catala_en.md",
                "linea": 12,
                "clave": "art-24",
                "apartado": "1",
            },
        }
        errors, warnings = inv.split_issues(inv.validate_event(ev))
        self.assertEqual(errors, [])
        self.assertEqual([w.code for w in warnings], ["source_id_null"])

    def test_evento_con_norma_separa_article_clave_y_unit_path_con_ordinal(self) -> None:
        ev = {
            "kind": "inv_remisiones",
            "boe_id": "BOE-A-2006-20764",
            "article": "art-24",
            "tax_year": 2026,
            "source_commit": COMMIT_A,
            "evidence": ["sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:974"],
            "review_required": False,
            "payload": {
                "source_id": "LIRPF_35_2006",
                "unit_path": ["3.ª", "a"],
            },
        }
        self.assertEqual(inv.validate_event(ev), [])


class QFast19SharedNormalizationTests(unittest.TestCase):
    """Normalización compartida de unidad: artículo + unit_path separados, entradas legadas equivalentes."""

    def test_14_2_y_14_apartado_2_misma_norma_y_version_producen_identica_clave_sin_duplicados(self) -> None:
        with tempfile.TemporaryDirectory(prefix="qfast19-norm-") as tmp:
            root = _make_remisiones_fixture(Path(tmp))
            corpus = lg_grafo.load_corpus(root, cache=False)

            ev_legacy_vacio = {
                "kind": "inv_remisiones",
                "boe_id": "BOE-A-2020-0001",
                "article": "art-14.2",
                "tax_year": 2026,
                "source_commit": COMMIT_A,
                "evidence": ["sources/ley_a.md:16"],
                "review_required": False,
                "payload": {"source_id": "LEY_A", "unit_path": [], "cambio": "modificacion"},
            }
            ev_legacy_none = {
                "kind": "inv_remisiones",
                "boe_id": "BOE-A-2020-0001",
                "article": "LEY_A#art-14.2",
                "tax_year": 2026,
                "source_commit": COMMIT_A,
                "evidence": ["sources/ley_a.md:16"],
                "review_required": False,
                "payload": {"source_id": "LEY_A", "cambio": "modificacion"},
            }
            ev_separado = {
                "kind": "inv_remisiones",
                "boe_id": "BOE-A-2020-0001",
                "article": "art-14",
                "tax_year": 2026,
                "source_commit": COMMIT_A,
                "evidence": ["sources/ley_a.md:16"],
                "review_required": False,
                "payload": {"source_id": "LEY_A", "unit_path": ["2"], "cambio": "modificacion"},
            }

            c_vacio, m1 = rem.resolver_cambio(corpus, ev_legacy_vacio)
            c_none, m2 = rem.resolver_cambio(corpus, ev_legacy_none)
            c_sep, m3 = rem.resolver_cambio(corpus, ev_separado)
            self.assertEqual((m1, m2, m3), ("", "", ""))
            assert c_vacio is not None and c_none is not None and c_sep is not None

            # Artículo y ruta de apartados separados internamente e idénticos entre sí.
            for cambio in (c_vacio, c_none, c_sep):
                self.assertEqual(cambio.source_id, "LEY_A")
                self.assertEqual(cambio.article, "art-14")
                self.assertEqual(cambio.unit_path, ("2",))
                self.assertEqual(cambio.nodo, "LEY_A#art-14.2")

            self.assertEqual(c_vacio, c_sep)
            self.assertEqual(c_none, c_sep)

            # En inventario (consumidor integrador), ambas formas legadas y separadas colapsan sin duplicar.
            inv_events = [
                {**ev_legacy_vacio, "kind": "inv_inventario"},
                {**ev_legacy_none, "kind": "inv_inventario"},
                {**ev_separado, "kind": "inv_inventario"},
            ]
            rows = inv.inventory_rows(inv_events)
            self.assertEqual(len(rows), 1, f"duplicados en inventario: {rows}")
            self.assertEqual(rows[0]["source_id"], "LEY_A")
            self.assertEqual(rows[0]["article"], "art-14")
            self.assertEqual(rows[0]["unit_path"], ["2"])

            # En el planificador (consumidor scheduler), la versión canónica coincide exactamente.
            v_legacy = sched.version_of(
                c_vacio.source_id, COMMIT_A, c_vacio.article, c_vacio.unit_path, 2026
            )
            v_sep = sched.version_of(
                c_sep.source_id, COMMIT_A, c_sep.article, c_sep.unit_path, 2026
            )
            self.assertEqual(v_legacy, v_sep)

            # Clave compartida y nodo_de coinciden en todas las formas equivalentes sin duplicar tramos.
            k1 = unidad.clave_unidad("LEY_A", "art-14.2", [], version=COMMIT_A)
            k2 = unidad.clave_unidad("LEY_A", "art-14", ["2"], version=COMMIT_A)
            k3 = unidad.clave_unidad(None, "LEY_A#art-14.2", None, version=COMMIT_A)
            k4 = unidad.clave_unidad("LEY_A", "art-14.2", ["2"], version=COMMIT_A)
            self.assertEqual(k1, k2)
            self.assertEqual(k1, k3)
            self.assertEqual(k1, k4)
            self.assertEqual(k1, ("LEY_A", COMMIT_A, "art-14", ("2",)))
            self.assertEqual(rem.nodo_de("LEY_A", "art-14.2", []), "LEY_A#art-14.2")
            self.assertEqual(rem.nodo_de("LEY_A", "art-14", ["2"]), "LEY_A#art-14.2")
            self.assertEqual(rem.nodo_de("LEY_A", "art-14.2", ["2"]), "LEY_A#art-14.2")

            # Contradicción explícita (art-14.2 + unit_path=["3"]) no se silencia.
            ev_contrad = {
                **ev_separado,
                "article": "art-14.2",
                "payload": {"source_id": "LEY_A", "unit_path": ["3"], "cambio": "modificacion"},
            }
            c_bad, motivo_bad = rem.resolver_cambio(corpus, ev_contrad)
            self.assertIsNone(c_bad)
            self.assertEqual(motivo_bad, "unidad_contradictoria")

    def test_14_3_otras_leyes_y_otras_versiones_siguen_distintos(self) -> None:
        with tempfile.TemporaryDirectory(prefix="qfast19-dist-") as tmp:
            root = _make_remisiones_fixture(Path(tmp))
            corpus = lg_grafo.load_corpus(root, cache=False)

            ev_a_14_2 = {
                "kind": "inv_remisiones",
                "boe_id": "BOE-A-2020-0001",
                "article": "art-14",
                "tax_year": 2026,
                "source_commit": COMMIT_A,
                "evidence": ["sources/ley_a.md:16"],
                "review_required": False,
                "payload": {"source_id": "LEY_A", "unit_path": ["2"], "cambio": "modificacion"},
            }
            ev_a_14_3 = {
                **ev_a_14_2,
                "article": "art-14.3",
                "payload": {"source_id": "LEY_A", "unit_path": [], "cambio": "modificacion"},
            }
            ev_b_14_2 = {
                **ev_a_14_2,
                "boe_id": "BOE-A-2020-0002",
                "source_commit": COMMIT_B,
                "evidence": ["sources/ley_b.md:14"],
                "payload": {"source_id": "LEY_B", "unit_path": ["2"], "cambio": "modificacion"},
            }

            c_a2, _ = rem.resolver_cambio(corpus, ev_a_14_2)
            c_a3, _ = rem.resolver_cambio(corpus, ev_a_14_3)
            c_b2, _ = rem.resolver_cambio(corpus, ev_b_14_2)
            assert c_a2 is not None and c_a3 is not None and c_b2 is not None

            # 14.2 vs 14.3 misma norma: distintos.
            self.assertNotEqual(c_a2.nodo, c_a3.nodo)
            self.assertEqual(c_a3.article, "art-14")
            self.assertEqual(c_a3.unit_path, ("3",))

            # 14.2 LEY_A vs LEY_B: distintos.
            self.assertNotEqual(c_a2.nodo, c_b2.nodo)

            # Misma norma y unidad, distinta versión (commit): distintas claves y filas separadas.
            k_a2_c1 = unidad.clave_unidad("LEY_A", "art-14.2", [], version=COMMIT_A)
            k_a2_c2 = unidad.clave_unidad("LEY_A", "art-14", ["2"], version=COMMIT_B)
            k_a3_c1 = unidad.clave_unidad("LEY_A", "art-14.3", [], version=COMMIT_A)
            k_b2_c1 = unidad.clave_unidad("LEY_B", "art-14.2", [], version=COMMIT_A)
            self.assertEqual(len({k_a2_c1, k_a2_c2, k_a3_c1, k_b2_c1}), 4)

            rows_vers = inv.inventory_rows(
                [
                    {**ev_a_14_2, "kind": "inv_inventario", "source_commit": COMMIT_A},
                    {**ev_a_14_2, "kind": "inv_inventario", "article": "art-14.2", "source_commit": COMMIT_B,
                     "payload": {"source_id": "LEY_A", "unit_path": []}},
                ]
            )
            self.assertEqual(len(rows_vers), 2)
            self.assertEqual(len(inv.version_conflicts(rows_vers)["errores"]), 1)

            # Misma norma y unidad, distinta versión (commit): distintas versiones en scheduler e inventario.
            v_a2_c1 = sched.version_of("LEY_A", COMMIT_A, c_a2.article, c_a2.unit_path, 2026)
            v_a2_c2 = sched.version_of("LEY_A", COMMIT_B, c_a2.article, c_a2.unit_path, 2026)
            v_a3_c1 = sched.version_of("LEY_A", COMMIT_A, c_a3.article, c_a3.unit_path, 2026)
            v_b2_c2 = sched.version_of("LEY_B", COMMIT_B, c_b2.article, c_b2.unit_path, 2026)
            self.assertEqual(len({v_a2_c1, v_a2_c2, v_a3_c1, v_b2_c2}), 4)

            # Inventario mantiene separadas 14.2 (LEY_A), 14.3 (LEY_A) y 14.2 (LEY_B).
            rows = inv.inventory_rows(
                [
                    {**ev_a_14_2, "kind": "inv_inventario"},
                    {**ev_a_14_3, "kind": "inv_inventario"},
                    {**ev_b_14_2, "kind": "inv_inventario"},
                ]
            )
            keys = {inv.event_key_of(r) for r in rows}
            self.assertEqual(
                keys,
                {
                    ("LEY_A", "art-14", ("2",)),
                    ("LEY_A", "art-14", ("3",)),
                    ("LEY_B", "art-14", ("2",)),
                },
            )

    def test_no_confunde_origen_con_destino_citado_y_consumidores_en_verde(self) -> None:
        with tempfile.TemporaryDirectory(prefix="qfast19-orig-dest-") as tmp:
            root = _make_remisiones_fixture(Path(tmp))
            eventos = rem.run(root, [], cache=False)
            self.assertTrue(eventos)

            # 1) Remisiones resueltas: el evento habla del ORIGEN (clave + unit_path separados),
            #    nunca del destino citado (que va en payload.destino / ley_destino / destino_unidad).
            remisiones = [e for e in eventos if e["payload"].get("tipo") == "remision"]
            self.assertTrue(remisiones)
            entre_leyes = [
                e for e in remisiones
                if e["payload"].get("ley_origen") == "LEY_A"
                and e["payload"].get("ley_destino") == "LEY_B"
                and e["payload"].get("destino") == "LEY_B#art-24.1"
            ]
            self.assertTrue(entre_leyes, f"falta remisión LEY_A → LEY_B#art-24.1: {remisiones}")
            for ev in entre_leyes:
                # Nunca se confunde origen (LEY_A#art-14) con el destino citado (LEY_B#art-24.1).
                self.assertEqual(ev["payload"]["source_id"], "LEY_A")
                self.assertEqual(ev["article"], "art-14")
                self.assertEqual(ev["payload"]["unit_path"], [])
                self.assertEqual(ev["payload"]["destino_unidad"], ["1"])

            # 1b) Dependencias a grano de unidad (LEY_A#art-14.2): article clave y unit_path separados.
            deps_14_2 = [
                e for e in eventos
                if e["payload"].get("tipo") == "dependencia"
                and e["payload"].get("desde") == "LEY_A#art-14.2"
            ]
            self.assertTrue(deps_14_2, "falta dependencia para nodo LEY_A#art-14.2")
            for ev in deps_14_2:
                self.assertEqual(ev["payload"]["source_id"], "LEY_A")
                self.assertEqual(ev["article"], "art-14")
                self.assertEqual(ev["payload"]["unit_path"], ["2"])

            # 2) Citas desde fichero que NO es norma: no inventa source_id ni afirma unidad del destino citado.
            refs_no_norma = [
                e for e in eventos
                if str(e["payload"].get("tipo", "")).startswith("referencia_")
                and e["payload"].get("ley_origen") is None
            ]
            self.assertTrue(refs_no_norma)
            for ev in refs_no_norma:
                self.assertIsNone(ev["payload"]["source_id"])
                self.assertIsNone(ev["article"])
                self.assertEqual(ev["payload"]["unit_path"], [])
                self.assertTrue(ev["payload"]["clave"])
                self.assertEqual(ev["payload"]["apartado"], "2")
                self.assertTrue(str(ev["payload"]["origen"]).endswith(".catala_en.md"))

            # 3) Consumidores: contrato del integrador, clasificación de evidencia (0 prosa) y auditor adversario.
            errors, _warnings = inv.split_issues(inv.validate_events(eventos))
            self.assertEqual(errors, [], [e.render() for e in errors])

            prosa_total = sum(
                len(inv.classify_evidence(ev.get("evidence") or [], root)["prosa"])
                for ev in eventos
            )
            self.assertEqual(prosa_total, 0, "hay migas en prosa en la evidencia de remisiones")

            findings = adv.audit(root, eventos)
            prohibidas = {
                "payload_sin_source_id",
                "evidencia_sin_procedencia",
                "unit_path_invalido",
            }
            rotos = [f for f in findings if f["regla"] in prohibidas]
            self.assertEqual(rotos, [], rotos)


class QFast19GuardHonestyTests(unittest.TestCase):
    """La guardia no confunde recortes, prosa, ni falta de cobertura con éxito."""

    def _base_pilot(self) -> dict:
        return {
            "estado": "completo",
            "ok": True,
            "alcance": "corpus",
            "resumen": {
                "normas": 44,
                "preceptos": 100,
                "apartados": 200,
                "eventos": 500,
                "sin_atribucion": 0,
                "identificadores_irresolubles": 0,
                "evidencia": {"fijada": 480, "manifest": 20, "estructurada": 0, "prosa": 0},
            },
            "inventario": {"filas": 200, "nuevas_en_segunda": 0, "duplicados": 0},
            "doble_pasada": {
                "estable": True,
                "determinista": True,
                "eventos_pasada_1": 500,
                "eventos_pasada_2": 500,
            },
            "planner": {"tareas": 200},
            "t3": {"tareas": 200, "enviadas": 0},
            "bloqueos": [],
        }

    def test_recorte_nunca_acredita_corpus(self) -> None:
        piloto = self._base_pilot()
        piloto["alcance"] = "subconjunto"
        ejes = guard.evaluar_ejes(
            contrato={"kinds": [{"kind": "xml", "ok": True}], "pendientes": [], "incumplen": []},
            piloto=piloto,
            recorte={"alcance": "subconjunto", "limite_eventos": 20},
            codigos={"contrato": 0, "piloto": 3, "recorte": 3},
            normas_esperadas=44,
        )
        estado, bloqueos = guard._estado_global(
            ejes, guardia_rota=False, alcance_piloto="subconjunto", codigo_piloto=3
        )
        self.assertEqual(estado, "bloqueado")
        self.assertTrue(any("recorte" in b or "subconjunto" in b for b in bloqueos))

    def test_ejes_detectan_cobertura_source_id_prosa_y_t3_real(self) -> None:
        piloto = self._base_pilot()
        piloto["resumen"]["normas"] = 10
        piloto["resumen"]["sin_atribucion"] = 2
        piloto["resumen"]["evidencia"]["prosa"] = 5
        piloto["t3"]["enviadas"] = 1
        ejes = guard.evaluar_ejes(
            contrato={"kinds": [{"kind": "xml", "ok": True}], "pendientes": [], "incumplen": []},
            piloto=piloto,
            recorte={"alcance": "subconjunto", "limite_eventos": 20},
            codigos={"contrato": 0, "piloto": 0, "recorte": 3},
            normas_esperadas=44,
        )
        for eje in ("cobertura", "source_id", "fichero_linea", "planificador"):
            self.assertEqual(ejes[eje]["estado"], "fallo", eje)


class QFast19MultiNormPilotFlowTests(unittest.TestCase):
    """Flujo completo multi-norma en fixture: cobertura, idempotencia, determinismo y T3 simulado."""

    def test_piloto_multi_norma_cierra_con_idempotencia_y_cero_t3_reales(self) -> None:
        with tempfile.TemporaryDirectory(prefix="qfast19-int-") as tmp:
            root = _make_multi_norm_repo(Path(tmp))
            seeds, problems = inv.manifest_seeds(root)
            self.assertEqual(problems, [])
            self.assertEqual(len(seeds), 3)

            first = inv.run_pipeline(
                root, seeds, scripts_dir=root / "scripts", corpus_seeds=True
            )
            self.assertEqual(first["estado"], "completo")
            self.assertEqual(first["alcance"], "corpus")
            self.assertEqual(first["resumen"]["normas"], 3)
            self.assertEqual(first["resumen"]["sin_atribucion"], 0)
            self.assertEqual(first["resumen"]["evidencia"]["prosa"], 0)

            second = inv.run_pipeline(
                root, first["eventos"], scripts_dir=root / "scripts"
            )
            self.assertEqual(second["resumen"]["huella"], first["resumen"]["huella"])
            self.assertEqual(len(second["eventos"]), len(first["eventos"]))

            rows = inv.inventory_rows(first["eventos"])
            planner = inv.planner_tasks(rows)
            t3 = inv.t3_tasks(planner)
            self.assertEqual(len(rows), 3)
            self.assertEqual(len(planner), 3)
            self.assertEqual(len(t3), 3)
            self.assertTrue(all(item["estado"] == "no_enviada" for item in t3))


if __name__ == "__main__":
    unittest.main()
