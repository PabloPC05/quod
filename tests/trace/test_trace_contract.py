"""Contrato del registro de trazabilidad (`docs/TRACE_CONTRACT.md`), sin compilador.

Todo lo que se prueba aquí sale de fixture: es la parte del piloto que tiene que ser determinista
y comprobable sin Catala instalado. El caso real está en `test_trace_real_case.py`.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

import trace_calculation as tc

REPO_ROOT = Path(__file__).resolve().parents[2]
FIXTURES = Path(__file__).resolve().parent / "fixtures"

TEST_FILE = "src/lirpf/tests/test_minimo_personal.catala_en.md"
MODULE_FILE = "src/lirpf/2026/minimo_personal.catala_en.md"


def load_fixture(name: str) -> object:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8").replace("__ROOT__", str(REPO_ROOT)))


@pytest.fixture()
def static_rules() -> list[dict]:
    """Árbol estático aplastado, como lo devuelve `collect_static_rules`."""
    envelope = load_fixture("exceptions_artifact.json")
    rules: list[dict] = []
    for tree in envelope["trees"]:
        for entry in tc.walk_tree(tree, REPO_ROOT):
            entry["scope"] = envelope["scope"]
            entry["variable"] = envelope["variable"]
            entry["module_file"] = MODULE_FILE
            rules.append(entry)
    return rules


@pytest.fixture()
def patch_engine(monkeypatch: pytest.MonkeyPatch) -> None:
    """Fija versión y commit: las pruebas no dependen del compilador ni de `git`."""
    monkeypatch.setattr(
        tc,
        "build_engine",
        lambda *args, **kwargs: {
            "name": "catala",
            "version": "1.3.2",
            "version_evidence": "repository: `catala --version`",
            "clerk_version": "1.3.2",
            "binary": "/nix/store/fixture/bin/catala",
            "binary_sha256": "0" * 64,
            "source_pin": {"evidence": tc.EVIDENCE_REPOSITORY},
        },
    )
    monkeypatch.setattr(
        tc,
        "build_repository",
        lambda *args, **kwargs: {
            "evidence": tc.EVIDENCE_REPOSITORY,
            "commit": "1" * 40,
            "commit_date": "2026-12-14T00:00:00+00:00",
            "branch": "fixture",
            "dirty": False,
            "flake_lock_sha256": "2" * 64,
        },
    )
    monkeypatch.setattr(
        tc,
        "capabilities",
        lambda *args, **kwargs: {
            "evidence": tc.EVIDENCE_REPOSITORY,
            "interpret_trace": True,
            "interpret_trace_json": True,
            "exceptions_json": True,
        },
    )


def build_case(inputs: dict | None = None) -> tc.Case:
    return tc.Case(
        file=TEST_FILE,
        scope="Test_Art57_Age_66",
        mode="with_inputs" if inputs else "test_scope",
        inputs=inputs,
        inputs_sha256="3" * 64 if inputs else None,
        command=["catala", "interpret"],
        exit_code=0,
    )


def build_record(
    *,
    options: tc.Options | None = None,
    static_rules: list[dict] | None = None,
    case: tc.Case | None = None,
    warnings: list[str] | None = None,
) -> dict:
    return tc.build_record(
        "/nix/store/fixture/bin/catala",
        case or build_case(),
        load_fixture("trace_artifact.json"),
        {"result": {"taxpayer_personal_allowance": "6700.00"}},
        static_rules=static_rules or [],
        options=options or tc.Options(root=REPO_ROOT),
        warnings=warnings or [],
        timestamp="2026-12-14T00:00:00Z",
    )


class TestContract:
    """Forma del registro y evidencia de cada sección."""

    def test_el_registro_cumple_su_contrato(self, patch_engine: None, static_rules: list[dict]) -> None:
        record = build_record(static_rules=static_rules)
        assert tc.validate_record(record) == []
        assert record["schema"] == tc.SCHEMA_ID
        assert record["position_convention"]["line_base"] == 1

    def test_version_y_commit_identifican_la_ejecucion(self, patch_engine: None) -> None:
        record = build_record()
        assert record["engine"]["version"] == "1.3.2"
        assert record["repository"]["commit"] == "1" * 40

    def test_toda_evidencia_pertenece_al_vocabulario(self, patch_engine: None, static_rules: list[dict]) -> None:
        record = build_record(static_rules=static_rules)
        for section in ("activated_rules", "available_rules", "inferences", "decisions", "outputs"):
            for entry in record[section]:
                evidence = entry["evidence"]
                values = evidence if isinstance(evidence, list) else [evidence]
                assert set(values) <= set(tc.EVIDENCE_VALUES), (section, evidence)

    def test_lo_inferido_lleva_su_base(self, patch_engine: None, static_rules: list[dict]) -> None:
        record = build_record(static_rules=static_rules)
        assert record["inferences"], "el registro siempre justifica sus deducciones"
        for entry in record["inferences"]:
            assert entry["evidence"] == tc.EVIDENCE_INFERRED
            assert entry["basis"]

    def test_las_salidas_vienen_de_la_traza(self, patch_engine: None) -> None:
        record = build_record()
        outputs = {(entry["scope"], entry["name"]): entry for entry in record["outputs"]}
        allowance = outputs[("TaxpayerPersonalAllowance", "taxpayer_personal_allowance")]
        assert allowance["value"] == "6700.00"
        assert allowance["evidence"] == tc.EVIDENCE_TRACE
        assert allowance["position"]["file"] == MODULE_FILE


class TestRules:
    """Reglas activadas (traza) frente a reglas disponibles (árbol estático) e inferidas."""

    def test_solo_las_excepciones_etiquetadas_son_reglas(self, patch_engine: None) -> None:
        record = build_record()
        labels = {entry["label"] for entry in record["activated_rules"]}
        assert labels == {"over_65_increase_art_57_2", "over_75_additional_increase_art_57_2"}

    def test_activacion_y_descarte_son_hechos_de_la_traza(self, patch_engine: None) -> None:
        record = build_record()
        status = {entry["label"]: entry["status"] for entry in record["activated_rules"]}
        assert status["over_65_increase_art_57_2"] == "activated"
        assert status["over_75_additional_increase_art_57_2"] == "not_activated"
        for entry in record["activated_rules"]:
            assert entry["evidence"] == tc.EVIDENCE_TRACE

    def test_la_regla_base_con_excepcion_activada_se_marca_desplazada(
        self, patch_engine: None, static_rules: list[dict]
    ) -> None:
        record = build_record(static_rules=static_rules)
        base = next(
            entry
            for entry in record["available_rules"]
            if entry["label"] == "general_allowance_art_57_1"
        )
        assert base["status"] == "superseded"
        assert base["status_evidence"] == tc.EVIDENCE_INFERRED
        assert base["superseded_by"] == ["over_65_increase_art_57_2"]
        assert any("definición base" in entry["statement"] for entry in record["inferences"])

    def test_la_base_desplazada_por_una_excepcion(self, patch_engine: None) -> None:
        available = [
            {"scope": "S", "variable": "v", "label": "base", "kind": "base"},
            {"scope": "S", "variable": "v", "label": "exc", "kind": "exception"},
        ]
        activated = [{"scope": "S", "label": "exc", "status": "activated"}]
        enriched, bases, superseded = tc.merge_rule_status(available, activated)
        assert superseded == ["v"]
        assert bases == []
        status = {entry["label"]: entry["status"] for entry in enriched}
        assert status == {"base": "superseded", "exc": "activated"}

    def test_la_base_sin_excepciones_activadas_se_infiere(self, patch_engine: None) -> None:
        available = [
            {"scope": "S", "variable": "v", "label": "base", "kind": "base"},
            {"scope": "S", "variable": "v", "label": "exc", "kind": "exception"},
        ]
        enriched, bases, superseded = tc.merge_rule_status(available, [])
        assert bases == ["v"]
        assert superseded == []
        status = {entry["label"]: entry["status"] for entry in enriched}
        assert status == {"base": "inferred_active_base", "exc": "not_observed_in_trace"}

    def test_el_arbol_estatico_conserva_la_condicion(self, static_rules: list[dict]) -> None:
        over_65 = next(entry for entry in static_rules if entry["label"] == "over_65_increase_art_57_2")
        assert over_65["condition_text"] == "taxpayer_age ≥ 65"
        assert over_65["parent_label"] == "general_allowance_art_57_1"
        assert over_65["evidence"] == tc.EVIDENCE_EXCEPTIONS

    def test_los_nodos_de_la_biblioteca_estandar_se_filtran(self, patch_engine: None) -> None:
        record = build_record()
        files = {entry["position"]["file"] for entry in record["decisions"] if "position" in entry}
        assert not any(file.startswith("_build/") for file in files)
        assert record["stats"]["by_kind"]["exception"] == 2


class TestPrivacy:
    """Ni PII ni importes intermedios por defecto."""

    def test_modo_estricto_retiene_intermedios(self, patch_engine: None) -> None:
        record = build_record()
        assert record["privacy"]["mode"] == "strict"
        assert record["privacy"]["withheld_nodes"] > 0

    def test_con_intermedios_se_incluyen_los_valores(self, patch_engine: None) -> None:
        options = tc.Options(root=REPO_ROOT, include_intermediate_values=True)
        record = build_record(options=options)
        assert record["privacy"]["mode"] == "intermediate_values"
        assert record["privacy"]["withheld_nodes"] == 0
        assert not any("value_withheld" in entry for entry in record["decisions"])

    def test_las_condiciones_no_se_enmascaran(self, patch_engine: None) -> None:
        record = build_record()
        conditions = [entry for entry in record["decisions"] if entry["kind"] == "branch_condition"]
        assert conditions, "la fixture trae una condición evaluada"
        assert all("value_withheld" not in entry for entry in conditions)

    def test_las_entradas_no_se_copian_por_defecto(self, patch_engine: None) -> None:
        record = build_record(case=build_case({"taxpayer_nif": "12345678Z"}))
        assert record["case"]["inputs"]["withheld"] is True
        assert "value" not in record["case"]["inputs"]
        assert record["privacy"]["pii_masking"] is True

    def test_las_entradas_incluidas_enmascaran_los_campos_personales(self, patch_engine: None) -> None:
        options = tc.Options(root=REPO_ROOT, include_inputs=True)
        case = build_case({"taxpayer_nif": "12345678Z", "accrual_date": "2026-12-31"})
        record = build_record(options=options, case=case)
        inputs = record["case"]["inputs"]
        assert record["privacy"]["mode"] == "inputs_included"
        assert inputs["policy"] == "hashed_personal_fields"
        assert inputs["pii_fields"] == ["taxpayer_nif"]
        assert inputs["value"]["taxpayer_nif"]["masked"].startswith("sha256:")
        assert "12345678Z" not in json.dumps(record)
        assert inputs["value"]["accrual_date"] == "2026-12-31"

    def test_include_pii_es_explicito_y_queda_registrado(self, patch_engine: None) -> None:
        options = tc.Options(root=REPO_ROOT, include_inputs=True, include_pii=True)
        case = build_case({"taxpayer_nif": "12345678Z"})
        record = build_record(options=options, case=case)
        assert record["privacy"]["mode"] == "raw_explicit"
        assert record["privacy"]["pii_masking"] is False
        assert record["case"]["inputs"]["value"]["taxpayer_nif"] == "12345678Z"
        assert record["case"]["inputs"]["policy"] == "raw_explicit"

    def test_el_contrato_rechaza_un_modo_estricto_con_entradas(self, patch_engine: None) -> None:
        record = build_record()
        record["case"]["inputs"] = {"withheld": False, "value": {"nif": "1"}}
        errors = tc.validate_record(record)
        assert any("case.inputs.withheld" in error for error in errors)

    def test_el_contrato_rechaza_un_registro_sin_version_ni_commit(self, patch_engine: None) -> None:
        record = build_record()
        record["engine"]["version"] = None
        record["repository"]["commit"] = None
        errors = tc.validate_record(record)
        assert any("engine.version" in error for error in errors)
        assert any("repository.commit" in error for error in errors)

    def test_mask_inputs_recorre_estructuras_anidadas(self) -> None:
        masked, touched = tc.mask_inputs(
            {"declarante": {"nombre": "Ana", "edad": 40}, "hijos": [{"fecha_nacimiento": "2010-01-01"}]},
            policy="hashed",
        )
        assert touched == ["declarante.nombre", "hijos[0].fecha_nacimiento"]
        assert masked["declarante"]["edad"] == 40
        assert masked["hijos"][0]["fecha_nacimiento"]["masked"].startswith("sha256:")


class TestLegalReference:
    """Referencia legal disponible: encabezados del compilador y artículos del backlog."""

    def test_los_encabezados_llegan_de_la_traza(self, patch_engine: None) -> None:
        record = build_record()
        articles = [entry["article"] for entry in record["legal_references"]]
        assert "57" in articles
        entry = next(item for item in record["legal_references"] if item["article"] == "57")
        assert tc.EVIDENCE_TRACE in entry["evidence"]
        assert any("Artículo 57" in heading for heading in entry["headings"])

    def test_el_arbol_estatico_aporta_referencia_propia(self, patch_engine: None, static_rules: list[dict]) -> None:
        record = build_record(static_rules=static_rules)
        entry = next(item for item in record["legal_references"] if item["article"] == "57")
        assert tc.EVIDENCE_EXCEPTIONS in entry["evidence"]

    def test_el_articulo_se_extrae_del_encabezado(self) -> None:
        assert tc.article_of(["Artículo 61. Normas comunes", "2. Edad"]) == "61"
        assert tc.article_of(["Artículos 56 a 61"]) is None, "un rango no es un artículo"
        assert tc.article_of(["Ley 35/2006 (LIRPF) — Arts. 56 a 61"]) is None

    def test_el_ticket_del_backlog_identifica_el_modulo(self) -> None:
        if not (REPO_ROOT / "docs" / "WAVE1_BACKLOG.json").is_file():
            pytest.skip("el repo no trae docs/WAVE1_BACKLOG.json")
        ticket = tc.find_backlog_ticket(REPO_ROOT, MODULE_FILE)
        assert ticket is not None
        assert ticket["ticket"] == "W1-11"
        assert "LIRPF 57" in ticket["articles"]
        assert ticket["evidence"] == tc.EVIDENCE_BACKLOG


class TestHelpers:
    """Utilidades pequeñas que sostienen el contrato."""

    def test_posiciones_en_base_1(self) -> None:
        pos = {
            "file": str(REPO_ROOT / MODULE_FILE),
            "start": {"line": 0, "character": 0},
            "end": {"line": 2, "character": 4},
            "law_headings": ["Artículo 57."],
        }
        normalized = tc.normalize_pos(pos, REPO_ROOT, line_offset=1)
        assert normalized["start_line"] == 1
        assert normalized["end_line"] == 3
        assert normalized["file"] == MODULE_FILE

    def test_las_rutas_del_arbol_estatico_ya_estan_en_base_1(self) -> None:
        pos = {"filename": str(REPO_ROOT / MODULE_FILE), "start_line": 121, "start_column": 3}
        normalized = tc.normalize_pos(pos, REPO_ROOT, line_offset=0)
        assert normalized["start_line"] == 121
        assert normalized["file"] == MODULE_FILE

    def test_is_stdlib_path(self) -> None:
        assert tc.is_stdlib_path("_build/libcatala/integer_en.catala_en")
        assert not tc.is_stdlib_path("src/core/fiscal_types.catala_en.md")

    def test_modo_de_privacidad_por_banderas(self) -> None:
        assert tc.privacy_mode(tc.Options()) == "strict"
        assert tc.privacy_mode(tc.Options(include_intermediate_values=True)) == "intermediate_values"
        assert tc.privacy_mode(tc.Options(include_inputs=True)) == "inputs_included"
        assert tc.privacy_mode(tc.Options(include_inputs=True, include_pii=True)) == "raw_explicit"

    def test_la_marca_temporal_es_estable_con_source_date_epoch(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setenv("SOURCE_DATE_EPOCH", "1797206400")
        assert tc.now_timestamp(None) == "2026-12-14T00:00:00Z"
        assert tc.now_timestamp("2026-01-01T00:00:00Z") == "2026-01-01T00:00:00Z"


# --------------------------------------------------------------------------------------------
# Privacidad de la línea de órdenes, del stderr y del fichero temporal de traza.
# --------------------------------------------------------------------------------------------

# Entrada sintética: no es un contribuyente, es el patrón de un NIF con letra de control.
SYNTHETIC_INPUTS = {
    "taxpayer_nif": "00000000T",
    "taxpayer_birth_date": "1956-06-01",
    "general_taxable_base": "20000.00",
}


def synthetic_case(*, exit_code: int = 0, stderr: str = "") -> tc.Case:
    payload = json.dumps(SYNTHETIC_INPUTS, sort_keys=True)
    case = tc.Case(file=TEST_FILE, scope="Minimo_personal", mode="with_inputs")
    case.command, case.inputs_sha256_command = tc.redact_command(
        ["catala", "interpret", "-s", "Minimo_personal", "--input", payload, TEST_FILE], payload
    )
    case.exit_code = exit_code
    case.stderr = stderr
    case.inputs = SYNTHETIC_INPUTS
    case.inputs_sha256 = tc.digest(payload)
    return case


class TestCommandRedaction:
    def test_el_payload_no_aparece_en_el_comando(self) -> None:
        case = synthetic_case()
        rendered = " ".join(case.command)
        assert "00000000T" not in rendered
        assert "1956-06-01" not in rendered
        assert "<redacted:inputs sha256:" in rendered
        # El payload sigue siendo sustituible por su huella, que sirve para emparejar.
        assert case.inputs_sha256_command == tc.digest(json.dumps(SYNTHETIC_INPUTS, sort_keys=True))

    def test_el_registro_declara_la_redaccion(self) -> None:
        record = tc.build_case(synthetic_case(), tc.Options(include_inputs=True))
        assert record["command_inputs_redacted"] is True
        assert "00000000T" not in json.dumps(record["command"])
        assert record["inputs"]["pii_fields"] == ["taxpayer_nif", "taxpayer_birth_date"]
        assert record["inputs"]["value"]["taxpayer_nif"]["masked"].startswith("sha256:")

    def test_sin_entradas_no_hay_nada_que_redactar(self) -> None:
        command, fingerprint = tc.redact_command(["catala", "interpret", TEST_FILE], None)
        assert command == ["catala", "interpret", TEST_FILE]
        assert fingerprint is None

    def test_el_contrato_rechaza_un_comando_con_payload(self) -> None:
        case = synthetic_case()
        record = tc.build_record(
            "catala", case, [], None, static_rules=[], options=tc.Options(), warnings=[], timestamp="2026-12-14T00:00:00Z"
        )
        del record["case"]["command_inputs_redacted"]
        errors = tc.validate_record(record)
        assert any("command_inputs_redacted" in error for error in errors)


class TestStderrPolicy:
    def test_por_defecto_solo_huella_y_lineas(self) -> None:
        record = tc.build_case(
            synthetic_case(stderr="invalid value 00000000T for taxpayer_nif"), tc.Options()
        )
        assert "tail" not in record["stderr"]
        assert record["stderr"]["withheld"] is True
        assert record["stderr"]["lines"] == 1
        assert "00000000T" not in json.dumps(record)

    def test_include_stderr_en_modo_estricto_sigue_redactando(self) -> None:
        options = tc.Options(include_stderr=True)
        record = tc.build_case(
            synthetic_case(stderr="invalid value 00000000T for taxpayer_nif"), options
        )
        assert tc.privacy_mode(options) == "strict"
        assert "tail" not in record["stderr"]
        assert "00000000T" not in json.dumps(record)

    def test_include_stderr_publica_el_final_solo_fuera_de_estricto(self) -> None:
        options = tc.Options(include_inputs=True, include_stderr=True)
        case = synthetic_case(stderr="[WARNING] constructor None never used")
        record = tc.build_case(case, options)
        assert record["stderr"]["policy"] == "raw_explicit"
        assert record["stderr"]["tail"] == ["[WARNING] constructor None never used"]

    def test_un_caso_fallido_no_publica_el_texto_ni_con_la_bandera(self) -> None:
        options = tc.Options(include_inputs=True, include_stderr=True)
        case = synthetic_case(exit_code=123, stderr="invalid value 00000000T")
        record = tc.build_case(case, options)
        assert "tail" not in record["stderr"]
        assert "el caso falló" in record["stderr"]["reason"]
        assert "00000000T" not in json.dumps(record)


class TestTempTraceCleanup:
    """La traza cruda no sobrevive a un fallo: se borra en un `finally`."""

    ARGS = [
        "--root",
        str(REPO_ROOT),
        "--file",
        TEST_FILE,
        "--scope",
        "Minimo_personal",
        "--input-json",
        json.dumps(SYNTHETIC_INPUTS, sort_keys=True),
    ]

    def _prepare(self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Path:
        trace_dir = tmp_path / "_target" / "trace"
        monkeypatch.setattr(tc, "find_catala", lambda explicit: "/usr/bin/true")
        monkeypatch.setattr(tc, "stdlib_dir", lambda root, explicit: tmp_path)
        monkeypatch.setattr(tc, "ROOT", tmp_path)
        return trace_dir

    def test_timeout_borra_la_traza_y_no_es_un_exito(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        trace_dir = self._prepare(monkeypatch, tmp_path)
        case_file = tmp_path / TEST_FILE
        case_file.parent.mkdir(parents=True)
        case_file.write_text("```catala\nscope Minimo_personal:\n```\n", encoding="utf-8")

        def explode(*args: object, **kwargs: object) -> object:
            raise tc.subprocess.TimeoutExpired("catala interpret", 300)

        monkeypatch.setattr(tc.subprocess, "run", explode)
        code = tc.main([*self.ARGS, "--root", str(tmp_path)])

        assert code == tc.EXIT_TIMEOUT
        assert list(trace_dir.glob("*.trace.json")) == []

    def test_una_excepcion_del_ejecutor_tambien_limpia(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        trace_dir = self._prepare(monkeypatch, tmp_path)
        case_file = tmp_path / TEST_FILE
        case_file.parent.mkdir(parents=True)
        case_file.write_text("```catala\nscope Minimo_personal:\n```\n", encoding="utf-8")

        def interrupted(*args: object, **kwargs: object) -> object:
            raise KeyboardInterrupt

        monkeypatch.setattr(tc.subprocess, "run", interrupted)
        with pytest.raises(KeyboardInterrupt):
            tc.main([*self.ARGS, "--root", str(tmp_path)])

        assert list(trace_dir.glob("*.trace.json")) == []

    def test_keep_raw_trace_conserva_el_fichero(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        trace_dir = self._prepare(monkeypatch, tmp_path)
        case_file = tmp_path / TEST_FILE
        case_file.parent.mkdir(parents=True)
        case_file.write_text("```catala\nscope Minimo_personal:\n```\n", encoding="utf-8")

        def fake_interpret(catala, case_file, scope, *, trace_file, **kwargs):
            trace_file.write_text("[]", encoding="utf-8")
            case = tc.Case(file=TEST_FILE, scope=scope, mode="with_inputs")
            case.command, case.inputs_sha256_command = tc.redact_command(
                ["catala", "interpret", "--input", kwargs["input_json"]], kwargs["input_json"]
            )
            return [], None, case

        monkeypatch.setattr(tc, "interpret", fake_interpret)
        monkeypatch.setattr(tc, "collect_static_rules", lambda *a, **k: [])
        code = tc.main([*self.ARGS, "--root", str(tmp_path), "--keep-raw-trace"])

        # El directorio temporal no es un repositorio git, así que el registro no puede declarar
        # el commit y el contrato lo rechaza; lo que se prueba aquí es que el fichero se conserva.
        assert code == 3
        assert len(list(trace_dir.glob("*.trace.json"))) == 1
