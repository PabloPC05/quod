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

La clase `RunnerThroughLoadCaseTest` ejercita al propio runner (`scripts/run_golden_aeat.py`) por su
ruta real de carga —`load_case`, no una comprobación suelta— con casos sintéticos en un árbol
temporal: comprueban que rechaza un caso sin huella, una huella que no casa con los bytes, una norma
cuyos bytes cambiaron, un `local_path` absoluto o que se sale del repositorio (también por enlace
simbólico), una entrada del manifiesto sin `id` y un `source_norm` que no es texto, en vez de confiar
en que lo haga. La sonda del `sha256` de la norma sustituido por 64 `f` se repite además sobre los
ficheros de verdad —el caso real y el `sources/MANIFEST.json` real, con su documento en su sitio—,
porque un árbol de juguete no demuestra que el caso publicado esté anclado.
"""

from __future__ import annotations

import hashlib
import html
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


def document_text(pin: dict) -> str:
    """Texto visible de un pin: sin etiquetas ni entidades, para poder buscar lo que el caso cita."""
    path = REPO_ROOT / str(pin.get("local_path") or "")
    raw = path.read_text(encoding="utf-8", errors="replace")
    raw = re.sub(r"(?is)<(script|style).*?</\1>", " ", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    return re.sub(r"\s+", " ", html.unescape(raw))


# Lo que una sección cita tiene que estar en los bytes del documento que el caso cita: un `id` no es
# una huella y una página de índice no es el texto del apartado que dice resumir. Cada entrada es
# (marca que busca la sección en `source_sections`, fragmentos que el documento tiene que contener).
CITED_TEXT = (
    ("fases 1.", ("Fase 1ª", "Fase 2ª", "Fase 3ª", "Fase 4ª")),
    ("arts. 63.1.2", ("63.1.2", "74.1.2")),
)


def unbacked_citations(case: dict, pins: dict[str, dict]) -> list[str]:
    """Secciones del caso cuya cita no aparece en el texto de ninguno de sus pines."""
    problems: list[str] = []
    sections = [s for s in case.get("source_sections") or [] if isinstance(s, str)]
    cited = pins_of(case)
    for needle, fragments in CITED_TEXT:
        for section in (s for s in sections if needle in s):
            if not cited:
                problems.append(f"la sección {section!r} no cita ningún pin")
                continue
            backed = any(
                all(fragment in document_text(pins[pin]) for fragment in fragments)
                for pin in cited
                if pin in pins
            )
            if not backed:
                problems.append(
                    f"la sección cita {needle!r} y ningún pin del caso contiene {fragments}"
                )
    return problems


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


_INDEX: runner.Index | None = None


def index() -> runner.Index:
    """Índice de `src/`, calculado una sola vez por proceso (tarda ~2 s)."""
    global _INDEX
    if _INDEX is None:
        _INDEX = runner.load_index()
    return _INDEX


def synthetic_case(**extra: object) -> dict:
    """Caso mínimo sintético: sin datos de nadie, solo lo que la procedencia necesita mirar."""
    raw: dict = {
        "id": "synthetic_case",
        "tax_year": 2026,
        "source_exercise": 2026,
        "source": "sintético",
        "inputs": {},
        "expected_boxes": {},
    }
    raw.update(extra)
    return raw


class RedirectedManifest:
    """Redirige solo `MANIFEST_PATH` del runner y deja `REPO_ROOT` en el repositorio de verdad.

    Sirve para las sondas sobre los ficheros reales: el manifiesto se copia y se manipula, pero el
    documento fijado sigue siendo el de `sources/`, así que lo que se mide es la comprobación de
    bytes del runner y no un árbol de juguete.
    """

    def __init__(self, path: Path) -> None:
        self.path = path
        self._saved: tuple[object, ...] = ()

    def __enter__(self) -> "RedirectedManifest":
        self._saved = (
            runner.MANIFEST_PATH,
            runner._MANIFEST_CACHE,
            runner._GOLDEN_SOURCES_CACHE,
        )
        runner.MANIFEST_PATH = self.path
        runner._MANIFEST_CACHE = None
        runner._GOLDEN_SOURCES_CACHE = None
        return self

    def __exit__(self, *_exception: object) -> bool:
        (
            runner.MANIFEST_PATH,
            runner._MANIFEST_CACHE,
            runner._GOLDEN_SOURCES_CACHE,
        ) = self._saved
        return False


class SandboxedTree:
    """Repositorio de juguete con su propio `sources/MANIFEST.json` y su propio `REPO_ROOT`.

    El runner exige que el `local_path` de una huella sea relativo y no se salga del árbol, así que
    una sonda no puede apuntar a un fichero suelto de `/tmp`: monta un árbol completo y redirige
    `REPO_ROOT`, `MANIFEST_PATH` y las dos cachés del runner mientras dura. Todo sintético.
    """

    def __init__(
        self,
        root: Path,
        *,
        norms: list[dict] | None = None,
        pins: list[dict] | None = None,
    ) -> None:
        self.root = root
        self.norms = list(norms or [])
        self.pins = list(pins or [])
        self._saved: tuple[object, ...] = ()

    # -- construcción del árbol, antes de entrar ---------------------------- #
    def write(self, relative: str, payload: bytes) -> None:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(payload)

    def entry(self, entry_id: str, relative: str, payload: bytes, **extra: object) -> dict:
        """Entrada de manifiesto con su documento escrito y la huella de esos bytes."""
        self.write(relative, payload)
        entry: dict = {
            "id": entry_id,
            "local_path": relative,
            "sha256": hashlib.sha256(payload).hexdigest(),
            "bytes": len(payload),
        }
        entry.update(extra)
        return entry

    def case(self, relative: str, raw: dict) -> Path:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(raw), encoding="utf-8")
        return path

    # -- redirección del runner -------------------------------------------- #
    def __enter__(self) -> "SandboxedTree":
        self._saved = (
            runner.REPO_ROOT,
            runner.MANIFEST_PATH,
            runner._MANIFEST_CACHE,
            runner._GOLDEN_SOURCES_CACHE,
        )
        manifest_path = self.root / "sources" / "MANIFEST.json"
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        manifest_path.write_text(
            json.dumps({"norms": self.norms, "golden_sources": self.pins}), encoding="utf-8"
        )
        runner.REPO_ROOT = self.root
        runner.MANIFEST_PATH = manifest_path
        runner._MANIFEST_CACHE = None
        runner._GOLDEN_SOURCES_CACHE = None
        return self

    def __exit__(self, *_exception: object) -> bool:
        (
            runner.REPO_ROOT,
            runner.MANIFEST_PATH,
            runner._MANIFEST_CACHE,
            runner._GOLDEN_SOURCES_CACHE,
        ) = self._saved
        return False


class RunnerThroughLoadCaseTest(unittest.TestCase):
    """El runner por su ruta real de carga (`load_case`), no por una comprobación suelta.

    Cada sonda escribe un caso en un árbol temporal y lo pasa por `load_case`, que es lo que ejecuta
    el programa: si una comprobación deja de cablearse en esa ruta, estos tests fallan aunque la
    función que la implementa siga existiendo.
    """

    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.base = Path(temporary.name)
        self.root = self.base / "repo"

    def tree(self, **kwargs: object) -> SandboxedTree:
        return SandboxedTree(self.root, **kwargs)

    def outside(self, payload: bytes) -> Path:
        """Documento fuera del árbol del repositorio, con los bytes pedidos."""
        path = self.base / "fuera" / "documento.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(payload)
        return path

    def assertRejected(self, case_path: Path, expected: str) -> str:
        # `index=None` a propósito: la procedencia se resuelve antes de tocar el índice, así que si
        # el caso llegara más lejos fallaría con `AttributeError` y el test se enteraría.
        with self.assertRaises(runner.GoldenError) as caught:
            runner.load_case(case_path, None)
        message = str(caught.exception)
        self.assertIn(expected, message)
        return message

    # -- lo que ya prometía el fichero -------------------------------------- #
    def test_case_without_hashed_anchor_is_rejected(self) -> None:
        with self.tree() as tree:
            path = tree.case(
                "tests/golden_aeat/caso.json",
                synthetic_case(source_url="https://example.invalid/caso.html"),
            )
            self.assertRejected(path, "no tiene huella fijada")

    def test_unknown_pin_is_rejected(self) -> None:
        with self.tree() as tree:
            path = tree.case(
                "tests/golden_aeat/caso.json", synthetic_case(source_pin=["AEAT_INEXISTENTE"])
            )
            self.assertRejected(path, "no está en 'golden_sources'")

    def test_pin_whose_bytes_changed_after_the_manifest_was_pinned_is_rejected(self) -> None:
        payload = b"<html>documento oficial</html>"
        tree = self.tree()
        tree.pins.append(
            tree.entry("AEAT_SINTETICO", "sources/golden_aeat/doc.html", payload, cases=["synthetic_case"])
        )
        tree.write("sources/golden_aeat/doc.html", b"<html>otra version del documento</html>")
        with tree:
            path = tree.case(
                "tests/golden_aeat/caso.json", synthetic_case(source_pin=["AEAT_SINTETICO"])
            )
            self.assertRejected(path, "no casan con la huella")

    def test_pin_that_does_not_back_the_case_is_rejected(self) -> None:
        tree = self.tree()
        tree.pins.append(
            tree.entry("AEAT_SINTETICO", "sources/golden_aeat/doc.html", b"<html>doc</html>", cases=["otro_caso"])
        )
        with tree:
            path = tree.case(
                "tests/golden_aeat/caso.json", synthetic_case(source_pin=["AEAT_SINTETICO"])
            )
            self.assertRejected(path, "no declara que respalde")

    # -- hallazgo 1: `source_norm` no verificaba bytes ----------------------- #
    def test_norm_whose_bytes_changed_after_the_manifest_was_pinned_is_rejected(self) -> None:
        tree = self.tree()
        tree.norms.append(
            tree.entry(
                "LIRPF_SINTETICA",
                "sources/sintetica/2026/norma.md",
                b"# texto fijado de la norma",
                tax_year=2026,
            )
        )
        tree.write("sources/sintetica/2026/norma.md", b"# texto cambiado")
        with tree:
            path = tree.case(
                "tests/golden_aeat/caso.json", synthetic_case(source_norm="LIRPF_SINTETICA")
            )
            message = self.assertRejected(path, "no casan con la huella")
            self.assertIn("LIRPF_SINTETICA", message)

    def test_norm_whose_bytes_match_gets_past_provenance(self) -> None:
        """Control positivo: con los bytes intactos el error ya es del contrato, no de la huella."""
        tree = self.tree()
        tree.norms.append(
            tree.entry(
                "LIRPF_SINTETICA",
                "sources/sintetica/2026/norma.md",
                b"# texto fijado de la norma",
                tax_year=2026,
            )
        )
        with tree:
            path = tree.case(
                "tests/golden_aeat/caso.json", synthetic_case(source_norm="LIRPF_SINTETICA")
            )
            self.assertRejected(path, "`inputs`")

    def test_source_norm_that_is_not_text_is_a_runner_error(self) -> None:
        """`source_norm` no textual no llega a buscar en el manifiesto: error del runner, no `TypeError`."""
        with self.tree() as tree:
            path = tree.case(
                "tests/golden_aeat/caso.json", synthetic_case(source_norm=["LIRPF_SINTETICA"])
            )
            message = self.assertRejected(path, "`source_norm` tiene que ser el `id`")
            self.assertIn("list", message)

    def test_norm_of_another_exercise_is_rejected(self) -> None:
        tree = self.tree()
        tree.norms.append(
            tree.entry(
                "LIRPF_SINTETICA",
                "sources/sintetica/2025/norma.md",
                b"# texto de otro ejercicio",
                tax_year=2025,
            )
        )
        with tree:
            path = tree.case(
                "tests/golden_aeat/caso.json", synthetic_case(source_norm="LIRPF_SINTETICA")
            )
            self.assertRejected(path, "fija el ejercicio")

    # -- hallazgo 2: `local_path` sin confinar ------------------------------ #
    def test_absolute_local_path_is_rejected(self) -> None:
        payload = b"# norma fuera del arbol"
        outside = self.outside(payload)
        tree = self.tree()
        tree.norms.append(
            {
                "id": "LIRPF_SINTETICA",
                "local_path": str(outside),
                "sha256": hashlib.sha256(payload).hexdigest(),
                "bytes": len(payload),
                "tax_year": 2026,
            }
        )
        with tree:
            path = tree.case(
                "tests/golden_aeat/caso.json", synthetic_case(source_norm="LIRPF_SINTETICA")
            )
            self.assertRejected(path, "relativo al repositorio")

    def test_local_path_that_escapes_the_tree_is_rejected(self) -> None:
        payload = b"# norma fuera del arbol"
        outside = self.outside(payload)
        tree = self.tree()
        tree.norms.append(
            {
                "id": "LIRPF_SINTETICA",
                "local_path": "../fuera/documento.md",
                "sha256": hashlib.sha256(payload).hexdigest(),
                "bytes": len(payload),
                "tax_year": 2026,
            }
        )
        with tree:
            path = tree.case(
                "tests/golden_aeat/caso.json", synthetic_case(source_norm="LIRPF_SINTETICA")
            )
            message = self.assertRejected(path, "se sale del repositorio")
            self.assertIn("../fuera/documento.md", message)
        self.assertTrue(outside.is_file())

    def test_symlink_to_a_document_outside_the_tree_is_rejected(self) -> None:
        """La huella casa, pero el documento real vive fuera: resolver antes de comparar lo delata."""
        payload = b"# norma fuera del arbol"
        outside = self.outside(payload)
        tree = self.tree()
        link = self.root / "sources" / "sintetica" / "2026" / "norma.md"
        link.parent.mkdir(parents=True, exist_ok=True)
        link.symlink_to(outside)
        tree.norms.append(
            {
                "id": "LIRPF_SINTETICA",
                "local_path": "sources/sintetica/2026/norma.md",
                "sha256": hashlib.sha256(payload).hexdigest(),
                "bytes": len(payload),
                "tax_year": 2026,
            }
        )
        with tree:
            path = tree.case(
                "tests/golden_aeat/caso.json", synthetic_case(source_norm="LIRPF_SINTETICA")
            )
            self.assertRejected(path, "se sale del repositorio")

    # -- hallazgo 4: entrada del manifiesto sin `id` ------------------------ #
    def test_manifest_entry_without_id_is_a_runner_error(self) -> None:
        """Sin `id` la respuesta es un `GoldenError` del runner, no un `KeyError` con traza."""
        payload = b"# documento"
        for key in ("norms", "golden_sources"):
            with self.subTest(key=key):
                self.root = self.base / f"repo_{key}"
                tree = self.tree()
                broken = tree.entry("SIN_ID", "sources/doc.md", payload, tax_year=2026)
                del broken["id"]
                if key == "norms":
                    tree.norms.append(broken)
                else:
                    tree.pins.append(broken)
                with tree:
                    anchor = (
                        synthetic_case(source_norm="SIN_ID")
                        if key == "norms"
                        else synthetic_case(source_pin=["SIN_ID"])
                    )
                    path = tree.case("tests/golden_aeat/caso.json", anchor)
                    with self.assertRaises(runner.GoldenError) as caught:
                        runner.load_case(path, None)
                    self.assertIn("no declara `id`", str(caught.exception))
                    self.assertIn(key, str(caught.exception))

    def test_manifest_with_invalid_json_is_a_runner_error(self) -> None:
        """Manifiesto corrupto: `GoldenError` con su motivo, no un `JSONDecodeError` con traza."""
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        manifest_path = Path(temporary.name) / "MANIFEST.json"
        manifest_path.write_text('{"norms": [,]}', encoding="utf-8")
        case_path = Path(temporary.name) / "caso.json"
        case_path.write_text(
            json.dumps(synthetic_case(source_norm="LIRPF_SINTETICA")), encoding="utf-8"
        )
        with RedirectedManifest(manifest_path):
            with self.assertRaises(runner.GoldenError) as caught:
                runner.load_case(case_path, None)
        self.assertIn("JSON inválido", str(caught.exception))

    def test_manifest_that_is_not_an_object_is_a_runner_error(self) -> None:
        """Raíz de lista: el manifiesto se rechaza con su motivo, no con un `AttributeError`."""
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        manifest_path = Path(temporary.name) / "MANIFEST.json"
        manifest_path.write_text(json.dumps([{"id": "LIRPF_SINTETICA"}]), encoding="utf-8")
        case_path = Path(temporary.name) / "caso.json"
        case_path.write_text(
            json.dumps(synthetic_case(source_norm="LIRPF_SINTETICA")), encoding="utf-8"
        )
        with RedirectedManifest(manifest_path):
            with self.assertRaises(runner.GoldenError) as caught:
                runner.load_case(case_path, None)
        self.assertIn("la raíz tiene que ser un objeto JSON", str(caught.exception))

    def test_duplicate_manifest_id_is_rejected(self) -> None:
        payload = b"# documento"
        tree = self.tree()
        tree.norms.append(
            tree.entry("LIRPF_SINTETICA", "sources/a/norma.md", payload, tax_year=2026)
        )
        tree.norms.append(
            tree.entry("LIRPF_SINTETICA", "sources/b/norma.md", payload, tax_year=2026)
        )
        with tree:
            path = tree.case(
                "tests/golden_aeat/caso.json", synthetic_case(source_norm="LIRPF_SINTETICA")
            )
            self.assertRejected(path, "repite el id")

    # -- hallazgo 3: el caso real con `source_norm` pasa por `load_case` ---- #
    def test_real_case_with_source_norm_loads_through_load_case(self) -> None:
        """El único caso del directorio anclado en una norma se carga entero, con sus bytes fijados."""
        runner._MANIFEST_CACHE = None
        runner._GOLDEN_SOURCES_CACHE = None
        case = runner.load_case(GOLDEN_DIR / "art57_minimo_personal.json", index())
        self.assertEqual(case.id, "aeat_2026_art57_contribuyente_76")
        self.assertEqual(case.tax_year, 2026)
        self.assertTrue(case.boxes)

    def test_real_case_rejects_a_norm_fingerprint_substituted_in_the_manifest(self) -> None:
        """La sonda del auditor, sobre los ficheros de verdad: 64 `f` en el `sha256` de la norma no pasan.

        No se monta un árbol sintético: se copia el `sources/MANIFEST.json` real, se sustituye la
        huella de la norma que cita `art57_minimo_personal.json` y el documento fijado se queda donde
        está. El caso se ancla solo en `source_norm`, que es la vía por la que se colaba un caso cuyo
        identificador había dejado de corresponder al documento que el manifiesto declara.
        """
        case_path = GOLDEN_DIR / "art57_minimo_personal.json"
        case = json.loads(case_path.read_text(encoding="utf-8"))
        self.assertNotIn("source_pin", case, "la sonda mide el anclaje por `source_norm`, sin pin")
        manifest = load_manifest()
        entry = next(norm for norm in manifest["norms"] if norm["id"] == case["source_norm"])
        document = REPO_ROOT / str(entry["local_path"])
        self.assertTrue(document.is_file(), f"falta el documento fijado {document}")
        self.assertEqual(
            hashlib.sha256(document.read_bytes()).hexdigest(),
            entry["sha256"],
            "antes de la sonda la huella real tiene que casar",
        )
        entry["sha256"] = "f" * 64
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        manifest_path = Path(temporary.name) / "MANIFEST.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        with RedirectedManifest(manifest_path):
            with self.assertRaises(runner.GoldenError) as caught:
                runner.load_case(case_path, None)
        message = str(caught.exception)
        self.assertIn("no casan con la huella", message)
        self.assertIn(entry["id"], message)


class CitedSectionTextTest(unittest.TestCase):
    """La sección que un caso cita tiene que estar en el texto del pin que cita.

    La referencia mutua del manifiesto (`caso.source_pin` ↔ `pin.cases`) solo prueba que el `id`
    existe. El hallazgo de la revisión de la #88 fue que los dos casos autonómicos citaban la
    «Introducción» del capítulo 15 y las fases 1.ª a 4.ª amparándose en `AEAT_RENTA_2025_C15_CAPITULO`,
    que es el índice del capítulo: un rótulo de enlace, sin el texto que la sección transcribía.
    """

    def setUp(self) -> None:
        self.pins = golden_sources(load_manifest())
        self.cases = golden_cases()

    def test_every_cited_section_appears_in_a_document_the_case_cites(self) -> None:
        report: list[str] = []
        checked = 0
        for path, case in self.cases:
            sections = [s for s in case.get("source_sections") or [] if isinstance(s, str)]
            for needle, _fragments in CITED_TEXT:
                checked += sum(1 for section in sections if needle in section)
            report.extend(f"{path.name}: {problem}" for problem in unbacked_citations(case, self.pins))
        self.assertGreater(checked, 0, "ningún caso cita las fases ni los arts. 63.1.2.º y 74.1.2.º")
        self.assertEqual(report, [], "citas sin documento que las contenga:\n" + "\n".join(report))

    def test_a_section_anchored_in_the_chapter_index_is_reported(self) -> None:
        """Control negativo con el documento real: el índice del capítulo no ampara las fases.

        Reproduce el caso tal y como estaba en `8742b263` —la sección de la Introducción con el
        índice del capítulo como único pin— y exige que la comprobación lo denuncie. Si alguien
        vuelve a anclar esa sección en el índice, el test positivo de esta clase lo dice con el
        nombre del fichero y de la sección.
        """
        case = synthetic_case(
            source_pin=["AEAT_RENTA_2025_C15_CAPITULO"],
            source_sections=[
                "Capítulo 15, «Introducción», fases 1.ª a 4.ª del gravamen de la base liquidable "
                "general, arts. 63.1.2.º y 74.1.2.º (pág. 1119)."
            ],
        )
        problems = unbacked_citations(case, self.pins)
        self.assertEqual(len(problems), 2, problems)
        self.assertIn("ningún pin del caso contiene", problems[0])
        self.assertIn("ningún pin del caso contiene", problems[1])


if __name__ == "__main__":
    unittest.main()
