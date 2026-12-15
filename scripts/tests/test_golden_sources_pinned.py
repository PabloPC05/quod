"""Puerta de las huellas de los golden AEAT (`tests/golden_aeat/`).

Un caso golden sin huella fijada es una transcripción sin fuente: la URL se puede citar sin haber
descargado nada y cambia sin que el caso se entere. Este fichero comprueba, para **todos** los casos
del directorio:

1. Que cada caso ancle sus cifras en algo con huella: `source_pin` (un documento de
   `golden_sources` en `sources/MANIFEST.json`) o `source_norm` (una norma de `norms`). Un caso
   nuevo sin ninguno de los dos hace fallar el test, que es el objetivo.
2. Que cada pin citado exista, declare el caso en su lista `cases` (la referencia es mutua, para que
   una huella no ampare un caso que no la cita y un caso no cite una huella que no lo respalda) y
   que el SHA-256 y el tamaño de los bytes guardados en `local_path` sean los declarados.
3. Que las normas citadas por `source_norm` estén fijadas y sus bytes casen con su `sha256`.
4. Que los candidatos bloqueados (`golden_blocked`) expliquen el motivo con un documento que exista.

Los dos últimos tests ejercitan al propio runner (`scripts/run_golden_aeat.py`) con casos sintéticos
en un directorio temporal: comprueban que rechaza un caso sin huella y que rechaza una huella que no
casa con los bytes, en vez de confiar en que lo haga.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import run_golden_aeat as runner  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
GOLDEN_DIR = REPO_ROOT / "tests" / "golden_aeat"
MANIFEST_PATH = REPO_ROOT / "sources" / "MANIFEST.json"

SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
PIN_ID_RE = re.compile(r"^[A-Z0-9_]+$")
RETRIEVED_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
SOURCE_KINDS = ("official_web_page", "official_pdf")


def load_manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def golden_cases() -> list[tuple[Path, dict]]:
    """Todos los casos del directorio, con un error explícito si no hay ninguno."""
    files = sorted(
        path for path in GOLDEN_DIR.glob("*.json") if not path.name.startswith("schema")
    )
    if not files:
        raise AssertionError(f"{GOLDEN_DIR} no tiene ningún caso `*.json`")
    return [(path, json.loads(path.read_text(encoding="utf-8"))) for path in files]


def pins_of(case: dict) -> list[str]:
    raw = case.get("source_pin")
    if raw is None:
        return []
    if isinstance(raw, str):
        return [raw]
    if isinstance(raw, list):
        return list(raw)
    raise AssertionError(f"`source_pin` con un tipo no admitido: {type(raw).__name__}")


def golden_sources(manifest: dict) -> dict[str, dict]:
    entries = manifest.get("golden_sources")
    if not isinstance(entries, list) or not entries:
        raise AssertionError("sources/MANIFEST.json no declara 'golden_sources'")
    return {entry["id"]: entry for entry in entries}


class GoldenPinnedSourcesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.manifest = load_manifest()
        self.pins = golden_sources(self.manifest)
        self.norms = {norm["id"]: norm for norm in self.manifest.get("norms", [])}

    def test_every_case_has_a_hashed_anchor(self) -> None:
        """Un caso sin `source_pin` ni `source_norm` no tiene huella fijada: falla aquí."""
        missing: list[str] = []
        for path, case in golden_cases():
            if not pins_of(case) and not case.get("source_norm"):
                missing.append(path.name)
        self.assertEqual(
            missing,
            [],
            "casos sin huella fijada (cita `source_pin` o `source_norm`): " + ", ".join(missing),
        )

    def test_pins_resolve_and_reference_is_mutual(self) -> None:
        for path, case in golden_cases():
            case_id = case["id"]
            for pin_id in pins_of(case):
                self.assertIn(pin_id, self.pins, f"{path.name}: pin {pin_id!r} inexistente")
                declared_cases = self.pins[pin_id].get("cases")
                self.assertIsInstance(
                    declared_cases, list, f"{pin_id}: tiene que declarar 'cases'"
                )
                self.assertIn(
                    case_id,
                    declared_cases,
                    f"{pin_id}: no declara que respalde el caso {case_id!r}",
                )

    def test_pin_bytes_match_declared_hash(self) -> None:
        for pin_id, entry in sorted(self.pins.items()):
            with self.subTest(pin=pin_id):
                self.assertTrue(PIN_ID_RE.match(pin_id), f"{pin_id}: id fuera de ^[A-Z0-9_]+$")
                self.assertIn(entry.get("source_kind"), SOURCE_KINDS, f"{pin_id}: source_kind")
                url = str(entry.get("source_url") or "")
                self.assertTrue(url.startswith("https://"), f"{pin_id}: source_url no es https")
                self.assertEqual(entry.get("http_status"), 200, f"{pin_id}: http_status")
                self.assertRegex(
                    str(entry.get("retrieved_at") or ""),
                    RETRIEVED_RE,
                    f"{pin_id}: retrieved_at en UTC `YYYY-MM-DDTHH:MM:SSZ`",
                )
                declared = str(entry.get("sha256") or "")
                self.assertTrue(SHA256_RE.match(declared), f"{pin_id}: sha256 de 64 hex")
                local = REPO_ROOT / str(entry.get("local_path") or "")
                self.assertTrue(local.is_file(), f"{pin_id}: falta {local}")
                data = local.read_bytes()
                self.assertEqual(
                    hashlib.sha256(data).hexdigest(),
                    declared,
                    f"{pin_id}: los bytes de {local} no casan con la huella fijada",
                )
                self.assertEqual(
                    entry.get("bytes"), len(data), f"{pin_id}: 'bytes' declarado != tamaño real"
                )

    def test_norm_anchors_are_pinned(self) -> None:
        for path, case in golden_cases():
            norm_id = case.get("source_norm")
            if norm_id is None:
                continue
            with self.subTest(case=case["id"]):
                self.assertIn(norm_id, self.norms, f"{path.name}: norma {norm_id!r} inexistente")
                norm = self.norms[norm_id]
                declared = str(norm.get("sha256") or "")
                self.assertTrue(SHA256_RE.match(declared), f"{norm_id}: sha256 de 64 hex")
                local = REPO_ROOT / str(norm.get("local_path") or "")
                self.assertTrue(local.is_file(), f"{norm_id}: falta {local}")
                self.assertEqual(
                    hashlib.sha256(local.read_bytes()).hexdigest(),
                    declared,
                    f"{norm_id}: los bytes de {local} no casan con su sha256",
                )
                if norm.get("tax_year") is not None:
                    self.assertEqual(
                        norm["tax_year"],
                        case["tax_year"],
                        f"{norm_id}: el texto fijado no es el del ejercicio del caso",
                    )

    def test_pins_declare_only_existing_cases(self) -> None:
        case_ids = {case["id"] for _, case in golden_cases()}
        for pin_id, entry in sorted(self.pins.items()):
            for case_id in entry.get("cases") or []:
                self.assertIn(case_id, case_ids, f"{pin_id}: cita un caso que no existe")

    def test_blocked_candidates_explain_why(self) -> None:
        blocked = self.manifest.get("golden_blocked")
        self.assertIsInstance(blocked, list, "sources/MANIFEST.json no declara 'golden_blocked'")
        for entry in blocked:
            with self.subTest(case=entry.get("id")):
                self.assertIn(entry.get("tax"), ("IRPF", "IS", "ISD"))
                reason = str(entry.get("reason") or "")
                self.assertGreater(len(reason.strip()), 40, "motivo del bloqueo demasiado corto")
                self.assertIn(
                    entry.get("documentation"),
                    self.pins,
                    "un candidato bloqueado tiene que citar el pin que documenta el bloqueo",
                )


class RunnerRequiresHashTest(unittest.TestCase):
    """El runner, no solo el test, se niega a ejecutar un caso sin huella."""

    def test_case_without_pin_or_norm_is_rejected(self) -> None:
        raw = {
            "id": "synthetic_case",
            "tax_year": 2026,
            "source_exercise": 2026,
            "source": "synthetic",
            "source_url": "https://example.invalid/case.html",
        }
        with self.assertRaises(runner.GoldenError) as caught:
            runner._check_provenance(
                raw, Path("tests/golden_aeat/synthetic.json"), None, tax_year=2026, case_id="synthetic_case"
            )
        self.assertIn("huella", str(caught.exception))

    def test_unknown_pin_is_rejected(self) -> None:
        raw = {
            "id": "synthetic_case",
            "tax_year": 2026,
            "source_exercise": 2026,
            "source": "synthetic",
            "source_pin": ["AEAT_DOES_NOT_EXIST"],
        }
        with self.assertRaises(runner.GoldenError) as caught:
            runner._check_provenance(
                raw, Path("tests/golden_aeat/synthetic.json"), None, tax_year=2026, case_id="synthetic_case"
            )
        self.assertIn("golden_sources", str(caught.exception))

    def test_pin_whose_bytes_do_not_match_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            document = Path(tmp) / "document.html"
            document.write_text("<html>otra versión del documento</html>", encoding="utf-8")
            manifest = {
                "norms": [],
                "golden_sources": [
                    {
                        "id": "AEAT_SYNTHETIC",
                        "local_path": str(document),
                        "sha256": hashlib.sha256("lo que se declaró".encode()).hexdigest(),
                        "bytes": len("lo que se declaró".encode()),
                        "cases": ["synthetic_case"],
                    }
                ],
            }
            manifest_path = Path(tmp) / "MANIFEST.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            saved_path = runner.MANIFEST_PATH
            saved_cache = runner._GOLDEN_SOURCES_CACHE
            runner.MANIFEST_PATH = manifest_path
            runner._GOLDEN_SOURCES_CACHE = None
            try:
                raw = {
                    "id": "synthetic_case",
                    "tax_year": 2026,
                    "source_exercise": 2026,
                    "source": "synthetic",
                    "source_pin": ["AEAT_SYNTHETIC"],
                }
                with self.assertRaises(runner.GoldenError) as caught:
                    runner._check_provenance(
                        raw,
                        Path("tests/golden_aeat/synthetic.json"),
                        None,
                        tax_year=2026,
                        case_id="synthetic_case",
                    )
                self.assertIn("no casan con la huella", str(caught.exception))
            finally:
                runner.MANIFEST_PATH = saved_path
                runner._GOLDEN_SOURCES_CACHE = saved_cache

    def test_pin_that_does_not_back_the_case_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            document = Path(tmp) / "document.html"
            payload = b"<html>documento</html>"
            document.write_bytes(payload)
            manifest = {
                "norms": [],
                "golden_sources": [
                    {
                        "id": "AEAT_SYNTHETIC",
                        "local_path": str(document),
                        "sha256": hashlib.sha256(payload).hexdigest(),
                        "bytes": len(payload),
                        "cases": ["otro_caso"],
                    }
                ],
            }
            manifest_path = Path(tmp) / "MANIFEST.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            saved_path = runner.MANIFEST_PATH
            saved_cache = runner._GOLDEN_SOURCES_CACHE
            runner.MANIFEST_PATH = manifest_path
            runner._GOLDEN_SOURCES_CACHE = None
            try:
                raw = {
                    "id": "synthetic_case",
                    "tax_year": 2026,
                    "source_exercise": 2026,
                    "source": "synthetic",
                    "source_pin": ["AEAT_SYNTHETIC"],
                }
                with self.assertRaises(runner.GoldenError) as caught:
                    runner._check_provenance(
                        raw,
                        Path("tests/golden_aeat/synthetic.json"),
                        None,
                        tax_year=2026,
                        case_id="synthetic_case",
                    )
                self.assertIn("no declara que respalde", str(caught.exception))
            finally:
                runner.MANIFEST_PATH = saved_path
                runner._GOLDEN_SOURCES_CACHE = saved_cache


if __name__ == "__main__":
    unittest.main()
