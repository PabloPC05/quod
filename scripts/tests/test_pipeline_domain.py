"""Tests de `scripts/pipeline_domain.py` (dominio puro de la cola de tickets).

Fase Q1 de la migración a `quod-pipeline`: son los 37 tests de dominio que vivían en
`test_run_wave2_queue.py` (36) y `test_wave2c_scheduler.py` (1), enumerados por id en
`tests/LEDGER.json` de `quod-pipeline`, reescritos **sin montar `Wave2Queue`** ni el *scheduler*,
más uno nuevo de `P6` (saneado del typecheck para el Oracle). Mantienen el nombre de clase y de
método de su origen para que el libro mayor siga trazable.

Este módulo no importa `run_wave2_queue`, `wave2c_scheduler` ni `test_run_wave2_queue`: el repo
de cada test lo escribe `backlog_fixtures.py` en un directorio temporal.
"""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import orchestrate_wave2  # noqa: E402
import pipeline_domain as pd  # noqa: E402
from backlog_fixtures import (  # noqa: E402
    CCAA,
    CODER_SENTINEL,
    build_repo,
    fragment_payload,
    state_fragment_payload,
    state_ticket_payload,
    ticket_payload,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
REAL_REPORT_SCHEMA = REPO_ROOT / "docs" / "ticket_reports" / "schema.json"


def cross_report(
    ticket: dict,
    *,
    ok: bool = True,
    coder_assertions: list[str] | None = None,
    oracle_assertions: list[str] | None = None,
    typecheck: str = "ok",
    typecheck_tail: list[str] | None = None,
    contract_problems: list[str] | None = None,
    boundaries: dict | None = None,
    problems: list[str] | None = None,
) -> dict:
    """Informe del cruce con la forma que imprime `cross_check_wave2.py --json`."""

    def rows(own_file: str, assertions: list[str]) -> dict:
        failed = len(assertions)
        return {
            "ocaml": {
                "passed": 71 - failed,
                "failed": failed,
                "total": 71,
                "ratio": "100 %" if not failed else "95 %",
                "status": "ok" if not failed else "fail",
                "failed_assertions": [
                    {"location": f"{own_file}:{100 + index}.3", "message": message}
                    for index, message in enumerate(assertions)
                ],
            }
        }

    return {
        "ticket": ticket["id"],
        "module": ticket["module_name"],
        "files": {
            "oracle": rows(ticket["oracle_test_file"], oracle_assertions or []),
            "coder": rows(ticket["test_file"], coder_assertions or []),
        },
        "typecheck": {"status": typecheck, "tail": typecheck_tail or []},
        "contract_problems": contract_problems or [],
        "boundaries": boundaries or {"problems": [], "per_role": {"coder": [], "oracle": []}},
        "problems": problems or [],
        "oracle_file": ticket["oracle_test_file"],
        "coder_file": ticket["test_file"],
        "worktree": {"created": True, "removed": True},
        "ok": ok,
    }


def closure_report(ticket_id: str, role: str, module: str, **overrides: object) -> dict:
    """Cierre JSON de un rol que cumple `docs/ticket_reports/schema.json`."""
    report: dict = {
        "ticket_id": ticket_id,
        "role": role,
        "module": module,
        "thresholds_verified": ["$0", "$12,450.00"],
        "edge_classes_verified": ["negative_money", "zero_divisor"],
        "decisions": [],
        "open_doubts": [],
        "checks_run": [{"command": "clerk test", "status": "ok", "duration_seconds": 1.0}],
    }
    report.update(overrides)
    return report


class DomainTestCase(unittest.TestCase):
    """Repo temporal con fragmentos sintéticos del Planner; ni cola, ni runner, ni `git`."""

    def setUp(self) -> None:
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root, ignore_errors=True)

    def repo(self, fragments: dict[str, dict], **kwargs) -> None:
        build_repo(self.root, fragments, **kwargs)

    def discovery(self) -> pd.Discovery:
        return pd.discover(self.root)

    def ticket_of(self, ticket_id: str) -> pd.Ticket:
        return pd.discover(self.root).tickets[ticket_id]

    def single_ticket_repo(self, module: str = "Galicia_scale", **kwargs) -> None:
        ticket = ticket_payload("W2-GA-01", module, **kwargs)
        self.repo({CCAA: fragment_payload(CCAA, [ticket])})

    def two_ccaa_repo(self) -> None:
        """Dos comunidades, una por máquina: la base del reparto con `--ccaa`/`--exclude-ccaa`."""
        self.repo(
            {
                "galicia": fragment_payload(
                    "galicia", [ticket_payload("W2-GA-01", "Galicia_scale", ccaa="galicia")]
                ),
                "cantabria": fragment_payload(
                    "cantabria", [ticket_payload("W2-CB-01", "Cantabria_scale", ccaa="cantabria")]
                ),
            }
        )

    def blocking(self, discovery: pd.Discovery, ticket_id: str) -> list[str]:
        """Lo que bloquea el ticket con lo integrado como único trabajo hecho."""
        return pd.blocking_dependencies(
            discovery, discovery.tickets[ticket_id], set(discovery.integrated)
        )


# --------------------------------------------------------------------------------------------
# Descubrimiento de todas las oleadas (de `test_run_wave2_queue.py::OleadasEstatalesTest`)
# --------------------------------------------------------------------------------------------


class OleadasEstatalesTest(DomainTestCase):
    """El descubrimiento lee también las oleadas 4/5/6: su nombre es el `identifier`, no la `ccaa`."""

    def state_repo(self, identifier: str = "sociedades", tickets: list[dict] | None = None) -> None:
        tickets = tickets or [
            state_ticket_payload("W4-IS-01", "Lis_value_corrections", identifier),
            state_ticket_payload(
                "W4-IS-07",
                "Lis_taxable_base",
                identifier,
                depends_on=["W4-IS-01"],
            ),
        ]
        self.repo(
            {identifier: state_fragment_payload(identifier, tickets)},
            fragment_dir="docs/wave4_backlog",
        )

    def test_descubre_los_tickets_de_una_oleada_estatal(self) -> None:
        self.state_repo()
        discovery = pd.discover(self.root)
        self.assertEqual(sorted(discovery.tickets), ["W4-IS-01", "W4-IS-07"])
        ticket = discovery.tickets["W4-IS-01"]
        self.assertEqual(ticket.ccaa, "sociedades")
        self.assertEqual(ticket.target_file, "src/lis/2026/lis_value_corrections.catala_en.md")
        self.assertIn("sociedades", discovery.ccaa_order())
        self.assertEqual(pd.discover(self.root).not_frozen, {})

    def test_el_dag_del_fragmento_estatal_se_respeta(self) -> None:
        self.state_repo()
        discovery = pd.discover(self.root)
        self.assertEqual(self.blocking(discovery, "W4-IS-01"), [])
        self.assertEqual(self.blocking(discovery, "W4-IS-07"), ["W4-IS-01"])
        order = [ticket.id for ticket in pd.resolve_order(discovery)]
        self.assertEqual(order, ["W4-IS-01", "W4-IS-07"])

    def test_convive_con_los_fragmentos_de_la_oleada_2(self) -> None:
        self.repo({CCAA: fragment_payload(CCAA, [ticket_payload("W2-GA-01", "Galicia_scale")])})
        (self.root / "docs" / "wave5_backlog").mkdir(parents=True, exist_ok=True)
        ticket = state_ticket_payload("W5-ISD-01", "Isd_transfer", "isd_donaciones", area="isd", wave="5")
        (self.root / "docs" / "wave5_backlog" / "isd_donaciones.json").write_text(
            json.dumps(state_fragment_payload("isd_donaciones", [ticket], wave="5"), ensure_ascii=False),
            encoding="utf-8",
        )
        discovery = pd.discover(self.root)
        self.assertEqual(sorted(discovery.tickets), ["W2-GA-01", "W5-ISD-01"])
        self.assertEqual(discovery.tickets["W5-ISD-01"].ccaa, "isd_donaciones")
        self.assertEqual(discovery.tickets["W2-GA-01"].ccaa, CCAA)

    def test_un_ticket_integrado_de_la_fusion_de_su_oleada_no_vuelve_a_la_cola(self) -> None:
        self.state_repo()
        # La fusión de la Oleada 4 es la que mantiene el Integrador para esa oleada.
        aggregated = {
            "wave": 4,
            "tickets": [state_ticket_payload("W4-IS-01", "Lis_value_corrections", "sociedades")],
        }
        (self.root / "docs" / "WAVE4_BACKLOG.json").write_text(
            json.dumps(aggregated, ensure_ascii=False), encoding="utf-8"
        )
        implemented = self.root / "src/lis/2026/lis_value_corrections.catala_en.md"
        implemented.write_text(
            "# Lis_value_corrections\n\n```catala\ndeclaration scope Item:\n  output x content money\n```\n",
            encoding="utf-8",
        )
        self.assertIn("W4-IS-01", pd.aggregated_ticket_ids(self.root))
        discovery = pd.discover(self.root)
        self.assertEqual(discovery.integrated, {"W4-IS-01"})
        # Lo integrado cuenta como hecho: su dependiente queda libre para lanzarse.
        self.assertEqual(self.blocking(discovery, "W4-IS-07"), [])
        self.assertNotIn("W4-IS-07", discovery.integrated)

    def test_las_fragmentos_de_todas_las_oleadas_salen_del_helper(self) -> None:
        self.state_repo()
        paths = [path.relative_to(self.root).as_posix() for path in pd.fragment_paths(self.root)]
        self.assertEqual(paths, ["docs/wave4_backlog/sociedades.json"])
        self.assertEqual(pd.backlog_slug({"identifier": "isd_donaciones"}), "isd_donaciones")
        self.assertEqual(pd.backlog_slug({"path": "docs/wave6_backlog/iva.json"}), "iva")


# --------------------------------------------------------------------------------------------
# DAG (de `test_run_wave2_queue.py::DagTest`)
# --------------------------------------------------------------------------------------------


class DagTest(DomainTestCase):
    """DAG de `depends_on` y cierre al final de cada comunidad."""

    def test_dependencias_antes_del_cierre(self) -> None:
        tickets = [
            ticket_payload("W2-GA-01", "Galicia_scale"),
            ticket_payload("W2-GA-02", "Galicia_minimum"),
            ticket_payload(
                "W2-GA-03", "Galicia_tax_liability", depends_on=["W2-GA-01", "W2-GA-02"]
            ),
        ]
        self.repo({CCAA: fragment_payload(CCAA, tickets, closing="W2-GA-03")})
        discovery = pd.discover(self.root)
        order = [ticket.id for ticket in pd.resolve_order(discovery)]
        self.assertEqual(order[-1], "W2-GA-03")
        self.assertEqual(set(order[:2]), {"W2-GA-01", "W2-GA-02"})

        self.assertTrue(discovery.tickets["W2-GA-03"].is_closing)
        self.assertEqual(self.blocking(discovery, "W2-GA-01"), [])
        self.assertEqual(self.blocking(discovery, "W2-GA-03"), ["W2-GA-01", "W2-GA-02"])
        # Con una dependencia cerrada, solo bloquea la otra.
        self.assertEqual(
            pd.blocking_dependencies(discovery, discovery.tickets["W2-GA-03"], {"W2-GA-01"}),
            ["W2-GA-02"],
        )

    def test_el_cierre_espera_a_toda_su_comunidad_aunque_no_declare_depends_on(self) -> None:
        """Extremadura y Baleares dejan el `depends_on` del cierre vacío: manda el cierre."""
        tickets = [
            ticket_payload("W2-EX-01", "Extremadura_scale", ccaa="extremadura"),
            ticket_payload("W2-EX-02", "ExtremaduraMinimum", ccaa="extremadura"),
        ]
        self.repo(
            {"extremadura": fragment_payload("extremadura", tickets, closing="W2-EX-02")}
        )
        discovery = pd.discover(self.root)
        closing = discovery.tickets["W2-EX-02"]
        self.assertEqual(closing.depends_on, ())
        self.assertEqual(pd.ccaa_peers(discovery, closing), ["W2-EX-01"])
        self.assertEqual(self.blocking(discovery, "W2-EX-01"), [])
        self.assertEqual(self.blocking(discovery, "W2-EX-02"), ["W2-EX-01"])
        self.assertEqual(
            [ticket.id for ticket in pd.resolve_order(discovery)], ["W2-EX-01", "W2-EX-02"]
        )

    def test_ciclo_en_depends_on_es_un_error_del_planner(self) -> None:
        tickets = [
            ticket_payload("W2-GA-01", "Galicia_scale", depends_on=["W2-GA-02"]),
            ticket_payload("W2-GA-02", "Galicia_minimum", depends_on=["W2-GA-01"]),
        ]
        self.repo({CCAA: fragment_payload(CCAA, tickets)})
        with self.assertRaises(ValueError) as raised:
            pd.resolve_order(pd.discover(self.root))
        self.assertIn("ciclo", str(raised.exception))
        self.assertIn("W2-GA-01", str(raised.exception))
        self.assertIn("W2-GA-02", str(raised.exception))

    def test_esqueleto_no_es_entrega_y_el_integrado_no_vuelve_a_la_cola(self) -> None:
        tickets = [
            ticket_payload("W2-GA-01", "Galicia_scale"),
            ticket_payload("W2-GA-02", "Galicia_minimum"),
        ]
        self.repo(
            {CCAA: fragment_payload(CCAA, tickets)},
            integrated={"W2-GA-01"},
            skeletons={"W2-GA-02"},
        )
        discovery = pd.discover(self.root)
        # Los dos tienen fichero, pero solo el integrado con código efectivo cuenta como hecho.
        self.assertEqual(discovery.integrated, {"W2-GA-01"})
        self.assertEqual(self.blocking(discovery, "W2-GA-02"), [])
        self.assertEqual(discovery.not_frozen, {})


# --------------------------------------------------------------------------------------------
# Aislamiento Coder/Oracle (de `test_run_wave2_queue.py::IsolationTest`)
# --------------------------------------------------------------------------------------------


class IsolationTest(DomainTestCase):
    """El Oracle no ve nunca el código, la rama ni las aserciones del Coder."""

    def test_los_prompts_del_planner_separan_a_los_dos_roles(self) -> None:
        self.repo(
            {CCAA: fragment_payload(CCAA, [ticket_payload("W2-GA-01", "Galicia_scale")])}
        )
        ticket = self.ticket_of("W2-GA-01")
        # Los mismos constructores que usa la cola para lanzar a cada rol.
        coder_prompt = orchestrate_wave2.build_coder_prompt(self.root, ticket.raw, ticket.backlog)
        oracle_prompt = orchestrate_wave2.build_oracle_prompt(self.root, ticket.raw, ticket.backlog)
        self.assertIn("Galicia_scale", coder_prompt)
        self.assertIn("Galicia_scale", oracle_prompt)
        self.assertIn(ticket.target_file, coder_prompt)
        # El código del Coder vive en su módulo y en su worktree, no en el prompt del Oracle.
        self.assertNotIn(CODER_SENTINEL, oracle_prompt)
        self.assertNotIn("src/ccaa/2026/galicia/galicia_scale.catala_en.md", oracle_prompt)
        self.assertIn(ticket.oracle_test_file, oracle_prompt)

    def test_el_feedback_al_oracle_no_lleva_nada_del_coder(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        coder_failure = f"{ticket.test_file}:1041.3-1041.58: this assertion doesn't hold"
        oracle_failure = f"{ticket.oracle_test_file}:200.3-200.30: this assertion doesn't hold"

        verdict = pd.judge(
            ticket,
            cross_report(
                ticket.raw,
                ok=False,
                coder_assertions=["this assertion doesn't hold"],
                oracle_assertions=["this assertion doesn't hold"],
            ),
        )
        self.assertFalse(verdict.ok)
        coder_message = pd.coder_feedback(ticket, verdict)
        oracle_message = pd.oracle_feedback(ticket, verdict)
        pd.assert_oracle_isolation(oracle_message, ticket)

        self.assertIn(ticket.test_file, coder_message)
        self.assertNotIn(ticket.oracle_test_file, coder_message)
        self.assertIn(ticket.oracle_test_file, oracle_message)
        self.assertNotIn(ticket.target_file, oracle_message)
        self.assertNotIn(ticket.test_file, oracle_message)
        self.assertNotIn(CODER_SENTINEL, oracle_message)
        self.assertNotIn("galicia_scale.catala_en.md", oracle_message)
        self.assertNotIn("wave2/W2-GA-01/coder", oracle_message)
        self.assertIn("BOE", oracle_message)
        self.assertIn("needs_adr", oracle_message)
        self.assertEqual(pd.oracle_isolation_problems(oracle_message, ticket), [])
        self.assertIn(coder_failure.split(":")[0], coder_message)
        self.assertIn(oracle_failure.split(":")[0], oracle_message)

    def test_el_reintento_del_coder_prohibe_debilitar_la_puerta(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        message = pd.coder_feedback(ticket, pd.Verdict(coder=["backend ocaml: 1 fallidos de 9"]))
        self.assertIn("primer error de cada módulo", message)
        self.assertIn("nunca la puerta", message)
        self.assertIn("open_doubts", message)

    def test_un_mensaje_del_coder_al_oracle_se_aborta(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        dirty = f"mira {ticket.target_file} y aplica lo mismo\n{ticket.test_file}:1: ok\n"
        with self.assertRaises(pd.IsolationError):
            pd.assert_oracle_isolation(dirty, ticket)
        self.assertTrue(pd.oracle_isolation_problems(dirty, ticket))

    def test_el_feedback_del_oracle_se_sanea_si_nombra_ficheros_ajenos(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        verdict = pd.Verdict(
            oracle=[f"`verify-scope --role oracle`: tocó {ticket.target_file} y {ticket.test_file}"]
        )
        message = pd.oracle_feedback(ticket, verdict)
        self.assertNotIn(ticket.target_file, message)
        self.assertNotIn(ticket.test_file, message)
        self.assertIn("<fichero que no es el tuyo>", message)
        self.assertEqual(pd.oracle_isolation_problems(message, ticket), [])

    def test_el_typecheck_global_solo_acusa_al_rol_que_aparece(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        verdict = pd.judge(
            ticket,
            cross_report(
                ticket.raw,
                ok=False,
                typecheck="fail",
                typecheck_tail=[f"{ticket.test_file}:12.1-12.4: unknown scope"],
            ),
        )
        self.assertTrue(any("typecheck" in reason for reason in verdict.coder))
        self.assertFalse(any("typecheck" in reason for reason in verdict.oracle))

    def test_el_typecheck_cita_el_mensaje_y_no_los_bordes_de_la_caja(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        report = cross_report(
            ticket.raw,
            ok=False,
            typecheck="fail",
            typecheck_tail=["│    │            ‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾", "└─ Metadatos congelados"],
        )
        report["typecheck"]["errors"] = [f"- {ticket.test_file}:12.1-12.4: Unknown scope Foo"]
        verdict = pd.judge(ticket, report)
        detail = " ".join(verdict.coder)
        self.assertIn("Unknown scope Foo", detail)
        self.assertNotIn("‾‾‾", detail)
        self.assertEqual(verdict.oracle, [])

    def test_cruce_sin_informe_se_marca_como_infraestructura(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        verdict = pd.judge(ticket, None)
        self.assertFalse(verdict.ok)
        self.assertTrue(verdict.infra)
        self.assertEqual(verdict.coder, [])
        self.assertEqual(verdict.oracle, [])

    def test_un_fallo_de_verify_scope_del_coder_no_llega_al_oracle(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        scope = "`verify-scope --role coder`: el agente tocó archivos fuera de su contrato"
        verdict = pd.judge(ticket, cross_report(ticket.raw, ok=True), coder_scope=scope)

        self.assertFalse(verdict.ok)
        self.assertEqual(verdict.coder, [scope])
        # Sin nada propio, el Oracle no recibe mensaje y el compartido está vacío.
        self.assertEqual(verdict.oracle, [])
        self.assertEqual(verdict.shared, [])
        message = pd.coder_feedback(ticket, verdict)
        self.assertIn("verify-scope", message)
        self.assertNotIn(ticket.oracle_test_file, message)

    def test_el_typecheck_del_oracle_sanea_errors_y_tail_y_nunca_recibe_shared(self) -> None:
        """`P6`: `errors` vacío, `tail` ajeno y `shared` con centinela no llegan al Oracle."""
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        shared_sentinel = "CENTINELA_COMPARTIDO_QUE_EL_ORACLE_NO_PUEDE_VER"
        own_line = f"{ticket.oracle_test_file}:7.1-7.9: Unknown scope Galicia_scale_typo"
        report = cross_report(
            ticket.raw,
            ok=False,
            typecheck="fail",
            typecheck_tail=[
                f"{ticket.target_file}:41.3-41.20: Unknown identifier tramo_b",
                f"│ 41 │ {CODER_SENTINEL} tramo_b",
                own_line,
                f"│ 42 │ {ticket.test_file} {CODER_SENTINEL}",
            ],
            problems=[shared_sentinel],
        )
        report["typecheck"]["errors"] = []

        verdict = pd.judge(ticket, report)
        self.assertEqual(verdict.shared, [shared_sentinel])
        oracle_text = " ".join(verdict.oracle)
        self.assertIn(own_line, oracle_text)
        self.assertNotIn(CODER_SENTINEL, oracle_text)
        self.assertNotIn("tramo_b", oracle_text)
        self.assertNotIn(ticket.target_file, oracle_text)
        # El Coder sigue recibiendo el error de su módulo y el canal compartido.
        self.assertIn("tramo_b", pd.coder_feedback(ticket, verdict))
        self.assertIn(shared_sentinel, pd.coder_feedback(ticket, verdict))

        message = pd.oracle_feedback(ticket, verdict)
        pd.assert_oracle_isolation(message, ticket)
        self.assertNotIn(shared_sentinel, message)
        self.assertNotIn(CODER_SENTINEL, message)
        self.assertNotIn("tramo_b", message)

        # Si la única línea con el fichero del Oracle es ajena (un diff), el detalle es neutro.
        diff_only = cross_report(
            ticket.raw,
            ok=False,
            typecheck="fail",
            typecheck_tail=[
                f"diff --git a/{ticket.oracle_test_file} b/{ticket.target_file}",
                f"│ 42 │ {CODER_SENTINEL}",
            ],
            problems=[shared_sentinel],
        )
        diff_only["typecheck"]["errors"] = []
        neutral = pd.judge(ticket, diff_only)
        self.assertEqual(
            neutral.oracle,
            [
                "el `clerk typecheck` global falla en tu fichero "
                f"({pd.ORACLE_NEUTRAL_TYPECHECK_DETAIL})"
            ],
        )
        neutral_message = pd.oracle_feedback(ticket, neutral)
        self.assertEqual(pd.oracle_isolation_problems(neutral_message, ticket), [])
        self.assertNotIn(CODER_SENTINEL, neutral_message)
        self.assertNotIn(shared_sentinel, neutral_message)


# --------------------------------------------------------------------------------------------
# Fronteras del cruce (de `test_run_wave2_queue.py::FronterasDelCruceTest`)
# --------------------------------------------------------------------------------------------


class FronterasDelCruceTest(DomainTestCase):
    """Los huecos de fronteras y clases de borde vuelven al rol dueño del fichero, no a Opus."""

    def informe_con_hueco(self, ticket, *, coder: str = "", oracle: str = "", conjunto: str = "") -> dict:
        """Informe del cruce en rojo por un hueco de fronteras, con su reparto por rol."""
        problemas = [texto for texto in (conjunto, coder, oracle) if texto]
        return cross_report(
            ticket.raw,
            ok=False,
            boundaries={
                "problems": problemas,
                "per_role": {
                    "coder": [coder] if coder else [],
                    "oracle": [oracle] if oracle else [],
                },
            },
        )

    def test_un_hueco_del_oracle_llega_al_oracle_y_no_al_coder(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        hueco = f"{ticket.oracle_test_file}: fronteras incompletas: falta $12,450.01"
        verdict = pd.judge(ticket, self.informe_con_hueco(ticket, oracle=hueco))

        self.assertFalse(verdict.ok)
        self.assertEqual(verdict.oracle, [hueco])
        self.assertEqual(verdict.coder, [])
        self.assertEqual(verdict.shared, [])
        message = pd.oracle_feedback(ticket, verdict)
        self.assertIn("$12,450.01", message)
        self.assertIn("verificación ciega", message)
        self.assertNotIn(ticket.test_file, message)

    def test_un_hueco_del_coder_no_llega_al_oracle(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        hueco = f"{ticket.test_file}: sin evidencia de las clases de entrada negative_money"
        verdict = pd.judge(ticket, self.informe_con_hueco(ticket, coder=hueco))

        self.assertFalse(verdict.ok)
        self.assertEqual(verdict.coder, [hueco])
        self.assertEqual(verdict.oracle, [])
        self.assertEqual(verdict.shared, [])
        message = pd.coder_feedback(ticket, verdict)
        self.assertIn("negative_money", message)
        self.assertNotIn("verificación ciega", message)

    def test_un_hueco_sin_fichero_va_al_canal_compartido(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        hueco = "W2-GA-01: declara umbrales en dinero y no declara 'test_file' ni 'test_files'"
        verdict = pd.judge(ticket, self.informe_con_hueco(ticket, conjunto=hueco))

        self.assertFalse(verdict.ok)
        self.assertEqual(verdict.shared, [hueco])
        self.assertEqual(verdict.coder, [])
        self.assertEqual(verdict.oracle, [])
        self.assertIn("no declara 'test_file' ni 'test_files'", pd.coder_feedback(ticket, verdict))
        self.assertNotIn("no declara 'test_file'", pd.oracle_feedback(ticket, verdict))

    def test_sin_huecos_de_fronteras_el_cruce_en_verde_no_gasta_reintento(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        verdict = pd.judge(ticket, cross_report(ticket.raw, ok=True))
        self.assertTrue(verdict.ok)
        self.assertFalse(verdict.infra)
        self.assertEqual((verdict.coder, verdict.oracle, verdict.shared), ([], [], []))


# --------------------------------------------------------------------------------------------
# Escalado por cierre (de `test_run_wave2_queue.py::EscalationTest`)
# --------------------------------------------------------------------------------------------


class EscalationTest(DomainTestCase):
    """Escalado a Opus: `needs_adr` del Planner o de un cierre, y cierre verde sin motivos."""

    def write_reports(self, reports: dict[str, dict]) -> None:
        directory = self.root / "docs" / "ticket_reports"
        directory.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REAL_REPORT_SCHEMA, directory / "schema.json")
        for name, payload in reports.items():
            (directory / name).write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")

    def test_escala_cuando_el_cierre_pide_adr(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        doubt = {
            "article": "4",
            "summary": "el artículo admite dos lecturas",
            "severity": "media",
            "needs_adr": True,
        }
        self.write_reports(
            {
                "W2-GA-01__coder.json": closure_report("W2-GA-01", "coder", "Galicia_scale"),
                "W2-GA-01__oracle.json": closure_report(
                    "W2-GA-01", "oracle", "Galicia_scale", open_doubts=[doubt]
                ),
            }
        )
        reasons = pd.escalation_reasons(self.root, ticket)
        self.assertEqual(
            reasons, ["duda con `needs_adr` (oracle): el artículo admite dos lecturas"]
        )

    def test_un_ticket_con_needs_adr_no_consume_cuota(self) -> None:
        self.repo(
            {
                CCAA: fragment_payload(
                    CCAA, [ticket_payload("W2-GA-01", "Galicia_scale", needs_adr=True)]
                )
            }
        )
        ticket = self.ticket_of("W2-GA-01")
        # El Planner lo marcó antes de implementarlo: no se lanza a nadie, se escala.
        self.assertTrue(ticket.needs_adr)
        self.assertTrue(pd.ticket_needs_adr({"open_doubts": [{"needs_adr": True}]}))
        self.assertFalse(pd.ticket_needs_adr({"open_doubts": [{"needs_adr": False}]}))

    def test_el_cierre_verde_sin_adr_pasa_a_ready_to_merge(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        self.write_reports(
            {
                "W2-GA-01__coder.json": closure_report("W2-GA-01", "coder", "Galicia_scale"),
                "W2-GA-01__oracle.json": closure_report("W2-GA-01", "oracle", "Galicia_scale"),
            }
        )
        self.assertEqual(pd.escalation_reasons(self.root, ticket), [])
        self.assertFalse(ticket.needs_adr)


# --------------------------------------------------------------------------------------------
# Política de `thinking` (de `ThinkingTest` y `RunnerTest` de `test_run_wave2_queue.py`)
# --------------------------------------------------------------------------------------------


def ticket_only(ticket_id: str = "W2-GA-01", module: str = "Galicia_scale",
                closing: bool = False) -> pd.Ticket:
    """Ticket suelto para probar piezas que no necesitan el repo."""
    return pd.Ticket(
        id=ticket_id,
        ccaa=CCAA,
        batch="W2-A",
        module_name=module,
        target_file=f"src/ccaa/2026/galicia/{module.lower()}.catala_en.md",
        test_file=f"src/ccaa/tests/test_{module.lower()}.catala_en.md",
        oracle_test_file=f"src/ccaa/tests/test_{module.lower()}_oracle.catala_en.md",
        depends_on=(),
        articles=(),
        needs_adr=False,
        is_closing=closing,
        fragment="docs/wave2_backlog/galicia.json",
    )


class ThinkingTest(DomainTestCase):
    """Política de `thinking` adaptativa: low en deducción, high en cálculo fino y en reintentos."""

    def test_la_deduccion_estandar_arranca_en_low(self) -> None:
        self.repo(
            {
                CCAA: fragment_payload(
                    CCAA, [ticket_payload("W2-GA-03", "Galicia_birth_deduction")]
                )
            }
        )
        ticket = self.ticket_of("W2-GA-03")
        self.assertFalse(pd.requires_careful_thinking(ticket))
        self.assertEqual(pd.thinking_for(ticket, 1), "low")
        self.assertEqual(pd.thinking_for(ticket, 1, pd.DEFAULT_THINKING_POLICY), pd.THINKING_FAST)

    def test_escala_minimo_y_cierre_arrancan_en_high(self) -> None:
        self.repo(
            {
                CCAA: fragment_payload(
                    CCAA,
                    [
                        ticket_payload("W2-GA-01", "Galicia_scale"),
                        ticket_payload("W2-GA-02", "Galicia_minimum"),
                        ticket_payload(
                            "W2-GA-15",
                            "Galicia_tax_liability",
                            depends_on=["W2-GA-01", "W2-GA-02"],
                        ),
                    ],
                    closing="W2-GA-15",
                )
            }
        )
        discovery = pd.discover(self.root)
        self.assertEqual(len(discovery.tickets), 3)
        for ticket_id in ("W2-GA-01", "W2-GA-02", "W2-GA-15"):
            ticket = discovery.tickets[ticket_id]
            self.assertTrue(pd.requires_careful_thinking(ticket), ticket_id)
            self.assertEqual(pd.thinking_for(ticket, 1), "high", ticket_id)

    def test_politica_desconocida(self) -> None:
        self.single_ticket_repo()
        ticket = self.ticket_of("W2-GA-01")
        with self.assertRaises(ValueError) as raised:
            pd.thinking_for(ticket, 1, "medium")
        self.assertIn("medium", str(raised.exception))
        self.assertNotIn("medium", pd.THINKING_POLICIES)


class RunnerTest(unittest.TestCase):
    """La política de `thinking` de cada ticket (la parte de dominio de `RunnerTest`)."""

    def test_politica_de_thinking_del_ticket(self) -> None:
        ticket = ticket_only(module="Andalucia_housing_deductions")
        escama = ticket_only(ticket_id="W2-GA-01", module="Galicia_scale")
        minimo = ticket_only(ticket_id="W2-GA-02", module="Galicia_minimum")
        cierre = ticket_only(
            ticket_id="W2-GA-15", module="Galicia_tax_liability", closing=True
        )
        for fino in (escama, minimo, cierre):
            self.assertTrue(pd.requires_careful_thinking(fino))
            self.assertEqual(pd.thinking_for(fino, 1), "high")
        self.assertFalse(pd.requires_careful_thinking(ticket))
        self.assertEqual(pd.thinking_for(ticket, 1), "low")
        self.assertEqual(pd.thinking_for(ticket, 2), "high")  # cualquier reintento sube
        self.assertEqual(pd.thinking_for(ticket, 1, "low"), "low")
        self.assertEqual(pd.thinking_for(ticket, 3, "low"), "low")
        self.assertEqual(pd.thinking_for(escama, 1, "high"), "high")


# --------------------------------------------------------------------------------------------
# Reparto por comunidad (de `test_run_wave2_queue.py::RepartoTest`)
# --------------------------------------------------------------------------------------------


class RepartoTest(DomainTestCase):
    """Reparto del backlog entre dos máquinas con `--ccaa` y `--exclude-ccaa`."""

    def test_ccaa_deja_en_la_cola_solo_su_mitad(self) -> None:
        self.two_ccaa_repo()
        discovery = pd.discover(self.root)
        self.assertEqual(pd.ccaa_selection_problems(discovery, ["galicia"]), [])
        filtered = pd.filter_discovery(discovery, ["galicia"])

        self.assertEqual(sorted(filtered.tickets), ["W2-GA-01"])
        self.assertEqual(filtered.ccaa_order(), ["galicia"])
        self.assertEqual(self.blocking(filtered, "W2-GA-01"), [])

    def test_exclude_ccaa_deja_la_otra_mitad(self) -> None:
        self.two_ccaa_repo()
        discovery = pd.discover(self.root)
        self.assertEqual(pd.ccaa_selection_problems(discovery, (), ["cantabria"]), [])
        filtered = pd.filter_discovery(discovery, exclude=["cantabria"])

        self.assertIn("W2-GA-01", filtered.tickets)
        self.assertNotIn("W2-CB-01", filtered.tickets)

    def test_un_slug_desconocido_es_un_error_de_argumentos(self) -> None:
        self.two_ccaa_repo()
        problems = pd.ccaa_selection_problems(pd.discover(self.root), ["galicia", "cantabira"])

        self.assertEqual(len(problems), 1)
        self.assertIn("cantabira", problems[0])
        self.assertIn("Disponibles:", problems[0])

    def test_el_solape_entre_ccaa_y_exclude_es_un_error(self) -> None:
        self.two_ccaa_repo()
        problems = pd.ccaa_selection_problems(
            pd.discover(self.root), ["galicia", "cantabria"], ["cantabria"]
        )

        self.assertEqual(len(problems), 1)
        self.assertIn("se solapan en: cantabria", problems[0])


# --------------------------------------------------------------------------------------------
# Puerta de lanzamiento (de `test_run_wave2_queue.py::PuertaDeLanzamientoTest`)
# --------------------------------------------------------------------------------------------


class PuertaDeLanzamientoTest(DomainTestCase):
    """`launch: false` y contrato bloqueado son problemas de lanzamiento del ticket (ADR 038 §17.10)."""

    def gated_repo(self, **overrides) -> None:
        ticket = ticket_payload("W2-GA-01", "Galicia_scale")
        ticket.update(overrides)
        self.repo({CCAA: fragment_payload(CCAA, [ticket])})

    def test_launch_false_no_entra_en_la_cola_lista(self) -> None:
        self.gated_repo(launch=False, launch_gate="No se lanza hasta la revisión personal")
        problems = " ".join(self.ticket_of("W2-GA-01").launch_problems)
        self.assertIn("'launch' es false", problems)
        self.assertIn("revisión personal", problems)

    def test_contrato_bloqueado_no_entra_en_la_cola_lista(self) -> None:
        self.gated_repo(
            contract_state="bloqueado",
            scope_states=[{"scope": "Galicia_scale", "state": "bloqueado", "blocked_by": ["D-1"]}],
        )
        reasons = " ".join(self.ticket_of("W2-GA-01").launch_problems)
        self.assertIn("'contract_state' es 'bloqueado'", reasons)
        self.assertIn("Galicia_scale", reasons)

    def test_el_ticket_lanzable_sigue_listo(self) -> None:
        self.gated_repo()
        discovery = pd.discover(self.root)
        ticket = discovery.tickets["W2-GA-01"]
        self.assertEqual(ticket.launch_problems, [])
        self.assertNotIn("W2-GA-01", discovery.not_frozen)
        self.assertFalse(ticket.needs_adr)
        self.assertEqual(self.blocking(discovery, "W2-GA-01"), [])


# --------------------------------------------------------------------------------------------
# Hallazgos del Blind Auditor (de `test_wave2c_scheduler.py::AuditFixLoopTest`)
# --------------------------------------------------------------------------------------------


class AuditFixLoopTest(DomainTestCase):
    """Rechazo corregible del auditor frente a lo que pide ADR (§5.7)."""

    def test_audit_findings_separa_adr_de_corregibles(self) -> None:
        report = self.root / "docs" / "ticket_reports" / "W2-NA-01__auditor.json"
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(json.dumps({"open_doubts": [
            {"article": "1", "severity": "alta", "needs_adr": False, "summary": "texto incompleto"},
            {"article": "2", "severity": "media", "needs_adr": True, "summary": "lectura dudosa"},
            {"article": "3", "severity": "baja", "needs_adr": False, "summary": "estilo"},
        ], "checks_run": [{"command": "clerk test", "status": "fail"}]}), encoding="utf-8")
        adr, fixable = pd.audit_findings(self.root, "W2-NA-01")
        self.assertEqual(len(adr), 1)
        self.assertEqual(len(fixable), 2)
        self.assertIn("texto incompleto", fixable[0])
        self.assertTrue(pd.AUDIT_FIX_HEADER.rstrip().endswith("Hallazgos:"))


if __name__ == "__main__":
    unittest.main()
