"""El caso real del piloto: un `#[test]` de `Minimo_personal` trazado por Catala 1.3.2.

Estas pruebas sí necesitan el compilador y su runtime. Se saltan —no fallan— cuando faltan, para
que la suite `tests/trace` siga sirviendo en un checkout sin `nix develop` y sin `clerk start`.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

import trace_calculation as tc

REPO_ROOT = Path(__file__).resolve().parents[2]
TEST_FILE = "src/lirpf/tests/test_minimo_personal.catala_en.md"
CATALA = tc.find_catala(None)
STDLIB = tc.stdlib_dir(REPO_ROOT, None)

pytestmark = pytest.mark.skipif(
    CATALA is None or STDLIB is None,
    reason="hace falta `catala` en el PATH y `_build/libcatala` (nix develop + clerk start)",
)


def run_trace(tmp_path: Path, scope: str) -> tuple[int, dict]:
    out = tmp_path / f"{scope}.json"
    code = tc.main(
        [
            "--root",
            str(REPO_ROOT),
            "--file",
            TEST_FILE,
            "--scope",
            scope,
            "--out",
            str(out),
            "--timestamp",
            "2026-12-14T00:00:00Z",
        ]
    )
    assert out.is_file(), "el registro se escribe aunque el intérprete falle"
    return code, json.loads(out.read_text(encoding="utf-8"))


def test_caso_base_declara_version_commit_y_contrato(tmp_path: Path) -> None:
    code, record = run_trace(tmp_path, "Test_Art57_Age_0")

    assert code == 0
    assert tc.validate_record(record) == []
    assert record["engine"]["version"] == tc.engine_version(CATALA, REPO_ROOT)
    assert record["engine"]["version"] == "1.3.2"
    assert len(record["repository"]["commit"]) == 40
    assert record["case"]["file"] == TEST_FILE
    assert record["case"]["file_sha256"]
    assert record["generated_at"] == "2026-12-14T00:00:00Z"


def test_caso_base_salida_y_reglas_activadas(tmp_path: Path) -> None:
    _, record = run_trace(tmp_path, "Test_Art57_Age_0")

    allowance = next(
        entry
        for entry in record["outputs"]
        if entry["scope"] == "TaxpayerPersonalAllowance"
        and entry["name"] == "taxpayer_personal_allowance"
    )
    assert allowance["value"] == "5550.00"
    assert allowance["evidence"] == tc.EVIDENCE_TRACE

    status = {entry["label"]: entry["status"] for entry in record["activated_rules"]}
    assert status["general_allowance_art_57_1"] == "activated"
    assert status["over_65_increase_art_57_2"] == "not_activated"
    assert status["over_75_additional_increase_art_57_2"] == "not_activated"

    assert record["assertions"] and all(
        entry["outcome"] == "passed" for entry in record["assertions"]
    )
    assert record["inferences"], "el registro explica sus deducciones"
    assert any(entry["article"] == "57" for entry in record["legal_references"])
    assert record["legal_backlog"]["ticket"] == "W1-11"


def test_umbral_65_activa_una_sola_excepcion(tmp_path: Path) -> None:
    _, record = run_trace(tmp_path, "Test_Art57_Age_66")

    status = {entry["label"]: entry["status"] for entry in record["activated_rules"]}
    assert status["over_65_increase_art_57_2"] == "activated"
    assert status["over_75_additional_increase_art_57_2"] == "not_activated"

    available = {
        entry["label"]: entry for entry in record["available_rules"] if entry["variable"] == "taxpayer_personal_allowance"
    }
    assert available["general_allowance_art_57_1"]["status"] == "superseded"
    assert available["general_allowance_art_57_1"]["status_evidence"] == tc.EVIDENCE_INFERRED
    assert available["over_65_increase_art_57_2"]["condition_text"] == "taxpayer_age ≥ 65"

    allowance = next(
        entry
        for entry in record["outputs"]
        if entry["scope"] == "TaxpayerPersonalAllowance"
    )
    assert allowance["value"] == "6700.00"


def test_las_entradas_no_se_escriben_por_defecto(tmp_path: Path) -> None:
    _, record = run_trace(tmp_path, "Test_Art57_Age_66")
    text = json.dumps(record, ensure_ascii=False)

    assert record["privacy"]["mode"] == "strict"
    assert record["case"]["inputs"]["withheld"] is True
    # Ninguna fecha de nacimiento del test debe llegar al registro.
    assert "1962-01-01" not in text
    assert "1951-01-01" not in text


def test_scope_inexistente_falla_sin_escribir_traza(tmp_path: Path) -> None:
    out = tmp_path / "inexistente.json"
    code = tc.main(
        [
            "--root",
            str(REPO_ROOT),
            "--file",
            TEST_FILE,
            "--scope",
            "Test_Que_No_Existe",
            "--out",
            str(out),
        ]
    )
    assert code == 2
    record = json.loads(out.read_text(encoding="utf-8"))
    assert record["case"]["status"] == "error"
    assert any("intérprete terminó con código" in warning for warning in record["warnings"])


def test_probe_declara_las_capacidades_del_binario(capsys: pytest.CaptureFixture[str]) -> None:
    assert tc.main(["--root", str(REPO_ROOT), "--probe"]) == 0
    probe = json.loads(capsys.readouterr().out)
    assert probe["engine"]["version"] == "1.3.2"
    assert probe["capabilities"]["interpret_trace_json"] is True
    assert probe["capabilities"]["exceptions_json"] is True
    assert probe["stdlib"]["present"] is True
