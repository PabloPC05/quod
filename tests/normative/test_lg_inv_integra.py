"""Tests de `scripts/lg_inv_integra.py`: contrato, flujo, deduplicación, piloto y negativos.

Se ejecutan sin red, sin Catala y **sin depender de los once componentes reales** de la línea: cada
test construye un repo mínimo (`sources/MANIFEST.json`, una fuente fijada) y escribe sus propios
`scripts/inv_<componente>.py` de mentira con el contrato común. Así se fija lo que el integrador
promete —orquestar, validar y verificar— y no el contenido de los componentes:

1. **El contrato se comprueba de verdad**: `kind: inv_integra`, los ocho campos, `payload.source_id`,
   `payload.unit_path` como lista de apartados vacía en el artículo, firma `run(root, events)` y
   retorno `list[dict]`. Un componente ausente es `pendiente` (salida 3), no un éxito.
2. **El flujo encadena los once componentes** sobre la historia acumulada, aplica la regla de las dos
   lecturas del retorno y no duplica lo que ya está.
3. **Nada se disimula**: una etapa que revienta, devuelve basura o incumple el contrato deja el flujo
   `fallido`; una etapa ausente lo deja `incompleto` y en `pendientes`.
4. **El piloto cierra de verdad**: inventario → tareas del Planner → tareas de T3 simuladas
   (`no_enviada`), caso negativo que caza un componente roto y doble pasada sin duplicados.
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

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_ci_r2  # noqa: E402
import lg_inv_integra as inv  # noqa: E402

COMMIT = "688dc2066620c95c604b1d2673bcc8e1b8c5386b"
OTRO_COMMIT = "d21982c4b567d6ec3694c18ed93c3e5fbf1ad76d"
#: Lo que se escribe en la fuente del fixture y su huella real: el `MANIFEST` declara el sha256 de
#: los bytes que hay en disco, así que un fichero tocado se puede detectar.
SOURCE_TEXT = "###### Artículo 24. Parentesco.\n"
SHA256 = hashlib.sha256(SOURCE_TEXT.encode("utf-8")).hexdigest()
BOE_ID = "BOE-A-2006-20764"
SOURCE_REL = "sources/a.md"
SOURCE_ID = "LIRPF_35_2006"

#: Componente de mentira con el contrato de la ronda. `@STAGE@` es su etapa y `@STYLE@` decide si
#: devuelve solo lo suyo (`propia`) o la entrada con lo suyo añadido (`acumulada`).
STUB = '''\
"""Componente de prueba `inv_@STAGE@.py`."""

from __future__ import annotations

from pathlib import Path

STAGE = "@STAGE@"
STYLE = "@STYLE@"
SOURCE_ID = "@SOURCE@"
COMMIT = "@COMMIT@"

ARTICLES = {
    "art-24": [["1"], ["1", "a"]],
    "art-25": [[]],
}


def _events() -> list[dict]:
    rows = []
    for article, units in ARTICLES.items():
        for unit in units:
            rows.append(
                {
                    "kind": f"inv_{STAGE}",
                    "boe_id": "@BOE@",
                    "article": article,
                    "tax_year": 2026,
                    "source_commit": COMMIT,
                    "evidence": [f"sources/a.md#{article}"],
                    "review_required": False,
                    "payload": {
                        "source_id": SOURCE_ID,
                        "unit_path": list(unit),
                        "data": {"tipo": "umbral", "umbral": 1000},
                    },
                }
            )
    return rows


def run(root: Path, events: list[dict]) -> list[dict]:
    if STYLE == "acumulada":
        return list(events) + _events()
    return _events()
'''


def stub(stage: str, *, style: str = "propia", source: str = SOURCE_ID, commit: str = COMMIT) -> str:
    return (
        STUB.replace("@STAGE@", stage)
        .replace("@STYLE@", style)
        .replace("@SOURCE@", source)
        .replace("@COMMIT@", commit)
        .replace("@BOE@", BOE_ID)
    )


def write_manifest(root: Path, norms: list[dict] | None = None) -> Path:
    """Manifiesto mínimo con una norma fijada y su fuente en disco."""

    (root / "sources").mkdir(parents=True, exist_ok=True)
    (root / SOURCE_REL).write_text(SOURCE_TEXT, encoding="utf-8")
    document = {
        "source_repo": "https://example.invalid/legalize-es",
        "pinned_commit": None,
        "norms": norms
        if norms is not None
        else [
            {
                "id": SOURCE_ID,
                "boe_id": BOE_ID,
                "local_path": SOURCE_REL,
                "sha256": SHA256,
                "commit": COMMIT,
                "tax_year": 2026,
            }
        ],
    }
    path = root / "sources" / "MANIFEST.json"
    path.write_text(json.dumps(document, ensure_ascii=False), encoding="utf-8")
    return path


def run_fixture(root: Path, stages: list[str] | None = None) -> dict:
    """Ejecuta el flujo del fixture declarando exactamente sus etapas."""

    return inv.run_pipeline(
        root, [], scripts_dir=root / "scripts", stages=stages if stages is not None else list(inv.STAGES)
    )


def make_root(base: Path, *, stages: list[str] | None = None, style: str = "propia") -> Path:
    """Repo mínimo con `stages` componentes de mentira (por defecto los once)."""

    root = base / "repo"
    root.mkdir(parents=True, exist_ok=True)
    write_manifest(root)
    scripts = root / "scripts"
    scripts.mkdir(exist_ok=True)
    for stage in stages if stages is not None else list(inv.STAGES):
        (scripts / f"inv_{stage}.py").write_text(stub(stage, style=style), encoding="utf-8")
    return root


class EventContractTests(unittest.TestCase):
    """El evento de la ronda: un solo `kind` y `payload` con `source_id` y `unit_path`."""

    def valid(self, **overrides) -> dict:
        event = {
            "kind": inv.EVENT_KIND,
            "boe_id": BOE_ID,
            "article": "art-24",
            "tax_year": 2026,
            "source_commit": COMMIT,
            "evidence": ["sources/a.md:1"],
            "review_required": False,
            "payload": {"source_id": SOURCE_ID, "unit_path": ["1", "a"]},
        }
        event.update(overrides)
        return event

    def codes(self, event: dict) -> list[str]:
        return [issue.code for issue in inv.validate_event(event)]

    def test_evento_valido_no_tiene_ni_un_problema(self) -> None:
        self.assertEqual(inv.validate_event(self.valid()), [])

    def test_kind_de_la_ronda_es_inv_integra(self) -> None:
        self.assertEqual(inv.EVENT_KIND, "inv_integra")
        self.assertIn("kind_ajeno", self.codes(self.valid(kind="inventario")))

    def test_articulo_entero_lleva_unit_path_vacia(self) -> None:
        event = self.valid(payload={"source_id": SOURCE_ID, "unit_path": []})
        self.assertEqual(inv.validate_event(event), [])

    def test_unit_path_ausente_se_trata_como_articulo_entero(self) -> None:
        errors, warnings = inv.split_issues(
            inv.validate_event(self.valid(payload={"source_id": SOURCE_ID}))
        )
        self.assertEqual(errors, [])
        self.assertEqual([issue.code for issue in warnings], ["unit_path_ausente"])

    def test_unit_path_con_forma_invalida_sigue_siendo_error(self) -> None:
        event = self.valid(payload={"source_id": SOURCE_ID, "unit_path": [1]})
        self.assertIn("unit_path_item", self.codes(event))

    def test_el_identificador_puede_ir_calificado_con_su_fuente(self) -> None:
        for article in ("LIRPF_35_2006#art-24", "CCAA_CATALUNA#art-684-2"):
            with self.subTest(article=article):
                self.assertEqual(inv.validate_event(self.valid(article=article)), [])

    def test_unit_path_en_texto_es_un_error(self) -> None:
        event = self.valid(payload={"source_id": SOURCE_ID, "unit_path": "1.a"})
        self.assertIn("unit_path_forma", self.codes(event))

    def test_unit_path_con_paso_vacio_es_un_error(self) -> None:
        event = self.valid(payload={"source_id": SOURCE_ID, "unit_path": ["1", ""]})
        self.assertIn("unit_path_item", self.codes(event))

    def test_unit_path_no_entera_es_un_aviso(self) -> None:
        event = self.valid(payload={"source_id": SOURCE_ID, "unit_path": ["1", "letra rara"]})
        issues = inv.validate_event(event)
        errors, warnings = inv.split_issues(issues)
        self.assertEqual(errors, [])
        self.assertEqual([issue.code for issue in warnings], ["unit_path_item"])

    def test_un_apartado_sin_articulo_no_es_inventariable(self) -> None:
        event = self.valid(article=None)
        self.assertIn("unidad_sin_articulo", self.codes(event))

    def test_un_bloqueo_sin_precepto_no_es_inventariable_y_conserva_el_rastro(self) -> None:
        """Un bloqueo no inventaría: puede declarar la unidad que no supo leer, con su referencia."""
        event = self.valid(
            article=None,
            payload={
                "source_id": SOURCE_ID,
                "unit_path": ["1"],
                "accion": "bloqueo",
                "unidad_original": "art. 24.1",
            },
        )
        issues = inv.validate_event(event)
        self.assertEqual([issue.code for issue in issues if issue.level == inv.ERROR], [], issues)
        self.assertIn("unidad_sin_articulo_en_bloqueo", [issue.code for issue in issues])

    def test_un_bloqueo_sin_precepto_ni_rastro_es_error(self) -> None:
        event = self.valid(
            article=None,
            payload={"source_id": SOURCE_ID, "unit_path": ["1"], "accion": "bloqueo"},
        )
        self.assertIn("bloqueo_sin_rastro", self.codes(event))

    def test_un_bloqueo_que_no_se_puede_auditar_es_error(self) -> None:
        event = self.valid(
            article=None,
            evidence=[],
            payload={"source_id": SOURCE_ID, "unit_path": [], "accion": "bloqueo"},
        )
        self.assertIn("bloqueo_sin_evidencia", self.codes(event))

    def test_la_exencion_del_bloqueo_no_ampara_a_un_evento_inventariable(self) -> None:
        event = self.valid(
            article=None,
            payload={
                "source_id": SOURCE_ID,
                "unit_path": ["1"],
                "accion": "tarea",
                "unidad_original": "art. 24.1",
            },
        )
        self.assertIn("unidad_sin_articulo", self.codes(event))

    def test_falta_source_id(self) -> None:
        event = self.valid(payload={"unit_path": []})
        self.assertIn("payload_ausente", self.codes(event))

    def test_source_id_vacio_es_error(self) -> None:
        event = self.valid(payload={"source_id": "  ", "unit_path": []})
        self.assertIn("source_id_forma", self.codes(event))

    def test_falta_alguna_clave_del_contrato(self) -> None:
        for key in inv.REQUIRED_KEYS:
            event = self.valid()
            del event[key]
            self.assertIn("campo_ausente", [issue.code for issue in inv.validate_event(event)], key)

    def test_clave_desconocida_es_aviso(self) -> None:
        event = self.valid(extra="x")
        errors, warnings = inv.split_issues(inv.validate_event(event))
        self.assertEqual(errors, [])
        self.assertIn("campo_desconocido", [issue.code for issue in warnings])

    def test_review_required_tiene_que_ser_bool(self) -> None:
        self.assertIn("review_no_bool", self.codes(self.valid(review_required="sí")))

    def test_tax_year_rango_y_tipo(self) -> None:
        self.assertIn("tax_year_rango", self.codes(self.valid(tax_year=1800)))
        self.assertIn("tax_year_forma", self.codes(self.valid(tax_year="2026")))
        self.assertIn("tax_year_forma", self.codes(self.valid(tax_year=True)))

    def test_commit_forma(self) -> None:
        self.assertIn("commit_forma", self.codes(self.valid(source_commit="abc")))
        self.assertIn("commit_forma", self.codes(self.valid(source_commit=COMMIT.upper())))

    def test_boe_id_con_forma_rara_es_aviso_no_error(self) -> None:
        errors, warnings = inv.split_issues(inv.validate_event(self.valid(boe_id="LIRPF")))
        self.assertEqual(errors, [])
        self.assertEqual([issue.code for issue in warnings], ["boe_id_forma"])

    def test_article_con_forma_rara_es_aviso(self) -> None:
        errors, warnings = inv.split_issues(inv.validate_event(self.valid(article="artículo 24")))
        self.assertEqual(errors, [])
        self.assertEqual([issue.code for issue in warnings], ["article_forma"])

    def test_evidence_no_lista_y_elementos_vacios(self) -> None:
        self.assertIn("evidence_forma", self.codes(self.valid(evidence="sources/a.md")))
        self.assertIn("evidence_item", self.codes(self.valid(evidence=[""])))
        self.assertIn("sin_evidencia", self.codes(self.valid(evidence=[])))

    def test_payload_no_objeto(self) -> None:
        self.assertIn("payload_forma", self.codes(self.valid(payload=["source_id"])))

    def test_stage_si_esta_tiene_que_ser_cadena(self) -> None:
        event = self.valid(payload={"source_id": SOURCE_ID, "unit_path": [], "stage": 3})
        self.assertIn("stage_forma", self.codes(event))

    def test_validate_events_exige_lista(self) -> None:
        issues = inv.validate_events({"kind": inv.EVENT_KIND})
        self.assertEqual([issue.code for issue in issues], ["eventos_no_lista"])

    def test_validate_events_numera_los_eventos_rotos(self) -> None:
        issues = inv.validate_events([self.valid(), {"kind": "otra"}])
        self.assertTrue(any(issue.index == 1 for issue in issues))
        self.assertTrue(any("evento[1]" in issue.render() for issue in issues))


class LineKindTests(unittest.TestCase):
    """La línea tiene un `kind` por componente y uno genérico para semillas y cierre."""

    def event(self, **overrides) -> dict:
        event = {
            "kind": "inv_vigencia",
            "boe_id": BOE_ID,
            "article": "art-684-2",
            "tax_year": 2026,
            "source_commit": COMMIT,
            "evidence": ["sources/a.md:974"],
            "review_required": False,
            "payload": {"source_id": SOURCE_ID, "unit_path": ["1"]},
        }
        event.update(overrides)
        if isinstance(overrides.get("payload"), dict):
            event["payload"] = overrides["payload"]
        return event

    def test_cada_componente_tiene_su_kind(self) -> None:
        for stage in inv.STAGES:
            with self.subTest(stage=stage):
                self.assertEqual(inv.validate_event(self.event(kind=f"inv_{stage}")), [])

    def test_el_kind_generico_sigue_siendo_valido(self) -> None:
        self.assertEqual(inv.validate_event(self.event(kind=inv.EVENT_KIND)), [])

    def test_un_kind_que_no_es_de_la_linea_es_error(self) -> None:
        issues = inv.validate_event(self.event(kind="vigencia"))
        self.assertIn("kind_ajeno", [issue.code for issue in issues])

    def test_los_identificadores_completos_no_llevan_aviso(self) -> None:
        for article in ("art-24", "art-684-2", "da-61", "dt-18", "dd-12", "df-3"):
            with self.subTest(article=article):
                self.assertEqual(inv.validate_event(self.event(article=article)), [])

    def test_source_id_nulo_es_aviso_y_no_error(self) -> None:
        errors, warnings = inv.split_issues(
            inv.validate_event(self.event(payload={"source_id": None, "unit_path": ["1"]}))
        )
        self.assertEqual(errors, [])
        self.assertEqual([issue.code for issue in warnings], ["source_id_null"])

    def test_la_etapa_se_lee_del_kind_y_no_del_payload(self) -> None:
        self.assertEqual(inv.event_stage({"kind": "inv_inventario"}), "inventario")
        self.assertEqual(inv.event_stage({"kind": inv.EVENT_KIND, "payload": {"stage": "semilla"}}), "semilla")
        self.assertEqual(inv.event_stage({"kind": inv.EVENT_KIND, "payload": {}}), "integracion")
        self.assertIsNone(inv.event_stage({"kind": "vigencia"}))


class CanonicalTests(unittest.TestCase):
    """Huellas y regla de las dos lecturas del retorno."""

    def test_huella_no_depende_del_orden(self) -> None:
        a = {"kind": inv.EVENT_KIND, "n": 1}
        b = {"kind": inv.EVENT_KIND, "n": 2}
        self.assertEqual(inv.digest([a, b]), inv.digest([b, a]))

    def test_dos_eventos_distintos_tienen_huellas_distintas(self) -> None:
        self.assertNotEqual(inv.canonical({"a": 1}), inv.canonical({"a": 2}))

    def test_la_huella_no_materializa_la_historia(self) -> None:
        """Se puede hashear un iterable de un solo uso: no se ordena ni se une el corpus."""

        eventos = [{"kind": inv.EVENT_KIND, "n": n} for n in range(5)]
        self.assertEqual(inv.digest(iter(eventos)), inv.digest(eventos))
        self.assertEqual(len(inv.digest(eventos)), 64)
        self.assertTrue(all(character in "0123456789abcdef" for character in inv.digest(eventos)))

    def test_la_huella_cambia_si_cambia_un_solo_evento(self) -> None:
        base = [{"kind": inv.EVENT_KIND, "n": n} for n in range(20)]
        cambiado = base + [{"kind": inv.EVENT_KIND, "n": 99}]
        self.assertNotEqual(inv.digest(base), inv.digest(cambiado))

    def test_lectura_propia_devuelve_todo(self) -> None:
        entrada = [{"kind": inv.EVENT_KIND, "n": 1}]
        salida = [{"kind": inv.EVENT_KIND, "n": 2}]
        añadidos, lectura = inv.new_events(entrada, salida)
        self.assertEqual(lectura, "propia")
        self.assertEqual(añadidos, salida)

    def test_lectura_acumulada_devuelve_solo_la_cola(self) -> None:
        entrada = [{"kind": inv.EVENT_KIND, "n": 1}]
        salida = entrada + [{"kind": inv.EVENT_KIND, "n": 2}]
        añadidos, lectura = inv.new_events(entrada, salida)
        self.assertEqual(lectura, "acumulada")
        self.assertEqual(añadidos, [{"kind": inv.EVENT_KIND, "n": 2}])

    def test_salida_que_no_es_lista(self) -> None:
        añadidos, lectura = inv.new_events([], {"kind": inv.EVENT_KIND})
        self.assertEqual((añadidos, lectura), ([], "no_lista"))


class SeedTests(unittest.TestCase):
    """Las semillas salen del MANIFEST fijado; una fuente sin fijar no se disimula."""

    def test_semilla_con_fuente_fijada(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_manifest(root)
            seeds, problems = inv.manifest_seeds(root)
        self.assertEqual(problems, [])
        self.assertEqual(len(seeds), 1)
        seed = seeds[0]
        self.assertEqual(inv.validate_event(seed), [])
        self.assertEqual(seed["payload"]["source_id"], SOURCE_ID)
        self.assertEqual(seed["payload"]["unit_path"], [])
        self.assertEqual(seed["payload"]["stage"], "semilla")
        self.assertFalse(seed["review_required"])
        self.assertIn(SOURCE_REL, seed["evidence"])
        self.assertIn(f"sha256:{SOURCE_ID}:{SHA256}", seed["evidence"])

    def test_fuente_que_no_esta_en_disco_pide_revision(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_manifest(
                root,
                norms=[
                    {
                        "id": SOURCE_ID,
                        "boe_id": BOE_ID,
                        "local_path": "sources/no-existe.md",
                        "sha256": SHA256,
                        "commit": COMMIT,
                        "tax_year": 2026,
                    }
                ],
            )
            seeds, problems = inv.manifest_seeds(root)
        self.assertTrue(seeds[0]["review_required"])
        self.assertEqual(seeds[0]["source_commit"], COMMIT)
        self.assertIn(f"falta:sources/no-existe.md", seeds[0]["evidence"])
        self.assertTrue(any("no existe" in problem for problem in problems))

    def test_sin_sha_ni_commit_pide_revision_y_no_inventa_source_commit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_manifest(root, norms=[{"id": SOURCE_ID, "boe_id": BOE_ID, "local_path": SOURCE_REL}])
            seeds, problems = inv.manifest_seeds(root)
        self.assertTrue(seeds[0]["review_required"])
        self.assertIsNone(seeds[0]["source_commit"])
        self.assertEqual(len(problems), 2)

    def test_el_filtro_de_fuentes_del_piloto(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_manifest(
                root,
                norms=[
                    {"id": "LIRPF_35_2006", "boe_id": BOE_ID, "local_path": SOURCE_REL,
                     "sha256": SHA256, "commit": COMMIT, "tax_year": 2026},
                    {"id": "RIRPF_439_2007", "boe_id": "BOE-A-2007-6820", "local_path": SOURCE_REL,
                     "sha256": SHA256, "commit": OTRO_COMMIT, "tax_year": 2026},
                ],
            )
            seeds, problems = inv.manifest_seeds(root, inv.IRPF_SOURCES)
            todas, _ = inv.manifest_seeds(root)
        self.assertEqual([seed["payload"]["source_id"] for seed in seeds], ["LIRPF_35_2006"])
        self.assertEqual(len(todas), 2)
        self.assertEqual(problems, [])

    def test_un_filtro_que_no_casa_no_recorre_el_corpus_y_devuelve_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_manifest(root)
            seeds, problems = inv.manifest_seeds(root, ("NO_EXISTE",))
        self.assertEqual(seeds, [])
        self.assertTrue(any("filtro" in problem and "NO_EXISTE" in problem for problem in problems))

    def test_filtro_mixto_devuelve_solo_validas_y_reporta_ausentes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_manifest(
                root,
                norms=[
                    {"id": "LIRPF_35_2006", "boe_id": BOE_ID, "local_path": SOURCE_REL,
                     "sha256": SHA256, "commit": COMMIT, "tax_year": 2026},
                    {"id": "RIRPF_439_2007", "boe_id": "BOE-A-2007-6820", "local_path": SOURCE_REL,
                     "sha256": SHA256, "commit": OTRO_COMMIT, "tax_year": 2026},
                ],
            )
            seeds, problems = inv.manifest_seeds(root, ("LIRPF_35_2006", "NO_EXISTE"))
            todas, prob_todas = inv.manifest_seeds(root, None)
        self.assertEqual([seed["payload"]["source_id"] for seed in seeds], ["LIRPF_35_2006"])
        self.assertTrue(any("NO_EXISTE" in problem for problem in problems))
        self.assertEqual(len(todas), 2)
        self.assertEqual(prob_todas, [])

    def test_semilla_de_manifest_seeds_en_extrae_solo_visita_las_pedidas(self) -> None:
        import lg_inv_extrae

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sources").mkdir(parents=True, exist_ok=True)
            txt_a = "# Ley A\n\n###### Artículo 1. Uno.\nTexto A.\n"
            txt_b = "# Ley B\n\n###### Artículo 2. Dos.\nTexto B.\n"
            (root / "sources" / "ley_a.md").write_text(txt_a, encoding="utf-8")
            (root / "sources" / "ley_b.md").write_text(txt_b, encoding="utf-8")
            write_manifest(
                root,
                norms=[
                    {"id": "LEY_A", "boe_id": BOE_ID, "local_path": "sources/ley_a.md",
                     "sha256": hashlib.sha256(txt_a.encode("utf-8")).hexdigest(), "commit": COMMIT, "tax_year": 2026},
                    {"id": "LEY_B", "boe_id": "BOE-A-2007-6820", "local_path": "sources/ley_b.md",
                     "sha256": hashlib.sha256(txt_b.encode("utf-8")).hexdigest(), "commit": OTRO_COMMIT, "tax_year": 2026},
                ],
            )
            seeds_una, prob_una = inv.manifest_seeds(root, ("LEY_A",))
            self.assertEqual(prob_una, [])
            visitadas: list[str] = []
            orig = lg_inv_extrae.ni.extract_source

            def wrapper(path: Path):
                visitadas.append(Path(path).relative_to(root).as_posix())
                return orig(path)

            lg_inv_extrae.ni.extract_source = wrapper
            try:
                lg_inv_extrae.run(root, seeds_una)
            finally:
                lg_inv_extrae.ni.extract_source = orig
            self.assertEqual(visitadas, ["sources/ley_a.md"])

    def test_manifiesto_ausente(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            seeds, problems = inv.manifest_seeds(Path(tmp))
        self.assertEqual(seeds, [])
        self.assertIn("MANIFEST.json", problems[0])

    def test_manifiesto_ilegible(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sources").mkdir()
            (root / "sources" / "MANIFEST.json").write_text("{", encoding="utf-8")
            seeds, problems = inv.manifest_seeds(root)
        self.assertEqual(seeds, [])
        self.assertIn("ilegible", problems[0])

    def test_un_fichero_tocado_no_es_la_fuente_que_fija_el_manifiesto(self) -> None:
        """El `sha256` del MANIFEST se comprueba con los bytes: un corpus tocado no es evidencia fijada."""

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_manifest(root)
            (root / SOURCE_REL).write_text(SOURCE_TEXT + "linea intrusa\n", encoding="utf-8")
            seeds, problems = inv.manifest_seeds(root)
        seed = seeds[0]
        self.assertTrue(seed["review_required"])
        fingerprint = seed["payload"]["fingerprint"]
        self.assertTrue(fingerprint["huella_rota"])
        self.assertEqual(fingerprint["sha256"], SHA256)
        self.assertNotEqual(fingerprint["sha256_calculado"], SHA256)
        roto = [item for item in seed["evidence"] if item.startswith("sha256_roto:")]
        self.assertEqual(len(roto), 1)
        self.assertIn(SHA256, roto[0])
        self.assertIn(fingerprint["sha256_calculado"], roto[0])
        self.assertTrue(any("no es el fichero que fija el MANIFEST" in problem for problem in problems))
        self.assertEqual(inv.huellas_rotas(seeds), [SOURCE_ID])

    def test_la_fuente_intacta_no_se_marca_como_rota(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_manifest(root)
            seeds, problems = inv.manifest_seeds(root)
        self.assertEqual(problems, [])
        fingerprint = seeds[0]["payload"]["fingerprint"]
        self.assertFalse(fingerprint["huella_rota"])
        self.assertEqual(fingerprint["sha256_calculado"], SHA256)
        self.assertEqual(inv.huellas_rotas(seeds), [])

    def test_sin_fichero_no_se_acusa_a_la_huella_de_estar_rota(self) -> None:
        """Un fichero que falta ya pide revisión: no se inventa además una huella rota."""

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_manifest(
                root,
                norms=[
                    {
                        "id": SOURCE_ID,
                        "boe_id": BOE_ID,
                        "local_path": "sources/no-existe.md",
                        "sha256": SHA256,
                        "commit": COMMIT,
                        "tax_year": 2026,
                    }
                ],
            )
            seeds, problems = inv.manifest_seeds(root)
        self.assertFalse(seeds[0]["payload"]["fingerprint"]["huella_rota"])
        self.assertIsNone(seeds[0]["payload"]["fingerprint"]["sha256_calculado"])
        self.assertEqual(inv.huellas_rotas(seeds), [])


class ContractTests(unittest.TestCase):
    """La puerta del contrato: presente, firmado, puro, con eventos válidos y CLI."""

    def check(self, source: str, kind: str = "inventario", *, extra: bool = False) -> inv.KindCheck:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_manifest(root)
            scripts = root / "scripts"
            scripts.mkdir()
            (scripts / f"inv_{kind}.py").write_text(source, encoding="utf-8")
            if extra:
                (scripts / "inv_clasifica.py").write_text(stub("clasifica"), encoding="utf-8")
            return inv.check_kind(root, kind, scripts)

    def test_componente_correcto(self) -> None:
        check = self.check(stub("inventario"))
        self.assertTrue(check.present)
        self.assertTrue(check.ok, check.errors)
        self.assertEqual(check.eventos, 3)

    def test_componente_ausente_es_pendiente(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_manifest(root)
            check = inv.check_kind(root, "scheduler", root / "scripts")
        self.assertFalse(check.present)
        self.assertFalse(check.ok)
        self.assertIn("falta", check.errors[0])

    def test_firma_con_un_solo_parametro(self) -> None:
        check = self.check('def run(root):\n    return []\n')
        self.assertFalse(check.ok)
        self.assertTrue(any("dos parámetros" in error or "posicional" in error for error in check.errors))

    def test_retorno_que_no_es_lista(self) -> None:
        check = self.check('def run(root, events):\n    return {"kind": "inv_integra"}\n')
        self.assertFalse(check.ok)
        self.assertTrue(any("debe devolver list" in error for error in check.errors))

    def test_componente_que_muta_la_entrada(self) -> None:
        check = self.check("def run(root, events):\n    events.append({'x': 1})\n    return []\n")
        self.assertFalse(check.ok)
        self.assertTrue(any("muta" in error for error in check.errors))

    def test_componente_que_revienta(self) -> None:
        check = self.check("def run(root, events):\n    raise RuntimeError('boom')\n")
        self.assertFalse(check.ok)
        self.assertTrue(any("RuntimeError" in error for error in check.errors))

    def test_evento_con_kind_ajeno(self) -> None:
        check = self.check(
            'def run(root, events):\n    return [{"kind": "inventario"}]\n'
        )
        self.assertFalse(check.ok)
        self.assertTrue(any("kind_ajeno" in error for error in check.errors))

    def test_evento_sin_unit_path_avisa_pero_no_rompe(self) -> None:
        """Ausente y lista vacía dicen lo mismo (artículo entero): no se tira la etapa por eso."""

        source = (
            "def run(root, events):\n"
            "    return [{'kind': 'inv_integra', 'boe_id': None, 'article': 'art-24', 'tax_year': 2026,\n"
            "             'source_commit': None, 'evidence': [], 'review_required': False,\n"
            "             'payload': {'source_id': 'LIRPF_35_2006'}}]\n"
        )
        check = self.check(source)
        self.assertTrue(check.ok, check.errors)
        self.assertTrue(any("unit_path_ausente" in warning for warning in check.warnings))

    def test_evento_sin_source_id_si_rompe(self) -> None:
        source = (
            "def run(root, events):\n"
            "    return [{'kind': 'inv_integra', 'boe_id': None, 'article': 'art-24', 'tax_year': 2026,\n"
            "             'source_commit': None, 'evidence': [], 'review_required': False,\n"
            "             'payload': {'unit_path': []}}]\n"
        )
        check = self.check(source)
        self.assertFalse(check.ok)
        self.assertTrue(any("payload_ausente" in error for error in check.errors))

    def test_declara_otro_kind(self) -> None:
        check = self.check('EVENT_KIND = "inventario"\ndef run(root, events):\n    return []\n')
        self.assertFalse(check.ok)
        self.assertTrue(any("inv_integra" in error for error in check.errors))

    def test_import_de_red_es_aviso(self) -> None:
        check = self.check(
            "import urllib.request\n\n\ndef run(root, events):\n    return []\n"
        )
        self.assertTrue(check.ok, check.errors)
        self.assertTrue(any("red" in warning for warning in check.warnings))

    def test_un_componente_con_dataclass_carga(self) -> None:
        """Regresión: sin registrar el módulo en `sys.modules`, `@dataclass` revienta al importar."""

        source = (
            "from __future__ import annotations\n"
            "from dataclasses import dataclass\n"
            "from pathlib import Path\n"
            "\n"
            "@dataclass\n"
            "class Unidad:\n"
            "    article: str\n"
            "\n"
            "def run(root, events):\n"
            "    unidad = Unidad('art-24')\n"
            "    return [{'kind': 'inv_inventario', 'boe_id': None, 'article': unidad.article,\n"
            "             'tax_year': 2026, 'source_commit': None, 'evidence': ['x'],\n"
            "             'review_required': False,\n"
            "             'payload': {'source_id': 'LIRPF_35_2006', 'unit_path': []}}]\n"
        )
        check = self.check(source)
        self.assertTrue(check.ok, check.errors)
        self.assertEqual(check.eventos, 1)

    def test_dos_cargas_del_mismo_componente_no_chocan(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_manifest(root)
            scripts = root / "scripts"
            scripts.mkdir()
            (scripts / "inv_xml.py").write_text(stub("xml"), encoding="utf-8")
            first, _, _ = inv.load_module(scripts, "xml")
            second, _, _ = inv.load_module(scripts, "xml")
        self.assertIsNotNone(first)
        self.assertIsNotNone(second)
        self.assertEqual(len(second.run(root, [])), 3)

    def test_sin_cli_es_aviso(self) -> None:
        check = self.check('if False:\n    pass\n\ndef run(root, events):\n    return []\n')
        self.assertTrue(check.ok, check.errors)

    def test_contrato_completo_e_incompleto(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            report = inv.check_contract(root, root / "scripts")
        self.assertEqual(report["pendientes"], [])
        self.assertEqual(report["incumplen"], [])
        self.assertEqual(report["estado"], "completo")

    def test_contrato_con_un_componente_roto(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml", "inventario"])
            (root / "scripts" / "inv_inventario.py").write_text(
                "def run(root, events):\n    return 'nada'\n", encoding="utf-8"
            )
            report = inv.check_contract(root, root / "scripts")
        self.assertIn("inventario", report["incumplen"])
        self.assertIn("extrae", report["pendientes"])
        self.assertEqual(report["estado"], "incompleto")

    def test_contrato_sin_ningun_componente(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_manifest(root)
            (root / "scripts").mkdir()
            report = inv.check_contract(root, root / "scripts")
        self.assertEqual(report["estado"], "ausente")
        self.assertEqual(report["pendientes"], list(inv.STAGES))

    def test_acepta_los_tres_nombres_de_fichero(self) -> None:
        for pattern in inv.MODULE_PATTERNS:
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                write_manifest(root)
                scripts = root / "scripts"
                scripts.mkdir()
                (scripts / pattern.format(kind="xml")).write_text(stub("xml"), encoding="utf-8")
                check = inv.check_kind(root, "xml", scripts)
            self.assertTrue(check.ok, (pattern, check.errors))


MUTANTE = '''\
"""Componente de prueba que muta el `payload` del primer evento y no devuelve nada."""

from pathlib import Path


def run(root: Path, events: list[dict]) -> list[dict]:
    if events:
        events[0].setdefault("payload", {})["unit_path"] = ["mutado"]
    return []
'''


class PipelineTests(unittest.TestCase):
    """El flujo: cadena, dos lecturas, deduplicación y estados que no se disimulan."""

    def test_flujo_completo_con_los_once_componentes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            report = run_fixture(root)
        self.assertEqual(report["estado"], "completo")
        self.assertEqual(report["pendientes"], [])
        self.assertEqual(len(report["etapas"]), len(inv.STAGES))
        self.assertTrue(all(stage["status"] == "ok" for stage in report["etapas"]))
        self.assertEqual(report["resumen"]["eventos"], 3 * len(inv.STAGES))

    def test_flujo_con_una_etapa_ausente_queda_incompleto(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml", "inventario"])
            report = run_fixture(root, ["xml", "extrae", "inventario"])
        self.assertEqual(report["estado"], "incompleto")
        self.assertIn("extrae", report["pendientes"])
        ausente = next(stage for stage in report["etapas"] if stage["kind"] == "extrae")
        self.assertEqual(ausente["status"], "ausente")

    def test_una_etapa_que_revienta_deja_el_flujo_fallido(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml", "extrae"])
            (root / "scripts" / "inv_extrae.py").write_text(
                "def run(root, events):\n    raise ValueError('roto')\n", encoding="utf-8"
            )
            report = run_fixture(root, ["xml", "extrae"])
        self.assertEqual(report["estado"], "fallido")
        self.assertIn("extrae", report["pendientes"])
        extrae = next(stage for stage in report["etapas"] if stage["kind"] == "extrae")
        self.assertTrue(any("ValueError" in error for error in extrae["errores"]))

    def test_una_etapa_que_devuelve_eventos_invalidos(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml", "extrae"])
            (root / "scripts" / "inv_extrae.py").write_text(
                "def run(root, events):\n    return [{'kind': 'inventario'}]\n", encoding="utf-8"
            )
            report = run_fixture(root, ["xml", "extrae"])
        self.assertEqual(report["estado"], "fallido")
        extrae = next(stage for stage in report["etapas"] if stage["kind"] == "extrae")
        self.assertEqual(extrae["status"], "invalido")

    def test_etapa_sin_run(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml"])
            (root / "scripts" / "inv_xml.py").write_text("X = 1\n", encoding="utf-8")
            report = run_fixture(root, ["xml"])
        self.assertEqual(report["estado"], "fallido")
        self.assertTrue(any("run" in error for error in report["etapas"][0]["errores"]))

    def test_lectura_acumulada_no_duplica_la_historia(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml", "extrae"], style="acumulada")
            report = run_fixture(root, ["xml", "extrae"])
        self.assertEqual(report["resumen"]["eventos"], 6)
        self.assertEqual([stage["lectura"] for stage in report["etapas"]], ["acumulada", "acumulada"])

    def test_deduplica_eventos_identicos_dentro_de_una_etapa(self) -> None:
        source = stub("xml").replace("    return _events()", "    return _events() + _events()")
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml"])
            (root / "scripts" / "inv_xml.py").write_text(source, encoding="utf-8")
            report = run_fixture(root, ["xml"])
        self.assertEqual(report["resumen"]["eventos"], 3)
        self.assertEqual(report["etapas"][0]["duplicados"], 3)
        self.assertTrue(any("no se duplican" in aviso for aviso in report["etapas"][0]["avisos"]))

    def test_la_entrada_no_se_muta_aunque_el_componente_lo_intente(self) -> None:
        source = (
            "def run(root, events):\n"
            "    events.append({'kind': 'inv_integra'})\n"
            "    return list(events)\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml"])
            (root / "scripts" / "inv_xml.py").write_text(source, encoding="utf-8")
            seeds, _ = inv.manifest_seeds(root)
            report = inv.run_pipeline(
                root, seeds, scripts_dir=root / "scripts", stages=["xml"], corpus_seeds=True
            )
        self.assertEqual(len(report["semillas"]), 1)
        self.assertTrue(any("muta" in aviso for aviso in report["etapas"][0]["avisos"]))
        self.assertEqual(report["estado"], "fallido")

    def test_las_semillas_no_entran_en_la_historia(self) -> None:
        """Una semilla es la entrada de la primera etapa, no un evento de inventario."""

        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml", "extrae"])
            seeds, _ = inv.manifest_seeds(root)
            report = inv.run_pipeline(
                root, seeds, scripts_dir=root / "scripts", stages=["xml", "extrae"], corpus_seeds=True
            )
        self.assertEqual(len(report["semillas"]), 1)
        self.assertEqual(report["resumen"]["eventos"], 6)
        self.assertNotIn("semilla", report["resumen"]["por_etapa"])
        self.assertEqual([stage["entrada"] for stage in report["etapas"]], [1, 3])

    def test_una_etapa_que_repite_la_entrada_no_mete_las_semillas_en_la_historia(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml"], style="acumulada")
            seeds, _ = inv.manifest_seeds(root)
            report = inv.run_pipeline(
                root, seeds, scripts_dir=root / "scripts", stages=["xml"], corpus_seeds=True
            )
        self.assertEqual(report["resumen"]["eventos"], 3)
        self.assertNotIn("semilla", report["resumen"]["por_etapa"])

    def test_orden_de_ejecucion_es_el_de_la_linea(self) -> None:
        orden: list[str] = []
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml", "extrae"])
            for kind in ("xml", "extrae"):
                (root / "scripts" / f"inv_{kind}.py").write_text(
                    "from pathlib import Path\n"
                    "def run(root, events):\n"
                    "    with Path(root, 'sources', 'orden.txt').open('a') as fh:\n"
                    f"        fh.write('{kind}\\n')\n"
                    "    return []\n",
                    encoding="utf-8",
                )
            run_fixture(root, ["xml", "extrae"])
            orden = (root / "sources" / "orden.txt").read_text(encoding="utf-8").split()
        self.assertEqual(orden[:2], ["xml", "extrae"])

    def test_un_aviso_de_evento_no_tumba_la_etapa(self) -> None:
        """Regresión: un `unit_path` con forma rara avisa y la etapa sigue en `ok`."""

        source = (
            "def run(root, events):\n"
            "    return [{'kind': 'inv_inventario', 'boe_id': None, 'article': 'art-24',\n"
            "             'tax_year': 2026, 'source_commit': None, 'evidence': ['x'],\n"
            "             'review_required': False,\n"
            "             'payload': {'source_id': 'LIRPF_35_2006', 'unit_path': ['letra rara']}}]\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml", "inventario"])
            (root / "scripts" / "inv_inventario.py").write_text(source, encoding="utf-8")
            report = run_fixture(root, ["xml", "inventario"])
        inventario = next(stage for stage in report["etapas"] if stage["kind"] == "inventario")
        self.assertEqual(report["estado"], "completo")
        self.assertEqual(inventario["status"], "ok")
        self.assertTrue(any("unit_path_item" in aviso for aviso in inventario["avisos"]), inventario["avisos"])

    def test_etapa_muda_es_aviso_y_sigue(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml", "extrae"])
            (root / "scripts" / "inv_extrae.py").write_text(
                "def run(root, events):\n    return []\n", encoding="utf-8"
            )
            report = run_fixture(root, ["xml", "extrae"])
        self.assertEqual(report["estado"], "completo")
        extrae = next(stage for stage in report["etapas"] if stage["kind"] == "extrae")
        self.assertEqual(extrae["status"], "ok")
        self.assertTrue(any("no añadió" in aviso for aviso in extrae["avisos"]))


SPY = '''\
"""Componente espía: deja en `vista-<etapa>.json` los `kind` que recibe y no emite nada."""

from __future__ import annotations

import json
from pathlib import Path


def run(root, events):
    kinds = sorted({event.get("kind") for event in events if isinstance(event, dict)})
    Path(root, "vista-@STAGE@.json").write_text(json.dumps(kinds), encoding="utf-8")
    return []
'''


class IdempotenciaDelFlujo(unittest.TestCase):
    """La doble pasada no puede realimentar el flujo con su propia salida."""

    def test_una_etapa_no_consume_los_hallazgos_de_si_misma_ni_de_las_de_despues(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            primera = run_fixture(root)
            self.assertTrue(any(event.get("kind") == "inv_scheduler" for event in primera["eventos"]))
            for stage in ("scheduler", "adversarial"):
                (root / "scripts" / f"inv_{stage}.py").write_text(
                    SPY.replace("@STAGE@", stage), encoding="utf-8"
                )
            inv.run_pipeline(
                root,
                primera["eventos"],
                scripts_dir=root / "scripts",
                stages=list(inv.STAGES),
            )
            vistas = {
                stage: json.loads((root / f"vista-{stage}.json").read_text(encoding="utf-8"))
                for stage in ("scheduler", "adversarial")
            }
        self.assertNotIn("inv_scheduler", vistas["scheduler"])
        self.assertNotIn("inv_adversarial", vistas["scheduler"])
        self.assertNotIn("inv_adversarial", vistas["adversarial"], "no se audita a sí misma")
        self.assertIn("inv_inventario", vistas["scheduler"], "lo anterior sí llega")

    def test_la_doble_pasada_no_crece_ni_cambia_la_huella(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            primera = run_fixture(root)
            segunda = inv.run_pipeline(
                root, primera["eventos"], scripts_dir=root / "scripts", stages=list(inv.STAGES)
            )
        self.assertEqual(segunda["resumen"]["huella"], primera["resumen"]["huella"])
        self.assertEqual(len(segunda["eventos"]), len(primera["eventos"]))
        self.assertEqual([stage["status"] for stage in segunda["etapas"]], ["ok"] * len(inv.STAGES))


class ConsumptionTests(unittest.TestCase):
    """Límites de consumo: tope de memoria explícito y RSS medido, sin efectos raros."""

    def test_sin_tope_no_toca_el_proceso(self) -> None:
        self.assertIsNone(inv.apply_memory_limit(None))
        self.assertIsNone(inv.apply_memory_limit(0))
        self.assertIsNone(inv.apply_memory_limit(-5))

    def test_el_rss_se_lee_del_proceso(self) -> None:
        rss = inv.current_rss_mb()
        self.assertIsNotNone(rss)
        self.assertGreater(rss, 0)

    def test_el_tope_por_defecto_es_tres_gib(self) -> None:
        self.assertEqual(inv.MAX_RSS_MB, 3072)


class _ResourceFalso:
    """`resource` de mentira: dice qué recurso se aceptó y con qué valores se llamó."""

    RLIMIT_AS = 9
    RLIMIT_DATA = 1
    RLIM_INFINITY = -1

    def __init__(self, *, falla: tuple[int, ...] = (), duro: int = -1) -> None:
        self.falla = falla
        self.duro = duro
        self.pedidos: list[tuple[int, int, int]] = []

    def getrlimit(self, numero: int) -> tuple[int, int]:
        return (self.duro, self.duro)

    def setrlimit(self, numero: int, valores: tuple[int, int]) -> None:
        if numero in self.falla:
            raise ValueError("current limit exceeds maximum limit")
        self.pedidos.append((numero, valores[0], valores[1]))


class TopeDeMemoriaTests(unittest.TestCase):
    """El tope duro se pide a la plataforma sin mentir: ni impide trabajar ni se da por puesto."""

    def test_usa_rlimit_as_cuando_la_plataforma_lo_admite(self) -> None:
        modulo = _ResourceFalso()
        problema = inv.apply_memory_limit(1024, modulo=modulo)
        self.assertIsNone(problema)
        self.assertEqual(modulo.pedidos, [(modulo.RLIMIT_AS, 1024 * 1024 * 1024, -1)])

    def test_cae_a_rlimit_data_si_as_no_vale(self) -> None:
        """macOS rechaza `RLIMIT_AS`: se prueba el siguiente recurso antes de rendirse."""

        modulo = _ResourceFalso(falla=(_ResourceFalso.RLIMIT_AS,))
        problema = inv.apply_memory_limit(512, modulo=modulo)
        self.assertIsNone(problema)
        self.assertEqual([numero for numero, _, _ in modulo.pedidos], [modulo.RLIMIT_DATA])

    def test_si_ningun_recurso_vale_devuelve_el_motivo(self) -> None:
        modulo = _ResourceFalso(falla=(_ResourceFalso.RLIMIT_AS, _ResourceFalso.RLIMIT_DATA))
        problema = inv.apply_memory_limit(3072, modulo=modulo)
        self.assertIsNotNone(problema)
        self.assertIn("3072 MB", problema)
        self.assertIn("RLIMIT_AS", problema)
        self.assertIn("RLIMIT_DATA", problema)
        self.assertEqual(modulo.pedidos, [])

    def test_nunca_pide_mas_que_el_maximo_duro(self) -> None:
        """Pedir por encima del máximo duro es lo que hace fallar a `setrlimit`."""

        modulo = _ResourceFalso(duro=1024 * 1024 * 1024)
        problema = inv.apply_memory_limit(3072, modulo=modulo)
        self.assertIsNone(problema)
        self.assertEqual(modulo.pedidos, [(modulo.RLIMIT_AS, 1024 * 1024 * 1024, 1024 * 1024 * 1024)])

    def test_sin_tope_no_se_pide_nada(self) -> None:
        modulo = _ResourceFalso()
        self.assertIsNone(inv.apply_memory_limit(None, modulo=modulo))
        self.assertEqual(modulo.pedidos, [])

    def test_el_informe_publica_si_el_tope_quedo_puesto(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            sin_tope = inv.run_pipeline(
                root, [], scripts_dir=root / "scripts", stages=["xml"], max_rss_mb=None
            )
            with mock.patch.object(inv, "apply_memory_limit", return_value="sin `RLIMIT_AS`"):
                sin_tope_duro = inv.run_pipeline(
                    root, [], scripts_dir=root / "scripts", stages=["xml"], max_rss_mb=2048
                )
        self.assertTrue(sin_tope["tope_memoria"]["aplicado"])
        self.assertIsNone(sin_tope["tope_memoria"]["aviso"])
        self.assertFalse(sin_tope_duro["tope_memoria"]["aplicado"])
        self.assertEqual(sin_tope_duro["tope_memoria"]["pedido_mb"], 2048)
        self.assertEqual(sin_tope_duro["tope_memoria"]["aviso"], "sin `RLIMIT_AS`")
        self.assertEqual(sin_tope_duro["estado"], "completo", "un aviso no es un fallo")


class DeepCopyBoundaryTests(unittest.TestCase):
    """`run` copia en profundidad lo que le llega: el flujo interno no, y eso se nota aquí."""

    def test_run_no_deja_que_un_componente_mute_la_entrada_del_llamador(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = make_root(Path(tmp.name), stages=[])
        (root / "scripts" / "inv_xml.py").write_text(MUTANTE, encoding="utf-8")
        event = {
            "kind": inv.EVENT_KIND,
            "boe_id": BOE_ID,
            "article": "art-24",
            "tax_year": 2026,
            "source_commit": COMMIT,
            "evidence": [f"{SOURCE_REL}:1"],
            "review_required": False,
            "payload": {"source_id": SOURCE_ID, "unit_path": ["1"]},
        }
        inv.run(root, [event])
        self.assertEqual(event["payload"]["unit_path"], ["1"])


class InventoryTests(unittest.TestCase):
    """Filas del inventario y proyección a tareas, siempre deterministas."""

    def pipeline(self, **kwargs):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = make_root(Path(tmp.name), **kwargs)
        return inv.run_pipeline(root, [], scripts_dir=root / "scripts")

    def test_filas_por_norma_precepto_y_apartado(self) -> None:
        report = self.pipeline()
        rows = inv.inventory_rows(report["eventos"])
        self.assertEqual(len(rows), 3)
        claves = [inv.event_key_of(row) for row in rows]
        self.assertEqual(
            claves,
            [
                (SOURCE_ID, "art-24", ("1",)),
                (SOURCE_ID, "art-24", ("1", "a")),
                (SOURCE_ID, "art-25", ()),
            ],
        )

    def test_filas_fusionan_evidencia_y_piden_revision_si_cualquiera_lo_pide(self) -> None:
        event = {
            "kind": inv.EVENT_KIND,
            "boe_id": BOE_ID,
            "article": "art-24",
            "tax_year": 2026,
            "source_commit": COMMIT,
            "evidence": ["sources/a.md:1"],
            "review_required": True,
            "payload": {"source_id": SOURCE_ID, "unit_path": ["1"], "stage": "inventario"},
        }
        otro = json.loads(json.dumps(event))
        otro["evidence"] = ["sources/a.md:2"]
        otro["payload"]["stage"] = "faltantes"
        rows = inv.inventory_rows([event, otro])
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["evidence"], ["sources/a.md:1", "sources/a.md:2"])
        self.assertTrue(rows[0]["review_required"])
        self.assertEqual(rows[0]["etapas"], ["inventario", "faltantes"])

    def test_etapas_que_no_son_inventario_no_crean_filas(self) -> None:
        event = {
            "kind": inv.EVENT_KIND,
            "boe_id": None,
            "article": "art-24",
            "tax_year": None,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {"source_id": SOURCE_ID, "unit_path": ["1"], "stage": "vigencia"},
        }
        self.assertEqual(inv.inventory_rows([event]), [])

    def test_tareas_del_planner_son_estables_y_ordenadas(self) -> None:
        rows = inv.inventory_rows(self.pipeline()["eventos"])
        first = inv.planner_tasks(rows)
        second = inv.planner_tasks(list(reversed(rows)))
        self.assertEqual(first, second)
        self.assertEqual([task["id"] for task in first], ["PT-INV19-0001", "PT-INV19-0002", "PT-INV19-0003"])
        self.assertTrue(all(task["estado"] == "listo_para_planner" for task in first))
        self.assertEqual(first[0]["titulo"], f"{SOURCE_ID} art-24 1")

    def test_una_fila_con_revision_no_queda_lista_para_el_planner(self) -> None:
        rows = inv.inventory_rows(self.pipeline()["eventos"])
        rows[0]["review_required"] = True
        task = inv.planner_tasks(rows)[0]
        self.assertEqual(task["estado"], "pendiente_revision")

    def test_el_subconjunto_se_declara_y_no_se_presenta_como_el_corpus(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = make_root(Path(tmp.name))
        report = inv.run_pipeline(root, [], scripts_dir=root / "scripts", limit_events=1)
        self.assertEqual(report["alcance"], "subconjunto")
        self.assertTrue(report["recortado"])
        self.assertEqual(report["limite_eventos"], 1)
        # El tope es por etapa: la historia acumulada puede crecer hasta una entrega por etapa.
        self.assertLessEqual(len(report["eventos"]), len(report["etapas"]))
        for stage in report["etapas"]:
            self.assertLessEqual(stage["nuevos"], 1, stage["kind"])
        self.assertTrue(any(stage["descartados"] for stage in report["etapas"]))
        self.assertIsNotNone(report["rss_max_mb"])
        self.assertGreater(report["rss_max_mb"], 0)

    def test_el_piloto_recortado_no_sale_verde(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = make_root(Path(tmp.name))
        report = inv.run_pilot(root, write=False, max_events=1)
        self.assertFalse(report["ok"])
        self.assertEqual(report["alcance"], "subconjunto")
        self.assertTrue(any("subconjunto" in item for item in report["bloqueos"]))

    def test_el_flujo_completo_es_alcance_corpus(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = make_root(Path(tmp.name))
        report = inv.run_pipeline(root, [], scripts_dir=root / "scripts")
        self.assertEqual(report["alcance"], "corpus")
        self.assertFalse(report["recortado"])

    def test_tareas_de_t3_son_simuladas_y_no_se_envian(self) -> None:
        rows = inv.inventory_rows(self.pipeline()["eventos"])
        t3 = inv.t3_tasks(inv.planner_tasks(rows))
        self.assertEqual(len(t3), 3)
        self.assertTrue(all(row["estado"] == "no_enviada" for row in t3))
        self.assertTrue(all(row["destino"] == "simulado" for row in t3))
        self.assertEqual([row["planner_id"] for row in t3], ["PT-INV19-0001", "PT-INV19-0002", "PT-INV19-0003"])


def _row(**overrides) -> dict:
    """Fila de inventario completa, con lo mínimo para las pruebas de contrato."""

    row = {
        "source_id": SOURCE_ID,
        "boe_id": BOE_ID,
        "article": "art-24",
        "unit_path": ["1"],
        "tax_year": 2026,
        "source_commit": COMMIT,
        "etapas": ["inventario"],
        "evidence": [f"{SOURCE_REL}:1"],
        "review_required": False,
        "resoluble": True,
        "anclas": [f"{SOURCE_REL}:1"],
        "datos": {},
    }
    row.update(overrides)
    return row


class NormalizationTests(unittest.TestCase):
    """Lo derivado se declara y lo legítimo no se confunde con un error.

    Los cuatro hallazgos de `docs/lg_inv_adversarial.md` que tocan al integrador: `boe_id` que falta
    y el `MANIFEST` demuestra, evidencia sin `file:line` que se clasifica sin borrarse, artículos que
    el corpus no resuelve y dos versiones publicadas de la misma unidad.
    """

    def root(self) -> Path:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name) / "repo"
        root.mkdir(parents=True)
        write_manifest(root)
        return root

    def test_manifest_anchors_da_la_linea_de_cada_norma(self) -> None:
        root = self.root()
        anchors = inv.manifest_anchors(root)
        self.assertEqual(anchors[SOURCE_ID], "sources/MANIFEST.json:1")

    def test_normalize_event_completa_boe_id_y_ancla_y_lo_declara(self) -> None:
        root = self.root()
        event = {
            "kind": "inv_scopes",
            "boe_id": None,
            "article": "art-24",
            "tax_year": 2026,
            "source_commit": COMMIT,
            "evidence": ["boe:BOE-A-2006-20764"],
            "review_required": False,
            "payload": {"source_id": SOURCE_ID, "unit_path": ["1"]},
        }
        normalizado, campos = inv.normalize_event(event, root, inv.manifest_anchors(root))
        self.assertEqual(sorted(campos), ["ancla", "boe_id"])
        self.assertEqual(normalizado["boe_id"], BOE_ID)
        self.assertEqual(normalizado["payload"]["derivado"], {"boe_id": "MANIFEST"})
        self.assertIn("sources/MANIFEST.json:1", normalizado["evidence"])
        self.assertIn("boe:BOE-A-2006-20764", normalizado["evidence"])
        self.assertIsNone(event["boe_id"], "el original no se muta")

    def test_normalize_event_respeta_lo_que_ya_venia(self) -> None:
        root = self.root()
        event = {
            "kind": "inv_scopes",
            "boe_id": BOE_ID,
            "article": "art-24",
            "tax_year": 2026,
            "source_commit": COMMIT,
            "evidence": ["sources/MANIFEST.json:1"],
            "review_required": False,
            "payload": {"source_id": SOURCE_ID, "unit_path": []},
        }
        normalizado, campos = inv.normalize_event(event, root, inv.manifest_anchors(root))
        self.assertEqual(campos, [], "sin nada que derivar no se declara nada")
        self.assertNotIn("derivado", normalizado["payload"])
        self.assertEqual(normalizado["evidence"], ["sources/MANIFEST.json:1"])

    def test_classify_evidence_no_borra_la_prosa(self) -> None:
        root = self.root()
        buckets = inv.classify_evidence(
            [
                f"{SOURCE_REL}:1",
                "sources/MANIFEST.json:1",
                "boe:BOE-A-2006-20764",
                "MANIFEST › LIRPF_35_2006",
                "sources/inexistente.md:9",
            ],
            root,
        )
        self.assertEqual(buckets["fijada"], [f"{SOURCE_REL}:1"])
        self.assertEqual(buckets["manifest"], ["sources/MANIFEST.json:1"])
        self.assertEqual(buckets["estructurada"], ["boe:BOE-A-2006-20764"])
        self.assertEqual(
            buckets["prosa"],
            ["MANIFEST › LIRPF_35_2006", "sources/inexistente.md:9"],
            "una ruta que no existe no es un ancla",
        )

    def test_un_articulo_que_el_corpus_no_resuelve_no_es_resoluble(self) -> None:
        rows = inv.inventory_rows(
            [
                {
                    "kind": inv.EVENT_KIND,
                    "boe_id": BOE_ID,
                    "article": "dd-?",
                    "tax_year": 2026,
                    "source_commit": COMMIT,
                    "evidence": [f"{SOURCE_REL}:1"],
                    "review_required": False,
                    "payload": {"source_id": SOURCE_ID, "unit_path": [], "stage": "inventario"},
                }
            ]
        )
        self.assertFalse(rows[0]["resoluble"])
        task = inv.planner_tasks(
            [dict(rows[0], unit_path=[], resoluble=False, anclas=[f"{SOURCE_REL}:1"])]
        )[0]
        self.assertEqual(task["estado"], "pendiente_revision")

    def test_una_fila_sin_ancla_no_queda_lista_para_el_planner(self) -> None:
        task = inv.planner_tasks([_row(anclas=[])])[0]
        self.assertEqual(task["estado"], "pendiente_revision")

    def test_normalize_unit_path_une_el_ordinal_partido(self) -> None:
        unido, cambio = inv.normalize_unit_path(["3", "ª"])
        self.assertTrue(cambio)
        self.assertEqual(unido, ["3.ª"])
        self.assertEqual(inv.normalize_unit_path(["1", "a"]), (["1", "a"], False))
        self.assertEqual(inv.normalize_unit_path([]), ([], False))

    def test_normalize_event_declara_el_ordinal_unido(self) -> None:
        root = self.root()
        event = {
            "kind": "inv_remisiones",
            "boe_id": BOE_ID,
            "article": "art-24",
            "tax_year": 2026,
            "source_commit": COMMIT,
            "evidence": ["sources/MANIFEST.json:1"],
            "review_required": False,
            "payload": {"source_id": SOURCE_ID, "unit_path": ["3", "ª"]},
        }
        normalizado, campos = inv.normalize_event(event, root, inv.manifest_anchors(root))
        self.assertEqual(campos, ["unit_path"])
        self.assertEqual(normalizado["payload"]["unit_path"], ["3.ª"])
        self.assertEqual(normalizado["payload"]["derivado"], {"unit_path": "ordinal"})

    def test_un_evento_sin_fuente_demostrada_no_llega_al_planner(self) -> None:
        rows = inv.inventory_rows(
            [
                {
                    "kind": inv.EVENT_KIND,
                    "boe_id": None,
                    "article": "art-24",
                    "tax_year": 2026,
                    "source_commit": None,
                    "evidence": ["sources/MANIFEST.json:1"],
                    "review_required": False,
                    "payload": {"source_id": None, "unit_path": ["1"], "stage": "inventario"},
                }
            ]
        )
        self.assertFalse(rows[0]["resoluble"])
        task = inv.planner_tasks(rows)[0]
        self.assertEqual(task["estado"], "pendiente_revision")

    def test_unit_re_acepta_los_apartados_reales_del_corpus(self) -> None:
        for unit in ("1", "20", "3.ª", "3.º", "ª", "a", "bis", "sexies", "septies"):
            self.assertTrue(inv.UNIT_RE.match(unit), unit)
        self.assertFalse(inv.UNIT_RE.match("apartado tercero"))

    def test_dos_versiones_publicadas_son_legitimas_si_cada_una_tiene_ancla(self) -> None:
        rows = [
            _row(source_id="LIRPF_35_2006", source_commit=COMMIT),
            _row(
                source_id="LIRPF_35_2006_PRE2027_A",
                source_commit=OTRO_COMMIT,
                evidence=["sources/b.md:1"],
                anclas=["sources/b.md:1"],
            ),
        ]
        conflicts = inv.version_conflicts(rows)
        self.assertEqual(conflicts["errores"], [])
        self.assertEqual(len(conflicts["legitimas"]), 1)
        self.assertEqual(
            conflicts["legitimas"][0]["commits"], sorted([COMMIT, OTRO_COMMIT])
        )
        self.assertEqual(conflicts["legitimas"][0]["clase"], "legitima")

    def test_el_mismo_source_id_con_dos_commits_es_un_error(self) -> None:
        rows = [
            _row(source_commit=COMMIT),
            _row(source_commit=OTRO_COMMIT),
        ]
        conflicts = inv.version_conflicts(rows)
        self.assertEqual(conflicts["legitimas"], [])
        self.assertEqual(len(conflicts["errores"]), 1)
        self.assertEqual(conflicts["errores"][0]["motivo"], "un mismo `source_id` con dos commits")

    def test_una_version_sin_ancla_no_se_da_por_buena(self) -> None:
        rows = [
            _row(source_commit=COMMIT),
            _row(source_id="LIRPF_35_2006_PRE2027_A", source_commit=OTRO_COMMIT, anclas=[]),
        ]
        conflicts = inv.version_conflicts(rows)
        self.assertEqual(conflicts["legitimas"], [])
        self.assertEqual(conflicts["errores"][0]["motivo"], "una versión sin ancla rastreable")


class PilotTests(unittest.TestCase):
    """El piloto: completo, determinista, idempotente y con el caso negativo cazado."""

    def test_piloto_cierra_con_los_once_componentes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            report = inv.run_pilot(root, write=True)
            # Los informes se comprueban dentro del temporal: fuera ya no existen.
            self.assertTrue(Path(report["root"], "_target", "inv19", "planner.json").is_file())
        self.assertTrue(report["ok"], report)
        self.assertEqual(report["estado"], "completo")
        self.assertEqual(report["inventario"]["filas"], 3)
        self.assertEqual(report["planner"]["tareas"], 3)
        self.assertEqual(report["t3"]["tareas"], 3)
        self.assertEqual(report["t3"]["enviadas"], 0)
        self.assertTrue(report["doble_pasada"]["estable"])
        self.assertTrue(report["doble_pasada"]["determinista"])
        self.assertEqual(report["inventario"]["duplicados"], 0)
        self.assertTrue(report["negativo"]["detectado"])
        self.assertTrue(report["comprobaciones"]["sin_falso_verde"], report["comprobaciones"])
        self.assertGreater(report["comprobaciones"]["tareas_del_planner"], 0)
        self.assertEqual(report["comprobaciones"]["semillas_con_huella_rota"], 0)

    def test_piloto_sin_componentes_queda_pendiente_y_no_inventa_tareas(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            root.mkdir()
            write_manifest(root)
            (root / "scripts").mkdir()
            report = inv.run_pilot(root, write=False)
        self.assertFalse(report["ok"])
        self.assertEqual(report["estado"], "incompleto")
        self.assertEqual(report["planner"]["tareas"], 0)
        self.assertEqual(report["t3"]["tareas"], 0)
        self.assertEqual(report["pendientes"], list(inv.STAGES))
        self.assertNotIn("ficheros", report)

    def test_una_fuente_tocada_no_cierra_el_piloto_en_verde(self) -> None:
        """Un fichero que no es el del MANIFEST invalida la evidencia: ni tareas ni verde."""

        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            (root / SOURCE_REL).write_text(SOURCE_TEXT + "linea intrusa\n", encoding="utf-8")
            report = inv.run_pilot(root, write=False)
        self.assertFalse(report["ok"], report)
        self.assertNotEqual(report["estado"], "completo")
        self.assertEqual(report["comprobaciones"]["semillas_con_huella_rota"], 1)
        self.assertFalse(report["comprobaciones"]["sin_falso_verde"])
        self.assertEqual(report["planner"]["tareas"], 0)
        self.assertEqual(report["t3"]["tareas"], 0)
        self.assertTrue(any("MANIFEST" in bloqueo for bloqueo in report["bloqueos"]), report["bloqueos"])
        self.assertTrue(
            any("huella_rota" in pendiente for pendiente in report["pendientes"]), report["pendientes"]
        )

    def test_cero_tareas_no_es_un_verde(self) -> None:
        """Sin inventario ni tareas el piloto no puede cerrarse en verde, aunque no falle nada."""
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            for stage in inv.STAGES:
                (root / "scripts" / f"inv_{stage}.py").write_text(
                    "def run(root, events):\n    return []\n", encoding="utf-8"
                )
            report = inv.run_pilot(root, write=False)
        self.assertFalse(report["ok"])
        self.assertNotEqual(report["estado"], "completo")
        self.assertEqual(report["comprobaciones"]["filas_de_inventario"], 0)
        self.assertEqual(report["comprobaciones"]["tareas_del_planner"], 0)
        self.assertFalse(report["comprobaciones"]["sin_falso_verde"])

    def test_piloto_con_una_etapa_rota(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            (root / "scripts" / "inv_inventario.py").write_text(
                "def run(root, events):\n    raise RuntimeError('roto')\n", encoding="utf-8"
            )
            report = inv.run_pilot(root, write=False)
        self.assertFalse(report["ok"])
        self.assertEqual(report["estado"], "fallido")
        self.assertEqual(report["planner"]["tareas"], 0)

    def test_caso_negativo_caza_el_componente_roto(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_manifest(root)
            negative = inv.negative_case(root, Path(tmp) / "negativo")
        self.assertTrue(negative["detectado"])
        self.assertFalse(negative["inventario"]["ok"])
        errores = " ".join(negative["inventario"]["errores"])
        self.assertIn("muta", errores)
        self.assertIn("unit_path_forma", errores)
        self.assertTrue(negative["clasifica"]["ok"])

    def test_piloto_es_reproducible_en_dos_ejecuciones(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            first = inv.run_pilot(root, write=False)
            second = inv.run_pilot(root, write=False)
        self.assertEqual(first["resumen"]["huella"], second["resumen"]["huella"])
        self.assertEqual(first["doble_pasada"]["huella_repeticion"], second["doble_pasada"]["huella_repeticion"])
        self.assertEqual(first["inventario"]["filas"], second["inventario"]["filas"])


class ReportTests(unittest.TestCase):
    """Los informes se renderizan sin romperse y dicen lo que hay."""

    def test_markdown_del_flujo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml"])
            report = run_fixture(root, ["xml", "extrae"])
            text = inv.render_markdown(report)
        self.assertIn("Flujo INV19", text)
        self.assertIn("incompleto", text)
        self.assertIn("xml", text)

    def test_markdown_del_contrato(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml"])
            report = inv.check_contract(root, root / "scripts")
            text = inv.render_contract_markdown(report)
        self.assertIn("Contrato INV19", text)
        self.assertIn("extrae", text)

    def test_markdown_del_piloto(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            report = inv.run_pilot(root, write=False)
            text = inv.render_markdown(report)
        self.assertIn("Piloto INV19", text)
        self.assertIn("Doble pasada", text)
        self.assertIn("Caso negativo detectado: sí", text)

    def test_la_clase_run_exige_revision_si_falta_algo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml"])
            events = inv.run(root, [])
        self.assertEqual(len(events), 3 + 1)
        closure = events[-1]
        errors, _ = inv.split_issues(inv.validate_event(closure))
        self.assertEqual(errors, [])
        self.assertTrue(closure["review_required"])
        self.assertEqual(closure["payload"]["stage"], "integracion")
        self.assertIn("extrae", closure["payload"]["data"]["pendientes"])

    def test_la_clase_run_sin_pendientes_no_exige_revision(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            events = inv.run(root, [])
        closure = events[-1]
        self.assertFalse(closure["review_required"])
        self.assertEqual(closure["payload"]["data"]["estado"], "completo")


class CliTests(unittest.TestCase):
    """La CLI devuelve los códigos que promete: 0, 1, 2 y 3."""

    def run_cli(self, argv: list[str]) -> tuple[int, str]:
        out = io.StringIO()
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = inv.main(argv)
        return code, out.getvalue() + err.getvalue()

    def test_contract_json_completo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            code, text = self.run_cli(["--root", str(root), "--scripts-dir", str(root / "scripts"), "contract", "--json"])
        self.assertEqual(code, 0)
        report = json.loads(text)
        self.assertEqual(report["estado"], "completo")

    def test_contract_con_pendientes_sale_3(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml"])
            code, _ = self.run_cli(["--root", str(root), "--scripts-dir", str(root / "scripts"), "contract", "--json"])
        self.assertEqual(code, 3)

    def test_contract_con_incumplimiento_sale_1(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml"])
            (root / "scripts" / "inv_xml.py").write_text(
                "def run(root):\n    return []\n", encoding="utf-8"
            )
            code, _ = self.run_cli(["--root", str(root), "--scripts-dir", str(root / "scripts"), "contract", "--json"])
        self.assertEqual(code, 1)

    def test_simulate_incompleto_sale_3_y_estricto_sale_1(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml"])
            base = ["--root", str(root), "--scripts-dir", str(root / "scripts"), "simulate", "--json"]
            code, text = self.run_cli(base)
            self.assertEqual(code, 3)
            self.assertEqual(json.loads(text)["estado"], "incompleto")
            code, _ = self.run_cli(base + ["--strict"])
        self.assertEqual(code, 1)

    def test_simulate_recortado_sale_3_y_lo_dice(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            code, text = self.run_cli(
                ["--root", str(root), "simulate", "--json", "--max-events", "1"]
            )
        self.assertEqual(code, 3)
        report = json.loads(text)
        self.assertEqual(report["alcance"], "subconjunto")
        self.assertTrue(report["recortado"])

    def test_simulate_recortado_y_estricto_sale_1(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            code, _ = self.run_cli(
                ["--root", str(root), "simulate", "--json", "--max-events", "1", "--strict"]
            )
        self.assertEqual(code, 1)

    def test_simulate_completo_sale_0(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            code, text = self.run_cli(["--root", str(root), "--scripts-dir", str(root / "scripts"), "simulate", "--json"])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(text)["estado"], "completo")

    def test_inventory_lista_las_filas(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            code, text = self.run_cli(
                ["--root", str(root), "--scripts-dir", str(root / "scripts"), "inventory", "--json"]
            )
        self.assertEqual(code, 0)
        payload = json.loads(text)
        self.assertEqual(payload["total"], 3)
        self.assertEqual(payload["filas"][0]["source_id"], SOURCE_ID)

    def test_pilot_sale_0_y_deja_los_ficheros(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            out = Path(tmp) / "piloto.json"
            code, text = self.run_cli(["--root", str(root), "pilot", "--json", "--out", str(out)])
            self.assertEqual(code, 0)
            self.assertTrue(out.is_file())
            self.assertTrue((root / "_target" / "inv19" / "t3_simulado.json").is_file())
            self.assertEqual(json.loads(out.read_text(encoding="utf-8"))["t3"]["enviadas"], 0)
        self.assertEqual(text.strip(), "")

    def test_pilot_incompleto_sale_3(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), stages=["xml"])
            code, _ = self.run_cli(["--root", str(root), "pilot", "--json", "--no-write"])
        self.assertEqual(code, 3)

    def test_report_de_un_informe_inexistente_sale_2(self) -> None:
        code, text = self.run_cli(["report", "--report", "/no/existe.json"])
        self.assertEqual(code, 2)
        self.assertIn("no existe", text)

    def test_report_renderiza_el_piloto(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp))
            path = Path(tmp) / "piloto.json"
            inv.run_pilot(root, workdir=Path(tmp) / "out")
            shutil_path = Path(tmp) / "out" / "piloto.json"
            text = shutil_path.read_text(encoding="utf-8")
            path.write_text(text, encoding="utf-8")
            code, rendered = self.run_cli(["report", "--report", str(path)])
        self.assertEqual(code, 0)
        self.assertIn("Piloto INV19", rendered)


class ScopeLaneTests(unittest.TestCase):
    """El alcance de la línea: misma puerta que LG19, familias separadas."""

    def test_la_linea_inv19_acepta_sus_ficheros(self) -> None:
        for rel in (
            "scripts/lg_inv_integra.py",
            "scripts/inv_xml.py",
            "scripts/inv_scheduler.py",
            "tests/normative/test_lg_inv_integra.py",
            "tests/normative/test_inv_extrae.py",
            "docs/lg_inv_integra.md",
            "docs/inv19_notas.md",
            "docs/ADR/057-linea-inv19-inventario.md",
            "scripts/lg_ci_r2.py",
            "scripts/check_repo.py",
            "scripts/normative_impact.py",
            ".github/workflows/inv19.yml",
        ):
            with self.subTest(rel=rel):
                self.assertTrue(lg_ci_r2.allowed(rel, "inv19"), rel)

    def test_la_linea_inv19_rechaza_lo_ajeno(self) -> None:
        for rel, needle in (
            ("sources/MANIFEST.json", "sources/"),
            ("src/lirpf/2026/tarifa.catala_en.md", "src/"),
            ("_target/inv19/piloto.json", "salida derivada"),
            ("clerk.toml", "no es un fichero"),
            ("docs/COVERAGE.md", "docs/"),
            (".github/workflows/ci.yml", "workflow"),
            ("scripts/lg_grafo.py", "no es un"),
            ("tests/normative/test_lg_grafo.py", "no es un"),
            ("docs/lg_grafo.md", "no es un"),
        ):
            with self.subTest(rel=rel):
                self.assertFalse(lg_ci_r2.allowed(rel, "inv19"), rel)
                self.assertIn(needle, lg_ci_r2.motif(rel, "inv19"))

    def test_el_alcance_inv19_admite_la_puerta_estatica_con_su_motivo(self) -> None:
        """`check_repo.py` entra solo por lo que la línea le pidió: no ser etapa de LG19."""

        self.assertTrue(lg_ci_r2.allowed("scripts/check_repo.py", "inv19"))
        motivos = dict(lg_ci_r2.ALLOWED_INV19)
        patron = next(pattern for pattern in motivos if "check_repo" in pattern)
        self.assertIn("lg_inv_*", motivos[patron])

    def test_lg19_sigue_siendo_estricta_con_las_familias_de_inv19(self) -> None:
        """Las dos líneas no se mezclan: `lg_inv_*` no entra en un cambio de LG19."""

        for rel in (
            "scripts/lg_inv_integra.py",
            "tests/normative/test_lg_inv_integra.py",
            "docs/lg_inv_integra.md",
        ):
            with self.subTest(rel=rel):
                self.assertFalse(lg_ci_r2.allowed(rel))
                self.assertIn("INV19", lg_ci_r2.motif(rel))

    def test_el_recibo_de_inv19_dice_su_linea_y_su_motivo(self) -> None:
        report = lg_ci_r2.receipt(
            ["scripts/inv_xml.py", "src/lirpf/2026/tarifa.catala_en.md"], "inv19"
        )
        self.assertEqual(report["linea"], "INV19")
        self.assertFalse(report["ok"])
        self.assertEqual(report["aceptados"], 1)
        self.assertIn("alcance INV19 rechazado", lg_ci_r2.render(report))
        self.assertIn("alcance LG19 OK", lg_ci_r2.render(lg_ci_r2.receipt(["scripts/lg_grafo.py"])))

    def test_cli_scope_linea_inv19(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            inside = Path(tmp) / "dentro.txt"
            inside.write_text("scripts/inv_xml.py\ndocs/lg_inv_integra.md\n", encoding="utf-8")
            outside = Path(tmp) / "fuera.txt"
            outside.write_text("scripts/inv_xml.py\nclerk.toml\n", encoding="utf-8")
            out = io.StringIO()
            with redirect_stdout(out):
                ok = lg_ci_r2.main(["scope", "--line", "inv19", "--from-file", str(inside), "--json"])
            self.assertEqual(ok, 0)
            report = json.loads(out.getvalue())
            self.assertEqual(report["linea"], "INV19")
            with redirect_stdout(io.StringIO()):
                ko = lg_ci_r2.main(["scope", "--line", "inv19", "--from-file", str(outside)])
            self.assertEqual(ko, 1)
            with redirect_stdout(io.StringIO()):
                default = lg_ci_r2.main(["scope", "--from-file", str(inside)])
            self.assertEqual(default, 1)

    def test_una_linea_desconocida_es_error_de_uso(self) -> None:
        with self.assertRaises(lg_ci_r2.UsageError):
            lg_ci_r2.allowed("scripts/inv_xml.py", "wave9")


class WorkflowTests(unittest.TestCase):
    """El workflow de la línea, leído como texto: sus invariantes no pueden volver atrás."""

    def setUp(self) -> None:
        self.path = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "inv19.yml"
        self.text = self.path.read_text(encoding="utf-8")

    def test_el_workflow_existe_y_es_de_solo_lectura(self) -> None:
        self.assertTrue(self.path.is_file())
        self.assertIn("permissions:", self.text)
        self.assertIn("contents: read", self.text)
        self.assertNotIn("contents: write", self.text)

    def test_el_alcance_lo_decide_la_lista_unica(self) -> None:
        self.assertIn("lg_ci_r2.py scope --line inv19", self.text)
        self.assertIn("origin/$base...HEAD", self.text)

    def test_la_base_es_la_punta_de_la_revision_lg19(self) -> None:
        self.assertIn("BASE_REF: feat/lg19-r2-revision", self.text)
        self.assertIn('base="main"', self.text)

    def test_el_piloto_y_sus_invariantes_son_la_puerta(self) -> None:
        for needle in (
            "lg_inv_integra.py pilot",
            "t3",
            "enviadas",
            "doble_pasada",
            "negativo",
            "git status --porcelain",
        ):
            with self.subTest(needle=needle):
                self.assertIn(needle, self.text)
        piloto = self.text.split("Piloto reproducible (inventario → Planner → T3 simulado)")[1]
        piloto = piloto.split("El piloto no ha tocado el repositorio")[0]
        self.assertIn("set -euo pipefail", piloto)
        self.assertNotIn("|| true", piloto)

    def test_la_severidad_distingue_rama_de_componente_de_integracion(self) -> None:
        self.assertIn("feat/inv19-integra", self.text)
        self.assertIn("STRICT", self.text)
        self.assertIn("feat/inv19-<componente>", self.text)


class RepoGateTests(unittest.TestCase):
    """`check_repo.py` no confunde una etapa INV19 con una séptima etapa de LG19."""

    def test_lg_inv_no_cuenta_como_etapa_de_lg19(self) -> None:
        import check_repo

        root = Path(__file__).resolve().parents[2]
        errors: list[str] = []
        warnings: list[str] = []
        check_repo.check_lg19_line(root, errors, warnings, strict=True)
        self.assertFalse(
            any("lg_inv_" in error for error in errors),
            [error for error in errors if "lg_inv_" in error],
        )

    def test_la_puerta_estatica_de_lg19_sigue_en_verde_en_este_repositorio(self) -> None:
        import subprocess

        root = Path(__file__).resolve().parents[2]
        result = subprocess.run(
            [sys.executable, str(root / "scripts" / "check_repo.py"), "--only-lg19"],
            cwd=str(root),
            capture_output=True,
            text=True,
            timeout=120,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
