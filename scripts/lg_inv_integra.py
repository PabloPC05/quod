#!/usr/bin/env python3
"""Integrador de la línea INV19: inventario por precepto y apartado hasta tareas.

`lg_inv_integra.py` encadena los once componentes de la ronda —`xml`, `extrae`, `inventario`,
`vigencia`, `remisiones`, `clasifica`, `scopes`, `spec`, `faltantes`, `scheduler` y `adversarial`—
sobre el corpus fijado de `sources/`, comprueba su contrato común y proyecta el inventario a tareas
del Planner y a tareas de T3 **simuladas**. No reimplementa ningún componente, no escribe en
`sources/` ni en `src/` y no activa nada: no hay hilos de T3, ni colas vivas, ni red.

Contrato de los componentes
---------------------------
Cada `scripts/<componente>.py` (también se aceptan `scripts/lg_inv_<componente>.py` y
`scripts/inv19_<componente>.py`) expone:

```python
def run(root: pathlib.Path, events: list[dict]) -> list[dict]
```

`run` es puro y offline: no escribe, no descarga y no ejecuta Catala. Devuelve eventos del contrato
LG19 con **un solo `kind`**, `inv_integra`:

| Campo | Contenido |
| :--- | :--- |
| `kind` | `inv_integra` (el de toda la línea) |
| `boe_id` | identificador del boletín (`BOE-A-2006-20764`) o `null` |
| `article` | identificador completo del precepto (`art-24`) o `null` |
| `tax_year` | ejercicio (`2026`) o `null` |
| `source_commit` | SHA-1 de 40 hex del que sale el texto, o `null` |
| `evidence` | rutas y anclas verificables (`sources/…md:974`, `boe:…`) |
| `review_required` | `true` si el evento no se puede dar por bueno sin una persona |
| `payload.source_id` | `id` de la norma en `sources/MANIFEST.json` |
| `payload.unit_path` | lista de apartados y letras (`["1", "a"]`); vacía si es del artículo entero |
| `payload.<etapa>` | los datos propios del componente; `payload.stage`, si está, debe coincidir |

El integrador **exige** los tres campos de `payload` que nombra el contrato de la ronda
(`source_id`, `unit_path`) y no inventa los que falten. Un componente ausente es `pendiente`
(código 3), nunca un verde: la línea no simula etapas que no existen.

Dos lecturas del retorno, las dos aceptadas
-------------------------------------------
Unos componentes devuelven solo sus eventos y otros devuelven la lista que reciben con los suyos
añadidos. Si la salida **empieza por la entrada tal cual**, el integrador incorpora solo la cola (lo
añadido) y lo deja dicho; si no, incorpora todo. Sin esa regla, un acumulador duplicaría la historia
en cada etapa y las cifras del inventario mentirían.

Deduplicación
-------------
La misma pasada dos veces no puede duplicar el inventario: un evento idéntico a otro ya presente
(misma huella canónica) no se incorpora y se cuenta como duplicado. Es lo que verifica la doble
pasada del piloto.

Lotes
-----
El flujo arrastra la historia de todas las etapas, y con las 44 normas eso no cabe en 2 GiB. Con
`--batch-size N` (o su alias `--lote-normas N`; por defecto `DEFAULT_BATCH_SIZE`) las normas se
reparten en lotes y cada etapa recibe solo la ventana de un lote: la historia consolidada vive en un
`AlmacenEventos` en disco, las huellas se guardan como SHA-256 de 32 B y cada ventana se suelta con
`gc.collect()`. Se recorre **el corpus entero** —el alcance no cambia— y `remisiones` se resuelve en
una sola pasada sobre el índice consolidado, que es la fase de cruce que conserva las remisiones
entre normas de lotes distintos. `--sin-lotes` pide el flujo directo; un `--batch-size` de cero o
menos es error de uso.

CLI
---
```bash
python3 scripts/lg_inv_integra.py contract --json            # firma, retorno, no mutación y evidencia
python3 scripts/lg_inv_integra.py simulate --json            # flujo completo sobre las semillas del MANIFEST
python3 scripts/lg_inv_integra.py inventory --json --out _target/inv19/inventario.json
python3 scripts/lg_inv_integra.py pilot --json --out _target/inv19/piloto.json
python3 scripts/lg_inv_integra.py pilot --all-sources --lote-normas 2 --json   # las 44 normas, por lotes
python3 scripts/lg_inv_integra.py simulate --sin-lotes --json                  # flujo directo
python3 scripts/lg_inv_integra.py report --report _target/inv19/piloto.json --json
```

Códigos de salida: `0` todo ejecutado y sin errores; `1` contrato incumplido, etapa rota, evidencia
obligatoria en falta con `--strict` o piloto que no cierra; `2` error de uso; `3` **pendiente**
(falta algún componente o alguna etapa no se ejecutó). El 3 distingue «no hemos terminado» de «está
bien».

Dónde se guarda
---------------
Nada, salvo el informe que se le pida con `--out`, el directorio del piloto (por defecto
`_target/inv19/`, derivado e ignorado por git) y el volcado por lotes
(`_target/inv19/lotes/paso-XXXX/`, que se borra al cerrar el informe). El integrador no escribe en
`sources/`, `src/`, `docs/` ni en ninguna cola viva.

Límites conocidos
-----------------
- **No valida el fondo jurídico.** Comprueba forma, contrato, deduplicación y trazabilidad de la
  evidencia; que un precepto salga limpio no acredita que esté bien inventariado. Eso es la revisión
  del rol 3 de `AGENTS.md` §2.
- **Los componentes corren en el proceso del integrador.** Que no llamen a la red no se puede
  impedir desde aquí: los imports de red se detectan de forma estática y se informan como aviso.
- **El piloto es sintético en la proyección.** Las tareas del Planner se derivan del inventario real
  y las de T3 son filas `estado: "no_enviada"`: no se crea ningún hilo ni se encola nada.
- **La doble pasada mide idempotencia y determinismo**, no que el inventario sea completo: un
  componente mudo produce las mismas cifras dos veces y eso no lo convierte en correcto.
- **El modo por lotes no es equivalente evento a evento.** Inventario, remisiones entre leyes y
  tareas del Planner y de T3 son idénticos al flujo directo (lo fija
  `tests/normative/test_lg_inv_lotes.py`), pero `adversarial`, `scheduler` y `scopes` deciden
  mirando su ventana: producen más hallazgos por lote y por eso la `huella` del resumen no coincide
  con la del flujo directo. Tampoco coinciden `resumen.evidencia.prosa` ni
  `resumen.sin_atribucion`, que cuentan esos hallazgos.
"""

from __future__ import annotations

import argparse
import copy
import gc
import hashlib
import importlib.util
import inspect
import json
import os
import re
import shutil
import sys
import tempfile
import time
import traceback
import weakref
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Iterator, Sequence

SCHEMA = "quod.inv19.integra/1"
CONTRACT_SCHEMA = "quod.inv19.contrato/1"
PILOT_SCHEMA = "quod.inv19.piloto/1"

#: `kind` del integrador: el de las semillas y el del evento de cierre.
EVENT_KIND = "inv_integra"

#: Componentes de la línea, en el orden en que se encadenan.
STAGES: tuple[str, ...] = (
    "xml",
    "extrae",
    "inventario",
    "vigencia",
    "remisiones",
    "clasifica",
    "scopes",
    "spec",
    "faltantes",
    "scheduler",
    "adversarial",
)

#: Nombres de fichero admitidos para un componente, en orden de preferencia.
MODULE_PATTERNS: tuple[str, ...] = ("inv_{kind}.py", "lg_inv_{kind}.py", "inv19_{kind}.py")

#: `kind` admitidos: el genérico del integrador y el propio de cada componente (`inv_vigencia`, …).
#: La línea publicó un `kind` por componente —como LG19—, así que el integrador no impone uno solo:
#: exige que el evento sea de la línea y que su `payload` cumpla el contrato.
LINE_KINDS: tuple[str, ...] = (EVENT_KIND,) + tuple(f"inv_{kind}" for kind in STAGES)

REQUIRED_KEYS: tuple[str, ...] = (
    "kind",
    "boe_id",
    "article",
    "tax_year",
    "source_commit",
    "evidence",
    "review_required",
    "payload",
)

#: Claves que este integrador exige dentro de `payload` (las del contrato de la ronda).
PAYLOAD_KEYS: tuple[str, ...] = ("source_id", "unit_path")

#: Etapas que el informe cuenta como inventario (precepto y apartado).
INVENTORY_STAGES: tuple[str, ...] = ("inventario", "faltantes")

MANIFEST_REL = Path("sources") / "MANIFEST.json"

#: Tope duro de memoria por prueba costosa. La CI y las mediciones lo pasan a `setrlimit`: un flujo
#: que se salga muere con `MemoryError` en la etapa, no se lleva por delante la máquina.
MAX_RSS_MB = 3072

#: Fuentes del piloto: la LIRPF de 2026 y su instantánea `pre2027`. Es el corpus que la ronda usa
#: como referencia («piloto reproducible IRPF»); el resto de normas se recorren con `--all-sources`.
# El piloto va acotado a propósito: `extrae` recorre el corpus entero por llamada y emite ~38 890
# eventos por semilla, y el flujo completo los copia por etapa. Dos semillas duplican historia y
# memoria (medido: 5,7 GB y 67 min, abortado). Una sola versión basta para el flujo IRPF; la
# colisión legítima de versiones (`main` frente a `pre2027`) se prueba con casos sintéticos y con
# las referencias de `docs/lg_inv_adversarial.md`.
IRPF_SOURCES: tuple[str, ...] = ("LIRPF_35_2006",)
SCRIPTS_REL = Path("scripts")
TARGET_REL = Path("_target") / "inv19"

#: Tamaño de lote por defecto (normas por lote). Dos normas dejan el pico muy por debajo del tope de
#: 2 GiB. Medido con la guardia externa sobre 8 de las 44 normas: el flujo directo gastaba 1 400 MB,
#: el de lotes de 4 unos 916 MB y el de lotes de 2 unos 812 MB, y `adversarial` —la etapa que manda
#: en el pico— no solo gasta menos con ventanas más pequeñas, también tarda menos.
DEFAULT_BATCH_SIZE = 2

#: Etapas que razonan sobre el corpus entero y no se pueden cortar por lote sin perder enlaces.
#: `remisiones` construye el grafo del corpus completo desde `sources/` y solo lee de la historia
#: los eventos que declaran un cambio (`payload.cambio`): se ejecuta **una vez** sobre el índice
#: consolidado, que es la fase de cruce que resuelve las remisiones entre lotes.
CRUCE_STAGES: tuple[str, ...] = ("remisiones",)

#: Claves con las que un evento declara un cambio de la norma (las mismas que lee `remisiones`).
CAMBIO_KEYS: tuple[str, ...] = ("cambio", "change")

#: Nombre del lote que recoge los eventos que no se pueden atribuir a una norma del corpus.
LOTE_COMUN = "sin-norma"

EXIT_OK = 0
EXIT_FALLO = 1
EXIT_USO = 2
EXIT_PENDIENTE = 3

TAX_YEAR_MIN = 1900
TAX_YEAR_MAX = 2100

COMMIT_RE = re.compile(r"^[0-9a-f]{40}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
BULLETIN_ID_RE = re.compile(r"^[A-Z]{2,6}-[A-Za-z0-9]+-\d{4}-\d+$")
ARTICLE_RE = re.compile(
    r"^(?:[A-Z0-9_]+#)?(?:art|da|dt|dd|df)-\d+(?:[.-][^\s#.-]+)*$"
)
#: Marcas de apartado/letra que el BOE usa de verdad: `1`, `3.ª`, `ª`, `a`, `bis`, `sexies`.
UNIT_RE = re.compile(
    r"^\d{1,3}(?:\.?[ºª])?$|^[ºª]$|^[a-z]$|^(?:bis|ter|quater|quinquies|sexies|septies)$"
)
#: Un identificador que el corpus publica sin resolver (`dd-?`): no se puede modelar ni encolar.
UNRESOLVED_ARTICLE_RE = re.compile(r"[?#]")
#: Ancla rastreable: `ruta:línea`.
ANCHOR_RE = re.compile(r"^(?P<path>[^:]+):(?P<line>\d+)$")
#: `id` de cada norma dentro del `MANIFEST`, para anclar su línea.
MANIFEST_ID_RE = re.compile(r'"id"\s*:\s*"(?P<id>[A-Za-z0-9_]+)"')
SOURCE_ID_RE = re.compile(r"^[A-Z0-9][A-Z0-9_]*$")
NETWORK_IMPORT_RE = re.compile(
    r"^[ \t]*(?:from|import)[ \t]+"
    r"(requests|urllib3?|httpx|aiohttp|socket|ssl|http|ftplib|telnetlib|smtplib)"
    r"\b",
    re.MULTILINE,
)

ERROR = "error"
AVISO = "aviso"


# ---------------------------------------------------------------------------
# Eventos: forma, tipos y motivos de rechazo
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Issue:
    """Un problema de un evento: `level` decide si rompe la puerta o solo se avisa."""

    level: str
    code: str
    detail: str
    index: int | None = None

    def render(self) -> str:
        where = f"evento[{self.index}]" if self.index is not None else "evento"
        return f"{where}: {self.code}: {self.detail}"


def validate_event(event: Any, *, index: int | None = None) -> list[Issue]:
    """Comprueba el contrato de un evento `inv_integra`. No normaliza nada."""

    issues: list[Issue] = []

    def add(level: str, code: str, detail: str) -> None:
        issues.append(Issue(level, code, detail, index))

    if not isinstance(event, dict):
        add(ERROR, "evento_no_objeto", f"se esperaba un objeto, llegó {type(event).__name__}")
        return issues

    for key in REQUIRED_KEYS:
        if key not in event:
            add(ERROR, "campo_ausente", f"falta `{key}`")
    for key in event:
        if key not in REQUIRED_KEYS:
            add(AVISO, "campo_desconocido", f"`{key}` no está en el contrato")

    if "kind" in event:
        kind = event["kind"]
        if kind not in LINE_KINDS:
            add(
                ERROR,
                "kind_ajeno",
                f"`kind` debe ser uno de la línea (`{EVENT_KIND}` o `inv_<componente>`), llegó {kind!r}",
            )

    if "boe_id" in event:
        boe_id = event["boe_id"]
        if boe_id is not None:
            if not isinstance(boe_id, str) or not boe_id.strip():
                add(ERROR, "boe_id_forma", "`boe_id` debe ser cadena no vacía o null")
            elif not BULLETIN_ID_RE.match(boe_id):
                add(
                    AVISO,
                    "boe_id_forma",
                    f"`{boe_id}` no tiene la forma de un identificador de boletín (BOE-A-2006-20764)",
                )

    if "article" in event:
        article = event["article"]
        if article is not None:
            if not isinstance(article, str) or not article.strip():
                add(ERROR, "article_forma", "`article` debe ser cadena no vacía o null")
            elif not ARTICLE_RE.match(article):
                add(
                    AVISO,
                    "article_forma",
                    f"`{article}` no tiene la forma `art-24` (identificador completo del precepto), "
                    "ni la calificada con su fuente `LIRPF_35_2006#art-24`",
                )

    if "tax_year" in event:
        year = event["tax_year"]
        if year is not None:
            if isinstance(year, bool) or not isinstance(year, int):
                add(ERROR, "tax_year_forma", f"`tax_year` debe ser int o null, llegó {type(year).__name__}")
            elif not TAX_YEAR_MIN <= year <= TAX_YEAR_MAX:
                add(ERROR, "tax_year_rango", f"`{year}` fuera de [{TAX_YEAR_MIN}, {TAX_YEAR_MAX}]")

    if "source_commit" in event:
        commit = event["source_commit"]
        if commit is not None and (not isinstance(commit, str) or not COMMIT_RE.match(commit)):
            add(ERROR, "commit_forma", "`source_commit` debe ser un SHA-1 de 40 hex en minúsculas o null")

    if "evidence" in event:
        evidence = event["evidence"]
        if not isinstance(evidence, list):
            add(ERROR, "evidence_forma", f"`evidence` debe ser lista, llegó {type(evidence).__name__}")
        else:
            for position, item in enumerate(evidence):
                if not isinstance(item, str):
                    add(ERROR, "evidence_item", f"`evidence[{position}]` no es una cadena")
                elif not item.strip():
                    add(ERROR, "evidence_item", f"`evidence[{position}]` está vacía")
            if not evidence:
                add(AVISO, "sin_evidencia", "`evidence` vacía: nada que verificar")

    if "review_required" in event:
        flag = event["review_required"]
        if not isinstance(flag, bool):
            add(ERROR, "review_no_bool", f"`review_required` debe ser bool (no null ni {type(flag).__name__})")

    if "payload" in event:
        payload = event["payload"]
        if not isinstance(payload, dict):
            add(ERROR, "payload_forma", f"`payload` debe ser objeto, llegó {type(payload).__name__}")
        else:
            for key in PAYLOAD_KEYS:
                if key not in payload:
                    if key == "unit_path":
                        # Ausente = lista vacía = el artículo entero. La clave no aporta nada que
                        # no diga ya su ausencia, así que se avisa (y se trata como `[]`) en vez de
                        # romper la etapa por un evento que dice exactamente lo mismo.
                        add(
                            AVISO,
                            "unit_path_ausente",
                            "`payload.unit_path` ausente: se trata como lista vacía (artículo entero)",
                        )
                        continue
                    add(ERROR, "payload_ausente", f"falta `payload.{key}`")
            source_id = payload.get("source_id")
            if "source_id" in payload:
                if source_id is None:
                    add(
                        AVISO,
                        "source_id_null",
                        "`payload.source_id` es null: el evento no tiene una fuente demostrada",
                    )
                elif not isinstance(source_id, str) or not source_id.strip():
                    add(ERROR, "source_id_forma", "`payload.source_id` debe ser cadena no vacía o null")
                elif not SOURCE_ID_RE.match(source_id):
                    add(
                        AVISO,
                        "source_id_forma",
                        f"`{source_id}` no tiene la forma de un `id` del MANIFEST (LIRPF_35_2006)",
                    )
            if "unit_path" in payload:
                unit_path = payload["unit_path"]
                if not isinstance(unit_path, list):
                    add(
                        ERROR,
                        "unit_path_forma",
                        f"`payload.unit_path` debe ser lista de cadenas, llegó {type(unit_path).__name__}",
                    )
                else:
                    for position, step in enumerate(unit_path):
                        if not isinstance(step, str):
                            add(ERROR, "unit_path_item", f"`payload.unit_path[{position}]` no es cadena")
                        elif not step.strip():
                            add(ERROR, "unit_path_item", f"`payload.unit_path[{position}]` está vacía")
                        elif not UNIT_RE.match(step):
                            add(
                                AVISO,
                                "unit_path_item",
                                f"`payload.unit_path[{position}]` = {step!r} no parece un apartado o letra",
                            )
                    if unit_path and event.get("article") is None:
                        original = payload.get("unidad_original")
                        bloqueo = payload.get("accion") == "bloqueo"
                        if bloqueo and isinstance(original, str) and original.strip():
                            # Un bloqueo no es inventariable: puede decir que no supo leer el
                            # precepto de una unidad concreta, pero no en silencio. La referencia
                            # original viaja en `payload.unidad_original`, así que se sigue el rastro
                            # sin inventar el artículo que falta.
                            add(
                                AVISO,
                                "unidad_sin_articulo_en_bloqueo",
                                "`payload.unit_path` sin `article` en un bloqueo: no es inventariable "
                                f"y la unidad bloqueada queda como `{original.strip()}`",
                            )
                        elif bloqueo:
                            add(
                                ERROR,
                                "bloqueo_sin_rastro",
                                "un bloqueo publica `payload.unit_path` sin `article` y sin "
                                "`payload.unidad_original`: no se puede seguir qué unidad bloqueó",
                            )
                        else:
                            add(
                                ERROR,
                                "unidad_sin_articulo",
                                "`payload.unit_path` no vacía exige `article`: un apartado sin precepto no es inventariable",
                            )
            if payload.get("accion") == "bloqueo":
                # Un bloqueo es un «no» y tiene que poder auditarse: o cita su evidencia o deja la
                # referencia original de la unidad. Sin ninguna de las dos no se puede seguir.
                original = payload.get("unidad_original")
                if not event.get("evidence") and not (
                    isinstance(original, str) and original.strip()
                ):
                    add(
                        ERROR,
                        "bloqueo_sin_evidencia",
                        "un bloqueo sin `evidence` ni `payload.unidad_original`: no se puede auditar",
                    )
            stage = payload.get("stage")
            if stage is not None and not isinstance(stage, str):
                add(ERROR, "stage_forma", "`payload.stage`, si está, debe ser cadena")

    return issues


def validate_events(events: Any) -> list[Issue]:
    """Valida una lista de eventos. Una lista que no es lista es un error en sí misma."""

    if not isinstance(events, list):
        return [Issue(ERROR, "eventos_no_lista", f"se esperaba una lista, llegó {type(events).__name__}")]
    issues: list[Issue] = []
    for index, event in enumerate(events):
        issues.extend(validate_event(event, index=index))
    return issues


def limited(messages: Sequence[str], limit: int = 20) -> list[str]:
    """Recorta una lista de mensajes para que el informe no sea una pared de repeticiones."""

    items = list(messages)
    if len(items) <= limit:
        return items
    return items[:limit] + [f"… y {len(items) - limit} más"]


def split_issues(issues: Iterable[Issue]) -> tuple[list[Issue], list[Issue]]:
    errors: list[Issue] = []
    warnings: list[Issue] = []
    for issue in issues:
        (errors if issue.level == ERROR else warnings).append(issue)
    return errors, warnings


# ---------------------------------------------------------------------------
# Huellas, deduplicación y lectura del retorno
# ---------------------------------------------------------------------------


def canonical(event: Any) -> str:
    """Forma canónica de un evento: dos iguales la tienen idéntica y el orden de claves no importa."""

    return json.dumps(event, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def huella(event: Any) -> bytes:
    """Huella de deduplicación: SHA-256 de la forma canónica, no la forma canónica entera.

    `seen` guarda una huella por evento de toda la historia. Con el JSON canónico completo cada
    entrada costaba ~1 KB y el conjunto de las 44 normas se iba a un giga; con el resumen de 32
    bytes, a una décima parte. La colisión de SHA-256 no es un riesgo que este conjunto tenga que
    considerar: un evento cuya huella colisione sería idéntico a otro a todos los efectos prácticos.
    """

    return hashlib.sha256(canonical(event).encode("utf-8")).digest()


#: Recursos con los que se puede acotar el proceso, en orden de preferencia. macOS no admite
#: `RLIMIT_AS` —su `setrlimit` lo rechaza— y Linux sí, así que se prueban los dos.
LIMIT_RESOURCES: tuple[str, ...] = ("RLIMIT_AS", "RLIMIT_DATA")


def apply_memory_limit(megabytes: int | None, *, modulo: Any | None = None) -> str | None:
    """Fija el tope duro de memoria del proceso. Devuelve el motivo si no se pudo, o `None`.

    `modulo` permite inyectar un `resource` de mentira en los tests. En un sistema que no admita
    ninguno de `LIMIT_RESOURCES` (macOS rechaza `RLIMIT_AS`) se devuelve el motivo en vez de
    mentir: el flujo sigue, el RSS se mide y el informe publica que el tope duro no está puesto.
    Nunca se pide un tope por encima del máximo duro del sistema, que es lo que hace fallar a
    `setrlimit` en macOS.
    """

    if megabytes is None or megabytes <= 0:
        return None
    if modulo is None:
        try:
            import resource as modulo  # noqa: PLC0415 - solo si se pide tope
        except ImportError:  # pragma: no cover - depende del sistema
            return "no hay módulo `resource`: el tope de memoria no se puede fijar"
    limite = int(megabytes) * 1024 * 1024
    infinitesimal = getattr(modulo, "RLIM_INFINITY", -1)
    problemas: list[str] = []
    for nombre in LIMIT_RESOURCES:
        numero = getattr(modulo, nombre, None)
        if numero is None:
            continue
        try:
            blando, duro = modulo.getrlimit(numero)
            tope = limite if duro == infinitesimal or duro <= 0 else min(limite, duro)
            if tope <= 0:  # pragma: no cover - máximo duro a cero: no hay nada que fijar
                problemas.append(f"{nombre}: sin margen")
                continue
            modulo.setrlimit(numero, (tope, duro))
        except (ValueError, OSError) as exc:
            problemas.append(f"{nombre}: {exc}")
            continue
        return None
    detalle = "; ".join(problemas) if problemas else "la plataforma no declara ningún recurso"
    return f"no se pudo fijar el tope de memoria de {megabytes} MB ({detalle})"


def current_rss_mb() -> float | None:
    """RSS del propio proceso en MB; `None` si no se puede medir en esta plataforma.

    Linux lo lee de `/proc/self/status`; fuera de Linux se usa `getrusage`, que da el máximo en
    KiB en Linux y en **bytes** en macOS. Es el pico del proceso, no el instante: sirve para
    publicar cuánto costó cada etapa, que es lo que el informe necesita.
    """

    try:
        for line in Path("/proc/self/status").read_text(encoding="utf-8").splitlines():
            if line.startswith("VmRSS:"):
                return round(int(line.split()[1]) / 1024, 1)
    except (OSError, ValueError, IndexError):
        pass
    try:
        import resource

        pico = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    except (ImportError, ValueError, OSError):  # pragma: no cover - depende del sistema
        return None
    if not pico:
        return None
    # macOS cuenta bytes; Linux y el resto, KiB.
    return round(pico / 1024**2 if sys.platform == "darwin" else pico / 1024, 1)


def digest(events: Iterable[Any]) -> str:
    """Huella de la historia **independiente del orden**, sin materializarla.

    Antes se ordenaban todas las formas canónicas y se unían en una sola cadena: con 38 890 eventos
    eso eran dos copias del corpus en memoria justo al cerrar cada pasada. Ahora se suma el SHA-256
    de cada evento en un entero de 256 bits: el resultado no depende del orden, cabe en memoria
    constante y sigue distinguiendo dos historias distintas.
    """

    total = 0
    modulo = 1 << 256
    for event in events:
        item = hashlib.sha256(canonical(event).encode("utf-8")).digest()
        total = (total + int.from_bytes(item, "big")) % modulo
    return f"{total:064x}"


def event_kind(event: Any) -> str:
    """`kind` de un evento, tal cual y sin normalizar; `""` si no lo trae."""
    if not isinstance(event, dict):
        return ""
    kind = event.get("kind")
    return kind.strip() if isinstance(kind, str) else ""


def event_stage(event: Any) -> str | None:
    """Etapa que produjo un evento: por su `kind` (`inv_vigencia` → `vigencia`) o por `payload.stage`.

    La línea publicó un `kind` por componente, así que el `kind` es la fuente principal. El genérico
    (`inv_integra`) se resuelve por `payload.stage`: es lo que usan las semillas (`semilla`) y el
    evento de cierre (`integracion`).
    """

    if not isinstance(event, dict):
        return None
    kind = event.get("kind")
    if isinstance(kind, str) and kind.startswith("inv_") and kind[4:] in STAGES:
        return kind[4:]
    if kind == EVENT_KIND:
        payload = event.get("payload")
        stage = payload.get("stage") if isinstance(payload, dict) else None
        if isinstance(stage, str) and stage:
            return stage
        return "integracion"
    return None


def event_key(event: dict) -> tuple[str, str, tuple[str, ...], str]:
    """Clave legible del inventario: norma, precepto, ruta de apartado y etapa que lo emitió."""

    payload = event.get("payload") or {}
    return (
        str(payload.get("source_id") or ""),
        str(event.get("article") or ""),
        tuple(str(step) for step in payload.get("unit_path") or []),
        str(payload.get("stage") or ""),
    )


def new_events(entrada: Sequence[dict], salida: Any) -> tuple[list[dict], str]:
    """Aplica la regla de las dos lecturas del retorno y devuelve (añadido, lectura)."""

    if not isinstance(salida, list):
        return [], "no_lista"
    if len(salida) >= len(entrada) and [
        canonical(event) for event in salida[: len(entrada)]
    ] == [canonical(event) for event in entrada]:
        return [event for event in salida[len(entrada) :] if isinstance(event, dict)], "acumulada"
    return [event for event in salida if isinstance(event, dict)], "propia"


# ---------------------------------------------------------------------------
# Lotes: planificación, volcado en disco y ventana de cada lote
# ---------------------------------------------------------------------------


def norma_de(event: Any) -> str:
    """Norma a la que se atribuye un evento: `payload.source_id`, o `""` si no declara ninguna."""

    if not isinstance(event, dict):
        return ""
    payload = event.get("payload")
    source_id = payload.get("source_id") if isinstance(payload, dict) else None
    return source_id.strip() if isinstance(source_id, str) else ""


@dataclass(frozen=True)
class Lote:
    """Un lote: las normas que procesa juntas y, si son semillas, las que le tocan."""

    indice: int
    normas: tuple[str, ...]
    semillas: tuple[dict, ...] = ()

    @property
    def etiqueta(self) -> str:
        return ", ".join(self.normas) if self.normas else LOTE_COMUN

    def as_dict(self) -> dict[str, Any]:
        return {
            "indice": self.indice,
            "normas": list(self.normas),
            "semillas": len(self.semillas),
        }


def planificar_lotes(
    eventos: Sequence[Any], batch_size: int | None
) -> list[Lote]:
    """Agrupa los eventos por norma, en orden de aparición, en lotes de ≤ `batch_size` normas.

    Las normas de un lote son contiguas y ninguna se parte entre dos lotes: una norma con dos
    versiones (`main` y `pre2027`) viaja entera en el mismo lote, para que la comparación de
    versiones de una misma unidad siga viéndose donde se veía. Un evento sin norma va al lote
    común, que se procesa como uno más: lo que no se puede atribuir no se pierde.

    `batch_size` `None` (o un corpus que cabe en un lote) devuelve un solo lote, que es el modo
    directo: el flujo de siempre. Un `batch_size` no positivo es un error de uso, no un lote de
    cero normas.
    """

    if batch_size is not None:
        if isinstance(batch_size, bool) or not isinstance(batch_size, int):
            raise ValueError(f"el tamaño de lote debe ser un entero, llegó {type(batch_size).__name__}")
        if batch_size <= 0:
            raise ValueError(
                f"el tamaño de lote debe ser mayor que cero, llegó {batch_size}: "
                "un lote vacío no recorre ninguna norma"
            )
    limites = batch_size if batch_size is not None else len(eventos) or 1
    grupos: dict[str, list[dict]] = {}
    for event in eventos:
        if not isinstance(event, dict):
            continue
        grupos.setdefault(norma_de(event), []).append(event)
    lotes: list[Lote] = []
    pendientes: list[tuple[str, list[dict]]] = list(grupos.items())
    while pendientes:
        caben: list[tuple[str, list[dict]]] = []
        while pendientes and len(caben) < limites:
            caben.append(pendientes.pop(0))
        normas = tuple(nombre for nombre, _ in caben if nombre)
        semillas = tuple(event for _, items in caben for event in items)
        lotes.append(Lote(indice=len(lotes), normas=normas, semillas=semillas))
    return lotes


class AlmacenEventos:
    """Historia consolidada **en disco**: la memoria solo guarda una ventana de un lote.

    El flujo directo arrastra la historia entera en una lista: con las 44 normas son cientos de
    miles de eventos y el pico se come el tope de la ronda. Aquí cada lote tiene su fichero JSONL
    —una línea por evento, en el orden en que se aceptó— y en memoria quedan las huellas ya vistas
    (para no duplicar) y los recuentos. La historia se lee por lotes, así que ninguna etapa recibe
    el corpus entero de golpe.

    Cumple lo que el informe necesita de una lista —`len`, iteración, indexación y verdad—, así que
    `summarize`, `inventory_rows` y `digest` funcionan sin materializarla. No es una `list`:
    `json.dumps` no la serializa, y `_json_ready` la resume con su ruta y su tamaño.

    `base` encadena un almacén sobre otro: la doble pasada lee la historia ya volcada por la primera
    y solo escribe lo que de verdad añada, que es exactamente lo que la idempotencia tiene que medir.
    """

    def __init__(
        self,
        lotes: Sequence[Lote],
        *,
        directorio: Path | None = None,
        base: AlmacenEventos | None = None,
    ) -> None:
        self.lotes: list[Lote] = list(lotes)
        self._base = base
        raiz = Path(directorio) if directorio is not None else Path(tempfile.gettempdir())
        self._directorio = _directorio_de_volcado(raiz)
        self._rutas: list[Path] = []
        self._cuentas: list[int] = []
        self._manejadores: list[Any] = []
        self._por_norma: dict[str, int] = {}
        self._comun: int | None = None
        for lote in self.lotes:
            for nombre in lote.normas:
                self._por_norma.setdefault(nombre, lote.indice)
        for lote in self.lotes:
            self._abrir(lote.indice)
        self._total = 0
        #: Huellas ya aceptadas. El motor de lotes usa este mismo conjunto como su `seen`, así que
        #: lo que una etapa descarta por duplicado es exactamente lo que el almacén no vuelve a escribir.
        self._vistas: set[bytes] = set()
        weakref.finalize(self, shutil.rmtree, self._directorio, ignore_errors=True)

    # -- planificación -----------------------------------------------------

    def plan(self) -> list[Lote]:
        """Los lotes del almacén, con el común al final si acabó haciendo falta."""

        plan = list(self.lotes)
        if self._comun is not None:
            plan.append(Lote(indice=self._comun, normas=()))
        return plan

    def indices(self) -> list[int]:
        """Índices de los ficheros abiertos, en orden (los lotes del plan y, si hay, el común)."""

        return list(range(len(self._rutas)))

    def _abrir(self, indice: int) -> int:
        """Abre el fichero del lote `indice` y devuelve su posición en las tablas internas."""

        while len(self._rutas) <= indice:
            ruta = self._directorio / f"lote_{len(self._rutas):03d}.jsonl"
            self._rutas.append(ruta)
            self._cuentas.append(0)
            self._manejadores.append(open(ruta, "a+", encoding="utf-8"))  # noqa: SIM115 - se cierra
        return indice

    # -- atribución --------------------------------------------------------

    def lote_de(self, event: Any) -> int:
        """Lote al que va un evento: el de su norma o el común, que se abre si hace falta."""

        indice = self._por_norma.get(norma_de(event))
        if indice is not None:
            return indice
        if self._comun is None:
            self._comun = len(self._rutas)
            self._abrir(self._comun)
        return self._comun

    # -- escritura ---------------------------------------------------------

    def anadir(self, eventos: Iterable[dict[str, Any]]) -> int:
        """Reparte los eventos al lote de su norma, sin repetir ninguno. Devuelve cuántos añade.

        La huella de cada evento se comprueba contra las ya aceptadas: reejecutar un lote o reanudar
        una pasada sobre lo mismo no escribe ni una línea, que es lo que la idempotencia exige.
        """

        por_lote: dict[int, list[dict[str, Any]]] = {}
        for event in eventos:
            marca = huella(event)
            if marca in self._vistas:
                continue
            self._vistas.add(marca)
            por_lote.setdefault(self.lote_de(event), []).append((marca, event))
        añadidos = 0
        for indice, items in sorted(por_lote.items()):
            manejador = self._manejadores[self._abrir(indice)]
            for marca, event in items:
                manejador.write(canonical(event) + "\n")
                self._cuentas[indice] += 1
                self._total += 1
                añadidos += 1
            manejador.flush()
        return añadidos

    # -- lectura -----------------------------------------------------------

    def iter_lote(self, indice: int) -> Iterator[dict[str, Any]]:
        """Eventos de un lote, en orden de aceptación, sin cargar los demás."""

        if self._base is not None:
            yield from self._base.iter_lote(indice)
        if indice >= len(self._rutas) or not self._cuentas[indice]:
            return
        lector = open(self._rutas[indice], "r", encoding="utf-8")  # noqa: SIM115 - se cierra
        try:
            for linea in lector:
                linea = linea.strip()
                if linea:
                    yield json.loads(linea)
        finally:
            lector.close()

    def __iter__(self) -> Iterator[dict[str, Any]]:
        for indice in self.indices():
            yield from self.iter_lote(indice)

    def __len__(self) -> int:
        return len(self._base) + self._total if self._base is not None else self._total

    def __bool__(self) -> bool:
        return len(self) > 0

    def __getitem__(self, posicion: Any) -> Any:
        if isinstance(posicion, slice):
            return self.materializar()[posicion]
        if not isinstance(posicion, int):
            raise TypeError("el índice de la historia tiene que ser un entero")
        total = len(self)
        if posicion < 0:
            posicion += total
        if not 0 <= posicion < total:
            raise IndexError(posicion)
        for indice, event in enumerate(self):
            if indice == posicion:
                return event
        raise IndexError(posicion)  # pragma: no cover - `posicion` está dentro del total

    # -- informes ----------------------------------------------------------

    def cuentas(self) -> list[int]:
        """Eventos aceptados por lote en esta pasada, en el orden de los lotes."""

        return list(self._cuentas)

    @property
    def vistas(self) -> set[bytes]:
        """Huellas ya aceptadas, compartidas con el motor del flujo."""

        return self._vistas

    def lote_de_norma(self, source_id: str) -> int | None:
        """Lote en el que cae una norma; `None` si el plan no la recorre."""

        return self._por_norma.get(source_id)

    def a_json(self) -> dict[str, Any]:
        return {
            "schema": "quod.inv19.lotes/1",
            "directorio": str(self._directorio),
            "lotes": [
                dict(lote.as_dict(), eventos=cuenta)
                for lote, cuenta in zip(self.lotes, self._cuentas)
            ],
            "comun": self._comun,
            "heredados": len(self._base) if self._base is not None else 0,
            "eventos": len(self),
        }

    def materializar(self) -> list[dict[str, Any]]:
        """Todo el contenido en una lista: es lo que el modo directo ya tiene y aquí cuesta."""

        return list(self)

    def cerrar(self) -> None:
        """Cierra los ficheros y borra el volcado de esta pasada."""

        for manejador in self._manejadores:
            try:
                manejador.close()
            except OSError:  # pragma: no cover - cerrar dos veces
                pass
        self._manejadores = []
        shutil.rmtree(self._directorio, ignore_errors=True)


def _directorio_de_volcado(raiz: Path) -> Path:
    """Un directorio propio por pasada bajo `raiz`, que se borra solo al terminar.

    Si `raiz` no se puede escribir (un checkout de solo lectura) el volcado se va al directorio
    temporal del sistema: no poder dejar el volcado en `_target/` no puede impedir recorrer el
    corpus.
    """

    for candidato in (Path(raiz), Path(tempfile.gettempdir())):
        try:
            candidato.mkdir(parents=True, exist_ok=True)
            return Path(tempfile.mkdtemp(prefix="paso-", dir=candidato))
        except OSError:  # pragma: no cover - depende del sistema de ficheros
            continue
    raise RuntimeError("no hay un directorio escribible para el volcado por lotes")


# ---------------------------------------------------------------------------
# Semillas: el MANIFEST fijado es la entrada del flujo
# ---------------------------------------------------------------------------


def load_manifest(root: Path) -> tuple[dict[str, Any] | None, list[str]]:
    """Carga `sources/MANIFEST.json`. Devuelve (documento, errores)."""

    path = Path(root) / MANIFEST_REL
    if not path.is_file():
        return None, [f"falta `{MANIFEST_REL.as_posix()}`: sin corpus fijado no hay inventario"]
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return None, [f"`{MANIFEST_REL.as_posix()}` ilegible: {exc}"]
    if not isinstance(document, dict):
        return None, [f"`{MANIFEST_REL.as_posix()}` no es un objeto JSON"]
    norms = document.get("norms")
    if not isinstance(norms, list):
        return None, [f"`{MANIFEST_REL.as_posix()}` no trae lista `norms`"]
    return document, []


def manifest_seeds(
    root: Path, only: Sequence[str] | None = None, limit: int | None = None
) -> tuple[list[dict], list[str]]:
    """Un evento semilla por norma fijada, con su commit, su SHA-256 y su ruta real.

    La semilla no inventa preceptos: dice qué fuente hay y si está fijada. Un `local_path` que no
    existe deja `review_required` a `true` y la evidencia con el motivo, para que la etapa
    `inventario` no confunda «no hay fichero» con «no hay preceptos».

    `only` limita las semillas a esas normas (el piloto usa `IRPF_SOURCES`) y `limit` recorta el
    número de semillas en el orden del `MANIFEST`, para que el piloto acotado tenga un tope declarado
    y no dependa de la memoria disponible. Si el filtro no casa
    con ninguna norma del `MANIFEST` —un corpus mínimo de test, una línea futura— se devuelven todas
    y el problema se anota: quedarse sin semillas por un filtro sería peor que recorrer de más.
    """

    document, errors = load_manifest(root)
    if document is None:
        return [], errors

    seeds: list[dict] = []
    problems: list[str] = []
    if limit is not None and limit >= 0:
        document["norms"] = document["norms"][:limit]
    wanted = {str(name) for name in only} if only else None
    matched = 0
    for entry in document["norms"]:
        if wanted is not None and entry.get("id") not in wanted:
            continue
        matched += 1
        if not isinstance(entry, dict):
            problems.append("entrada de `norms` que no es objeto")
            continue
        source_id = entry.get("id")
        local_path = entry.get("local_path")
        if not isinstance(source_id, str) or not source_id:
            problems.append(f"norma sin `id`: {entry!r}")
            continue
        evidence: list[str] = []
        review = False
        target: Path | None = None
        if isinstance(local_path, str) and local_path:
            target = Path(root) / local_path
            evidence.append(local_path)
            if not target.is_file():
                evidence.append(f"falta:{local_path}")
                review = True
                problems.append(f"{source_id}: `{local_path}` no existe en el corpus")
        else:
            review = True
            problems.append(f"{source_id}: sin `local_path` fijado")
        # El `sha256` del MANIFEST no se cree: se comprueba con los bytes del fichero. Un corpus
        # tocado sigue teniendo forma de corpus, y sin esta comparación la evidencia se publicaba
        # como fijada aunque el fichero ya no fuera el que el MANIFEST declara.
        calculado = None
        if target is not None and target.is_file():
            calculado = hashlib.sha256(target.read_bytes()).hexdigest()
        huella_rota = False
        sha256 = entry.get("sha256")
        if isinstance(sha256, str) and sha256:
            evidence.append(f"sha256:{source_id}:{sha256}")
            if not SHA256_RE.match(sha256):
                review = True
                problems.append(f"{source_id}: `sha256` con forma inválida")
            elif calculado is not None and calculado != sha256:
                review = True
                huella_rota = True
                evidence.append(f"sha256_roto:{source_id}:{sha256}!={calculado}")
                problems.append(
                    f"{source_id}: `{local_path}` no es el fichero que fija el MANIFEST "
                    f"(sha256 declarado {sha256[:12]}…, calculado {calculado[:12]}…)"
                )
        else:
            review = True
            problems.append(f"{source_id}: sin `sha256` fijado")
        commit = entry.get("commit")
        if isinstance(commit, str) and commit:
            evidence.append(f"commit:{source_id}:{commit}")
            if not COMMIT_RE.match(commit):
                review = True
                problems.append(f"{source_id}: `commit` con forma inválida")
        else:
            review = True
            problems.append(f"{source_id}: sin `commit` fijado")
        year = entry.get("tax_year")
        if not isinstance(year, int) or isinstance(year, bool):
            year = None
        seeds.append(
            {
                "kind": EVENT_KIND,
                "boe_id": entry.get("boe_id"),
                "article": None,
                "tax_year": year,
                "source_commit": commit if isinstance(commit, str) and COMMIT_RE.match(commit) else None,
                "evidence": evidence,
                "review_required": review,
                "payload": {
                    "source_id": source_id,
                    "unit_path": [],
                    "stage": "semilla",
                    "local_path": local_path if isinstance(local_path, str) else None,
                    "sha256": sha256 if isinstance(sha256, str) else None,
                    "snapshot_of": entry.get("snapshot_of"),
                    "fingerprint": {
                        "sha256": sha256 if isinstance(sha256, str) else None,
                        "sha256_calculado": calculado,
                        "huella_rota": huella_rota,
                        "commit": commit if isinstance(commit, str) else None,
                    },
                },
            }
        )
    if wanted is not None and not matched:
        todas, problemas_todas = manifest_seeds(root)
        return todas, [
            f"ninguna semilla del filtro ({', '.join(sorted(wanted))}) está en el MANIFEST: "
            "se recorren todas"
        ] + problemas_todas
    return seeds, problems


def huellas_rotas(seeds: Sequence[dict]) -> list[str]:
    """Semillas cuyo fichero no es el que fija el `MANIFEST` (`sha256` declarado ≠ calculado).

    No se arregla el corpus ni se reescribe el `MANIFEST`: se dice qué norma no cuadra y el flujo
    deja de declararse completo, para que una fuente tocada no se lea como evidencia verificada.
    """

    rotas: list[str] = []
    for seed in seeds:
        payload = seed.get("payload") or {}
        fingerprint = payload.get("fingerprint") or {}
        if fingerprint.get("huella_rota"):
            rotas.append(str(payload.get("source_id")))
    return rotas


# ---------------------------------------------------------------------------
# Carga de componentes y contrato común
# ---------------------------------------------------------------------------


def module_path(scripts_dir: Path, kind: str) -> Path:
    """Primer nombre de fichero admitido que exista para `kind` (`scripts/<x>.py`)."""

    for pattern in MODULE_PATTERNS:
        candidate = Path(scripts_dir) / pattern.format(kind=kind)
        if candidate.is_file():
            return candidate
    return Path(scripts_dir) / MODULE_PATTERNS[0].format(kind=kind)


def load_module(scripts_dir: Path, kind: str) -> tuple[Any | None, Path, str | None]:
    """Importa el componente de `kind`. Devuelve (módulo, ruta, error)."""

    path = module_path(scripts_dir, kind)
    if not path.is_file():
        return None, path, f"no existe `{path.name}`"
    spec = importlib.util.spec_from_file_location(f"inv19_{kind}", path)
    if spec is None or spec.loader is None:
        return None, path, f"no se puede importar `{path}`"
    module = importlib.util.module_from_spec(spec)
    # El módulo se registra antes de ejecutarlo: `@dataclass` (y cualquier introspección que use
    # `cls.__module__`) busca la clase en `sys.modules` y, si no está, revienta con un
    # `AttributeError` que no tiene nada que ver con el componente.
    sys.modules[spec.name] = module
    try:
        spec.loader.exec_module(module)
    except Exception as exc:  # noqa: BLE001 - el informe publica el error de importación
        sys.modules.pop(spec.name, None)
        return None, path, f"error al importar: {exc.__class__.__name__}: {exc}"
    return module, path, None


def check_signature(func: Any) -> tuple[list[str], list[str]]:
    """Comprueba `run(root, events)`: dos parámetros posicionales, sin obligatorios de más."""

    errors: list[str] = []
    warnings: list[str] = []
    try:
        signature = inspect.signature(func)
    except (TypeError, ValueError) as exc:
        return [f"no se puede inspeccionar la firma: {exc}"], warnings
    positional = [
        parameter
        for parameter in signature.parameters.values()
        if parameter.kind
        in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)
    ]
    if len(positional) < 2:
        errors.append(
            f"`run` debe aceptar (root, events); declara {len(positional)} parámetro(s) posicional(es)"
        )
    for parameter in positional[:2]:
        if parameter.default is not inspect.Parameter.empty:
            warnings.append(f"`run` da valor por defecto a `{parameter.name}`")
    for parameter in signature.parameters.values():
        if parameter.kind is inspect.Parameter.VAR_KEYWORD:
            warnings.append("`run` acepta `**kwargs`: el contrato no los usa")
    return errors, warnings


def network_imports(source: str) -> list[str]:
    """Imports de red del módulo: se informan como aviso, no se pueden impedir desde aquí."""

    return sorted({match.group(1) for match in NETWORK_IMPORT_RE.finditer(source)})


def _cli_help_ok(path: Path) -> bool:
    """`--help` del componente responde 0: hay CLI, aunque no fije la forma de sus eventos."""

    import subprocess

    try:
        result = subprocess.run(
            [sys.executable, str(path), "--help"],
            cwd=str(path.parent.parent),
            capture_output=True,
            text=True,
            timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return result.returncode == 0


@dataclass
class KindCheck:
    """Resultado de comprobar un componente. `errors` rompe la puerta; `warnings` solo informa."""

    kind: str
    path: str
    present: bool
    ok: bool = False
    cli: str = "no"
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    eventos: int = 0
    segundos: float = 0.0

    def as_dict(self) -> dict[str, Any]:
        return {
            "kind": self.kind,
            "ruta": self.path,
            "present": self.present,
            "ok": self.ok,
            "cli": self.cli,
            "errors": self.errors,
            "warnings": self.warnings,
            "eventos": self.eventos,
            "segundos": round(self.segundos, 3),
        }


def manifest_anchors(root: Path) -> dict[str, str]:
    """`source_id` → `sources/MANIFEST.json:<línea>`: el ancla rastreable de cada fuente fijada."""

    path = Path(root) / MANIFEST_REL
    if not path.is_file():
        return {}
    anchors: dict[str, str] = {}
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        for match in MANIFEST_ID_RE.finditer(line):
            anchors.setdefault(match.group("id"), f"{MANIFEST_REL.as_posix()}:{lineno}")
    return anchors


def classify_evidence(
    items: Sequence[str], root: Path
) -> dict[str, list[str]]:
    """Clasifica la evidencia de un evento: `fijada`, `manifest`, `estructurada` o `prosa`.

    `fijada` es la única que un consumidor puede saltar a ver: `ruta:línea` con el fichero en
    disco. `estructurada` (`boe:`, `commit:`, `sha256:`) identifica la fuente pero no la línea;
    `prosa` es una miga legible (`MANIFEST › …`) que no se puede seguir. Se informan las cuatro:
    el integrador no borra la prosa, la cuenta.
    """

    base = Path(root)
    buckets: dict[str, list[str]] = {"fijada": [], "manifest": [], "estructurada": [], "prosa": []}
    for item in items:
        if not isinstance(item, str) or not item.strip():
            continue
        anchor = ANCHOR_RE.match(item)
        if item.startswith("sources/MANIFEST.json"):
            buckets["manifest"].append(item)
        elif anchor and (base / anchor.group("path")).is_file():
            buckets["fijada"].append(item)
        elif item.split(":", 1)[0] in {"boe", "commit", "sha256"}:
            buckets["estructurada"].append(item)
        else:
            buckets["prosa"].append(item)
    return buckets


def normalize_unit_path(unit_path: Sequence[Any]) -> tuple[list[str], bool]:
    """Une el ordinal partido que publica el corpus: `["3", "ª"]` → `["3.ª"]`.

    `ª` suelto no es apartado ni letra: es la segunda mitad de `3.ª`, que el extractor separó. Se
    une con el número que lo precede y se declara; no se descarta ni se convierte en otra cosa.
    """

    tokens = [str(step) for step in unit_path]
    salida: list[str] = []
    unido = False
    for token in tokens:
        if token in {"ª", "º"} and salida and salida[-1].isdigit():
            salida[-1] = f"{salida[-1]}.{token}"
            unido = True
            continue
        salida.append(token)
    return salida, unido


def normalize_event(
    event: dict[str, Any], root: Path, anchors: dict[str, str]
) -> tuple[dict[str, Any], list[str]]:
    """Completa lo que el `MANIFEST` demuestra y **declara** lo derivado.

    - `boe_id` ausente con `payload.source_id` fijado: se rellena desde el `MANIFEST` y se anota
      `payload.derivado.boe_id = "MANIFEST"` (nunca se inventa un boletín).
    - Se añade el ancla `sources/MANIFEST.json:<línea>` de esa fuente a la evidencia, para que el
      evento tenga al menos una miga rastreable.

    Devuelve `(evento, campos_derivados)`. No toca el `kind`, ni el `article`, ni la evidencia que
    ya venía: añade, no sustituye.
    """

    normalizado = copy.deepcopy(event)
    payload = normalizado.setdefault("payload", {})
    source_id = payload.get("source_id")
    anchor = anchors.get(str(source_id)) if source_id else None
    derivados: list[str] = []
    if source_id and anchor:
        if normalizado.get("boe_id") is None:
            manifest, _ = load_manifest(root)
            boe_id = None
            if manifest:
                for entry in manifest.get("norms") or []:
                    if isinstance(entry, dict) and entry.get("id") == source_id:
                        boe_id = entry.get("boe_id")
                        break
            if isinstance(boe_id, str) and boe_id:
                normalizado["boe_id"] = boe_id
                derivados.append("boe_id")
                derivado = payload.get("derivado")
                if not isinstance(derivado, dict):
                    derivado = {}
                derivado["boe_id"] = "MANIFEST"
                payload["derivado"] = derivado
        evidence = normalizado.setdefault("evidence", [])
        if isinstance(evidence, list) and anchor not in evidence:
            evidence.append(anchor)
            derivados.append("ancla")
        unit_path = payload.get("unit_path")
        if isinstance(unit_path, list):
            unido, cambio = normalize_unit_path(unit_path)
            if cambio:
                payload["unit_path"] = unido
                derivado = payload.get("derivado")
                if not isinstance(derivado, dict):
                    derivado = {}
                derivado["unit_path"] = "ordinal"
                payload["derivado"] = derivado
                derivados.append("unit_path")
    return normalizado, derivados


def probe_seed(root: Path | None = None) -> dict[str, Any]:
    """Semilla válida para llamar a un componente en la comprobación de contrato.

    Si el `MANIFEST` fijado trae la LIRPF, se usa su semilla real (con `local_path`, `sha256` y
    `commit`): un componente que lee la fuente por la semilla no se queda sin ella por la prueba.
    """

    if root is not None:
        seeds, _ = manifest_seeds(Path(root))
        for seed in seeds:
            if (seed.get("payload") or {}).get("source_id") == "LIRPF_35_2006":
                probe = copy.deepcopy(seed)
                probe["article"] = "art-24"
                probe["payload"]["unit_path"] = []
                return probe
    return {
        "kind": EVENT_KIND,
        "boe_id": "BOE-A-2006-20764",
        "article": "art-24",
        "tax_year": 2026,
        "source_commit": "0" * 40,
        "evidence": ["sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:974"],
        "review_required": False,
        "payload": {
            "source_id": "LIRPF_35_2006",
            "unit_path": [],
            "stage": "semilla",
        },
    }


def check_kind(root: Path, kind: str, scripts_dir: Path | None = None) -> KindCheck:
    """Comprueba un componente: importación, firma, retorno, no mutación, eventos y CLI."""

    base = Path(root)
    directory = Path(scripts_dir) if scripts_dir is not None else base / SCRIPTS_REL
    path = module_path(directory, kind)
    check = KindCheck(kind=kind, path=str(path), present=path.is_file())
    if not check.present:
        check.errors.append(f"falta `{path.name}`")
        return check

    module, loaded_path, error = load_module(directory, kind)
    if error or module is None:
        check.errors.append(error or "no se pudo cargar")
        return check

    source = loaded_path.read_text(encoding="utf-8", errors="replace")
    found = network_imports(source)
    if found:
        check.warnings.append(f"importa red ({', '.join(found)}): el flujo corre offline")

    func = getattr(module, "run", None)
    if not callable(func):
        check.errors.append("no expone `run(root, events)`")
        return check
    signature_errors, signature_warnings = check_signature(func)
    check.errors.extend(signature_errors)
    check.warnings.extend(signature_warnings)

    declared = getattr(module, "EVENT_KIND", None) or getattr(module, "KIND", None)
    esperado = (f"inv_{kind}", EVENT_KIND)
    if declared is not None and declared not in esperado:
        check.errors.append(
            f"declara `{declared}` como `kind` y el contrato de la línea es `inv_{kind}` o `{EVENT_KIND}`"
        )

    entrada = [probe_seed(base)]
    before = copy.deepcopy(entrada)
    started = time.perf_counter()
    try:
        salida = func(base, entrada)
    except Exception as exc:  # noqa: BLE001 - un componente que revienta es un fallo de contrato
        check.segundos = time.perf_counter() - started
        check.errors.append(f"`run` lanzó {exc.__class__.__name__}: {exc}")
        check.errors.extend(traceback.format_exc().splitlines()[-3:])
        return check
    check.segundos = time.perf_counter() - started

    if entrada != before:
        check.errors.append("`run` muta la lista que recibe: el integrador entrega una copia, pero el contrato es puro")

    if not isinstance(salida, list):
        check.errors.append(f"`run` debe devolver list, devolvió {type(salida).__name__}")
        return check

    añadidos, lectura = new_events(entrada, salida)
    if lectura == "acumulada":
        check.warnings.append("devuelve la entrada con lo suyo añadido (lectura acumulada)")
    check.eventos = len(añadidos)
    if not añadidos:
        check.warnings.append("no añade ningún evento con la semilla de prueba")
    issues = validate_events(añadidos)
    errors, warnings = split_issues(issues)
    check.errors.extend(limited([issue.render() for issue in errors]))
    check.warnings.extend(limited([issue.render() for issue in warnings]))

    ajenas = sorted(
        {
            etapa
            for etapa in (event_stage(event) for event in añadidos)
            if etapa and etapa != kind
        }
    )
    if ajenas:
        check.warnings.append(f"eventos de otra etapa en la salida: {', '.join(ajenas)}")

    check.cli = "sí" if _cli_help_ok(loaded_path) else "no"
    if check.cli == "no":
        check.warnings.append("`--help` no responde 0: sin CLI utilizable")
    check.ok = not check.errors
    return check


def check_contract(root: Path, scripts_dir: Path | None = None) -> dict[str, Any]:
    """Contrato de los once componentes. `pendientes` son los ausentes; `incumplen`, los rotos."""

    checks = [check_kind(root, kind, scripts_dir) for kind in STAGES]
    pendientes = [check.kind for check in checks if not check.present]
    incumplen = [check.kind for check in checks if check.present and not check.ok]
    return {
        "schema": CONTRACT_SCHEMA,
        "root": str(Path(root)),
        "kinds": [check.as_dict() for check in checks],
        "pendientes": pendientes,
        "incumplen": incumplen,
        "estado": "ausente" if len(pendientes) == len(STAGES) else ("incompleto" if pendientes else "completo"),
    }


# ---------------------------------------------------------------------------
# Flujo: de las semillas del MANIFEST al inventario
# ---------------------------------------------------------------------------


@dataclass
class Stage:
    """Una etapa ejecutada: qué entró, qué añadió y con qué estado quedó."""

    kind: str
    status: str
    entrada: int = 0
    salida: int = 0
    nuevos: int = 0
    duplicados: int = 0
    lectura: str = "propia"
    ruta: str = ""
    cli: str = "no"
    segundos: float = 0.0
    rss_mb: float | None = None
    descartados: int = 0
    #: Ventanas (lotes) que sostienen la fila: 1 en el flujo directo, N en el modo por lotes.
    lotes: int = 1
    errores: list[str] = field(default_factory=list)
    avisos: list[str] = field(default_factory=list)

    def as_dict(self) -> dict[str, Any]:
        return {
            "kind": self.kind,
            "status": self.status,
            "entrada": self.entrada,
            "salida": self.salida,
            "nuevos": self.nuevos,
            "duplicados": self.duplicados,
            "lectura": self.lectura,
            "ruta": self.ruta,
            "cli": self.cli,
            "segundos": round(self.segundos, 3),
            "rss_mb": self.rss_mb,
            "descartados": self.descartados,
            "lotes": self.lotes,
            "errores": self.errores,
            "avisos": self.avisos,
        }


@dataclass
class ResultadoEtapa:
    """Una etapa ejecutada sobre una ventana: su fila del informe y lo que añadió."""

    stage: Stage
    fresh: list[dict] = field(default_factory=list)
    pendiente: bool = False
    fallo: bool = False
    ejecutada: bool = False


#: Gravedad de los estados de una etapa, para fusionar los lotes de uno en uno sin perder el peor.
GRAVEDAD: dict[str, int] = {"ok": 0, "invalido": 1, "fallido": 2, "ausente": 3}


def fusionar_stages(filas: Sequence[Stage]) -> Stage:
    """Un solo renglón por etapa a partir de sus lotes: se suman cifras y se queda el peor estado.

    El informe publica una fila por etapa —once, no once por lote— para que se pueda leer de un
    vistazo; `lotes` dice cuántas ventanas la sostienen. Avisos y errores se recortan como en el
    flujo directo: cien veces el mismo aviso no informa de nada.
    """

    if not filas:
        return Stage(kind="", status="ausente")
    primero = filas[0]
    peor = max(filas, key=lambda fila: GRAVEDAD.get(fila.status, 3))
    errores: list[str] = []
    avisos: list[str] = []
    for fila in filas:
        errores.extend(fila.errores)
        avisos.extend(fila.avisos)
    return Stage(
        kind=primero.kind,
        status=peor.status,
        entrada=sum(fila.entrada for fila in filas),
        salida=sum(fila.salida for fila in filas),
        nuevos=sum(fila.nuevos for fila in filas),
        duplicados=sum(fila.duplicados for fila in filas),
        lectura=primero.lectura,
        ruta=primero.ruta,
        cli=primero.cli,
        segundos=sum(fila.segundos for fila in filas),
        rss_mb=max((fila.rss_mb or 0.0) for fila in filas) or None,
        descartados=sum(fila.descartados for fila in filas),
        errores=limited(errores),
        avisos=limited(list(dict.fromkeys(avisos))),
        lotes=len(filas),
    )


def _ejecutar_etapa(
    base: Path,
    directory: Path,
    kind: str,
    *,
    entrada: list[dict],
    esperado: list[dict],
    limite: int | None,
    anchors: dict[str, str],
    seen: set[bytes],
) -> ResultadoEtapa:
    """El cuerpo de una etapa, sin decidir qué ventana recibe: eso lo pone quien llama.

    El modo directo le da la historia entera y el modo por lotes, la rebanada de un lote. Todo lo
    que se publica —estado, avisos, descartes y contadores— sale de aquí, así que los dos modos no
    pueden diferir en la forma del informe aunque difieran en la ventana.
    """

    path = module_path(directory, kind)
    if not path.is_file():
        return ResultadoEtapa(Stage(kind=kind, status="ausente", ruta=str(path)), pendiente=True)

    module, _loaded, error = load_module(directory, kind)
    if error or module is None:
        return ResultadoEtapa(
            Stage(kind=kind, status="fallido", ruta=str(path), errores=[error or "no se pudo cargar"]),
            pendiente=True,
            fallo=True,
        )

    func = getattr(module, "run", None)
    if not callable(func):
        return ResultadoEtapa(
            Stage(kind=kind, status="fallido", ruta=str(path), errores=["no expone `run(root, events)`"]),
            pendiente=True,
            fallo=True,
        )

    # Se pasa una lista nueva (así un `append` del componente no toca la historia) y se compara con
    # la instantánea previa a la llamada: la mutación de la entrada se detecta y se informa.
    pasada = list(entrada)
    started = time.perf_counter()
    try:
        salida = func(base, pasada)
    except Exception as exc:  # noqa: BLE001 - una etapa que revienta se informa, no se disimula
        elapsed = time.perf_counter() - started
        return ResultadoEtapa(
            Stage(
                kind=kind,
                status="fallido",
                entrada=len(entrada),
                ruta=str(path),
                segundos=elapsed,
                errores=[f"`run` lanzó {exc.__class__.__name__}: {exc}"],
            ),
            pendiente=True,
            fallo=True,
        )
    elapsed = time.perf_counter() - started

    avisos: list[str] = []
    if pasada != esperado[: len(pasada)]:
        avisos.append(
            "muta la lista que recibe: el integrador le da una lista nueva y la comparación lo caza"
        )
    añadidos, lectura = new_events(esperado, salida)
    descartados_salida = 0
    if limite and len(añadidos) > limite:
        descartados_salida = len(añadidos) - limite
        añadidos = añadidos[:limite]
        avisos.append(f"{descartados_salida} evento(s) descartados por el tope de {limite} de la prueba")
    if lectura == "no_lista":
        return ResultadoEtapa(
            Stage(
                kind=kind,
                status="invalido",
                entrada=len(entrada),
                ruta=str(path),
                segundos=elapsed,
                errores=[f"devolvió {type(salida).__name__} y el contrato es list[dict]"],
            ),
            pendiente=True,
            fallo=True,
        )

    issues = validate_events(añadidos)
    errors, warnings = split_issues(issues)
    avisos.extend(limited([issue.render() for issue in warnings]))
    if errors:
        return ResultadoEtapa(
            Stage(
                kind=kind,
                status="invalido",
                entrada=len(entrada),
                salida=len(salida) if isinstance(salida, list) else 0,
                ruta=str(path),
                segundos=elapsed,
                errores=limited([issue.render() for issue in errors]),
                avisos=avisos,
            ),
            pendiente=True,
            fallo=True,
        )

    # Lo que el MANIFEST puede demostrar se completa aquí y se declara en `payload.derivado`.
    derivados = 0
    normalizados: list[dict] = []
    for event in añadidos:
        normalizado, campos = normalize_event(event, base, anchors)
        if campos:
            derivados += 1
        normalizados.append(normalizado)
    añadidos = normalizados
    if derivados:
        avisos.append(f"{derivados} evento(s) completados desde el MANIFEST (`boe_id` y ancla)")

    fresh: list[dict] = []
    duplicados = 0
    # Las huellas de esta entrega se apartan sin tocar `seen`: lo que aquí se descarta por repetido
    # es exactamente lo que quien llama ya tiene, y es él quien registra lo aceptado (la lista del
    # flujo directo o el almacén de los lotes). Así el almacén no puede creer que ya escribió algo
    # que solo pasó por el filtro.
    pendientes: set[bytes] = set()
    for event in añadidos:
        fingerprint = huella(event)
        if fingerprint in seen or fingerprint in pendientes:
            duplicados += 1
            continue
        pendientes.add(fingerprint)
        fresh.append(event)
    if duplicados:
        avisos.append(f"{duplicados} evento(s) idénticos a otros ya presentes: no se duplican")
    if not añadidos:
        avisos.append("la etapa no añadió eventos con esta entrada")

    return ResultadoEtapa(
        Stage(
            kind=kind,
            status="ok",
            entrada=len(entrada),
            salida=len(salida) if isinstance(salida, list) else 0,
            nuevos=len(fresh),
            duplicados=duplicados,
            lectura=lectura,
            ruta=str(path),
            cli="no_probado",
            segundos=elapsed,
            rss_mb=current_rss_mb(),
            descartados=descartados_salida,
            avisos=avisos,
        ),
        fresh=fresh,
        ejecutada=True,
    )


def _cierre_informe(
    base: Path,
    *,
    estado: str,
    results: Sequence[Stage],
    pendientes: Sequence[str],
    limite: int | None,
    max_rss_mb: int | None,
    aviso_tope: str | None,
    historia: Any,
    semillas: Sequence[dict],
    lotes: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """El informe del flujo, con la historia tal y como se haya guardado (lista o almacén)."""

    if estado == "completo" and pendientes:
        estado = "incompleto"
    informe: dict[str, Any] = {
        "schema": SCHEMA,
        "root": str(base),
        "estado": estado,
        "alcance": "subconjunto" if limite else "corpus",
        "recortado": bool(limite),
        # Un tope duro que la plataforma no admite (macOS rechaza `RLIMIT_AS`) no se calla: se
        # publica con el RSS medido al lado, para que nadie lea «acotado» donde no lo está.
        "tope_memoria": {
            "pedido_mb": int(max_rss_mb) if max_rss_mb else None,
            "aplicado": aviso_tope is None,
            "aviso": aviso_tope,
        },
        "limite_eventos": limite,
        "rss_max_mb": max((stage.rss_mb or 0.0) for stage in results) if results else None,
        "etapas": [stage.as_dict() for stage in results],
        "pendientes": list(pendientes),
        "eventos": historia,
        "semillas": list(semillas),
        "resumen": summarize(historia, seeds=semillas, root=base),
    }
    if lotes is not None:
        informe["lotes"] = lotes
    return informe


def run_pipeline(
    root: Path,
    seed_events: Sequence[dict] | None = None,
    *,
    scripts_dir: Path | None = None,
    stages: Sequence[str] = STAGES,
    corpus_seeds: bool = False,
    limit_events: int | None = None,
    max_rss_mb: int | None = None,
    batch_size: int | None = DEFAULT_BATCH_SIZE,
) -> dict[str, Any]:
    """Encadena los componentes presentes sobre la historia acumulada. No lanza por uno ausente.

    `limit_events` acota la prueba a un subconjunto declarado: cada etapa recibe y deja como mucho
    esa cifra de eventos, en el orden en que llegaron, y lo descartado se cuenta en `descartados` y
    en `alcance: "subconjunto"`. Un informe recortado nunca se presenta como el corpus entero.
    `max_rss_mb` es el tope duro del proceso; si el sistema lo permite, se aplica aquí mismo.

    `corpus_seeds` distingue las dos entradas posibles:

    - `False` (contrato público de `run`): lo que llega es **historia ya acumulada** y cada etapa la
      recibe con lo suyo añadido.
    - `True` (`simulate`, `inventory`, `pilot`): lo que llega son las **semillas del corpus**
      —declaraciones de fuente del `MANIFEST`, no eventos de inventario—. Se entregan a la primera
      etapa presente y no entran en la historia, así que una etapa posterior no vuelve a contar la
      fuente como si fuera un precepto. El informe las conserva en `semillas`.

    `batch_size` decide cuántas normas ve una etapa a la vez: `None`, o un corpus que quepa en un
    solo lote, es el flujo directo de siempre. Con más de un lote la historia consolidada vive en un
    `AlmacenEventos` en disco y cada etapa recibe solo la rebanada del lote que toca, así que el pico
    de memoria es el del lote más caro y no el del corpus. El alcance no cambia —se recorren todas
    las normas— y `remisiones` se resuelve una sola vez sobre el índice consolidado: esa es la fase
    de cruce que conserva las remisiones entre normas de lotes distintos.
    """

    base = Path(root)
    directory = Path(scripts_dir) if scripts_dir is not None else base / SCRIPTS_REL
    aviso_tope = apply_memory_limit(max_rss_mb) if max_rss_mb else None
    # Una historia ya volcada se lee tal cual: materializarla aquí sería volver a tener el corpus
    # entero en memoria justo para lo que el modo por lotes existe.
    heredada = seed_events if isinstance(seed_events, AlmacenEventos) else None
    given = (
        []
        if heredada is not None
        else [dict(event) if isinstance(event, dict) else event for event in (seed_events or [])]
    )
    lotes = planificar_lotes(given, batch_size) if heredada is None else heredada.plan()
    if heredada is None and len(lotes) <= 1:
        return _flujo_una_pasada(
            base,
            directory,
            given,
            stages=stages,
            corpus_seeds=corpus_seeds,
            limit_events=limit_events,
            max_rss_mb=max_rss_mb,
            aviso_tope=aviso_tope,
        )
    return _flujo_por_lotes(
        base,
        directory,
        given,
        lotes=lotes,
        heredada=heredada,
        stages=stages,
        corpus_seeds=corpus_seeds,
        limit_events=limit_events,
        max_rss_mb=max_rss_mb,
        aviso_tope=aviso_tope,
        batch_size=batch_size,
    )


def _flujo_una_pasada(
    base: Path,
    directory: Path,
    given: list[dict],
    *,
    stages: Sequence[str],
    corpus_seeds: bool,
    limit_events: int | None,
    max_rss_mb: int | None,
    aviso_tope: str | None,
) -> dict[str, Any]:
    """El flujo directo: una sola ventana con toda la historia, como antes de los lotes."""

    # Copia superficial por evento: basta para que un componente no cambie las claves de arriba, y
    # la historia acumulada ya es propiedad del flujo. Copiarla en profundidad por etapa eran dos
    # corpus más en memoria (medido: 12 GB en la doble pasada). Los componentes no deben mutar el
    # `payload`; si lo hacen, el defecto es suyo y el informe lo publica.
    history: list[dict] = [] if corpus_seeds else list(given)
    seeds_original = copy.deepcopy(given) if corpus_seeds else []
    entry: list[dict] = list(given) if corpus_seeds else []
    results: list[Stage] = []
    pendientes: list[str] = []
    estado = "completo"
    limite = int(limit_events) if limit_events is not None and limit_events > 0 else None
    # Huellas ya vistas, incrementales: recalcularlas por etapa era O(etapas × historia) de JSON.
    seen: set[bytes] = {huella(event) for event in history}
    anchors = manifest_anchors(base)
    # Una semilla cuyo fichero no es el que el MANIFEST declara deja el flujo `incompleto`: sus
    # eventos se publican con la huella rota a la vista, pero no cuentan como evidencia fijada.
    rotas = huellas_rotas(seeds_original)
    if rotas:
        pendientes.append(f"huella_rota:{','.join(sorted(rotas))}")
        estado = "incompleto"

    for position, kind in enumerate(stages):
        # Solo lo que existe **antes** de esta etapa: un componente no consume sus propios hallazgos
        # ni los de las etapas que van detrás. Sin ese corte, la doble pasada del piloto realimentaba
        # el flujo con su propia salida y crecía en cada vuelta (idempotencia).
        posteriores = {f"inv_{name}" for name in stages[position:]}
        previa = [event for event in history if event_kind(event) not in posteriores]
        esperado = list(entry) + previa
        # El tope de la prueba se aplica **después** del corte: recorta lo que la etapa ve, no la
        # historia que ya existe, y lo descartado se cuenta aparte.
        entrada = list(esperado[:limite] if limite else esperado)
        resultado = _ejecutar_etapa(
            base,
            directory,
            kind,
            entrada=entrada,
            esperado=esperado,
            limite=limite,
            anchors=anchors,
            seen=seen,
        )
        resultado.stage.descartados += (len(esperado) - len(entrada)) if limite else 0
        results.append(resultado.stage)
        if resultado.ejecutada:
            entry = []
        if resultado.pendiente:
            pendientes.append(kind)
            if resultado.fallo:
                estado = "fallido"
            elif estado == "completo":
                estado = "incompleto"
            continue
        seen.update(huella(event) for event in resultado.fresh)
        history.extend(resultado.fresh)

    return _cierre_informe(
        base,
        estado=estado,
        results=results,
        pendientes=pendientes,
        limite=limite,
        max_rss_mb=max_rss_mb,
        aviso_tope=aviso_tope,
        historia=history,
        semillas=seeds_original,
    )


def _eventos_de_cruce(historia: AlmacenEventos, limite: int | None) -> list[dict]:
    """Lo que la fase de cruce necesita de la historia: los eventos que declaran un cambio.

    `remisiones` construye el grafo del corpus entero desde `sources/` y de la historia solo lee
    `payload.cambio` / `payload.change` (todo lo demás lo descarta `eventos_de_cambios`). Pasarle la
    historia entera sería volver a tenerla en memoria sin que cambiara un solo vínculo; pasarle esta
    lista da exactamente el mismo resultado con el tamaño de lo que declara cambios.
    """

    seleccion: list[dict] = []
    for event in historia:
        payload = event.get("payload") if isinstance(event, dict) else None
        if isinstance(payload, dict) and any(clave in payload for clave in CAMBIO_KEYS):
            seleccion.append(event)
        if limite and len(seleccion) >= limite:
            break
    return seleccion[:limite] if limite else seleccion


def cruce_de_lotes(historia: Iterable[dict], almacen: AlmacenEventos) -> dict[str, Any]:
    """Informe del cruce: cuántas aristas de remisión van de un lote a otro.

    Las remisiones se resuelven una sola vez sobre el índice consolidado, así que una arista entre
    dos normas de lotes distintos no puede perderse. Lo que hay que publicar es **cuántas hay**: un
    cero significaría que el corpus no cruza normas y que el modo por lotes no se ha probado contra
    ningún enlace real. `sin_lote` cuenta las aristas con un extremo fuera del plan de lotes, que es
    el único agujero posible de esa fase.
    """

    aristas: set[tuple[str, str]] = set()
    vistas = 0
    entre_leyes = 0
    entre_lotes = 0
    sin_lote = 0
    for event in historia:
        payload = event.get("payload") if isinstance(event, dict) else None
        if not isinstance(payload, dict) or payload.get("tipo") != "remision":
            continue
        vistas += 1
        origen = str(payload.get("origen") or "")
        destino = str(payload.get("destino") or "")
        aristas.add((origen, destino))
        if payload.get("entre_leyes"):
            entre_leyes += 1
        lote_origen = almacen.lote_de_norma(origen.split("#", 1)[0])
        lote_destino = almacen.lote_de_norma(destino.split("#", 1)[0])
        if lote_origen is None or lote_destino is None:
            sin_lote += 1
        elif lote_origen != lote_destino:
            entre_lotes += 1
    return {
        "fase": "remisiones sobre el índice consolidado, una sola pasada",
        "aristas": vistas,
        "distintas": len(aristas),
        "entre_leyes": entre_leyes,
        "entre_lotes": entre_lotes,
        "sin_lote": sin_lote,
    }


def _ventana_de_lote(
    almacen: AlmacenEventos,
    indice: int,
    posteriores: set[str],
    limite: int | None,
    *,
    semillas: Sequence[dict] = (),
) -> tuple[list[dict], int]:
    """Lo que ve una etapa en un lote: sus semillas y su rebanada de lo anterior a la etapa.

    Devuelve la ventana y cuántos eventos se quedaron fuera por el tope de la prueba, para que el
    descarte se cuente en el lote que lo produjo en vez de perderse en la suma.
    """

    esperado: list[dict] = list(semillas)
    for event in almacen.iter_lote(indice):
        if event_kind(event) not in posteriores:
            esperado.append(event)
    if limite:
        return esperado[:limite], max(len(esperado) - limite, 0)
    return esperado, 0


def _flujo_por_lotes(
    base: Path,
    directory: Path,
    given: list[dict],
    *,
    lotes: Sequence[Lote],
    heredada: AlmacenEventos | None,
    stages: Sequence[str],
    corpus_seeds: bool,
    limit_events: int | None,
    max_rss_mb: int | None,
    aviso_tope: str | None,
    batch_size: int | None,
) -> dict[str, Any]:
    """El flujo por lotes: una ventana por lote y la historia consolidada en disco.

    Se recorre el corpus entero —cada lote aporta sus normas y no se recorta ninguna— y lo que cambia
    es cuánto se pide a la vez. Después de cada etapa se sueltan las ventanas y se llama a
    `gc.collect`: el pico deja de ser la suma del corpus y pasa a ser el del lote más caro.
    """

    seeds_original = copy.deepcopy(given) if corpus_seeds else []
    results: list[Stage] = []
    pendientes: list[str] = []
    estado = "completo"
    limite = int(limit_events) if limit_events is not None and limit_events > 0 else None
    anchors = manifest_anchors(base)
    rotas = huellas_rotas(seeds_original)
    if rotas:
        pendientes.append(f"huella_rota:{','.join(sorted(rotas))}")
        estado = "incompleto"

    almacen = AlmacenEventos(lotes, directorio=base / TARGET_REL / "lotes", base=heredada)
    # Un solo conjunto de huellas para las dos piezas: la historia que llegó y la que se va aceptando.
    seen = almacen.vistas
    for event in given:
        seen.add(huella(event))
    if heredada is not None:
        for event in heredada:
            seen.add(huella(event))
    try:
        semillas_por_lote: dict[int, tuple[dict, ...]] = {}
        if corpus_seeds:
            semillas_por_lote = {lote.indice: lote.semillas for lote in lotes}
        entrega = bool(semillas_por_lote)

        for position, kind in enumerate(stages):
            posteriores = {f"inv_{name}" for name in stages[position:]}
            if kind in CRUCE_STAGES and len(lotes) > 1:
                # Fase de cruce: una sola llamada sobre el índice consolidado. Las aristas que
                # produce remiten a normas de lotes distintos por construcción, así que se reparten
                # a su lote después de obtenerlas.
                entrada = _eventos_de_cruce(almacen, limite)
                if entrega:
                    # Solo si ninguna etapa anterior llegó a correr: las semillas son de la primera
                    # etapa presente, como en el flujo directo.
                    entrada = [event for lote in lotes for event in lote.semillas] + entrada
                    entrega = False
                    semillas_por_lote = {}
                resultado = _ejecutar_etapa(
                    base,
                    directory,
                    kind,
                    entrada=entrada,
                    esperado=entrada,
                    limite=None,
                    anchors=anchors,
                    seen=seen,
                )
                almacen.anadir(resultado.fresh)
                results.append(resultado.stage)
                if resultado.pendiente:
                    pendientes.append(kind)
                    if resultado.fallo:
                        estado = "fallido"
                    elif estado == "completo":
                        estado = "incompleto"
                del resultado, entrada
                gc.collect()
                continue

            filas: list[Stage] = []
            corrio = False
            # Se recorre el plan **y** el lote común, que se abre en cuanto aparece un evento que
            # no se puede atribuir a una norma: lo que no tiene norma también se procesa, y en su
            # propia ventana, igual que la doble pasada encontrará.
            for indice in almacen.indices():
                ventana, descartados = _ventana_de_lote(
                    almacen,
                    indice,
                    posteriores,
                    limite,
                    semillas=semillas_por_lote.get(indice, ()) if entrega else (),
                )
                resultado = _ejecutar_etapa(
                    base,
                    directory,
                    kind,
                    entrada=ventana,
                    esperado=ventana,
                    limite=limite,
                    anchors=anchors,
                    seen=seen,
                )
                resultado.stage.descartados += descartados
                filas.append(resultado.stage)
                corrio = corrio or resultado.ejecutada
                pendiente_lote = resultado.pendiente
                fallo_lote = resultado.fallo
                if pendiente_lote:
                    if kind not in pendientes:
                        pendientes.append(kind)
                    if fallo_lote:
                        estado = "fallido"
                    elif estado == "completo":
                        estado = "incompleto"
                else:
                    almacen.anadir(resultado.fresh)
                # La ventana del lote se suelta aquí: sin esto, once lotes son once historias.
                del resultado, ventana
            if corrio and entrega:
                # Las semillas se entregan a la primera etapa que corre, como en el flujo directo:
                # una etapa ausente no se las queda, y cada lote recibe las suyas.
                entrega = False
                semillas_por_lote = {}
            results.append(fusionar_stages(filas))
            del filas
            gc.collect()

        plan = {
            "tamano": int(batch_size) if batch_size else None,
            "lotes": len(lotes),
            "normas_por_lote": [len(lote.normas) for lote in lotes],
            "eventos_por_lote": almacen.cuentas(),
            "almacen": almacen.a_json(),
            "cruce": cruce_de_lotes(
                (event for event in almacen if event_stage(event) == "remisiones"), almacen
            ),
        }
        return _cierre_informe(
            base,
            estado=estado,
            results=results,
            pendientes=pendientes,
            limite=limite,
            max_rss_mb=max_rss_mb,
            aviso_tope=aviso_tope,
            historia=almacen,
            semillas=seeds_original,
            lotes=plan,
        )
    except BaseException:
        almacen.cerrar()
        raise


def summarize(
    events: Iterable[dict], *, seeds: Sequence[dict] | None = None, root: Path | None = None
) -> dict[str, Any]:
    """Cifras del flujo: normas, preceptos, apartados, eventos, revisión y etapas.

    En una sola pasada y sin materializar la historia: en el modo por lotes `events` es un
    `AlmacenEventos` en disco y cada vuelta más sería releerlo entero. La huella se acumula aquí
    —suma de SHA-256 de cada evento, independiente del orden— en vez de recorrerlo otra vez.
    """

    normas: set[str] = set()
    preceptos: set[tuple[str, str]] = set()
    apartados: set[tuple[str, str, tuple[str, ...]]] = set()
    por_etapa: dict[str, int] = {}
    evidencia: dict[str, int] = {"fijada": 0, "manifest": 0, "estructurada": 0, "prosa": 0}
    revisión = 0
    irresolubles = 0
    sin_atribucion = 0
    total = 0
    huella = 0
    modulo = 1 << 256
    for event in events:
        total += 1
        huella = (
            huella + int.from_bytes(hashlib.sha256(canonical(event).encode("utf-8")).digest(), "big")
        ) % modulo
        payload = event.get("payload") if isinstance(event, dict) else None
        payload = payload if isinstance(payload, dict) else {}
        source_id = payload.get("source_id")
        article = event.get("article") if isinstance(event, dict) else None
        if source_id:
            normas.add(str(source_id))
        else:
            sin_atribucion += 1
        if article:
            preceptos.add((str(source_id), str(article)))
            if payload.get("unit_path"):
                apartados.add(
                    (
                        str(source_id),
                        str(article),
                        tuple(str(step) for step in payload["unit_path"]),
                    )
                )
        stage = event_stage(event) or "sin_etapa"
        por_etapa[stage] = por_etapa.get(stage, 0) + 1
        if event.get("review_required"):
            revisión += 1
        for name, items in classify_evidence(event.get("evidence") or [], root).items():
            evidencia[name] += len(items)
        if isinstance(article, str) and UNRESOLVED_ARTICLE_RE.search(article):
            irresolubles += 1
    return {
        "normas": len(normas),
        "preceptos": len(preceptos),
        "apartados": len(apartados),
        "eventos": total,
        "semillas": len(seeds or []),
        "revision": revisión,
        "evidencia": evidencia,
        "identificadores_irresolubles": irresolubles,
        "sin_atribucion": sin_atribucion,
        "por_etapa": dict(sorted(por_etapa.items())),
        "huella": f"{huella:064x}",
    }


def inventory_rows(events: Sequence[dict]) -> list[dict[str, Any]]:
    """Filas del inventario: una por (norma, precepto, apartado) con su evidencia y su etapa."""

    rows: dict[tuple[str, str, tuple[str, ...]], dict[str, Any]] = {}
    for event in events:
        payload = event.get("payload") or {}
        source_id = payload.get("source_id")
        stage = event_stage(event)
        if not event.get("article") or stage not in INVENTORY_STAGES:
            continue
        unit = tuple(str(step) for step in payload.get("unit_path") or [])
        key = (str(source_id or ""), str(event.get("article")), unit)
        row = rows.setdefault(
            key,
            {
                "source_id": source_id,
                "boe_id": event.get("boe_id"),
                "article": str(event.get("article")),
                "unit_path": list(unit),
                "tax_year": event.get("tax_year"),
                "source_commit": event.get("source_commit"),
                "etapas": [],
                "evidence": [],
                "review_required": False,
                "resoluble": True,
                "anclas": [],
                "datos": {},
            },
        )
        if stage not in row["etapas"]:
            row["etapas"].append(stage)
        for item in event.get("evidence") or []:
            if item not in row["evidence"]:
                row["evidence"].append(item)
        row["review_required"] = bool(row["review_required"] or event.get("review_required"))
        if UNRESOLVED_ARTICLE_RE.search(str(event.get("article"))):
            row["resoluble"] = False
        if not source_id:
            # `payload.source_id` nulo: el evento dice de qué habla pero no de qué norma fijada.
            row["resoluble"] = False
        if isinstance(payload.get("data"), dict):
            row["datos"].update(payload["data"])
        elif isinstance(payload.get("datos"), dict):
            row["datos"].update(payload["datos"])
    # El ancla rastreable de cada fila se calcula una vez, sobre su evidencia completa.
    resultado = [rows[key] for key in sorted(rows)]
    for row in resultado:
        row["anclas"] = [
            item
            for item in row["evidence"]
            if ANCHOR_RE.match(item) or item.startswith("sources/MANIFEST.json")
        ]
    return resultado


def version_conflicts(rows: Sequence[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    """Separa las dos versiones legítimas de una unidad de una colisión de verdad.

    La LIRPF está fijada dos veces en el corpus (`main` y la foto `pre2027`): misma norma, mismo
    precepto y mismo apartado, con `source_id` y `commit` distintos. Eso **no** es un error: son dos
    versiones publicadas, cada una con su evidencia. Lo que sí es un error es que un mismo
    `source_id` aparezca con dos commits, o que una versión no tenga ninguna ancla rastreable.
    """

    groups: dict[tuple[str, tuple[str, ...]], list[dict[str, Any]]] = {}
    for row in rows:
        key = (str(row.get("article")), tuple(str(step) for step in row.get("unit_path") or []))
        groups.setdefault(key, []).append(row)

    legitimas: list[dict[str, Any]] = []
    errores: list[dict[str, Any]] = []
    for (article, unit), members in sorted(groups.items()):
        commits = {str(row.get("source_commit")) for row in members if row.get("source_commit")}
        if len(commits) <= 1:
            continue
        versiones = [
            {
                "source_id": row.get("source_id"),
                "source_commit": row.get("source_commit"),
                "con_ancla": bool(row.get("anclas")),
            }
            for row in members
        ]
        fuentes = {str(row.get("source_id")) for row in members}
        entry = {
            "article": article,
            "unit_path": list(unit),
            "commits": sorted(commits),
            "versiones": versiones,
        }
        if len(fuentes) > 1 and all(item["con_ancla"] for item in versiones):
            entry["clase"] = "legitima"
            entry["motivo"] = "dos versiones publicadas de la misma norma, cada una con su ancla"
            legitimas.append(entry)
        else:
            entry["clase"] = "error"
            entry["motivo"] = (
                "un mismo `source_id` con dos commits"
                if len(fuentes) == 1
                else "una versión sin ancla rastreable"
            )
            errores.append(entry)
    return {"legitimas": legitimas, "errores": errores}


# ---------------------------------------------------------------------------
# Proyección: inventario → tareas del Planner → tareas de T3 simuladas
# ---------------------------------------------------------------------------


def planner_tasks(rows: Sequence[dict[str, Any]]) -> list[dict[str, Any]]:
    """Una tarea de Planner por apartado inventariado. Determinista y sin escribir nada."""

    tasks: list[dict[str, Any]] = []
    ordered = sorted(
        rows,
        key=lambda row: (
            str(row.get("source_id") or ""),
            str(row.get("article")),
            tuple(str(step) for step in row.get("unit_path") or []),
        ),
    )
    for position, row in enumerate(ordered, start=1):
        unit = [str(step) for step in row.get("unit_path") or []]
        unit_label = ".".join(unit) if unit else "artículo"
        tasks.append(
            {
                "id": f"PT-INV19-{position:04d}",
                "origen": "inventario",
                "source_id": row.get("source_id"),
                "boe_id": row.get("boe_id"),
                "article": row.get("article"),
                "unit_path": unit,
                "tax_year": row.get("tax_year"),
                "source_commit": row.get("source_commit"),
                "titulo": f"{row.get('source_id') or 'sin-fuente'} {row.get('article')} {unit_label}",
                "etapas": list(row.get("etapas") or []),
                "evidence": list(row.get("evidence") or []),
                "review_required": bool(row.get("review_required")),
                "resoluble": bool(row.get("resoluble", True)),
                "anclas": list(row.get("anclas") or []),
                "estado": (
                    "listo_para_planner"
                    if row.get("resoluble", True)
                    and row.get("anclas")
                    and not row.get("review_required")
                    else "pendiente_revision"
                ),
            }
        )
    return tasks


def t3_tasks(tasks: Sequence[dict[str, Any]]) -> list[dict[str, Any]]:
    """Tareas de T3 **simuladas**: se describen, no se envían; ninguna sale del informe.

    `estado: "no_enviada"` es el dato que impide confundir el piloto con una activación real: no se
    abre ningún hilo, no se toca ninguna cola viva y no hay red.
    """

    rows: list[dict[str, Any]] = []
    for position, task in enumerate(tasks, start=1):
        rows.append(
            {
                "id": f"T3-INV19-{position:04d}",
                "planner_id": task["id"],
                "titulo": task["titulo"],
                "prompt": (
                    f"Inventaria {task['titulo']} del ejercicio {task['tax_year']} "
                    f"desde el commit {task['source_commit']} y declara apartados y letras."
                ),
                "estado": "no_enviada",
                "destino": "simulado",
                "review_required": bool(task.get("review_required")),
            }
        )
    return rows


# ---------------------------------------------------------------------------
# Piloto: caso negativo y doble pasada
# ---------------------------------------------------------------------------

BAD_STUB = '''\
"""Componente de prueba `{name}`: incumple el contrato a propósito."""

from __future__ import annotations

from pathlib import Path


def run(root: Path, events: list[dict]) -> list[dict]:
    events.append({{"kind": "otra_cosa"}})
    return [{{"kind": "inv_integra", "payload": {{"source_id": "LIRPF_35_2006", "unit_path": "1.a"}}}}]
'''

GOOD_STUB = '''\
"""Componente de prueba `{name}`: cumple el contrato y no muta la entrada."""

from __future__ import annotations

from pathlib import Path


def run(root: Path, events: list[dict]) -> list[dict]:
    return [
        {{
            "kind": "inv_integra",
            "boe_id": "BOE-A-2006-20764",
            "article": "art-24",
            "tax_year": 2026,
            "source_commit": "0" * 40,
            "evidence": ["sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:974"],
            "review_required": False,
            "payload": {{"source_id": "LIRPF_35_2006", "unit_path": ["1"], "stage": "{name}"}},
        }}
    ]
'''


def negative_case(root: Path, workdir: Path) -> dict[str, Any]:
    """Caso negativo: un componente que muta y devuelve basura no puede salir `ok`.

    Se ejecuta en un directorio temporal con componentes de mentira: comprobar que la puerta caza
    un contrato roto no depende del contenido de los once componentes reales.
    """

    scripts = Path(workdir) / "scripts"
    scripts.mkdir(parents=True, exist_ok=True)
    (scripts / "inv_inventario.py").write_text(BAD_STUB.format(name="inventario"), encoding="utf-8")
    (scripts / "inv_clasifica.py").write_text(GOOD_STUB.format(name="clasifica"), encoding="utf-8")
    report = check_contract(root, scripts)
    inventario = next(row for row in report["kinds"] if row["kind"] == "inventario")
    clasifica = next(row for row in report["kinds"] if row["kind"] == "clasifica")
    detected = (
        inventario["present"] and not inventario["ok"] and bool(inventario["errors"]) and clasifica["ok"]
    )
    return {
        "detectado": detected,
        "inventario": {
            "ok": inventario["ok"],
            "errores": inventario["errors"],
        },
        "clasifica": {"ok": clasifica["ok"]},
        "regla": "un componente que muta la entrada o devuelve eventos sin contrato no sale `ok`",
    }


def run_pilot(
    root: Path,
    *,
    workdir: Path | None = None,
    write: bool = True,
    all_sources: bool = False,
    max_seeds: int | None = 1,
    max_events: int | None = None,
    max_rss_mb: int | None = None,
    batch_size: int | None = DEFAULT_BATCH_SIZE,
) -> dict[str, Any]:
    """Piloto reproducible: inventario IRPF → tareas del Planner → T3 simulado, con negativos.

    - **Doble pasada**: dos pasadas del flujo (la segunda alimentada por la primera) deben dar la
      misma huella de inventario y no duplicar ni una fila.
    - **Determinismo**: dos ejecuciones de la primera pasada con las mismas semillas dan la misma
      huella.
    - **Caso negativo**: un componente que muta y devuelve basura rompe la puerta, no la pasa.

    `batch_size` se pasa tal cual a las tres pasadas, así que la doble pasada de un flujo por lotes
    también va por lotes: la segunda lee el volcado de la primera lote a lote y no lo materializa.
    """

    base = Path(root)
    started = time.perf_counter()
    # Un subconjunto se declara desde el principio: el informe no puede confundirlo con el corpus.
    recortado = bool(max_events)
    seeds, seed_problems = manifest_seeds(
        base, None if all_sources else IRPF_SOURCES, limit=None if all_sources else max_seeds
    )
    first = run_pipeline(
        base,
        seeds,
        corpus_seeds=True,
        limit_events=max_events,
        max_rss_mb=max_rss_mb,
        batch_size=batch_size,
    )

    # Un inventario incompleto o fallido no se proyecta a tareas: la línea no simula éxito.
    flujo_ok = first["estado"] == "completo" and not first["pendientes"]
    rows_first = inventory_rows(first["eventos"])
    tasks = planner_tasks(rows_first) if flujo_ok else []
    t3 = t3_tasks(tasks) if flujo_ok else []
    first_keys = {event_key_of(row) for row in rows_first}
    huella_1 = first["resumen"]["huella"]
    eventos_1 = len(first["eventos"])

    # Doble pasada: el flujo se alimenta de su propia salida. La segunda historia se libera antes
    # de la repetición para no tener tres historias del corpus vivas a la vez.
    second = run_pipeline(
        base,
        first["eventos"],
        limit_events=max_events,
        max_rss_mb=max_rss_mb,
        batch_size=batch_size,
    )
    second_keys = {event_key_of(row) for row in inventory_rows(second["eventos"])}
    huella_2 = second["resumen"]["huella"]
    eventos_2 = len(second["eventos"])
    duplicated = eventos_2 - eventos_1
    stable = huella_2 == huella_1 and not duplicated
    if isinstance(second["eventos"], AlmacenEventos):
        second["eventos"].cerrar()
    del second
    # Lo que queda del informe son cifras: la historia de la primera pasada ya no hace falta, y si
    # está volcada en disco se cierra para no dejar el corpus en `_target/` entre pasadas.
    volcado_1 = first.pop("eventos", None)
    if isinstance(volcado_1, AlmacenEventos):
        volcado_1.cerrar()
    del volcado_1

    repeat = run_pipeline(
        base,
        seeds,
        corpus_seeds=True,
        limit_events=max_events,
        max_rss_mb=max_rss_mb,
        batch_size=batch_size,
    )
    deterministic = repeat["resumen"]["huella"] == huella_1
    huella_repeticion = repeat["resumen"]["huella"]
    if isinstance(repeat["eventos"], AlmacenEventos):
        repeat["eventos"].cerrar()
    del repeat

    with tempfile.TemporaryDirectory(prefix="inv19-negativo-") as tmp:
        negative = negative_case(base, Path(tmp))

    sin_ancla = sum(1 for row in rows_first if not row.get("anclas"))
    rotas = huellas_rotas(seeds)
    # Cero tareas no es un verde: sin tareas no hay nada que demuestre la línea, y una fila sin ancla
    # es evidencia que no se puede verificar. Las dos cosas se cuentan y bloquean el «completo» para
    # que un informe sin trabajo real no se lea como éxito.
    comprobaciones = {
        "filas_de_inventario": len(rows_first),
        "tareas_del_planner": len(tasks),
        "tareas_de_t3": len(t3),
        "filas_sin_ancla": sin_ancla,
        "semillas_con_huella_rota": len(rotas),
        "sin_falso_verde": (
            bool(rows_first) and bool(tasks) and bool(t3) and sin_ancla == 0 and not rotas
        ),
    }
    completo = (
        first["estado"] == "completo"
        and not first["pendientes"]
        and comprobaciones["sin_falso_verde"]
    )
    versiones = version_conflicts(rows_first)
    # Lo que impide que una fila llegue al Planner se dice con su cifra, no se deja en el detalle.
    bloqueos: list[str] = []
    resumen_1 = first["resumen"]
    if rotas:
        bloqueos.append(
            f"{len(rotas)} semilla(s) cuyo fichero no es el que fija el MANIFEST "
            f"(sha256 distinto: {', '.join(sorted(rotas))}): la evidencia no se puede verificar"
        )
    if resumen_1.get("sin_atribucion"):
        bloqueos.append(
            f"{resumen_1['sin_atribucion']} evento(s) sin `payload.source_id`: no se pueden "
            f"atribuir a una norma fijada"
        )
    if resumen_1.get("identificadores_irresolubles"):
        bloqueos.append(
            f"{resumen_1['identificadores_irresolubles']} evento(s) con un identificador que el "
            f"corpus no resuelve (`dd-?`)"
        )
    if versiones["errores"]:
        bloqueos.append(
            f"{len(versiones['errores'])} unidad(es) con dos commits del mismo `source_id` o con "
            f"una versión sin ancla"
        )
    if recortado:
        bloqueos.append(
            f"prueba sobre un subconjunto de {int(max_events)} evento(s): mide consumo, no acredita "
            f"el corpus entero"
        )
    if resumen_1.get("evidencia", {}).get("prosa"):
        bloqueos.append(
            f"{resumen_1['evidencia']['prosa']} miga(s) de evidencia sin `fichero:línea`: se "
            f"publican, no se borran, y quedan pendientes del componente"
        )
    ok = (
        completo
        and stable
        and deterministic
        and negative["detectado"]
        and not versiones["errores"]
        # Un subconjunto no acredita el corpus: se mide, no se declara verde.
        and not recortado
    )
    report = {
        "schema": PILOT_SCHEMA,
        "root": str(base),
        "estado": "completo" if completo else ("fallido" if first["estado"] == "fallido" else "incompleto"),
        "ok": ok,
        "resumen": first["resumen"],
        "alcance": "subconjunto" if recortado else "corpus",
        "limite_eventos": int(max_events) if recortado else None,
        "rss_max_mb": first.get("rss_max_mb"),
        "tope_memoria": first.get("tope_memoria"),
        "inventario": {
            "filas": len(rows_first),
            "claves": len(first_keys),
            "segunda_pasada": len(second_keys),
            "nuevas_en_segunda": len(second_keys - first_keys),
            "duplicados": duplicated,
            "muestra": rows_first[:5],
        },
        "planner": {
            "tareas": len(tasks),
            "muestra": tasks[:5],
            "motivo": "" if flujo_ok else "el flujo no está completo: no se proyecta a tareas",
        },
        "t3": {
            "tareas": len(t3),
            "enviadas": 0,
            "muestra": t3[:5],
            "motivo": "" if flujo_ok else "sin tareas del Planner no hay tareas que simular",
        },
        "lotes": first.get("lotes"),
        "doble_pasada": {
            "estable": stable,
            "determinista": deterministic,
            "huella_pasada_1": huella_1,
            "huella_pasada_2": huella_2,
            "huella_repeticion": huella_repeticion,
            "eventos_pasada_1": eventos_1,
            "eventos_pasada_2": eventos_2,
        },
        "resolucion": {
            "filas": len(rows_first),
            "resolubles": sum(1 for row in rows_first if row.get("resoluble", True)),
            "irresolubles": sum(1 for row in rows_first if not row.get("resoluble", True)),
            "con_ancla": sum(1 for row in rows_first if row.get("anclas")),
            "sin_ancla": sum(1 for row in rows_first if not row.get("anclas")),
            "revision": sum(1 for row in rows_first if row.get("review_required")),
            # Dos versiones de la misma unidad (main / pre2027) son legítimas si cada una tiene ancla.
            "versiones_legitimas": len(versiones["legitimas"]),
            "colisiones_error": len(versiones["errores"]),
            "listas_para_planner": sum(1 for task in tasks if task.get("estado") == "listo_para_planner"),
            "pendientes_de_revision": sum(
                1 for task in tasks if task.get("estado") == "pendiente_revision"
            ),
        },
        "versiones": {
            "legitimas": limited(versiones["legitimas"], 20),
            "errores": limited(versiones["errores"], 20),
        },
        "negativo": negative,
        "comprobaciones": comprobaciones,
        "bloqueos": bloqueos,
        "pendientes": first["pendientes"],
        "etapas": first["etapas"],
        "avisos_semillas": limited(seed_problems, 20),
        "segundos": round(time.perf_counter() - started, 3),
        "huella_informe": digest([{"estado": first["estado"], "filas": len(rows_first)}]),
    }
    if write:
        target = Path(workdir) if workdir is not None else base / TARGET_REL
        target.mkdir(parents=True, exist_ok=True)
        (target / "inventario.json").write_text(
            json.dumps(rows_first, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        (target / "planner.json").write_text(
            json.dumps(tasks, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        (target / "t3_simulado.json").write_text(
            json.dumps(t3, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        (target / "piloto.json").write_text(
            json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        report["ficheros"] = sorted(
            str(path.relative_to(target)) for path in target.glob("*.json")
        )
    return report


def event_key_of(row: dict[str, Any]) -> tuple[str, str, tuple[str, ...]]:
    """Clave de inventario de una fila: norma, precepto y ruta de apartado."""

    return (
        str(row.get("source_id")),
        str(row.get("article")),
        tuple(str(step) for step in row.get("unit_path") or []),
    )


# ---------------------------------------------------------------------------
# Informes
# ---------------------------------------------------------------------------


def _cell(value: Any) -> str:
    if value is None:
        return "—"
    if value is True:
        return "sí"
    if value is False:
        return "no"
    if isinstance(value, (list, tuple)):
        return ".".join(str(step) for step in value) if value else "—"
    return str(value)


def _table(headers: Sequence[str], rows: Sequence[Sequence[Any]]) -> list[str]:
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(":---" for _ in headers) + " |"]
    for row in rows:
        lines.append("| " + " | ".join(_cell(value) for value in row) + " |")
    return lines


def render_markdown(report: dict[str, Any]) -> str:
    """Informe en markdown del flujo o del piloto, con las cifras y las etapas."""

    lines: list[str] = []
    if report.get("schema") == PILOT_SCHEMA:
        resumen = report["resumen"]
        lines.append("# Piloto INV19 — inventario IRPF → Planner → T3 simulado")
        lines.append("")
        lines.append(f"- Estado: **{report['estado']}** · ok: {_cell(report['ok'])}")
        if report.get("alcance"):
            lines.append(
                f"- Alcance: **{report['alcance']}**"
                + (
                    f" (tope {report['limite_eventos']} eventos por etapa)"
                    if report.get("limite_eventos")
                    else " (todas las semillas del `MANIFEST`)"
                )
                + (f" · RSS máximo {report['rss_max_mb']} MB" if report.get("rss_max_mb") else "")
            )
        lines.append(
            f"- Normas: {resumen['normas']} · preceptos: {resumen['preceptos']} · "
            f"apartados: {resumen['apartados']} · eventos: {resumen['eventos']} · "
            f"revisión: {resumen['revision']}"
        )
        lines.append(
            f"- Inventario: {report['inventario']['filas']} fila(s) · "
            f"Planner: {report['planner']['tareas']} tarea(s) · "
            f"T3: {report['t3']['tareas']} tarea(s) simuladas (enviadas: {report['t3']['enviadas']})"
        )
        if report.get("lotes"):
            planes = report["lotes"]
            lines.append(
                f"- Lotes: {planes.get('lotes')} de {planes.get('tamano')} norma(s) · "
                f"cruce de remisiones: {planes['cruce']['entre_lotes']} arista(s) entre lotes "
                f"(de {planes['cruce']['aristas']})"
            )
        doble = report["doble_pasada"]
        lines.append(
            f"- Doble pasada: estable {_cell(doble['estable'])} · determinista "
            f"{_cell(doble['determinista'])} · {doble['eventos_pasada_1']} → {doble['eventos_pasada_2']} eventos"
        )
        lines.append(
            f"- Caso negativo detectado: {_cell(report['negativo']['detectado'])} "
            f"({'; '.join(report['negativo']['inventario']['errores'][:3])})"
        )
        resumen_ev = resumen.get("evidencia") or {}
        if resumen_ev:
            lines.append(
                f"- Evidencia: fijada {resumen_ev.get('fijada', 0)} · manifest "
                f"{resumen_ev.get('manifest', 0)} · estructurada "
                f"{resumen_ev.get('estructurada', 0)} · prosa {resumen_ev.get('prosa', 0)} · "
                f"artículos irresolubles {resumen.get('identificadores_irresolubles', 0)}"
            )
        resolucion = report.get("resolucion") or {}
        if resolucion:
            lines.append(
                f"- Resolución: {resolucion['resolubles']} resoluble(s) · "
                f"{resolucion['irresolubles']} irresoluble(s) · {resolucion['con_ancla']} con ancla · "
                f"{resolucion['sin_ancla']} sin ancla · versiones legítimas "
                f"{resolucion['versiones_legitimas']} · colisiones no explicadas "
                f"{resolucion['colisiones_error']} · Planner: {resolucion['listas_para_planner']} "
                f"lista(s), {resolucion['pendientes_de_revision']} pendiente(s)"
            )
        bloqueos = report.get("bloqueos") or []
        if bloqueos:
            lines.extend(["", "## Bloqueos", ""])
            lines.extend(f"- {item}" for item in bloqueos)
        if report.get("ficheros"):
            lines.append(f"- Ficheros: {', '.join(report['ficheros'])}")
        lines.append("")
        lines.append("## Etapas")
        lines.append("")
        lines.extend(
            _table(
                ("Etapa", "Estado", "Entrada", "Nuevos", "Duplicados", "Lectura", "s"),
                [
                    (
                        stage["kind"],
                        stage["status"],
                        stage["entrada"],
                        stage["nuevos"],
                        stage["duplicados"],
                        stage["lectura"],
                        stage["segundos"],
                    )
                    for stage in report["etapas"]
                ],
            )
        )
        lines.append("")
        lines.append("## Inventario (muestra)")
        lines.append("")
        lines.extend(
            _table(
                ("Norma", "Precepto", "Apartado", "Etapas", "Revisión"),
                [
                    (
                        row["source_id"],
                        row["article"],
                        row["unit_path"],
                        ", ".join(row["etapas"]),
                        row["review_required"],
                    )
                    for row in report["inventario"]["muestra"]
                ],
            )
        )
        return "\n".join(lines) + "\n"

    resumen = report.get("resumen", {})
    lines.append("# Flujo INV19 — inventario por precepto y apartado")
    lines.append("")
    lines.append(f"- Estado: **{report.get('estado')}** · pendientes: {', '.join(report.get('pendientes') or []) or '—'}")
    if report.get("alcance"):
        lines.append(
            f"- Alcance: **{report['alcance']}**"
            + (
                f" (tope {report['limite_eventos']} eventos por etapa)"
                if report.get("limite_eventos")
                else ""
            )
            + (f" · RSS máximo {report['rss_max_mb']} MB" if report.get("rss_max_mb") else "")
        )
    lines.append(
        f"- Normas: {resumen.get('normas')} · preceptos: {resumen.get('preceptos')} · "
        f"apartados: {resumen.get('apartados')} · eventos: {resumen.get('eventos')}"
    )
    if report.get("lotes"):
        planes = report["lotes"]
        lines.append(
            f"- Lotes: {planes.get('lotes')} de {planes.get('tamano')} norma(s) · almacén en "
            f"`{planes['almacen']['directorio']}` · cruce de remisiones: "
            f"{planes['cruce']['entre_lotes']} arista(s) entre lotes (de {planes['cruce']['aristas']})"
        )
    lines.append("")
    lines.extend(
        _table(
            ("Etapa", "Estado", "Lotes", "Entrada", "Salida", "Nuevos", "Lectura", "s"),
            [
                (
                    stage["kind"],
                    stage["status"],
                    stage.get("lotes", 1),
                    stage["entrada"],
                    stage["salida"],
                    stage["nuevos"],
                    stage["lectura"],
                    stage["segundos"],
                )
                for stage in report.get("etapas", [])
            ],
        )
    )
    return "\n".join(lines) + "\n"


def render_contract_markdown(report: dict[str, Any]) -> str:
    """Informe del contrato: una fila por componente, con lo que incumple y lo que solo avisa."""

    lines = ["# Contrato INV19 — once componentes", ""]
    lines.append(
        f"Pendientes: {', '.join(report['pendientes']) or '—'} · "
        f"incumplen: {', '.join(report['incumplen']) or '—'}"
    )
    lines.append("")
    lines.extend(
        _table(
            ("Componente", "Presente", "OK", "CLI", "Eventos", "Errores", "Avisos"),
            [
                (
                    row["kind"],
                    row["present"],
                    row["ok"],
                    row["cli"],
                    row["eventos"],
                    "; ".join(row["errors"]) or "—",
                    "; ".join(row["warnings"]) or "—",
                )
                for row in report["kinds"]
            ],
        )
    )
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Contrato `run(root, events)` del propio integrador
# ---------------------------------------------------------------------------


def run(root: Path, events: list[dict]) -> list[dict]:
    """Contrato común: ejecuta el flujo completo y devuelve los eventos más el cierre.

    El cierre es un evento `inv_integra` más, con `payload.stage` = `integracion` y el informe en
    `payload.data`. `review_required` queda a `true` si falta algún componente o si alguna etapa no
    se ejecutó: un flujo parcial nunca se presenta como completo.

    Este contrato devuelve `list[dict]`, así que materializa la historia: es la puerta de los otros
    consumidores de la línea, no el camino acotado. El camino acotado es `run_pipeline` con lotes,
    que deja la historia en disco y la lee por ventanas.
    """

    started = time.perf_counter()
    report = run_pipeline(root, copy.deepcopy(list(events)))
    report["segundos_totales"] = round(time.perf_counter() - started, 3)
    closure = {
        "kind": EVENT_KIND,
        "boe_id": None,
        "article": None,
        "tax_year": None,
        "source_commit": None,
        "evidence": [],
        "review_required": bool(report["pendientes"]) or report["estado"] != "completo",
        "payload": {
            "source_id": "INV19",
            "unit_path": [],
            "stage": "integracion",
            "schema": SCHEMA,
            "data": {
                "estado": report["estado"],
                "resumen": report["resumen"],
                "pendientes": report["pendientes"],
                "etapas": [
                    {"kind": stage["kind"], "status": stage["status"], "nuevos": stage["nuevos"]}
                    for stage in report["etapas"]
                ],
                "segundos_totales": report["segundos_totales"],
            },
        },
    }
    historia = list(report["eventos"])
    if isinstance(report.get("eventos"), AlmacenEventos):
        report["eventos"].cerrar()
    return historia + [closure]


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


class UsageError(Exception):
    """Error de uso de la CLI: se informa por stderr y sale con 2, no con 1."""


def _json_ready(payload: Any) -> Any:
    """Prepara un informe para JSON: un almacén por lotes se resume, no se materializa.

    El modo por lotes deja la historia en disco; volcarla en el informe sería exactamente la memoria
    que el modo ahorra. Lo que se publica es su ruta, sus lotes y su número de eventos, que es lo que
    hace falta para auditar de dónde salió cada cifra.
    """

    if isinstance(payload, AlmacenEventos):
        return payload.a_json()
    if isinstance(payload, dict):
        return {clave: _json_ready(valor) for clave, valor in payload.items()}
    if isinstance(payload, (list, tuple)):
        return [_json_ready(valor) for valor in payload]
    return payload


def _emit(payload: Any, *, out: Path | None, json_format: bool) -> None:
    text = (
        json.dumps(_json_ready(payload), ensure_ascii=False, indent=2)
        if json_format
        else str(payload)
    )
    if not text.endswith("\n"):
        text += "\n"
    if out is None:
        try:
            sys.stdout.write(text)
            sys.stdout.flush()
        except BrokenPipeError:
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")


def cmd_contract(args: argparse.Namespace) -> int:
    report = check_contract(args.root, args.scripts_dir)
    if args.json:
        _emit(report, out=args.out, json_format=True)
    else:
        _emit(render_contract_markdown(report), out=args.out, json_format=False)
    if report["incumplen"]:
        return EXIT_FALLO
    if report["pendientes"]:
        return EXIT_PENDIENTE
    return EXIT_OK


def _flow_report(args: argparse.Namespace, seeds: list[dict]) -> dict[str, Any]:
    started = time.perf_counter()
    report = run_pipeline(
        args.root,
        seeds,
        scripts_dir=args.scripts_dir,
        corpus_seeds=True,
        limit_events=getattr(args, "max_events", None),
        max_rss_mb=getattr(args, "max_rss_mb", MAX_RSS_MB),
        batch_size=_batch_de(args),
    )
    report["segundos_totales"] = round(time.perf_counter() - started, 3)
    return report


def _flow_exit(report: dict[str, Any], *, strict: bool) -> int:
    if report["estado"] == "fallido":
        return EXIT_FALLO
    # Un subconjunto no ha recorrido el corpus: se mide, no se cierra como el corpus entero.
    if report.get("recortado"):
        return EXIT_FALLO if strict else EXIT_PENDIENTE
    if report["estado"] != "completo":
        return EXIT_FALLO if strict else EXIT_PENDIENTE
    if not report["resumen"]["eventos"] and strict:
        return EXIT_FALLO
    return EXIT_OK


def _check_memory_flag(args: argparse.Namespace) -> None:
    """Aplica el tope de memoria pedido antes de arrancar.

    Que la plataforma no admita el tope duro (macOS rechaza `RLIMIT_AS`) no puede impedir trabajar:
    se aplica lo que se pueda, el informe publica `tope_memoria.aplicado` con el RSS medido al lado
    y la ejecución sigue. Antes, el defecto de 3 GiB hacía que **toda** invocación saliera con
    error de uso en macOS.
    """

    apply_memory_limit(getattr(args, "max_rss_mb", None))


def _batch_de(args: argparse.Namespace) -> int | None:
    """Tamaño de lote pedido en la CLI, validado antes de arrancar nada.

    Un lote de cero normas no recorre el corpus, así que es un error de uso (salida 2) y no un flujo
    vacío; `--sin-lotes` es la forma explícita de pedir el flujo directo de siempre.
    """

    valor = getattr(args, "batch_size", DEFAULT_BATCH_SIZE)
    if getattr(args, "sin_lotes", False):
        return None
    if valor is None:
        return None
    if isinstance(valor, bool) or not isinstance(valor, int) or valor <= 0:
        raise UsageError(
            f"el tamaño de lote tiene que ser un entero mayor que cero, llegó {valor!r}: "
            "un lote vacío no recorre ninguna norma (`--sin-lotes` pide el flujo directo)"
        )
    return valor


def cmd_simulate(args: argparse.Namespace) -> int:
    _check_memory_flag(args)
    seeds, problems = manifest_seeds(
        args.root,
        None if args.all_sources else IRPF_SOURCES,
        limit=None if args.all_sources else args.max_seeds,
    )
    if problems and not seeds:
        raise UsageError("no hay semillas: " + "; ".join(problems))
    report = _flow_report(args, seeds)
    report["avisos_semillas"] = limited(problems)
    if args.json:
        _emit(report, out=args.out, json_format=True)
    else:
        _emit(render_markdown(report), out=args.out, json_format=False)
    return _flow_exit(report, strict=args.strict)


def cmd_inventory(args: argparse.Namespace) -> int:
    _check_memory_flag(args)
    seeds, problems = manifest_seeds(
        args.root,
        None if args.all_sources else IRPF_SOURCES,
        limit=None if args.all_sources else args.max_seeds,
    )
    report = _flow_report(args, seeds)
    rows = inventory_rows(report["eventos"])
    payload = {
        "schema": SCHEMA,
        "root": str(args.root),
        "estado": report["estado"],
        "filas": rows,
        "total": len(rows),
        "resumen": report["resumen"],
        "pendientes": report["pendientes"],
        "avisos_semillas": limited(problems),
    }
    if report.get("lotes"):
        payload["lotes"] = report["lotes"]
    if args.json:
        _emit(payload, out=args.out, json_format=True)
    else:
        lines = render_markdown(report).rstrip().splitlines()
        lines.extend(["", "## Inventario", ""])
        lines.extend(
            _table(
                ("Norma", "Precepto", "Apartado", "Etapas", "Revisión"),
                [
                    (row["source_id"], row["article"], row["unit_path"], ", ".join(row["etapas"]), row["review_required"])
                    for row in rows[:40]
                ],
            )
        )
        _emit("\n".join(lines) + "\n", out=args.out, json_format=False)
    return _flow_exit(report, strict=args.strict)


def cmd_pilot(args: argparse.Namespace) -> int:
    _check_memory_flag(args)
    report = run_pilot(
        args.root,
        workdir=args.workdir,
        write=not args.no_write,
        all_sources=args.all_sources,
        max_seeds=args.max_seeds,
        max_events=args.max_events,
        max_rss_mb=args.max_rss_mb,
        batch_size=_batch_de(args),
    )
    if args.json:
        _emit(report, out=args.out, json_format=True)
    else:
        _emit(render_markdown(report), out=args.out, json_format=False)
    if report["ok"]:
        return EXIT_OK
    return EXIT_FALLO if report["estado"] == "fallido" else EXIT_PENDIENTE


def cmd_report(args: argparse.Namespace) -> int:
    path = Path(args.report)
    if not path.is_file():
        raise UsageError(f"no existe el informe `{path}`")
    try:
        report = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise UsageError(f"informe ilegible: {exc}") from exc
    if args.json:
        _emit(report, out=args.out, json_format=True)
    elif report.get("schema") == CONTRACT_SCHEMA:
        _emit(render_contract_markdown(report), out=args.out, json_format=False)
    else:
        _emit(render_markdown(report), out=args.out, json_format=False)
    return EXIT_OK


def _add_batch_flags(parser: argparse.ArgumentParser) -> None:
    """Las dos formas de pedir el lote (`--batch-size` y `--lote-normas`) y la de no usarlo."""

    parser.add_argument(
        "--batch-size",
        "--lote-normas",
        dest="batch_size",
        type=int,
        default=DEFAULT_BATCH_SIZE,
        metavar="N",
        help=(
            f"normas por lote (por defecto {DEFAULT_BATCH_SIZE}): el flujo recorre el corpus entero "
            "pidiendo a cada etapa solo la ventana de un lote"
        ),
    )
    parser.add_argument(
        "--sin-lotes",
        action="store_true",
        help="flujo directo: una sola ventana con toda la historia (el de siempre)",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lg_inv_integra.py",
        description="Integrador INV19: inventario por precepto y apartado hasta tareas (offline).",
    )
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--scripts-dir", type=Path, default=None, help="directorio de componentes (tests)")
    sub = parser.add_subparsers(dest="command", required=True)

    contract = sub.add_parser("contract", help="comprueba el contrato de los once componentes")
    contract.add_argument("--json", action="store_true")
    contract.add_argument("--out", type=Path, default=None)
    contract.set_defaults(func=cmd_contract)

    simulate = sub.add_parser("simulate", help="ejecuta el flujo sobre las semillas del MANIFEST")
    simulate.add_argument("--json", action="store_true")
    simulate.add_argument("--out", type=Path, default=None)
    simulate.add_argument("--strict", action="store_true", help="un flujo incompleto es un fallo")
    simulate.add_argument(
        "--max-events", type=int, default=None, help="acota la prueba a N eventos por etapa"
    )
    simulate.add_argument(
        "--max-rss-mb", type=int, default=MAX_RSS_MB, help="tope duro de memoria del proceso"
    )
    _add_batch_flags(simulate)
    simulate.add_argument(
        "--all-sources",
        action="store_true",
        help="recorre las 44 normas del MANIFEST (lento: cada componente barre el corpus)",
    )
    simulate.add_argument(
        "--max-seeds",
        type=int,
        default=1,
        help="tope de semillas del piloto; 0 o negativo para no recortar",
    )
    simulate.set_defaults(func=cmd_simulate)

    inventory = sub.add_parser("inventory", help="filas del inventario y resumen del flujo")
    inventory.add_argument("--json", action="store_true")
    inventory.add_argument("--out", type=Path, default=None)
    inventory.add_argument("--strict", action="store_true")
    inventory.add_argument("--all-sources", action="store_true")
    inventory.add_argument("--max-seeds", type=int, default=1, help="tope de semillas")
    inventory.add_argument("--max-events", type=int, default=None, help="acota la prueba a N eventos")
    inventory.add_argument("--max-rss-mb", type=int, default=MAX_RSS_MB, help="tope duro de memoria")
    _add_batch_flags(inventory)
    inventory.set_defaults(func=cmd_inventory)

    pilot = sub.add_parser("pilot", help="piloto IRPF: inventario → Planner → T3 simulado")
    pilot.add_argument("--json", action="store_true")
    pilot.add_argument("--out", type=Path, default=None)
    pilot.add_argument("--workdir", type=Path, default=None, help="dónde deja los informes del piloto")
    pilot.add_argument("--no-write", action="store_true", help="no escribe los informes del piloto")
    pilot.add_argument(
        "--all-sources",
        action="store_true",
        help="piloto sobre las 44 normas en vez del corpus IRPF fijado",
    )
    pilot.add_argument("--max-seeds", type=int, default=1, help="tope de semillas del piloto")
    pilot.add_argument("--max-events", type=int, default=None, help="acota el piloto a N eventos")
    pilot.add_argument("--max-rss-mb", type=int, default=MAX_RSS_MB, help="tope duro de memoria")
    _add_batch_flags(pilot)
    pilot.set_defaults(func=cmd_pilot)

    report = sub.add_parser("report", help="vuelve a renderizar un informe JSON")
    report.add_argument("--report", type=Path, required=True)
    report.add_argument("--json", action="store_true")
    report.add_argument("--out", type=Path, default=None)
    report.set_defaults(func=cmd_report)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.func(args))
    except UsageError as exc:
        sys.stderr.write(f"lg_inv_integra.py: {exc}\n")
        return EXIT_USO


if __name__ == "__main__":
    raise SystemExit(main())
