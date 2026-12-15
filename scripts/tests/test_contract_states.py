"""Tests de los estados de contrato y del registro de dudas de `check_repo.py`.

La regla que se prueba (ADR 038 §16): un ticket puede separar su núcleo determinista de las decisiones
pendientes solo si cada duda abierta de severidad `alta` o con `needs_adr` bloquea un ticket o un scope
declarado bloqueado, si un scope bloqueado no publica salidas y si el módulo no se declara `auditado` ni
`validado_aeat` mientras quede una duda bloqueante. Una duda que no bloquea nada es un error, no un aviso.
"""

from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_contracts  # noqa: E402
import check_repo  # noqa: E402
import collect_reports  # noqa: E402

SCHEMA = Path(__file__).resolve().parents[2] / "scripts" / ".." / "docs" / "wave_backlog_schema.json"


def question(
    identifier: str,
    *,
    severity: str = "alta",
    needs_adr: bool = True,
    blocks: list[str] | None = None,
    resolution: str | None = None,
    status: str | None = None,
) -> dict:
    entry = {
        "id": identifier,
        "article": "LIS 11.4",
        "summary": "Duda de prueba.",
        "severity": severity,
        "needs_adr": needs_adr,
        "blocks": ["W4-IS-10"] if blocks is None else blocks,
        "resolution": resolution,
    }
    if status is not None:
        entry["status"] = status
    return entry


def core_ticket() -> dict:
    return {
        "id": "W4-IS-07",
        "wave": "4",
        "module_name": "Lis_taxable_base",
        "target_file": "src/lis/2026/lis_taxable_base.catala_en.md",
        "test_file": "src/lis/tests/test_lis_taxable_base.catala_en.md",
        "oracle_test_file": "src/lis/tests/test_lis_taxable_base_oracle.catala_en.md",
        "articles": ["LIS 11"],
        "contract_state": "determinista_implementable",
        "launch": False,
        "launch_gate": "Revisión personal del diff antes de lanzar.",
        "scopes": ["LisDeferredPriceOperation"],
        "scope_states": [
            {"scope": "LisDeferredPriceOperation", "state": "determinista"},
        ],
        "exclusions": [
            {
                "question": "D-7",
                "scope": "LisDeferredPriceOperation",
                "behavior": "unknown",
            }
        ],
        "validation_blockers": ["D-7"],
        "produces": [
            {
                "scope": "LisDeferredPriceOperation",
                "name": "outcome",
                "type": "LisDeferredRentOutcome",
            }
        ],
        "consumes": [],
    }


def blocked_ticket() -> dict:
    return {
        "id": "W4-IS-10",
        "wave": "4",
        "module_name": "Lis_deferred_price_open_interpretations",
        "target_file": "src/lis/2026/lis_deferred_price_open_interpretations.catala_en.md",
        "test_file": "src/lis/tests/test_open.catala_en.md",
        "oracle_test_file": "src/lis/tests/test_open_oracle.catala_en.md",
        "articles": ["LIS 11"],
        "contract_state": "bloqueado",
        "launch": False,
        "launch_gate": "Sin fuente ni firma jurídica no se lanza.",
        "needs_adr": True,
        "scopes": ["LisDeferredInstalmentCreditImpairment"],
        "scope_states": [
            {
                "scope": "LisDeferredInstalmentCreditImpairment",
                "state": "bloqueado",
                "blocked_by": ["D-7"],
            }
        ],
        "produces": [],
        "consumes": [],
    }


def fragment() -> dict:
    return {
        "wave": "4",
        "identifier": "sociedades",
        "source_norm": "LIS_27_2014",
        "tickets": [core_ticket(), blocked_ticket()],
        "open_doubts": [question("D-7")],
    }


class ContractStateProblemsTest(unittest.TestCase):
    def check(self, payload: dict) -> tuple[list[str], list[str]]:
        return check_repo.contract_state_problems(payload)

    def test_el_nucleo_con_una_duda_que_bloquea_su_ticket_pasa(self) -> None:
        errors, warnings = self.check(fragment())
        self.assertEqual(errors, [])
        self.assertTrue(any("D-7" in warning for warning in warnings))

    def test_un_fragmento_sin_el_mecanismo_no_se_toca(self) -> None:
        payload = copy.deepcopy(fragment())
        for ticket in payload["tickets"]:
            for key in (
                "contract_state",
                "scope_states",
                "exclusions",
                "validation_blockers",
            ):
                ticket.pop(key, None)
        payload["open_doubts"] = [
            question("D-7", severity="alta", needs_adr=False, blocks=[])
        ]
        errors, warnings = self.check(payload)
        self.assertEqual((errors, warnings), ([], []))

    def test_una_duda_alta_sin_bloqueo_es_un_error(self) -> None:
        """Sin `blocks` ni `validation_blockers` la duda no bloquea nada y es un error."""
        payload = fragment()
        payload["open_doubts"] = [question("D-7", blocks=[])]
        payload["tickets"][1]["scope_states"][0]["blocked_by"] = ["D-7"]
        for ticket in payload["tickets"]:
            ticket["validation_blockers"] = []
        errors, _ = self.check(payload)
        self.assertTrue(
            any("queda silenciada" in error for error in errors), errors
        )

    def test_un_scope_bloqueado_por_una_duda_cerrada_es_un_error(self) -> None:
        payload = fragment()
        payload["open_doubts"] = [
            question("D-7", resolution="Cerrada en el ADR 039.")
        ]
        errors, _ = self.check(payload)
        self.assertTrue(any("duda cerrada" in error for error in errors), errors)

    def test_una_duda_con_status_abierta_no_se_cierra_con_una_nota(self) -> None:
        payload = fragment()
        payload["open_doubts"] = [
            question(
                "D-7",
                resolution="Pendiente: sigue abierta, la cerrará el ADR 039.",
                status="abierta",
            )
        ]
        errors, _ = self.check(payload)
        self.assertEqual(errors, [])

    def test_un_scope_bloqueado_por_una_duda_menor_es_un_error(self) -> None:
        payload = fragment()
        payload["open_doubts"] = [
            question("D-7", severity="baja", needs_adr=False)
        ]
        errors, _ = self.check(payload)
        self.assertTrue(
            any("no es de severidad alta ni exige ADR" in error for error in errors),
            errors,
        )

    def test_un_produces_de_un_scope_bloqueado_es_un_error(self) -> None:
        payload = fragment()
        payload["tickets"][1]["produces"] = [
            {
                "scope": "LisDeferredInstalmentCreditImpairment",
                "name": "deductible_impairment_loss",
                "type": "optional of money",
            }
        ]
        errors, _ = self.check(payload)
        self.assertTrue(
            any("declara bloqueado" in error for error in errors), errors
        )

    def test_un_ticket_bloqueado_no_publica_salidas(self) -> None:
        payload = fragment()
        payload["tickets"][1]["produces"] = [
            {
                "scope": "LisDeferredInstalmentCreditImpairment",
                "name": "anything",
                "type": "money",
            }
        ]
        payload["tickets"][1]["scope_states"] = []
        errors, _ = self.check(payload)
        self.assertTrue(
            any("un contrato bloqueado no publica nada" in error for error in errors),
            errors,
        )

    def test_un_contrato_sin_scope_states_es_un_error(self) -> None:
        payload = fragment()
        payload["tickets"][0]["scope_states"] = []
        errors, _ = self.check(payload)
        self.assertTrue(
            any("sin 'scope_states'" in error for error in errors), errors
        )

    def test_un_produces_con_scope_ajeno_es_un_error(self) -> None:
        payload = fragment()
        payload["tickets"][0]["produces"].append(
            {"scope": "LisPhantom", "name": "phantom", "type": "money"}
        )
        errors, _ = self.check(payload)
        self.assertTrue(
            any("'LisPhantom', que el ticket no declara" in error for error in errors),
            errors,
        )

    def test_una_exclusion_sin_duda_registrada_es_un_error(self) -> None:
        payload = fragment()
        payload["tickets"][0]["exclusions"][0]["question"] = "D-99"
        errors, _ = self.check(payload)
        self.assertTrue(
            any("no registra" in error and "D-99" in error for error in errors),
            errors,
        )

    def test_una_exclusion_unknown_sin_scope_es_un_error(self) -> None:
        payload = fragment()
        payload["tickets"][0]["exclusions"][0]["scope"] = None
        errors, _ = self.check(payload)
        self.assertTrue(
            any("no dice en qué scope" in error for error in errors), errors
        )

    def test_un_validation_blocker_cerrado_es_un_error(self) -> None:
        payload = fragment()
        payload["open_doubts"] = [question("D-7", resolution="Cerrada.")]
        errors, _ = self.check(payload)
        self.assertTrue(
            any("'validation_blockers' cita la duda cerrada" in error for error in errors),
            errors,
        )

    def test_un_validation_blocker_menor_es_un_error(self) -> None:
        payload = fragment()
        payload["open_doubts"] = [
            question("D-7", severity="baja", needs_adr=False)
        ]
        payload["tickets"][1]["scope_states"][0]["blocked_by"] = ["D-7"]
        errors, _ = self.check(payload)
        self.assertTrue(
            any(
                "'validation_blockers' cita la duda 'D-7', que no es de severidad alta" in error
                for error in errors
            ),
            errors,
        )

    def test_un_validation_blocker_que_no_es_id_no_rompe(self) -> None:
        payload = fragment()
        payload["tickets"][0]["validation_blockers"] = [{"id": "D-7"}]
        errors, _ = self.check(payload)
        self.assertTrue(
            any("no es un id de duda" in error for error in errors), errors
        )

    def test_un_id_de_duda_repetido_es_un_error(self) -> None:
        payload = fragment()
        payload["open_doubts"].append(question("D-7", resolution="Cerrada."))
        errors, _ = self.check(payload)
        self.assertTrue(
            any("el id está repetido" in error for error in errors), errors
        )

    def test_una_dependencia_sin_depends_on_es_un_error(self) -> None:
        payload = fragment()
        payload["tickets"][0]["depends_on"] = []
        payload["tickets"][0]["dependency_effects"] = [
            {"ticket": "W4-IS-04", "state": "pendiente", "effect": "Valoración aparte."}
        ]
        errors, _ = self.check(payload)
        self.assertTrue(
            any("no figura en 'depends_on'" in error for error in errors), errors
        )

    def test_los_scope_states_tienen_que_cubrir_los_scopes(self) -> None:
        payload = fragment()
        payload["tickets"][0]["scopes"] = [
            "LisDeferredPriceOperation",
            "LisAccountingImputation",
        ]
        errors, _ = self.check(payload)
        self.assertTrue(
            any("no coinciden en 'LisAccountingImputation'" in error for error in errors),
            errors,
        )

    def test_launch_false_necesita_su_condicion(self) -> None:
        payload = fragment()
        payload["tickets"][0].pop("launch_gate")
        errors, _ = self.check(payload)
        self.assertTrue(any("launch_gate" in error for error in errors), errors)

    def test_una_duda_alta_que_solo_bloquea_la_validacion_tiene_efecto(self) -> None:
        """Una duda movida al fragmento no pierde el bloqueo aunque no haya scope bloqueado.

        Es la mitad que pedía la revisión de #29: la duda `alta` que solo figura en
        `validation_blockers` impide declarar el módulo `auditado` o `validado_aeat`, así que tiene
        efecto y no se denuncia como silenciada (ADR 038 §17.5).
        """
        payload = fragment()
        payload["open_doubts"] = [question("D-7", blocks=[])]
        errors, warnings = self.check(payload)
        self.assertEqual(errors, [])
        self.assertTrue(
            any("bloquea la validación" in warning for warning in warnings), warnings
        )
        self.assertTrue(
            check_repo.coverage_blocker_problems(payload, {"W4-IS-07": "auditado"})
        )
        self.assertTrue(
            check_repo.coverage_blocker_problems(payload, {"W4-IS-07": "validado_aeat"})
        )

    def test_un_ticket_bloqueado_con_scopes_deterministas_es_un_error(self) -> None:
        payload = fragment()
        for entry in payload["tickets"][1]["scope_states"]:
            entry["state"] = "determinista"
            entry.pop("blocked_by", None)
        errors, _ = self.check(payload)
        self.assertTrue(
            any("no dice qué está bloqueado" in error for error in errors), errors
        )

    def test_un_ticket_bloqueado_no_se_lanza(self) -> None:
        payload = fragment()
        payload["tickets"][1]["launch"] = True
        errors, _ = self.check(payload)
        self.assertTrue(
            any("la cola no puede lanzar un contrato bloqueado" in error for error in errors),
            errors,
        )

    def test_un_scope_bloqueado_no_se_lanza(self) -> None:
        payload = fragment()
        payload["tickets"][1]["contract_state"] = "dependencia_pendiente"
        payload["tickets"][1]["launch"] = True
        errors, _ = self.check(payload)
        self.assertTrue(
            any("la cola no puede lanzar un contrato bloqueado" in error for error in errors),
            errors,
        )


class DiscriminatedOutcomeContractTest(unittest.TestCase):
    """Un `produces` cita el `output` del scope, no el bloque `optional` que lleva dentro."""

    def metadata(self) -> str:
        return (
            "declaration structure LisDeferredRentAmounts:\n"
            "  data period_rent content money\n"
            "\ndeclaration structure LisDeferredRentOutcome:\n"
            "  data outcome_status content LisDeferredRentStatus\n"
            "  data amounts content optional of LisDeferredRentAmounts\n"
            "\ndeclaration scope LisDeferredPriceOperation:\n"
            "  input total_consideration content money\n"
            "  output outcome content LisDeferredRentOutcome\n"
        )

    def fragment(self, produced_name: str) -> dict:
        ticket = {
            "id": "W4-IS-07",
            "catala_metadata": self.metadata(),
            "produces": [
                {
                    "scope": "LisDeferredPriceOperation",
                    "name": produced_name,
                    "type": "LisDeferredRentOutcome",
                }
            ],
            "consumes": [],
        }
        return {"wave": "4", "identifier": "sociedades", "tickets": [ticket]}

    def test_el_output_del_scope_se_acepta(self) -> None:
        errors: list[str] = []
        warnings: list[str] = []
        check_repo.check_fragment_contract_names(
            "sociedades.json", self.fragment("outcome"), errors, warnings
        )
        self.assertEqual(errors, [])

    def test_publicar_el_bloque_opcional_es_un_error(self) -> None:
        errors: list[str] = []
        warnings: list[str] = []
        check_repo.check_fragment_contract_names(
            "sociedades.json", self.fragment("amounts"), errors, warnings
        )
        self.assertTrue(
            any("no declara ese nombre en el scope" in error for error in errors), errors
        )


class CoverageRowTest(unittest.TestCase):
    def test_un_ticket_con_estado_de_contrato_necesita_fila(self) -> None:
        payload = fragment()
        self.assertTrue(
            check_repo.coverage_row_problems(payload, {"W4-IS-10": "pendiente"})
        )
        self.assertEqual(
            check_repo.coverage_row_problems(
                payload, {"W4-IS-07": "pendiente", "W4-IS-10": "pendiente"}
            ),
            [],
        )

    def test_un_ticket_sin_el_mecanismo_no_necesita_fila(self) -> None:
        payload = {"wave": "4", "identifier": "sociedades", "tickets": [{"id": "W4-IS-01"}]}
        self.assertEqual(check_repo.coverage_row_problems(payload, {}), [])


class BlockedProducerTest(unittest.TestCase):
    def test_un_consumes_de_un_productor_bloqueado_es_un_error(self) -> None:
        producer = {
            "id": "W4-IS-10",
            "contract_state": "bloqueado",
            "scope_states": [
                {"scope": "LisDeferredInstalmentCreditImpairment", "state": "bloqueado"}
            ],
            "produces": [
                {
                    "scope": "LisDeferredInstalmentCreditImpairment",
                    "name": "deductible_impairment_loss",
                    "type": "money",
                }
            ],
        }
        module = check_contracts.ModuleInfo(
            "Lis_deferred_price_open_interpretations",
            Path("src/lis/2026/lis_deferred_price_open_interpretations.catala_en.md"),
        )
        info = check_contracts.ScopeInfo("LisDeferredInstalmentCreditImpairment", 1)
        info.add("output", "deductible_impairment_loss", "money", 2)
        module.scopes = {"LisDeferredInstalmentCreditImpairment": info}
        entry = {
            "from": "W4-IS-10",
            "from_scope": "LisDeferredInstalmentCreditImpairment",
            "from_name": "deductible_impairment_loss",
        }
        problems = check_contracts._check_producer_side(producer, module, entry, "money")
        self.assertTrue(
            any("no puede colgar de un contrato bloqueado" in problem for problem in problems),
            problems,
        )


class CoverageBlockerTest(unittest.TestCase):
    def test_un_ticket_con_dudas_bloqueantes_no_puede_estar_validado(self) -> None:
        payload = fragment()
        for status in ("validado_aeat", "auditado"):
            self.assertTrue(
                check_repo.coverage_blocker_problems(payload, {"W4-IS-07": status}),
                status,
            )

    def test_un_ticket_bloqueado_no_puede_estar_validado(self) -> None:
        payload = fragment()
        payload["tickets"][1].pop("validation_blockers", None)
        self.assertTrue(
            check_repo.coverage_blocker_problems(payload, {"W4-IS-10": "auditado"})
        )

    def test_pendiente_o_en_curso_no_se_tocan(self) -> None:
        payload = fragment()
        for status in ("pendiente", "en_curso", "no_computacional"):
            self.assertEqual(
                check_repo.coverage_blocker_problems(payload, {"W4-IS-07": status}),
                [],
            )

    def test_el_estado_se_lee_de_la_fila_de_coverage(self) -> None:
        rows = (
            "| Ticket | Módulo Catala | Archivo | Estado |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| W4-IS-07 | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` | **`pendiente`** |\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs").mkdir()
            (root / "docs" / "COVERAGE.md").write_text(rows, encoding="utf-8")
            statuses = check_repo.coverage_statuses(root)
        self.assertEqual(statuses, {"W4-IS-07": "pendiente"})


class OpenDoubtsSchemaTest(unittest.TestCase):
    def setUp(self) -> None:
        self.schema = json.loads(
            (Path(__file__).resolve().parents[2] / "docs" / "wave_backlog_schema.json").read_text(
                encoding="utf-8"
            )
        )

    def validate(self, payload: dict) -> list[str]:
        wrapper = {
            "type": "object",
            "properties": {"open_doubts": self.schema["properties"]["open_doubts"]},
        }
        return collect_reports.validate(
            {"open_doubts": payload["open_doubts"]}, wrapper
        )

    def test_una_severidad_con_mayuscula_se_rechaza(self) -> None:
        payload = fragment()
        payload["open_doubts"] = [question("D-7", severity="Alta")]
        self.assertTrue(self.validate(payload))

    def test_un_needs_adr_de_texto_se_rechaza(self) -> None:
        payload = fragment()
        entry = question("D-7")
        entry["needs_adr"] = "true"
        payload["open_doubts"] = [entry]
        self.assertTrue(self.validate(payload))

    def test_el_fragmento_valido_pasa(self) -> None:
        self.assertEqual(self.validate(fragment()), [])


if __name__ == "__main__":
    unittest.main()
