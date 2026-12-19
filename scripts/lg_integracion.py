#!/usr/bin/env python3
"""Integración de la línea Legalize LG19: contrato, simulación offline, evidencia y cola.

Qué hace este script
--------------------
Es el extremo a extremo de la línea LG19. Cada módulo de la línea es un fichero
`scripts/lg_<nombre>.py` con un nombre en `KINDS` (`monitor`, `temporal`, `grafo`, `auditoria`,
`backlog`, `cola`) y expone dos cosas:

1. `run(root: pathlib.Path, events: list[dict]) -> list[dict]`, **offline**: recibe la historia de
   eventos y devuelve los suyos. No lee la red, no escribe fuera de `root` y no muta la entrada.
2. Una CLI que imprime **un único array JSON de eventos** en la salida estándar.

Este script no reimplementa ninguno de los seis módulos: los descubre en `scripts/`, comprueba su
contrato, los encadena en el orden Reforma → Impacto → Tickets y valida lo que sale de cada uno.
Si un módulo falta, la etapa queda `ausente` y el script **sale con 3** y lo lista en `pendientes`:
nunca se declara un flujo completo que no se ha ejecutado entero.

El contrato del evento
----------------------
```json
{
  "kind": "monitor",
  "boe_id": "BOE-A-2006-20764",
  "article": "art-24",
  "tax_year": 2026,
  "source_commit": "688dc2066620c95c604b1d2673bcc8e1b8c5386b",
  "evidence": ["sources/lirpf_35_2006/2026/BOE-A-2006-20764.md#art-24", "commit:688dc20…"],
  "review_required": false,
  "payload": {}
}
```

| Campo | Tipo | Regla |
| :--- | :--- | :--- |
| `kind` | `str` | el nombre del módulo sin `lg_`; este script emite además `integracion` |
| `boe_id` | `str` o `null` | identificador BOE de la norma; `null` si no se conoce |
| `article` | `str` o `null` | precepto (`art-24`, `da-61`); `null` si el cambio es de fichero entero |
| `tax_year` | `int` o `null` | ejercicio; `null` si el evento no es de un ejercicio (nunca se inventa) |
| `source_commit` | `str` o `null` | SHA-1 de 40 hex del commit de origen; `null` si no hay |
| `evidence` | `list[str]` | cadenas de evidencia (gramática más abajo); puede venir vacía, y entonces se avisa |
| `review_required` | `bool` | `true` si un humano tiene que revisarlo; **no** admite `null` |
| `payload` | `object` | lo que el módulo necesite; su forma la documenta `docs/lg_integracion.md` |

Se admite cualquier campo extra (queda como `aviso`, no como error) para no romper a un módulo que
añada contexto propio, pero los ocho campos del contrato son obligatorios y con ese tipo.

**La clase de cambio es `payload.cambio`** (`alta`, `modificacion`, `baja`). `payload.change` es el
alias legado que publica `lg_monitor.py`; el integrador lee las dos claves y escribe la canónica
antes de entregar la historia a la etapa siguiente, dejando el alias donde estaba. Un evento que
declara las dos con valores distintos no se arregla en silencio: manda la canónica y la discrepancia
se informa.

Gramática de `evidence`
-----------------------
| Forma | Significado | Comprobación en modo `fijada` |
| :--- | :--- | :--- |
| `sources/<ruta>[#<precepto>]` | fuente fijada en `sources/` | existe y su `local_path` está en `sources/MANIFEST.json` |
| `commit:<40 hex>` | commit de origen | el SHA aparece como `commit` de alguna entrada del `MANIFEST` |
| `boe:BOE-…` | norma por identificador | el `boe_id` está en el `MANIFEST` |
| `sha256:<64 hex>` | huella de un fichero fijado | la huella está en el `MANIFEST` |
| `src/…`, `docs/…`, `tests/…`, `scripts/…` | ruta del repo | el fichero existe |
| cualquier otra cosa | prosa, URL, recuerdo | `sin_esquema`: **no** cuenta como evidencia verificada |

Una ruta puede llevar `:<línea>` al final (`docs/ADR/011-x.md:42`). En modo `estructural` (el de la
simulación sintética) solo se comprueba la forma: una ruta no fijada no se da por buena, se etiqueta
`forma_ok`, y el informe dice que no se verificó contra el `MANIFEST`.

Las etapas
----------
| Orden | `kind` | Qué aporta al flujo | Qué se cuenta como |
| :--- | :--- | :--- | :--- |
| 1 | `monitor` | detecta la reforma publicada | **reforma** |
| 2 | `temporal` | fija la vigencia por ejercicio | **reforma** |
| 3 | `grafo` | impacto artículo → módulo/test/ADR | **impacto** |
| 4 | `auditoria` | revisión de texto literal y evidencias | (revisión) |
| 5 | `backlog` | convierte el impacto en peticiones de ticket | **tickets** |
| 6 | `cola` | encola los tickets en la cola **temporal** | **tickets** |

Cada etapa recibe **la historia acumulada** (la semilla más lo que han devuelto las anteriores) y su
salida se añade a la historia. `reforma` cuenta los eventos de `monitor` y `temporal`, `impacto` los
de `grafo` y `tickets` los de `backlog` y `cola`; son las tres cifras del cierre del flujo.

Solo cuenta lo que la reforma sostiene. Un evento de `monitor` o `temporal` sin clase de cambio
(cobertura, integridad, catálogo, lagunas de vigencia), un evento de `grafo` de un precepto que no se
ha reformado en esta ejecución o un ticket del inventario para otro precepto se cuentan aparte en
`actividad_ajena` y **nunca** como reforma, impacto o ticket. `trazabilidad` sigue cada reforma hasta
la tarea que la cola creó para ella: una reforma que no llega a una tarea no es un flujo completo.

Dos instantáneas, un diff
-------------------------
`simulate` no se inventa los cambios. Parte de los pares de instantáneas del mismo corpus que declara
`sources/MANIFEST.json` (`snapshot_of` / `historical_of`), elige el que menos preceptos cambia y
publica **solo** lo que encuentra el diff, con la clase de cambio (`alta`, `modificacion`, `baja`) que
sale de comparar los dos textos. El índice de preceptos y la comparación son los de
`scripts/normative_impact.py`, el mismo módulo que usa `lg_monitor.py`: aquí no se reimplementa
ninguno de los dos. Sin red, sin corpus nuevo y sin eventos intermedios inyectados. Si el repo no
tiene ningún par de instantáneas, `simulate` no finge una reforma: el flujo queda `sin_reforma` y
sale con 3.

La cola es un directorio temporal
---------------------------------
La ruta de la cola viaja en la variable de entorno `QUOD_LG19_QUEUE_DIR` y en `payload.queue_dir` de
los eventos de ticket. Sin `--queue-dir` el script crea un `mkdtemp` por ejecución y lo informa: no
hay tarea programada, ni cron, ni servicio. `--queue-dir` se rechaza si cae dentro de `sources/` o
`src/`, porque esta línea no escribe en las fuentes ni en los módulos.

CLI
---
```bash
# ¿Están los seis módulos y cumplen el contrato? Sale 3 si falta alguno, 1 si alguno lo incumple.
python3 scripts/lg_integracion.py contract
python3 scripts/lg_integracion.py contract --json --no-cli

# Simulación offline: el diff de dos instantáneas del corpus fijado, sin red ni eventos a mano.
python3 scripts/lg_integracion.py simulate --tax-year 2026
python3 scripts/lg_integracion.py simulate --json      # el informe en JSON

# Flujo de extremo a extremo con eventos reales (una lista JSON, o `{"events": [...]}`).
python3 scripts/lg_integracion.py pipeline --events eventos.json --queue-dir /tmp/cola-lg19
python3 scripts/lg_integracion.py pipeline --events eventos.json --json

# Evidencias de una lista de eventos, y cobertura/impacto de un flujo ya ejecutado.
python3 scripts/lg_integracion.py evidence --events eventos.json [--mode fijada|estructural]
python3 scripts/lg_integracion.py report --events eventos.json            # markdown
python3 scripts/lg_integracion.py report --report _target/lg19/informe.json --json
```

Códigos de salida: `0` todo ejecutado y sin errores; `1` contrato incumplido, etapa fallida o
evidencia obligatoria en falta con `--strict`; `2` error de uso; `3` **pendiente**: falta algún
módulo, alguna etapa no se ejecutó, no hay reforma que trazar (`sin_reforma`) o la reforma no llega a
una tarea en la cola (`sin_trazabilidad`). El 3 es el que distingue «no hemos terminado» de «está
bien»: el control negativo sin reforma y la reforma sin tarea salen con él, y en contexto estricto
—la integración de la línea— un 3 es un fallo de la puerta.

Dónde se guarda
---------------
Nada, salvo la cola que se le pida. `--out <ruta>` escribe el informe; sin él, la salida estándar.
Los tests viven en `tests/normative/test_lg_integracion.py` y `tests/normative/test_lg_flujo_r2.py`;
la documentación de payloads y comandos, en `docs/lg_integracion.md`, y la de la segunda ronda del
flujo (siembra por diff, trazabilidad y control negativo), en `docs/lg_flujo_r2.md`. La CI aislada y
de solo lectura está en `.github/workflows/legalize.yml`.

Límites conocidos
-----------------
- Este script **no** valida el fondo jurídico: comprueba forma, contrato y trazabilidad de la
  evidencia. Que un evento salga limpio no acredita que el precepto esté bien transcrito; eso es la
  revisión del rol 3 de `AGENTS.md` §2.
- `run()` de un módulo se ejecuta en el proceso de este script: un módulo que llame a la red o
  escriba fuera de la cola no se puede impedir desde aquí. La comprobación de imports de red es
  estática y se informa como aviso.
- El impacto es de **citas**: sale de lo que devuelve `lg_grafo.py`; el informe lo presenta con la
  evidencia de cada evento y sin contarlo como resuelto por sí mismo.
- **Depende del contrato de la línea, no lo posee.** El diff por precepto es el de
  `scripts/normative_impact.py` (compartido con `lg_monitor.py`) y `lg_grafo.py` solo impacta eventos
  que declaran `payload.cambio`. Aquí se normaliza el alias legado `change` para que la cadena no se
  rompa, pero no se cambia el contrato de ningún módulo: cuando la línea cierre la interfaz
  monitor → grafo en su propia rama (`feat/lg19-r2-contrato`), esta normalización queda como red de
  seguridad y así queda anotado en `docs/lg_flujo_r2.md`.
- La trazabilidad se apoya en la identidad que los módulos ya publican —la fuente y el precepto—, en
  el `payload.ticket` del backlog y en el `payload.tarea` de la cola. Si un módulo deja de publicar esa
  identidad, la traza lo dice como reforma sin tarea; no se rellena a mano.
"""

from __future__ import annotations

import argparse
import copy
import importlib.util
import inspect
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import traceback
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Sequence

SCHEMA = "quod.lg19.integracion/1"
CONTRACT_SCHEMA = "quod.lg19.contrato/1"

#: Módulos de la línea, en el orden en que se encadenan.
KINDS: tuple[str, ...] = ("monitor", "temporal", "grafo", "auditoria", "backlog", "cola")
#: Este script emite además un evento de cierre con `kind: integracion`.
INTEGRATION_KIND = "integracion"
ALL_EVENT_KINDS: tuple[str, ...] = KINDS + (INTEGRATION_KIND,)

#: Qué se cuenta como reforma, impacto y ticket en el resumen del flujo.
REFORM_KINDS: tuple[str, ...] = ("monitor", "temporal")
IMPACT_KINDS: tuple[str, ...] = ("grafo",)
TICKET_KINDS: tuple[str, ...] = ("backlog", "cola")

#: Clases de cambio que la línea entiende: el vocabulario que publica `lg_monitor` y que filtra
#: `lg_grafo` al calcular el impacto.
CHANGE_KINDS: tuple[str, ...] = ("alta", "modificacion", "baja")
#: Clave canónica del contrato y su alias legado: `lg_monitor` publica `change`, `lg_grafo` lee
#: `cambio`. El integrador lee las dos y solo escribe la canónica.
CHANGE_KEY = "cambio"
CHANGE_ALIAS = "change"

#: Campos del diff por precepto que el informe conserva (lo demás es del módulo que lo calculó).
CHANGE_FIELDS: tuple[str, ...] = (
    "precepto",
    "label",
    "cambio",
    "clasificaciones",
    "lineas_antes",
    "lineas_despues",
    "efectos_con_fecha",
    "notas_sin_fecha",
)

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

#: Invocaciones documentadas por etapa para su modo JSON. Se prueban en orden; cada forma puede
#: usar `{root}` y `{events}` (un fichero temporal con una lista vacía). Los módulos de la línea
#: publicaron CLI distintas (subcomandos, documentos con `events`, …), así que el contrato no
#: impone una sola forma: impone que **una** de estas devuelva sus eventos en JSON.
CLI_INVOCATIONS: dict[str, tuple[tuple[str, ...], ...]] = {
    "monitor": (("--root", "{root}", "scan", "--no-write", "--all"),),
    "temporal": (("--root", "{root}", "--events", "{events}"),),
    "grafo": (("--root", "{root}", "impacto", "--events", "{events}"),),
    "cola": (("run", "--root", "{root}", "--events", "{events}", "--format", "json"),),
}

#: Formas genéricas que se prueban para cualquier etapa, después de las suyas.
CLI_FALLBACK: tuple[tuple[str, ...], ...] = (
    ("--root", "{root}", "--events", "{events}", "--json"),
    ("--root", "{root}", "--events", "{events}"),
    ("--root", "{root}", "--json"),
)

#: Artefactos que una etapa declara fuera de la cola del flujo. El informe los inspecciona en
#: disco: si una etapa dice haber encolado y el fichero no está, se ve.
STAGE_ARTIFACTS: dict[str, tuple[str, ...]] = {
    "cola": ("_target/lg_cola/queue.json", "_target/lg_cola/registry.json"),
}

#: Parámetros que el flujo activa cuando la etapa los declara: `apply` convierte la simulación por
#: defecto en escritura real sobre la cola temporal (nunca sobre una cola viva).
STAGE_ACTIVATION: tuple[str, ...] = ("apply",)

QUEUE_ENV = "QUOD_LG19_QUEUE_DIR"
OFFLINE_ENV = "QUOD_LG19_OFFLINE"
DEFAULT_QUEUE_DIRNAME = Path("_target") / "lg19" / "queue"

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_REL = Path("scripts")
MANIFEST_REL = Path("sources") / "MANIFEST.json"

EXIT_OK = 0
EXIT_FALLO = 1
EXIT_USO = 2
EXIT_PENDIENTE = 3

TAX_YEAR_MIN = 1900
TAX_YEAR_MAX = 2100

COMMIT_RE = re.compile(r"^[0-9a-f]{40}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
BULLETIN_ID_RE = re.compile(r"^[A-Z]{2,6}-[A-Za-z0-9]+-\d{4}-\d+$")
LINE_SUFFIX_RE = re.compile(r"^(?P<path>.+):(?P<line>\d+)$")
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


def validate_event(
    event: Any,
    *,
    index: int | None = None,
    allowed: Sequence[str] = KINDS,
) -> list[Issue]:
    """Comprueba los ocho campos del contrato en un evento. No normaliza nada."""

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
        if not isinstance(kind, str) or not kind:
            add(ERROR, "kind_forma", "`kind` debe ser una cadena no vacía")
        elif kind not in allowed:
            add(ERROR, "kind_desconocido", f"`{kind}` no es uno de {', '.join(allowed)}")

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
        if article is not None and (not isinstance(article, str) or not article.strip()):
            add(ERROR, "article_forma", "`article` debe ser cadena no vacía o null")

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
            add(
                ERROR,
                "review_no_bool",
                f"`review_required` debe ser bool (no null ni {type(flag).__name__})",
            )

    if "payload" in event and not isinstance(event["payload"], dict):
        add(ERROR, "payload_forma", f"`payload` debe ser objeto, llegó {type(event['payload']).__name__}")

    return issues


def validate_events(
    events: Any,
    *,
    allowed: Sequence[str] = KINDS,
) -> list[Issue]:
    """Valida una lista de eventos. Una lista que no es lista es un error en sí misma."""

    if not isinstance(events, list):
        return [Issue(ERROR, "eventos_no_lista", f"se esperaba una lista, llegó {type(events).__name__}")]
    issues: list[Issue] = []
    for index, event in enumerate(events):
        issues.extend(validate_event(event, index=index, allowed=allowed))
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
# La clase de cambio: `payload.cambio` canónico, `payload.change` legado
# ---------------------------------------------------------------------------


def change_kind(event: Any) -> str | None:
    """La clase de cambio de un evento, por la clave canónica o por el alias legado.

    `payload.cambio` es el contrato; `payload.change` es lo que publica hoy `lg_monitor.py`. Se
    aceptan las dos y solo se devuelve una clase conocida: un evento sin clase de cambio no es una
    reforma, y no se le inventa una.
    """

    if not isinstance(event, dict):
        return None
    payload = event.get("payload")
    if not isinstance(payload, dict):
        return None
    for key in (CHANGE_KEY, CHANGE_ALIAS):
        value = payload.get(key)
        if value in CHANGE_KINDS:
            return value
    return None


def canonicalise_changes(
    events: Sequence[dict[str, Any]],
) -> tuple[list[dict[str, Any]], int, list[str]]:
    """Copia los eventos poniendo `payload.cambio` a partir del alias legado `payload.change`.

    Devuelve `(eventos, alias_normalizados, discrepancias)`. El alias no se borra —es lo que el
    módulo publicó— y se añade la clave canónica, que es la que leen las etapas siguientes. Si las
    dos claves están y no coinciden manda la canónica y la discrepancia se informa: un evento que
    dice dos cosas distintas no se arregla en silencio.
    """

    canonical: list[dict[str, Any]] = []
    alias = 0
    conflicts: list[str] = []
    for event in events:
        payload = event.get("payload") if isinstance(event, dict) else None
        if not isinstance(payload, dict):
            canonical.append(event)
            continue
        legacy = payload.get(CHANGE_ALIAS)
        current = payload.get(CHANGE_KEY)
        if legacy in CHANGE_KINDS and current in CHANGE_KINDS and legacy != current:
            conflicts.append(
                f"{event.get('boe_id')}#{event.get('article')}: `{CHANGE_KEY}` {current} y "
                f"`{CHANGE_ALIAS}` {legacy} no coinciden; manda la canónica"
            )
        elif current not in CHANGE_KINDS and legacy in CHANGE_KINDS:
            event = copy.deepcopy(event)
            event["payload"][CHANGE_KEY] = legacy
            alias += 1
        canonical.append(event)
    return canonical, alias, conflicts


def event_source(event: Any) -> str | None:
    """La fuente (`SOURCE_ID`) de la que habla un evento, mire donde mire cada módulo.

    No hay un campo para esto en el contrato, así que se lee de donde cada etapa ya lo publica: la
    `fuente` de la cola, la `norm` del ticket del backlog, el prefijo `NORMA#precepto` del grafo y de
    las semillas, o un `payload.source_id` propio. Sin fuente no hay identidad y la traza lo dirá.
    """

    if not isinstance(event, dict):
        return None
    payload = event.get("payload")
    if isinstance(payload, dict):
        fuente = payload.get("fuente")
        if isinstance(fuente, dict):
            source = fuente.get("source_id")
            if isinstance(source, str) and source:
                return source
        ticket = payload.get("ticket")
        if isinstance(ticket, dict):
            norm = ticket.get("norm")
            if isinstance(norm, dict):
                source = norm.get("id")
                if isinstance(source, str) and source:
                    return source
        source = payload.get("source_id")
        if isinstance(source, str) and source:
            return source
    article = event.get("article")
    if isinstance(article, str) and "#" in article:
        return article.split("#", 1)[0] or None
    return None


def precept_key(article: Any) -> str | None:
    """La clave del precepto sin norma ni apartado: `LIRPF_35_2006#art-24.1` → `art-24`."""

    if not isinstance(article, str) or not article.strip():
        return None
    text = article.strip()
    if "#" in text:
        text = text.split("#", 1)[1]
    text = text.split(".", 1)[0].strip()
    return text or None


def event_identity(event: Any) -> tuple[str | None, str | None]:
    """Identidad de una reforma dentro del flujo: la fuente y el precepto.

    El `boe_id` no sirve para esto: la versión fijada y su instantánea lo comparten, y el grafo
    publica en `article` la norma que cita, no la citada. La fuente sí distingue, y el precepto se
    compara sin apartado porque un cambio en `art-24` alcanza a `art-24.1`.
    """

    if not isinstance(event, dict):
        return (None, None)
    return (event_source(event), precept_key(event.get("article")))


def is_impact(event: Any) -> bool:
    """¿Es un evento de impacto del grafo? El grafo publica también todo el grafo de citas."""

    payload = event.get("payload") if isinstance(event, dict) else None
    return isinstance(payload, dict) and payload.get("tipo") == "impacto"


def reform_identities(events: Sequence[dict[str, Any]]) -> dict[tuple[Any, Any], dict[str, Any]]:
    """Las reformas que el flujo declara: identidad → clase de cambio y número de eventos.

    Solo cuentan las etapas de la reforma (`monitor`, `temporal`) y solo si el evento lleva clase de
    cambio. Un aviso de cobertura o de integridad del monitor no es una reforma, por mucho que sea
    actividad de la línea.
    """

    reforms: dict[tuple[Any, Any], dict[str, Any]] = {}
    for event in events:
        if not isinstance(event, dict) or event.get("kind") not in REFORM_KINDS:
            continue
        kind = change_kind(event)
        if kind is None:
            continue
        key = event_identity(event)
        row = reforms.setdefault(
            key,
            {
                "fuente": key[0],
                "precepto": key[1],
                "article": event.get("article"),
                "boe_id": event.get("boe_id"),
                "cambio": kind,
                "eventos": 0,
            },
        )
        row["cambio"] = kind
        row["eventos"] += 1
    return reforms


def is_impact_of(event: Any, reforms: dict[tuple[Any, Any], Any]) -> bool:
    """¿Un impacto del grafo atribuible a una reforma de esta ejecución?

    El grafo publica todo el grafo de citas en la misma lista; solo los eventos `tipo: impacto`
    hablan del cambio que se le pasó, y solo si el precepto es el reformado.
    """

    return (
        isinstance(event, dict)
        and event.get("kind") in IMPACT_KINDS
        and is_impact(event)
        and event_identity(event) in reforms
    )


def is_ticket_of(event: Any, reforms: dict[tuple[Any, Any], Any]) -> bool:
    """¿Un ticket del backlog o de la cola atribuible a una reforma de esta ejecución?"""

    return (
        isinstance(event, dict)
        and event.get("kind") in TICKET_KINDS
        and event_identity(event) in reforms
    )



# ---------------------------------------------------------------------------
# Carga de módulos y comprobación de contrato
# ---------------------------------------------------------------------------


def module_path(scripts_dir: Path, kind: str) -> Path:
    return scripts_dir / f"lg_{kind}.py"


def load_module(scripts_dir: Path, kind: str) -> tuple[Any | None, Path, str | None]:
    """Importa `scripts/lg_<kind>.py` por ruta. Devuelve `(módulo, ruta, error)`."""

    path = module_path(scripts_dir, kind)
    if not path.is_file():
        return None, path, "ausente"
    name = f"_lg19_{kind}"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:  # pragma: no cover - defensivo
        return None, path, "no se puede construir el cargador del módulo"
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    try:
        spec.loader.exec_module(module)
    except Exception as exc:  # noqa: BLE001 - el motivo se informa, no se propaga
        sys.modules.pop(name, None)
        return None, path, f"falla al importar: {type(exc).__name__}: {exc}"
    return module, path, None


def check_signature(func: Any) -> tuple[list[str], list[str]]:
    """Comprueba `run(root, events)`. Devuelve `(errores, avisos)`."""

    errors: list[str] = []
    warnings: list[str] = []
    try:
        signature = inspect.signature(func)
    except (TypeError, ValueError) as exc:
        return [f"firma: no se puede leer la firma ({exc})"], warnings

    positional = []
    for parameter in signature.parameters.values():
        if parameter.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD):
            warnings.append(f"firma: `{parameter.name}` es variable y el contrato no lo necesita")
        elif parameter.kind in (
            inspect.Parameter.POSITIONAL_ONLY,
            inspect.Parameter.POSITIONAL_OR_KEYWORD,
        ):
            positional.append(parameter.name)
        elif parameter.default is inspect.Parameter.empty:
            errors.append(f"firma: `{parameter.name}` es obligatorio y no es posicional")

    if len(positional) < 2:
        errors.append(f"firma: `run` necesita `(root, events)`, tiene ({', '.join(positional)})")
    else:
        if positional[0] != "root":
            errors.append(f"firma: el primer parámetro es `{positional[0]}`, se esperaba `root`")
        if positional[1] != "events":
            errors.append(f"firma: el segundo parámetro es `{positional[1]}`, se esperaba `events`")
        if len(positional) > 2:
            warnings.append(f"firma: parámetros de más en `run`: {', '.join(positional[2:])}")
    return errors, warnings


def network_imports(source: str) -> list[str]:
    """Imports de red en el fuente del módulo: el contrato es offline y esto lo vigila."""

    return sorted({match.group(1) for match in NETWORK_IMPORT_RE.finditer(source)})


@dataclass
class KindCheck:
    """Resultado del contrato de un módulo: presencia, `run`, retorno, eventos y CLI."""

    kind: str
    path: Path
    present: bool = False
    cli: str | None = None
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return self.present and not self.errors

    def as_dict(self) -> dict[str, Any]:
        return {
            "kind": self.kind,
            "module": self.path.name,
            "present": self.present,
            "ok": self.ok,
            "cli": self.cli,
            "errors": list(self.errors),
            "warnings": list(self.warnings),
        }


def _parse_cli_stdout(stdout: str) -> Any:
    """Un array JSON, o la última línea de stdout que lo sea (tolerancia a logs de arranque)."""

    text = stdout.strip()
    if not text:
        raise ValueError("stdout vacío")
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    for line in reversed(text.splitlines()):
        line = line.strip()
        if not line.startswith("["):
            continue
        try:
            return json.loads(line)
        except json.JSONDecodeError:
            continue
    raise ValueError("stdout no contiene un array JSON")


def _cli_events(payload: Any) -> list[dict[str, Any]] | None:
    """Los eventos de una salida de CLI: una lista, o un documento con `events`/`eventos`."""

    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        for key in ("events", "eventos"):
            candidate = payload.get(key)
            if isinstance(candidate, list):
                return candidate
    return None


def cli_invocations(kind: str) -> tuple[tuple[str, ...], ...]:
    """Las formas de invocación de la CLI que se prueban para una etapa, en orden."""

    return CLI_INVOCATIONS.get(kind, ()) + CLI_FALLBACK


def cli_seed(root: Path) -> list[dict[str, Any]]:
    """Un evento válido de la línea para que la CLI de una etapa tenga algo que procesar.

    Si el repo tiene un par de instantáneas, es el primer cambio real del diff. Si no, un cambio
    **declarado de sonda**, porque una CLI que solo sabe calcular el impacto de un cambio real no
    demuestra nada con una lista vacía: el grafo sale con «sin cambios que impactar» y el paso 2 se
    convierte en un falso negativo. La sonda va marcada (`payload.sonda`) para no confundirla con
    una semilla de la simulación.
    """

    seeds = synthetic_events(root)
    if seeds:
        return seeds[:1]
    manifest = load_manifest(root)
    evidence: list[str] = []
    if manifest is not None and manifest.local_paths:
        evidence.append(f"{sorted(manifest.local_paths)[0]}#art-24")
    commit = sorted(manifest.commits)[0] if manifest is not None and manifest.commits else None
    return [
        {
            "kind": "monitor",
            "boe_id": None,
            "article": "art-24",
            "tax_year": None,
            "source_commit": commit,
            "evidence": evidence,
            "review_required": False,
            "payload": {
                "sonda": True,
                "titulo": "Sonda de CLI: cambio declarado (sin instantáneas que comparar)",
                CHANGE_KEY: "modificacion",
            },
        }
    ]


def probe_cli(
    root: Path,
    path: Path,
    *,
    kind: str,
    timeout: float = 60.0,
    queue_dir: Path | None = None,
    seed: Sequence[dict[str, Any]] | None = None,
) -> tuple[bool, str | None, list[str], list[str]]:
    """Ejecuta la CLI del módulo con una lista de eventos de prueba y valida lo que imprime.

    Devuelve `(ok, invocación, errores, avisos)`. La invocación que funciona se conserva porque es
    parte del contrato comprobado: una CLI que solo responde a `run --format json` no es la misma
    que una que responde a `--events --json`, y el informe lo dice.
    """

    attempts: list[str] = []
    with tempfile.TemporaryDirectory(prefix="lg19-cli-") as tmp:
        events_path = Path(tmp) / "events.json"
        payload_seed = list(cli_seed(root) if seed is None else seed)
        events_path.write_text(json.dumps(payload_seed, ensure_ascii=False), encoding="utf-8")
        env = dict(os.environ)
        env[OFFLINE_ENV] = "1"
        env[QUEUE_ENV] = str(queue_dir or (Path(tmp) / "queue"))
        for shape in cli_invocations(kind):
            argv = [
                str(part).replace("{root}", str(root)).replace("{events}", str(events_path))
                for part in shape
            ]
            command = [sys.executable, str(path), *argv]
            try:
                completed = subprocess.run(
                    command,
                    capture_output=True,
                    text=True,
                    timeout=timeout,
                    cwd=str(root),
                    env=env,
                )
            except subprocess.TimeoutExpired:
                attempts.append(f"`{' '.join(shape)}`: no termina en {timeout:g} s")
                continue
            except OSError as exc:
                attempts.append(f"`{' '.join(shape)}`: no se puede ejecutar ({exc})")
                continue

            tail = " / ".join((completed.stderr or "").strip().splitlines()[-2:])
            detail = f"sale {completed.returncode}" + (f" (stderr: {tail})" if tail else "")
            # Un 1 puede ser el aviso propio del módulo (`cola`: «algún evento bloqueado»), así que
            # lo que decide es que imprima eventos válidos; el código solo se descarta si es otro.
            if completed.returncode not in (0, 1):
                attempts.append(f"`{' '.join(shape)}`: {detail}")
                continue
            try:
                payload = _parse_cli_stdout(completed.stdout or "")
            except ValueError as exc:
                attempts.append(f"`{' '.join(shape)}`: {detail}, {exc}")
                continue
            events = _cli_events(payload)
            if events is None:
                attempts.append(
                    f"`{' '.join(shape)}`: la salida es {type(payload).__name__} y no lleva eventos"
                )
                continue
            errors, warnings = split_issues(validate_events(events))
            rendered = " ".join(argv)
            if errors:
                return (
                    False,
                    rendered,
                    [f"cli: {issue.render()}" for issue in errors],
                    [f"cli: {issue.render()}" for issue in warnings],
                )
            return True, rendered, [], [f"cli: {issue.render()}" for issue in warnings]
    return False, None, [f"cli: ninguna invocación funciona ({'; '.join(attempts)})"], []


def check_kind(
    root: Path,
    scripts_dir: Path,
    kind: str,
    *,
    probe: bool = True,
    timeout: float = 60.0,
    seed: Sequence[dict[str, Any]] | None = None,
) -> KindCheck:
    """Contrato completo de un módulo: import, firma, retorno, no mutación, eventos y CLI."""

    check = KindCheck(kind=kind, path=module_path(scripts_dir, kind))
    if not check.path.is_file():
        check.errors.append("ausente: no existe el fichero del módulo")
        return check
    check.present = True

    try:
        source = check.path.read_text(encoding="utf-8")
    except OSError as exc:  # pragma: no cover - defensivo
        check.errors.append(f"lectura: {exc}")
        return check
    imports = network_imports(source)
    if imports:
        check.warnings.append(f"red: importa {', '.join(imports)}; el contrato es offline")

    module, path, error = load_module(scripts_dir, kind)
    if error is not None or module is None:
        check.errors.append(f"import: {error}")
        return check

    run = getattr(module, "run", None)
    if not callable(run):
        check.errors.append("run: el módulo no expone `run`")
        return check

    errors, warnings = check_signature(run)
    check.errors.extend(errors)
    check.warnings.extend(warnings)
    if errors:
        return check

    # La sonda de `run` va con una lista vacía (no con la semilla de la CLI: son dos cosas).
    empty: list[dict[str, Any]] = []
    untouched = copy.deepcopy(empty)
    with tempfile.TemporaryDirectory(prefix="lg19-run-") as tmp:
        previous = os.environ.get(QUEUE_ENV)
        os.environ[QUEUE_ENV] = str(Path(tmp) / "queue")
        try:
            returned = run(root, empty)
        except Exception as exc:  # noqa: BLE001 - un `run` que revienta es un hallazgo
            check.errors.append(
                f"run: revienta con una lista vacía: {type(exc).__name__}: {exc}\n"
                + "".join(traceback.format_exc(limit=3)).strip()
            )
            return check
        finally:
            if previous is None:
                os.environ.pop(QUEUE_ENV, None)
            else:
                os.environ[QUEUE_ENV] = previous

    if empty != untouched:
        check.warnings.append("run: muta la lista de eventos de entrada")
    if not isinstance(returned, list):
        check.errors.append(f"run: devuelve {type(returned).__name__}, el contrato pide `list[dict]`")
        return check
    run_errors, run_warnings = split_issues(validate_events(returned))
    check.errors.extend(limited([f"run: {issue.render()}" for issue in run_errors], 10))
    check.warnings.extend(limited([f"run: {issue.render()}" for issue in run_warnings], 10))

    if probe:
        _ok, invocation, cli_errors, cli_warnings = probe_cli(
            root, check.path, kind=kind, timeout=timeout, seed=seed
        )
        check.cli = invocation
        check.errors.extend(limited(cli_errors, 10))
        check.warnings.extend(limited(cli_warnings, 10))
    return check


def check_contract(
    root: Path,
    *,
    scripts_dir: Path | None = None,
    kinds: Sequence[str] = KINDS,
    probe: bool = True,
    timeout: float = 60.0,
) -> dict[str, Any]:
    """Contrato de todos los módulos de la línea, con la lista de los que faltan."""

    scripts = scripts_dir or (root / SCRIPTS_REL)
    # La semilla se calcula una vez: comparar instantáneas por cada módulo sería repetir el diff.
    seed = cli_seed(root) if probe else None
    checks = [
        check_kind(root, scripts, kind, probe=probe, timeout=timeout, seed=seed) for kind in kinds
    ]
    pendientes = [check.kind for check in checks if not check.present]
    incumplen = [check.kind for check in checks if check.present and not check.ok]
    return {
        "schema": CONTRACT_SCHEMA,
        "scripts": scripts.as_posix() if scripts.is_absolute() else str(scripts),
        "kinds": [check.as_dict() for check in checks],
        "pendientes": pendientes,
        "incumplen": incumplen,
        "ok": not pendientes and not incumplen,
    }


# ---------------------------------------------------------------------------
# Evidencias
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ManifestIndex:
    """Lo que el `MANIFEST` fija: rutas, commits, huellas e identificadores."""

    local_paths: frozenset[str] = frozenset()
    commits: frozenset[str] = frozenset()
    sha256s: frozenset[str] = frozenset()
    boe_ids: frozenset[str] = frozenset()

    @classmethod
    def from_manifest(cls, manifest: Any) -> "ManifestIndex":
        paths: set[str] = set()
        commits: set[str] = set()
        sha256s: set[str] = set()
        boe_ids: set[str] = set()
        norms = manifest.get("norms", []) if isinstance(manifest, dict) else []
        if isinstance(norms, list):
            for norm in norms:
                if not isinstance(norm, dict):
                    continue
                local_path = norm.get("local_path")
                if isinstance(local_path, str) and local_path:
                    paths.add(local_path.strip("/"))
                commit = norm.get("commit")
                if isinstance(commit, str) and commit:
                    commits.add(commit)
                sha = norm.get("sha256")
                if isinstance(sha, str) and sha:
                    sha256s.add(sha)
                boe_id = norm.get("boe_id")
                if isinstance(boe_id, str) and boe_id:
                    boe_ids.add(boe_id)
        return cls(frozenset(paths), frozenset(commits), frozenset(sha256s), frozenset(boe_ids))


def load_manifest(root: Path) -> ManifestIndex | None:
    """Índice del `MANIFEST`; `None` si no existe (un repo mínimo de test no lo tiene)."""

    path = root / MANIFEST_REL
    if not path.is_file():
        return None
    try:
        return ManifestIndex.from_manifest(json.loads(path.read_text(encoding="utf-8")))
    except (OSError, json.JSONDecodeError):
        return None


EVIDENCE_STATUSES = (
    "ok",
    "forma_ok",
    "sin_esquema",
    "ruta_ausente",
    "ruta_ilegible",
    "fuente_no_fijada",
    "commit_no_fijado",
    "commit_invalido",
    "boe_no_fijado",
    "sha256_no_fijado",
)
#: Estados que permiten decir que una evidencia está verificada (en su modo).
EVIDENCE_ACCEPTED = frozenset({"ok", "forma_ok"})


def classify_evidence(
    root: Path,
    text: str,
    *,
    manifest: ManifestIndex | None = None,
    mode: str = "fijada",
) -> tuple[str, str]:
    """Clasifica una cadena de evidencia. Devuelve `(estado, detalle)`."""

    if mode not in ("fijada", "estructural"):
        raise ValueError(f"modo de evidencia desconocido: {mode}")

    raw = text.strip()
    if not raw:
        return "sin_esquema", "cadena vacía"

    if raw.startswith("commit:"):
        sha = raw[len("commit:") :].strip().lower()
        if not COMMIT_RE.match(sha):
            return "commit_invalido", f"`{sha}` no es un SHA-1 de 40 hex"
        if mode == "estructural":
            return "forma_ok", "forma de commit"
        if manifest is None or sha not in manifest.commits:
            return "commit_no_fijado", f"`{sha}` no es el `commit` de ninguna entrada del MANIFEST"
        return "ok", "commit fijado en el MANIFEST"

    if raw.startswith("sha256:"):
        digest = raw[len("sha256:") :].strip().lower()
        if not SHA256_RE.match(digest):
            return "sha256_no_fijado", f"`{digest}` no es un SHA-256"
        if mode == "estructural":
            return "forma_ok", "forma de huella"
        if manifest is None or digest not in manifest.sha256s:
            return "sha256_no_fijado", "la huella no está en el MANIFEST"
        return "ok", "huella fijada en el MANIFEST"

    if raw.startswith("boe:"):
        boe_id = raw[len("boe:") :].strip()
        if not BULLETIN_ID_RE.match(boe_id):
            return "sin_esquema", f"`{boe_id}` no tiene la forma de un identificador de boletín"
        if mode == "estructural":
            return "forma_ok", "forma de identificador BOE"
        if manifest is None or boe_id not in manifest.boe_ids:
            return "boe_no_fijado", f"`{boe_id}` no está en el MANIFEST"
        return "ok", "norma fijada en el MANIFEST"

    # La ruta va primero y puede llevar detrás la sección o el motivo (`…md:3 sección «Tests»`).
    # Se toma el primer token; una cadena larguísima sin espacios no es una ruta.
    if len(raw) > 4096:
        return "sin_esquema", "cadena demasiado larga para ser una ruta o una huella"
    path_part, _, anchor = raw.partition("#")
    path_part = path_part.split(maxsplit=1)[0] if path_part.split() else ""
    match = LINE_SUFFIX_RE.match(path_part)
    if match:
        path_part = match.group("path")
    path_part = path_part.strip()
    anchor = anchor.strip()

    repo_prefixes = ("src/", "docs/", "tests/", "scripts/")
    if path_part.startswith("sources/"):
        if mode == "estructural":
            return "forma_ok", "ruta de fuente (no fijada en modo estructural)"
        candidate = root / path_part
        try:
            exists = candidate.is_file()
        except OSError as exc:
            return "ruta_ilegible", f"no se puede comprobar `{path_part}` ({exc.__class__.__name__})"
        if not exists:
            return "ruta_ausente", f"no existe `{path_part}`"
        if manifest is None:
            return "fuente_no_fijada", "no hay `sources/MANIFEST.json` que fije la ruta"
        if path_part.strip("/") not in manifest.local_paths:
            return "fuente_no_fijada", f"`{path_part}` no está en el MANIFEST"
        detail = "fuente fijada en el MANIFEST"
        return "ok", f"{detail} ({anchor})" if anchor else detail

    if path_part.startswith(repo_prefixes):
        if mode == "estructural":
            return "forma_ok", "ruta del repo (no comprobada en modo estructural)"
        try:
            exists = (root / path_part).exists()
        except OSError as exc:
            return "ruta_ilegible", f"no se puede comprobar `{path_part}` ({exc.__class__.__name__})"
        if not exists:
            return "ruta_ausente", f"no existe `{path_part}`"
        return "ok", f"ruta del repo ({anchor})" if anchor else "ruta del repo"

    return "sin_esquema", f"`{raw[:60]}` no es una forma de evidencia reconocida"


def validate_evidence(
    root: Path,
    events: Sequence[dict[str, Any]],
    *,
    mode: str = "fijada",
    max_findings: int = 200,
) -> dict[str, Any]:
    """Evidencias de una lista de eventos, agrupadas por estado y por evento."""

    manifest = load_manifest(root) if mode == "fijada" else None
    cache: dict[str, tuple[str, str]] = {}
    findings: list[dict[str, Any]] = []
    totals: dict[str, int] = {status: 0 for status in EVIDENCE_STATUSES}
    pending: set[int] = set()
    events_without_evidence: list[int] = []

    for index, event in enumerate(events):
        evidence = event.get("evidence") if isinstance(event, dict) else None
        if not isinstance(evidence, list) or not evidence:
            events_without_evidence.append(index)
        for item in evidence if isinstance(evidence, list) else []:
            if not isinstance(item, str):
                continue
            cached = cache.get(item)
            if cached is None:
                cached = classify_evidence(root, item, manifest=manifest, mode=mode)
                cache[item] = cached
            status, detail = cached
            totals[status] = totals.get(status, 0) + 1
            if status not in EVIDENCE_ACCEPTED:
                pending.add(index)
            if status not in EVIDENCE_ACCEPTED and len(findings) < max_findings:
                findings.append(
                    {
                        "evento": index,
                        "kind": event.get("kind"),
                        "evidence": item,
                        "estado": status,
                        "detalle": detail,
                    }
                )

    return {
        "modo": mode,
        "manifest": manifest is not None,
        "totales": totals,
        "findings": findings,
        "eventos_sin_evidencia": events_without_evidence,
        "eventos_con_pendiente": sorted(pending),
        "ok": not findings,
    }


def evidence_ok(validation: dict[str, Any], index: int) -> bool:
    """¿La evidencia de este evento se tiene por verificada en el modo del informe?

    Para recorrer miles de eventos, usa `pending_events()` una vez en lugar de esta función: aquí
    el conjunto se reconstruye en cada llamada.
    """

    return index not in pending_events(validation)


def pending_events(validation: dict[str, Any]) -> set[int]:
    """Índices con evidencia no verificada, como conjunto listo para consultar."""

    return set(validation.get("eventos_con_pendiente", ()))


# ---------------------------------------------------------------------------
# Ejecución del flujo
# ---------------------------------------------------------------------------


@dataclass
class Stage:
    """Una etapa ejecutada (o no) del flujo."""

    kind: str
    status: str
    entrada: int = 0
    salida: int = 0
    segundos: float = 0.0
    motivo: str | None = None
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def as_dict(self) -> dict[str, Any]:
        return {
            "kind": self.kind,
            "status": self.status,
            "entrada": self.entrada,
            "salida": self.salida,
            "segundos": round(self.segundos, 3),
            "motivo": self.motivo,
            "errors": list(self.errors),
            "warnings": list(self.warnings),
        }


def default_queue_dir() -> Path:
    """Cola temporal de una ejecución: `mkdtemp`, nunca una ruta compartida."""

    configured = os.environ.get(QUEUE_ENV)
    if configured:
        return Path(configured)
    return Path(tempfile.mkdtemp(prefix="lg19-cola-"))


def check_queue_dir(queue_dir: Path, root: Path) -> str | None:
    """`--queue-dir` no puede caer dentro de `sources/` ni de `src/`."""

    try:
        relative = queue_dir.resolve().relative_to(root.resolve())
    except (ValueError, OSError):
        return None
    top = relative.parts[0] if relative.parts else ""
    if top in ("sources", "src"):
        return f"la cola no puede vivir dentro de `{top}/` (esta línea no escribe fuentes ni módulos)"
    return None


def new_events(
    produced: Sequence[dict[str, Any]],
    income: Sequence[dict[str, Any]],
    origin: int | None = None,
) -> list[dict[str, Any]]:
    """Lo que una etapa **aporta** al flujo.

    Los módulos de la línea leyeron el contrato de tres maneras, y las tres son defendibles: unos
    devuelven solo sus eventos (`monitor`, `temporal`, `cola`), otros devuelven la lista que reciben
    con los suyos añadidos (`auditoria`, que además los añade en el sitio) y otros devuelven la
    entrada **sin añadir nada** —que es el caso de `auditoria` cuando no encuentra hallazgos—. El
    integrador no elige por ellos: si la salida empieza por la entrada tal cual, se queda con la cola
    —lo añadido, que puede estar vacía—, y si no, se queda con todo. Sin esta regla, un módulo
    acumulador duplicaría la historia en cada etapa y las cifras del informe mentirían.
    """

    prefix = origin if origin is not None else len(income)
    if len(produced) < prefix:
        return list(produced)
    # Camino barato: la etapa ha devuelto los mismos objetos que recibió (los ha extendido en el
    # sitio, como `lg_auditoria.run`). Comparar por identidad evita comparar 40.000 diccionarios.
    if all(a is b for a, b in zip(produced[:prefix], income[:prefix])):
        return list(produced[prefix:])
    if list(produced[:prefix]) == list(income[:prefix]):
        return list(produced[prefix:])
    return list(produced)


def stage_kwargs(func: Any) -> dict[str, Any]:
    """Parámetros de activación que la etapa declara en su propio `run`.

    El contrato es `run(root, events)` y se respeta llamándolo así. Esto añade **solo** lo que la
    firma del módulo ya declara (hoy `apply`), para que una etapa que simula por defecto escriba de
    verdad en la cola temporal cuando la ejecuta el flujo. Una etapa sin ese parámetro no recibe
    nada de más.
    """

    try:
        params = inspect.signature(func).parameters
    except (TypeError, ValueError):  # pragma: no cover - defensivo
        return {}
    return {name: True for name in STAGE_ACTIVATION if name in params}


def collect_artifacts(root: Path, kinds: Sequence[str]) -> list[dict[str, Any]]:
    """Ficheros que las etapas declaran fuera de la cola del flujo, con su recuento de tareas."""

    rows: list[dict[str, Any]] = []
    for kind in kinds:
        for rel in STAGE_ARTIFACTS.get(kind, ()):
            path = root / rel
            row: dict[str, Any] = {"kind": kind, "ruta": rel, "existe": path.is_file(), "tareas": None}
            if row["existe"]:
                try:
                    data = json.loads(path.read_text(encoding="utf-8"))
                except (OSError, json.JSONDecodeError):
                    data = None
                if isinstance(data, dict) and isinstance(data.get("tasks"), list):
                    row["tareas"] = len(data["tasks"])
                elif isinstance(data, list):
                    row["tareas"] = len(data)
            rows.append(row)
    return rows


def run_pipeline(
    root: Path,
    events: Sequence[dict[str, Any]],
    *,
    scripts_dir: Path | None = None,
    kinds: Sequence[str] = KINDS,
    queue_dir: Path | None = None,
    synthetic: bool = False,
) -> dict[str, Any]:
    """Encadena las seis etapas sobre la historia acumulada y devuelve el informe del flujo."""

    scripts = scripts_dir or (root / SCRIPTS_REL)
    queue = queue_dir or default_queue_dir()
    queue_error = check_queue_dir(queue, root)
    if queue_error:
        raise ValueError(queue_error)
    queue.mkdir(parents=True, exist_ok=True)
    previous_queue = os.environ.get(QUEUE_ENV)
    os.environ[QUEUE_ENV] = str(queue)
    try:
        return _run_stages(
            root, events, scripts=scripts, kinds=kinds, queue=queue, synthetic=synthetic
        )
    finally:
        # La cola de una ejecución no se hereda: cada flujo tiene la suya.
        if previous_queue is None:
            os.environ.pop(QUEUE_ENV, None)
        else:
            os.environ[QUEUE_ENV] = previous_queue


def _run_stages(
    root: Path,
    events: Sequence[dict[str, Any]],
    *,
    scripts: Path,
    kinds: Sequence[str],
    queue: Path,
    synthetic: bool,
) -> dict[str, Any]:
    seeds, alias_total, conflictos = canonicalise_changes(
        [copy.deepcopy(event) for event in events]
    )
    history: list[dict[str, Any]] = seeds
    stages: list[Stage] = []
    pendientes: list[str] = []
    failed = False

    for kind in kinds:
        if failed:
            stages.append(Stage(kind=kind, status="no_ejecutada", motivo="una etapa anterior falló"))
            pendientes.append(kind)
            continue
        module, path, error = load_module(scripts, kind)
        if error is not None or module is None or not callable(getattr(module, "run", None)):
            stage = Stage(kind=kind, status="ausente", motivo=error or "no expone `run`")
            stages.append(stage)
            pendientes.append(kind)
            continue

        stage = Stage(kind=kind, status="ejecutada", entrada=len(history))
        origin = len(history)
        income = copy.deepcopy(history)
        started = time.perf_counter()
        try:
            produced = module.run(root, income, **stage_kwargs(module.run))
        except Exception as exc:  # noqa: BLE001 - la etapa falla y se informa
            stage.segundos = time.perf_counter() - started
            stage.status = "fallo"
            stage.errors.append(f"run: {type(exc).__name__}: {exc}")
            stages.append(stage)
            failed = True
            pendientes.append(kind)
            continue
        stage.segundos = time.perf_counter() - started

        if len(income) != origin or any(a is not b for a, b in zip(income, history)):
            stage.warnings.append("run: muta la historia de entrada")

        if not isinstance(produced, list):
            stage.status = "fallo"
            stage.errors.append(f"run: devuelve {type(produced).__name__}, el contrato pide `list[dict]`")
            stages.append(stage)
            failed = True
            pendientes.append(kind)
            continue

        issues = validate_events(produced, allowed=ALL_EVENT_KINDS)
        errors, warnings = split_issues(issues)
        stage.errors.extend(limited([issue.render() for issue in errors], 20))
        stage.warnings.extend(limited([issue.render() for issue in warnings], 20))
        added = new_events(produced, income, origin)
        stage.salida = len(added)
        if len(added) != len(produced):
            stage.warnings.append(
                f"run: devuelve la historia con {len(added)} evento(s) añadido(s); se incorpora solo lo nuevo"
            )
        if errors:
            stage.status = "salida_invalida"
            failed = True
            pendientes.append(kind)
        fresh, alias, conflicts = canonicalise_changes(copy.deepcopy(added))
        if alias:
            stage.warnings.append(
                f"contrato: {alias} evento(s) con el alias legado `{CHANGE_ALIAS}` "
                f"normalizado(s) a `{CHANGE_KEY}`"
            )
        for conflict in conflicts:
            stage.warnings.append(f"contrato: {conflict}")
        alias_total += alias
        conflictos.extend(conflicts)
        history.extend(fresh)
        stages.append(stage)

    evidence_mode = "estructural" if synthetic else "fijada"
    validation = validate_evidence(root, history, mode=evidence_mode)
    report = build_report(
        root,
        history,
        stages=stages,
        pendientes=pendientes,
        queue_dir=queue,
        synthetic=synthetic,
        evidence_validation=validation,
        kinds=kinds,
        failed=failed,
        semilla=len(events),
        alias_normalizados=alias_total,
        conflictos=conflictos,
    )
    return report


def summarize(events: Sequence[dict[str, Any]], semilla: int = 0) -> dict[str, Any]:
    """Las tres cifras del flujo (reforma, impacto, tickets) y lo que no es de la reforma.

    Las cifras son **eventos atribuibles**, no actividad: `reforma` cuenta los eventos de `monitor` y
    `temporal` que declaran clase de cambio (la semilla incluida, informada aparte en `semilla`),
    `impacto` los de `grafo` de un precepto reformado en esta ejecución y `tickets` los de `backlog`
    y `cola` de esos mismos preceptos. Todo lo demás —cobertura del monitor, lagunas del temporal,
    revisión del auditor, el inventario entero del backlog para preceptos que no se han reformado—
    cae en `actividad_ajena` y no suma en ninguna de las tres.
    """

    counts: dict[str, int] = {}
    for event in events:
        kind = event.get("kind")
        if isinstance(kind, str):
            counts[kind] = counts.get(kind, 0) + 1

    reforms = reform_identities(events)
    reforma = sum(
        1
        for event in events
        if isinstance(event, dict)
        and event.get("kind") in REFORM_KINDS
        and change_kind(event) is not None
    )
    impacto = sum(1 for event in events if is_impact_of(event, reforms))
    tickets = sum(1 for event in events if is_ticket_of(event, reforms))
    revision = sum(1 for event in events if event.get("review_required") is True)
    ajenos = sum(
        1
        for event in events
        if isinstance(event, dict) and event.get("kind") != INTEGRATION_KIND
    ) - (reforma + impacto + tickets)
    return {
        "reforma": reforma,
        "impacto": impacto,
        "tickets": tickets,
        "cambios": len(reforms),
        "revision": revision,
        "actividad_ajena": max(ajenos, 0),
        "semilla": semilla,
        "por_kind": dict(sorted(counts.items())),
        "eventos": len(events),
    }


def _ticket_ids(event: Any) -> list[str]:
    """Los identificadores de ticket que publica un evento de `backlog` (`payload.ticket`)."""

    payload = event.get("payload") if isinstance(event, dict) else None
    if not isinstance(payload, dict):
        return []
    ticket = payload.get("ticket")
    candidates: list[Any] = []
    if isinstance(ticket, dict):
        candidates.append(ticket.get("id"))
    elif isinstance(ticket, str):
        candidates.append(ticket)
    return [item for item in candidates if isinstance(item, str) and item]


def _task_of(event: Any) -> dict[str, Any] | None:
    """La tarea que publica un evento de `cola` (`payload.tarea`), si es que creó una."""

    payload = event.get("payload") if isinstance(event, dict) else None
    if not isinstance(payload, dict):
        return None
    task = payload.get("tarea")
    if not isinstance(task, dict):
        return None
    task_id = task.get("id")
    ticket = task.get("ticket")
    return {
        "id": task_id if isinstance(task_id, str) and task_id else None,
        "ticket": ticket if isinstance(ticket, str) and ticket else None,
        "accion": payload.get("accion"),
    }


def queue_task_ids(root: Path | None, queue_dir: Path | None) -> dict[str, set[str]]:
    """Tareas y tickets que están de verdad en disco: la cola del flujo y la propia de `cola`.

    Se leen los ficheros JSON del directorio de la cola del flujo y los artefactos que la etapa
    `cola` declara (`STAGE_ARTIFACTS`). Una tarea que el evento dice haber creado y no está aquí es
    una tarea que no se encoló.
    """

    paths: list[Path] = []
    if root is not None:
        paths.extend(root / rel for rel in STAGE_ARTIFACTS.get("cola", ()))
    if queue_dir is not None and queue_dir.is_dir():
        paths.extend(sorted(path for path in queue_dir.rglob("*.json") if path.is_file()))

    task_ids: set[str] = set()
    ticket_ids: set[str] = set()

    def absorb(payload: Any) -> None:
        if isinstance(payload, dict) and isinstance(payload.get("tasks"), list):
            for task in payload["tasks"]:
                if not isinstance(task, dict):
                    continue
                for field_name, bucket in (("id", task_ids), ("ticket", ticket_ids)):
                    value = task.get(field_name)
                    if isinstance(value, str) and value:
                        bucket.add(value)
        task = _task_of(payload)
        if task is not None:
            if task["id"]:
                task_ids.add(task["id"])
            if task["ticket"]:
                ticket_ids.add(task["ticket"])
        if isinstance(payload, list):
            for item in payload:
                absorb(item)

    for path in paths:
        if not path.is_file():
            continue
        try:
            absorb(json.loads(path.read_text(encoding="utf-8")))
        except (OSError, json.JSONDecodeError):
            continue
    return {"tareas": task_ids, "tickets": ticket_ids}


def trace_rows(
    events: Sequence[dict[str, Any]],
    *,
    root: Path | None = None,
    queue_dir: Path | None = None,
) -> list[dict[str, Any]]:
    """Una fila por reforma: de qué cambio sale, qué impacta y con qué tarea acaba.

    La traza es de identidades, no de parecidos: la reforma es el evento que declara el cambio, el
    impacto es un evento de `grafo` con el mismo precepto, el ticket es el del `backlog` para ese
    precepto y la tarea es la de `cola` con ese mismo ticket. `en_cola` comprueba el disco. Una fila
    con reforma pero sin tarea no está `ok`: es una reforma que no se ha convertido en trabajo.
    """

    reforms = reform_identities(events)
    on_disk = queue_task_ids(root, queue_dir)
    rows: list[dict[str, Any]] = []
    for key in sorted(reforms, key=lambda item: (str(item[0]), str(item[1]))):
        reform = reforms[key]
        mine = {key: reform}
        impacts = [event for event in events if is_impact_of(event, mine)]
        backlog = [event for event in events if is_ticket_of(event, mine) and event.get("kind") == "backlog"]
        cola = [event for event in events if is_ticket_of(event, mine) and event.get("kind") == "cola"]

        nodes = sorted(
            {
                str((event.get("payload") or {}).get("nodo"))
                for event in impacts
                if isinstance(event.get("payload"), dict)
                and isinstance(event["payload"].get("nodo"), str)
            }
        )
        tickets = sorted({ticket for event in backlog for ticket in _ticket_ids(event)})
        tasks = [task for event in cola for task in [_task_of(event)] if task is not None]
        # La tarea es «correcta» por identidad: es la que la cola creó para el precepto reformado.
        # Los ids del backlog (`LG19-RIRPF-art-85`) y los de la cola
        # (`LG19-RIRPF_439_2007-art-85-2026:planner:v…`) siguen convenciones distintas y no se
        # comparan entre sí; el precepto y la fuente sí son los mismos.
        on_queue = [task for task in tasks if task["id"] and task["id"] in on_disk["tareas"]]
        missing = [task["id"] for task in tasks if not (task["id"] and task["id"] in on_disk["tareas"])]

        rows.append(
            {
                "boe_id": reform["boe_id"],
                "fuente": reform["fuente"],
                "precepto": reform["precepto"],
                "article": reform["article"],
                "cambio": reform["cambio"],
                "eventos_reforma": reform["eventos"],
                "impacto": len(impacts),
                "nodos": nodes[:20],
                "tickets": tickets,
                "tareas": [task["id"] for task in tasks if task["id"]],
                "en_cola": [task["id"] for task in on_queue if task["id"]],
                "tareas_sin_fichero": missing,
                "ok": bool(impacts) and bool(tickets) and bool(tasks) and not missing,
            }
        )
    return rows


def trace_summary(rows: Sequence[dict[str, Any]]) -> dict[str, Any]:
    """Resumen de la traza: ¿cada reforma acaba en una tarea que está en la cola?"""

    return {
        "reformas": len(rows),
        "trazadas": sum(1 for row in rows if row["ok"]),
        "ok": bool(rows) and all(row["ok"] for row in rows),
        "filas": list(rows),
    }


def impact_rows(events: Sequence[dict[str, Any]], validation: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    """Impacto agregado por (norma, precepto, ejercicio), con sus evidencias."""

    grouped: dict[tuple[Any, Any, Any], dict[str, Any]] = {}
    pending = pending_events(validation) if validation is not None else set()
    for index, event in enumerate(events):
        key = (event.get("boe_id"), event.get("article"), event.get("tax_year"))
        row = grouped.setdefault(
            key,
            {
                "boe_id": key[0],
                "article": key[1],
                "tax_year": key[2],
                "kinds": set(),
                "eventos": 0,
                "review_required": False,
                "evidence": 0,
                "evidencia_ok": True,
            },
        )
        row["eventos"] += 1
        kind = event.get("kind")
        if isinstance(kind, str):
            row["kinds"].add(kind)
        row["review_required"] = row["review_required"] or event.get("review_required") is True
        evidence = event.get("evidence")
        if isinstance(evidence, list):
            row["evidence"] += len(evidence)
        if index in pending:
            row["evidencia_ok"] = False

    rows = []
    for row in grouped.values():
        row = dict(row)
        row["kinds"] = sorted(row["kinds"])
        rows.append(row)
    rows.sort(
        key=lambda row: (
            row["boe_id"] or "",
            row["article"] or "",
            row["tax_year"] if row["tax_year"] is not None else 0,
        )
    )
    return rows


def coverage_rows(
    events: Sequence[dict[str, Any]],
    kinds: Sequence[str],
    checks: Sequence[KindCheck] = (),
) -> list[dict[str, Any]]:
    """Cobertura por etapa: si el módulo está, si cumple y cuánto aporta al flujo."""

    by_kind = {check.kind: check for check in checks}
    rows = []
    for kind in kinds:
        mine = [event for event in events if event.get("kind") == kind]
        check = by_kind.get(kind)
        rows.append(
            {
                "kind": kind,
                "modulo": check.present if check else None,
                "contrato_ok": check.ok if check else None,
                "eventos": len(mine),
                "normas": len({event.get("boe_id") for event in mine if event.get("boe_id")}),
                "preceptos": len({event.get("article") for event in mine if event.get("article")}),
                "revision": sum(1 for event in mine if event.get("review_required") is True),
            }
        )
    return rows


def queue_files(queue_dir: Path) -> list[str]:
    """Ficheros realmente presentes en la cola temporal (la prueba de que algo se encoló)."""

    if not queue_dir.is_dir():
        return []
    return sorted(
        path.relative_to(queue_dir).as_posix() for path in queue_dir.rglob("*") if path.is_file()
    )


def build_report(
    root: Path,
    events: Sequence[dict[str, Any]],
    *,
    stages: Sequence[Stage],
    pendientes: Sequence[str],
    queue_dir: Path,
    synthetic: bool,
    evidence_validation: dict[str, Any],
    kinds: Sequence[str],
    failed: bool,
    semilla: int = 0,
    checks: Sequence[KindCheck] = (),
    alias_normalizados: int = 0,
    conflictos: Sequence[str] = (),
    origen_cambios: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Informe del flujo: estado, etapas, cifras, impacto, cobertura, traza, evidencia y pendientes.

    El estado no es un adorno: `sin_reforma` dice que no hay reforma que trazar (control negativo o
    repo sin instantáneas) y `sin_trazabilidad` que la hay pero no llega a una tarea en la cola. Los
    dos impiden llamar éxito al flujo, igual que `incompleto` y `fallido`.
    """

    broken = [stage for stage in stages if stage.status in ("fallo", "salida_invalida")]
    trace = trace_summary(trace_rows(events, root=root, queue_dir=queue_dir))
    if failed or broken:
        estado = "fallido"
    elif pendientes:
        estado = "incompleto"
    elif not trace["reformas"]:
        estado = "sin_reforma"
    elif not trace["ok"]:
        estado = "sin_trazabilidad"
    else:
        estado = "completo"

    return {
        "schema": SCHEMA,
        "root": str(root),
        "queue_dir": str(queue_dir),
        "cola_ficheros": queue_files(queue_dir),
        "cola_artefactos": collect_artifacts(root, kinds),
        "sintetico": synthetic,
        "estado": estado,
        "etapas": [stage.as_dict() for stage in stages],
        "resumen": summarize(events, semilla),
        "impacto": impact_rows(events, evidence_validation),
        "cobertura": coverage_rows(events, kinds, checks),
        "trazabilidad": trace,
        "contrato_cambio": {
            "clave": CHANGE_KEY,
            "alias_legado": CHANGE_ALIAS,
            "clases": list(CHANGE_KINDS),
            "alias_normalizados": alias_normalizados,
            "discrepancias": list(conflictos),
        },
        "origen_cambios": origen_cambios,
        "evidencia": evidence_validation,
        "pendientes": list(pendientes),
        "eventos": list(events),
        "eventos_incluidos": len(events),
        "eventos_totales": len(events),
        "eventos_truncados": False,
    }


# ---------------------------------------------------------------------------
# Simulación offline: el diff de dos instantáneas del mismo corpus
# ---------------------------------------------------------------------------


def manifest_entries(root: Path) -> list[dict[str, Any]]:
    """Las entradas del `MANIFEST` tal cual. Lista vacía si no hay, o si no se puede leer."""

    path = root / MANIFEST_REL
    if not path.is_file():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    norms = data.get("norms") if isinstance(data, dict) else None
    if not isinstance(norms, list):
        return []
    return [norm for norm in norms if isinstance(norm, dict) and isinstance(norm.get("id"), str)]


def snapshot_pairs(root: Path) -> list[tuple[dict[str, Any], dict[str, Any]]]:
    """Pares `(instantánea, versión fijada)` del mismo corpus, según el `MANIFEST`.

    Una instantánea se declara con `snapshot_of` (redacción anterior de un precepto reformado) o con
    `historical_of` (redacción histórica). Solo valen los pares cuyos dos ficheros están en disco:
    una instantánea que falta no se sustituye por otra cosa.
    """

    entries = manifest_entries(root)
    by_id = {entry["id"]: entry for entry in entries}
    pairs: list[tuple[dict[str, Any], dict[str, Any]]] = []
    for entry in entries:
        target = entry.get("snapshot_of") or entry.get("historical_of")
        head = by_id.get(target) if isinstance(target, str) else None
        if head is None or head is entry:
            continue
        paths = [root / str(item.get("local_path") or "") for item in (entry, head)]
        if not all(path.is_file() for path in paths):
            continue
        pairs.append((entry, head))
    pairs.sort(key=lambda pair: (str(pair[1]["id"]), str(pair[0]["id"])))
    return pairs


def _load_script(scripts_dir: Path, name: str) -> Any | None:
    """Importa `scripts/<name>.py` por ruta y lo cachea (el diff se comparte, no se copia)."""

    path = scripts_dir / f"{name}.py"
    if not path.is_file():
        return None
    module_name = f"_lg19_{name}"
    cached = sys.modules.get(module_name)
    if cached is not None:
        return cached
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:  # pragma: no cover - defensivo
        return None
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    try:
        spec.loader.exec_module(module)
    except Exception:  # noqa: BLE001 - sin el módulo no hay diff, y se dice
        sys.modules.pop(module_name, None)
        return None
    return module


def _snapshot_ficha(
    root: Path, normative_impact: Any, entry: dict[str, Any], source_id: str
) -> dict[str, Any]:
    """Ficha de una instantánea con el índice de preceptos de `normative_impact`."""

    path = root / str(entry.get("local_path") or "")
    extraction = normative_impact.extract_source(path)
    digest = normative_impact.sha256_bytes(path.read_bytes())
    return normative_impact.describe_source(
        {**entry, "id": source_id}, extraction, normative_impact.rel(path, root), digest
    )


def _normative_impact(root: Path, scripts_dir: Path | None) -> Any | None:
    """El módulo de impacto compartido: el del repo que se integra, o el de este script.

    El diff por precepto no se copia en cada repo de prueba: se usa el `normative_impact.py` que
    acompaña a este integrador cuando el repo integrado no trae el suyo.
    """

    candidates = [directory for directory in (scripts_dir,) if directory is not None]
    candidates.extend([Path(__file__).resolve().parent, root / SCRIPTS_REL])
    for directory in candidates:
        module = _load_script(directory, "normative_impact")
        if module is not None:
            return module
    return None


def snapshot_changes(
    root: Path,
    base_entry: dict[str, Any],
    head_entry: dict[str, Any],
    *,
    scripts_dir: Path | None = None,
) -> list[dict[str, Any]]:
    """Cambios por precepto entre dos instantáneas del mismo corpus.

    El diff es `normative_impact.diff_snapshots`, el mismo que usa `lg_monitor.py`: aquí no se
    reimplementa ni el índice de preceptos ni la comparación. Las dos fichas llevan el `id` de la
    versión fijada para que el diff compare precepto con precepto; con ids distintos saldría un alta
    y una baja de fichero entero, que no es lo que ha pasado.
    """

    normative_impact = _normative_impact(root, scripts_dir)
    if normative_impact is None:
        return []
    base = _snapshot_ficha(root, normative_impact, base_entry, str(head_entry["id"]))
    head = _snapshot_ficha(root, normative_impact, head_entry, str(head_entry["id"]))
    diff = normative_impact.diff_snapshots(
        {"sources": {head["id"]: base}, "graph": {}, "use_for": {}},
        {"sources": {head["id"]: head}, "graph": {}, "use_for": {}},
    )
    rows: list[dict[str, Any]] = []
    for row in diff.get("preceptos") or []:
        if not isinstance(row, dict) or row.get("cambio") not in CHANGE_KINDS:
            continue
        rows.append({key: row.get(key) for key in CHANGE_FIELDS if key in row})
    rows.sort(key=lambda row: (str(row.get("precepto") or ""), str(row.get("cambio") or "")))
    return rows


def snapshot_selection(
    root: Path,
    *,
    scripts_dir: Path | None = None,
    base_id: str | None = None,
    head_id: str | None = None,
) -> tuple[dict[str, Any], dict[str, Any], list[dict[str, Any]]] | None:
    """El par de instantáneas a comparar: el que se pide, o el que aísla una reforma.

    Por defecto se elige el par que **menos preceptos cambia**: un par histórico contra la versión
    fijada cambia cientos de preceptos y eso no es una reforma, es una década. El empate se rompe
    por el orden del `MANIFEST`, así que la elección es determinista. Con `base_id`/`head_id` se fija
    el par a mano (para trazar un precepto concreto); si no está en el `MANIFEST`, no se inventa.
    """

    pairs = snapshot_pairs(root)
    if base_id is not None or head_id is not None:
        pairs = [
            pair
            for pair in pairs
            if (base_id is None or pair[0]["id"] == base_id)
            and (head_id is None or pair[1]["id"] == head_id)
        ]
        if not pairs:
            return None
    best: tuple[dict[str, Any], dict[str, Any], list[dict[str, Any]]] | None = None
    for base_entry, head_entry in pairs:
        rows = snapshot_changes(root, base_entry, head_entry, scripts_dir=scripts_dir)
        if not rows:
            continue
        if best is None or len(rows) < len(best[2]):
            best = (base_entry, head_entry, rows)
    return best


def reform_seeds(
    root: Path,
    tax_year: int | None = None,
    *,
    scripts_dir: Path | None = None,
    base_id: str | None = None,
    head_id: str | None = None,
) -> tuple[list[dict[str, Any]], dict[str, Any] | None]:
    """Semillas de la simulación: un evento `monitor` por cada cambio que encuentra el diff.

    La clase de cambio, las líneas de antes y después y las fechas de efectos salen de comparar los
    dos textos; aquí no se escribe ninguna. La evidencia son las dos rutas fijadas (con su precepto),
    la huella y el commit de la versión fijada, que es lo que el `MANIFEST` sostiene. Devuelve
    `(eventos, origen)` con el par usado, y `([], None)` si el repo no tiene pares que comparar.
    """

    selection = snapshot_selection(
        root, scripts_dir=scripts_dir, base_id=base_id, head_id=head_id
    )
    if selection is None:
        return [], None
    base_entry, head_entry, rows = selection
    boe_id = head_entry.get("boe_id")
    year = head_entry.get("tax_year")
    if not isinstance(year, int) or isinstance(year, bool):
        year = tax_year
    commit = head_entry.get("commit")
    commit = commit if isinstance(commit, str) and COMMIT_RE.match(commit) else None
    base_path = str(base_entry.get("local_path") or "")
    head_path = str(head_entry.get("local_path") or "")
    origin = {
        "base": {
            "id": base_entry["id"],
            "path": base_path,
            "commit": base_entry.get("commit"),
            "sha256": base_entry.get("sha256"),
        },
        "head": {
            "id": head_entry["id"],
            "path": head_path,
            "commit": commit,
            "sha256": head_entry.get("sha256"),
        },
        "cambios": len(rows),
    }

    seeds: list[dict[str, Any]] = []
    for row in rows:
        article = str(row.get("precepto") or "")
        label = str(row.get("label") or article)
        # El `article` del evento va con la fuente delante (`LIRPF_35_2006#art-24`): es como
        # `lg_grafo` direcciona un precepto. Con la clave pelada impactaría todos los `art-24` de
        # todas las normas, que es justo la actividad ajena que este informe no cuenta.
        qualified = f"{head_entry['id']}#{article}"
        evidence = [f"{base_path}#{article}", f"{head_path}#{article}"]
        head_sha = head_entry.get("sha256")
        if isinstance(head_sha, str) and SHA256_RE.match(head_sha):
            evidence.append(f"sha256:{head_sha}")
        if commit is not None:
            evidence.append(f"commit:{commit}")
        efectos = [str(item) for item in row.get("efectos_con_fecha") or []]
        notas = [str(item) for item in row.get("notas_sin_fecha") or []]
        seeds.append(
            {
                "kind": "monitor",
                "boe_id": boe_id if isinstance(boe_id, str) else None,
                "article": qualified or None,
                "tax_year": year,
                "source_commit": commit,
                "evidence": evidence,
                "review_required": not efectos,
                "payload": {
                    "sintetico": True,
                    "tipo": "reforma_publicada",
                    "titulo": f"Diff de instantáneas {base_entry['id']} → {head_entry['id']}: {label}",
                    "cambio_origen": "diff_instantaneas",
                    CHANGE_KEY: row.get("cambio"),
                    "source_id": head_entry["id"],
                    "precepto": article,
                    "lineas_antes": row.get("lineas_antes"),
                    "lineas_despues": row.get("lineas_despues"),
                    "clasificaciones": list(row.get("clasificaciones") or []),
                    "efectos_con_fecha": efectos,
                    "notas_sin_fecha": notas,
                    "snapshots": dict(origin),
                },
            }
        )
    return seeds, origin


def synthetic_events(root: Path, tax_year: int = 2026) -> list[dict[str, Any]]:
    """Semillas de la simulación: los cambios reales de dos instantáneas del corpus fijado.

    Deterministas (las elige el `MANIFEST` y ordena el diff) y sin red. Van marcadas con
    `payload.sintetico = true` porque la ejecución es de prueba; la clase de cambio, no: esa la
    calcula el diff. Sin pares de instantáneas devuelve la lista vacía, que es un flujo
    `sin_reforma`, no una reforma inventada.
    """

    seeds, _origin = reform_seeds(root, tax_year=tax_year)
    return seeds



def load_events_file(path: Path | None) -> list[dict[str, Any]]:
    """Lee eventos de un fichero (lista o `{events: [...]}`) o de la entrada estándar con `-`."""

    if path is None or str(path) == "-":
        raw = sys.stdin.read()
        origin = "stdin"
    else:
        raw = path.read_text(encoding="utf-8")
        origin = path.as_posix()
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise UsageError(f"{origin}: JSON inválido ({exc})") from exc
    if isinstance(payload, dict):
        for key in ("events", "eventos"):
            if isinstance(payload.get(key), list):
                return payload[key]
    if isinstance(payload, list):
        return payload
    raise UsageError(f"{origin}: se esperaba una lista de eventos o `{{events: [...]}}`")


# ---------------------------------------------------------------------------
# Informe en Markdown
# ---------------------------------------------------------------------------


def _cell(value: Any) -> str:
    if value is None:
        return "`null`"
    if isinstance(value, bool):
        return "sí" if value else "no"
    if isinstance(value, (list, tuple)):
        return ", ".join(f"`{item}`" for item in value) if value else "—"
    return str(value)


def _table(headers: Sequence[str], rows: Sequence[Sequence[Any]]) -> list[str]:
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(":---" for _ in headers) + " |"]
    for row in rows:
        lines.append("| " + " | ".join(_cell(value) for value in row) + " |")
    return lines


def limit_events(report: dict[str, Any], limit: int | None) -> dict[str, Any]:
    """Recorta la lista de eventos del informe que se publica, sin tocar las cifras.

    Los agregados (`resumen`, `impacto`, `cobertura`) se calculan sobre la historia completa antes
    de este recorte, así que truncar `eventos` no cambia ningún número: solo evita publicar un JSON
    de cien megas. El recorte se declara en `eventos_truncados`.
    """

    events = report.get("eventos") or []
    if not limit or limit < 0 or len(events) <= limit:
        return report
    trimmed = dict(report)
    trimmed["eventos"] = events[:limit]
    trimmed["eventos_incluidos"] = limit
    trimmed["eventos_totales"] = len(events)
    trimmed["eventos_truncados"] = True
    return trimmed


def render_markdown(report: dict[str, Any]) -> str:
    """Informe legible del flujo. Sin secciones vacías inventadas: cada una dice lo que hay."""

    lines: list[str] = []
    sintetico = report.get("sintetico")
    lines.append("# Integración LG19: reforma → impacto → tickets")
    lines.append("")
    if sintetico:
        lines.append(
            "> **Ejecución sintética.** Las semillas son de prueba: el informe acredita que el flujo "
            "corre y que el contrato se cumple, no que una reforma real exista."
        )
        lines.append("")
    lines.append(f"- Estado: **{report['estado']}**")
    if report["estado"] == "sin_reforma":
        lines.append(
            "- **Sin reforma que trazar.** Ningún evento declara una clase de cambio: no hay "
            "impacto ni tickets que contar, y la actividad de las etapas (cobertura, inventario, "
            "revisión) no se cuenta como reforma."
        )
    elif report["estado"] == "sin_trazabilidad":
        lines.append(
            "- **Reforma sin tarea.** Hay reforma, pero no llega a una tarea del backlog en la cola: "
            "el flujo no está cerrado."
        )
    origen = report.get("origen_cambios")
    if origen:
        lines.append(
            f"- Cambios de dos instantáneas: `{origen['base']['id']}` → `{origen['head']['id']}` "
            f"({origen['cambios']} precepto(s); diff de `normative_impact`)"
        )
    lines.append(f"- Cola temporal: `{report['queue_dir']}` ({len(report['cola_ficheros'])} fichero(s))")
    resumen = report["resumen"]
    lines.append(
        f"- Reforma: {resumen['reforma']} · Impacto: {resumen['impacto']} · "
        f"Tickets: {resumen['tickets']} · Revisión: {resumen['revision']} · "
        f"Cambios: {resumen['cambios']} · Actividad ajena: {resumen['actividad_ajena']} · "
        f"Eventos: {resumen['eventos']} (semilla: {resumen['semilla']})"
    )
    contrato = report.get("contrato_cambio") or {}
    if contrato.get("alias_normalizados"):
        lines.append(
            f"- Contrato de cambio: {contrato['alias_normalizados']} evento(s) con el alias legado "
            f"`{contrato['alias_legado']}` normalizados a `{contrato['clave']}`"
        )
    for discrepancia in contrato.get("discrepancias") or []:
        lines.append(f"- Contrato de cambio (aviso): {discrepancia}")
    if report["pendientes"]:
        lines.append(f"- Pendientes: {', '.join(f'`{kind}`' for kind in report['pendientes'])}")
    lines.append("")

    lines.append("## 1. Etapas")
    lines.append("")
    if not report["etapas"]:
        lines.append("Sin etapas: el informe se ha construido sobre una lista de eventos suelta.")
        lines.append("")
    else:
        lines.extend(
        _table(
            ("Etapa", "Estado", "Entrada", "Salida", "s", "Errores", "Avisos"),
            [
                (
                    stage["kind"],
                    stage["status"],
                    stage["entrada"],
                    stage["salida"],
                    f"{stage['segundos']:.2f}",
                    len(stage["errors"]),
                    len(stage["warnings"]),
                )
                for stage in report["etapas"]
            ],
        )
    )
    lines.append("")
    for stage in report["etapas"]:
        if stage["motivo"]:
            lines.append(f"- `{stage['kind']}`: {stage['status']} ({stage['motivo']})")
        for error in stage["errors"]:
            lines.append(f"- `{stage['kind']}`: {error}")
        for warning in stage["warnings"]:
            lines.append(f"- `{stage['kind']}` (aviso): {warning}")
    lines.append("")

    lines.append("## 2. Impacto posible")
    lines.append("")
    if report["impacto"]:
        lines.extend(
            _table(
                ("Norma", "Precepto", "Ejercicio", "Etapas", "Eventos", "Revisión", "Evidencias", "Evidencia ok"),
                [
                    (
                        row["boe_id"],
                        row["article"],
                        row["tax_year"],
                        row["kinds"],
                        row["eventos"],
                        row["review_required"],
                        row["evidence"],
                        row["evidencia_ok"],
                    )
                    for row in report["impacto"]
                ],
            )
        )
    else:
        lines.append("Sin eventos de impacto: ninguna etapa ha atribuido un precepto.")
    lines.append("")

    lines.append("## 3. Cobertura por etapa")
    lines.append("")
    lines.extend(
        _table(
            ("Etapa", "Módulo", "Contrato", "Eventos", "Normas", "Preceptos", "Revisión"),
            [
                (
                    row["kind"],
                    row["modulo"],
                    row["contrato_ok"],
                    row["eventos"],
                    row["normas"],
                    row["preceptos"],
                    row["revision"],
                )
                for row in report["cobertura"]
            ],
        )
    )
    lines.append("")

    evidence = report["evidencia"]
    lines.append("## 4. Evidencias")
    lines.append("")
    if evidence["modo"] == "estructural":
        lines.append(
            "- Modo: `estructural` (solo la forma de la evidencia: **no** se ha comprobado contra "
            "`sources/MANIFEST.json`, así que ninguna se da por verificada)"
        )
    elif evidence["manifest"]:
        lines.append("- Modo: `fijada` (MANIFEST leído)")
    else:
        lines.append("- Modo: `fijada`, pero no hay `sources/MANIFEST.json`: nada se da por fijado")
    lines.append(
        "- Estados: "
        + (", ".join(f"`{status}` {count}" for status, count in evidence["totales"].items() if count) or "—")
    )
    if evidence["eventos_sin_evidencia"]:
        lines.append(
            f"- Eventos sin evidencia: {', '.join(str(index) for index in evidence['eventos_sin_evidencia'][:20])}"
        )
    if evidence["findings"]:
        lines.append("")
        lines.extend(
            _table(
                ("Evento", "Etapa", "Evidencia", "Estado", "Detalle"),
                [
                    (finding["evento"], finding["kind"], finding["evidence"], finding["estado"], finding["detalle"])
                    for finding in evidence["findings"]
                ],
            )
        )
    elif evidence["totales"].get("ok") or evidence["totales"].get("forma_ok"):
        lines.append("- Sin hallazgos: todas las evidencias encajan con su esquema.")
    lines.append("")

    tiene_cola = bool(report["cola_ficheros"] or report.get("cola_artefactos"))
    if tiene_cola:
        lines.append("## 5. Cola temporal")
        lines.append("")
        if report["cola_ficheros"]:
            lines.append(f"En el directorio del flujo (`{report['queue_dir']}`):")
            lines.extend(f"- `{name}`" for name in report["cola_ficheros"])
        else:
            lines.append(f"El directorio del flujo (`{report['queue_dir']}`) está vacío.")
        if report.get("cola_artefactos"):
            lines.append("")
            lines.extend(
                _table(
                    ("Etapa", "Fichero", "Existe", "Tareas"),
                    [
                        (row["kind"], row["ruta"], row["existe"], row["tareas"])
                        for row in report["cola_artefactos"]
                    ],
                )
            )
        lines.append("")

    trace = report.get("trazabilidad") or {}
    lines.append("## 6. Trazabilidad reforma → impacto → ticket → tarea")
    lines.append("")
    if not trace.get("filas"):
        lines.append(
            "Sin reformas que trazar: ningún evento declara una clase de cambio. Es el resultado "
            "esperado de un control negativo sin reforma, no un éxito del flujo."
        )
        lines.append("")
    else:
        lines.append(
            f"- Reformas: {trace['reformas']} · Trazadas hasta una tarea en cola: "
            f"{trace['trazadas']} · Completa: {'sí' if trace['ok'] else 'no'}"
        )
        lines.append("")
        lines.extend(
            _table(
                (
                    "Norma",
                    "Precepto",
                    "Cambio",
                    "Impacto",
                    "Nodos",
                    "Tickets",
                    "Tareas",
                    "En cola",
                    "ok",
                ),
                [
                    (
                        row["boe_id"],
                        row["article"],
                        row["cambio"],
                        row["impacto"],
                        row["nodos"],
                        row["tickets"],
                        row["tareas"],
                        row["en_cola"],
                        row["ok"],
                    )
                    for row in trace["filas"]
                ],
            )
        )
        lines.append("")
        for row in trace["filas"]:
            if row["tareas_sin_fichero"]:
                lines.append(
                    f"- `{row['article']}`: tarea(s) declaradas y sin fichero en la cola: "
                    + ", ".join(f"`{task}`" for task in row["tareas_sin_fichero"])
                )
        lines.append("")

    if report["pendientes"]:
        number = 7 if tiene_cola else 6
        lines.append(f"## {number}. Pendientes")
        lines.append("")
        for kind in report["pendientes"]:
            lines.append(f"- `{kind}`: etapa no ejecutada (módulo ausente, fallo o salida inválida)")
        lines.append("")
    return "\n".join(lines) + "\n"


def render_contract_markdown(report: dict[str, Any]) -> str:
    lines = ["# Contrato de los módulos LG19", ""]
    lines.append(f"- Directorio: `{report['scripts']}`")
    lines.append(f"- Resultado: {'correcto' if report['ok'] else 'INCOMPLETO'}")
    if report["pendientes"]:
        lines.append(f"- Ausentes: {', '.join(f'`{kind}`' for kind in report['pendientes'])}")
    if report["incumplen"]:
        lines.append(f"- Incumplen: {', '.join(f'`{kind}`' for kind in report['incumplen'])}")
    lines.append("")
    lines.extend(
        _table(
            ("Etapa", "Módulo", "Presente", "Contrato", "Errores", "Avisos"),
            [
                (entry["kind"], entry["module"], entry["present"], entry["ok"], len(entry["errors"]), len(entry["warnings"]))
                for entry in report["kinds"]
            ],
        )
    )
    lines.append("")
    for entry in report["kinds"]:
        for error in entry["errors"]:
            lines.append(f"- `{entry['kind']}`: {error}")
        for warning in entry["warnings"]:
            lines.append(f"- `{entry['kind']}` (aviso): {warning}")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# `run()` del propio módulo y CLI
# ---------------------------------------------------------------------------


def run(root: Path, events: list[dict]) -> list[dict]:
    """Contrato común: ejecuta el flujo completo y devuelve los eventos más el cierre.

    La cola es un `mkdtemp` salvo que `QUOD_LG19_QUEUE_DIR` diga otra cosa; el evento de cierre
    (`kind: integracion`) lleva el informe en `payload`, con `review_required` a `true` si queda
    algo pendiente. Nunca lanza por una etapa ausente: lo deja escrito y lo marca.
    """

    started = time.perf_counter()
    report = run_pipeline(root, list(events))
    report["segundos_totales"] = round(time.perf_counter() - started, 3)
    closure = {
        "kind": INTEGRATION_KIND,
        "boe_id": None,
        "article": None,
        "tax_year": None,
        "source_commit": None,
        "evidence": [],
        "review_required": bool(report["pendientes"]) or report["estado"] != "completo",
        "payload": {
            "schema": SCHEMA,
            "estado": report["estado"],
            "resumen": report["resumen"],
            "etapas": [
                {"kind": stage["kind"], "status": stage["status"], "salida": stage["salida"]}
                for stage in report["etapas"]
            ],
            "trazabilidad": {
                "reformas": report["trazabilidad"]["reformas"],
                "trazadas": report["trazabilidad"]["trazadas"],
                "ok": report["trazabilidad"]["ok"],
            },
            "cambios": report["resumen"]["cambios"],
            "pendientes": report["pendientes"],
            "queue_dir": report["queue_dir"],
            "tickets_en_cola": sum(
                row["tareas"] or 0 for row in report.get("cola_artefactos", [])
            ),
        },
    }
    return list(report["eventos"]) + [closure]


class UsageError(Exception):
    """Error de uso de la CLI: se informa por stderr y sale con 2, no con 1."""


def _emit(payload: Any, *, out: Path | None, json_format: bool) -> None:
    text = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=False) if json_format else str(payload)
    if not text.endswith("\n"):
        text += "\n"
    if out is None:
        try:
            sys.stdout.write(text)
            sys.stdout.flush()
        except BrokenPipeError:
            # `| head`: el consumidor cerró la tubería. No es un fallo del informe, así que no se
            # devuelve un traceback por algo que el usuario ha pedido.
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")


def cmd_contract(args: argparse.Namespace) -> int:
    report = check_contract(
        args.root,
        scripts_dir=args.scripts_dir,
        kinds=KINDS,
        probe=not args.no_cli,
        timeout=args.timeout,
    )
    body = report if args.json else render_contract_markdown(report)
    _emit(body, out=args.out, json_format=args.json)
    if report["incumplen"]:
        return EXIT_FALLO
    if report["pendientes"]:
        return EXIT_PENDIENTE
    return EXIT_OK


def _flow_report(args: argparse.Namespace, events: list[dict], synthetic: bool) -> dict[str, Any]:
    queue_dir = Path(args.queue_dir) if args.queue_dir else None
    try:
        return run_pipeline(
            args.root,
            events,
            scripts_dir=args.scripts_dir,
            queue_dir=queue_dir,
            synthetic=synthetic,
        )
    except ValueError as exc:
        raise UsageError(str(exc)) from exc


def _flow_exit(report: dict[str, Any], strict: bool) -> int:
    estado = report["estado"]
    if estado == "fallido":
        return EXIT_FALLO
    if strict and report["evidencia"]["findings"]:
        return EXIT_FALLO
    if report["pendientes"] or estado in ("sin_trazabilidad", "sin_reforma"):
        return EXIT_PENDIENTE
    return EXIT_OK


def cmd_simulate(args: argparse.Namespace) -> int:
    seeds, origin = reform_seeds(
        args.root,
        tax_year=args.tax_year,
        scripts_dir=args.scripts_dir,
        base_id=args.snapshot_base,
        head_id=args.snapshot_head,
    )
    if origin is None and (args.snapshot_base or args.snapshot_head):
        raise UsageError(
            "el par de instantáneas pedido no existe en `sources/MANIFEST.json` o no cambia nada"
        )
    report = _flow_report(args, seeds, synthetic=True)
    report["origen_cambios"] = origin
    body = limit_events(report, args.max_events) if args.json else render_markdown(report)
    _emit(body, out=args.out, json_format=args.json)
    return _flow_exit(report, args.strict)


def cmd_pipeline(args: argparse.Namespace) -> int:
    if args.events is None:
        raise UsageError("`pipeline` necesita `--events <fichero>`")
    events = load_events_file(args.events)
    issues = validate_events(events, allowed=ALL_EVENT_KINDS)
    errors, warnings = split_issues(issues)
    if errors:
        for issue in errors:
            print(f"ERROR: semilla: {issue.render()}", file=sys.stderr)
        return EXIT_FALLO
    for issue in warnings:
        print(f"AVISO: semilla: {issue.render()}", file=sys.stderr)
    report = _flow_report(args, events, synthetic=False)
    body = limit_events(report, args.max_events) if args.json else render_markdown(report)
    _emit(body, out=args.out, json_format=args.json)
    return _flow_exit(report, args.strict)


def cmd_evidence(args: argparse.Namespace) -> int:
    events = load_events_file(args.events)
    validation = validate_evidence(args.root, events, mode=args.mode, max_findings=args.max_findings)
    if args.json:
        _emit(validation, out=args.out, json_format=True)
    else:
        lines = [
            "# Evidencias LG19",
            "",
            f"- Modo: `{validation['modo']}`"
            + (
                " (no se comprueba contra el MANIFEST)"
                if validation["modo"] == "estructural"
                else (" (MANIFEST leído)" if validation["manifest"] else " (sin `sources/MANIFEST.json`)")
            ),
            "- Estados: "
            + (", ".join(f"`{s}` {n}" for s, n in validation["totales"].items() if n) or "—"),
        ]
        if validation["findings"]:
            lines.append("")
            lines.extend(
                _table(
                    ("Evento", "Etapa", "Evidencia", "Estado", "Detalle"),
                    [
                        (f["evento"], f["kind"], f["evidence"], f["estado"], f["detalle"])
                        for f in validation["findings"]
                    ],
                )
            )
        _emit("\n".join(lines) + "\n", out=args.out, json_format=False)
    return EXIT_OK if validation["ok"] else EXIT_FALLO


def cmd_report(args: argparse.Namespace) -> int:
    if args.report is not None:
        try:
            payload = json.loads(args.report.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise UsageError(f"{args.report}: {exc}") from exc
        if not isinstance(payload, dict) or "etapas" not in payload:
            raise UsageError(f"{args.report}: no parece un informe de `lg_integracion.py`")
        report = payload
        report.setdefault("evidencia", validate_evidence(args.root, report.get("eventos", [])))
        report.setdefault("pendientes", [])
        report.setdefault("cola_ficheros", [])
        report.setdefault("sintetico", False)
        report.setdefault("impacto", impact_rows(report.get("eventos", [])))
        report.setdefault("cobertura", coverage_rows(report.get("eventos", []), KINDS))
        report.setdefault("resumen", summarize(report.get("eventos", [])))
    else:
        events = load_events_file(args.events)
        errors, warnings = split_issues(validate_events(events, allowed=ALL_EVENT_KINDS))
        for issue in warnings:
            print(f"AVISO: {issue.render()}", file=sys.stderr)
        if errors:
            for issue in errors:
                print(f"ERROR: {issue.render()}", file=sys.stderr)
            return EXIT_FALLO
        validation = validate_evidence(
            args.root, events, mode="estructural" if args.synthetic else "fijada"
        )
        report = build_report(
            args.root,
            events,
            stages=[],
            pendientes=args.pending,
            queue_dir=Path(args.queue_dir) if args.queue_dir else args.root / DEFAULT_QUEUE_DIRNAME,
            synthetic=args.synthetic,
            evidence_validation=validation,
            kinds=KINDS,
            failed=False,
        )
    if args.json:
        _emit(report, out=args.out, json_format=True)
    else:
        _emit(render_markdown(report), out=args.out, json_format=False)
    return EXIT_OK


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lg_integracion.py",
        description="Integración de la línea Legalize LG19: contrato, flujo, evidencia y cola.",
    )
    parser.add_argument("--root", type=Path, default=ROOT, help="raíz del repo (por defecto, la del script)")
    subparsers = parser.add_subparsers(dest="command", required=True)

    contract = subparsers.add_parser("contract", help="contrato de los seis módulos `scripts/lg_*.py`")
    contract.add_argument("--scripts-dir", type=Path, default=None, help="directorio de módulos (por defecto `scripts/`)")
    contract.add_argument("--no-cli", action="store_true", help="no ejecuta la CLI de cada módulo")
    contract.add_argument("--timeout", type=float, default=60.0, help="segundos por sonda de CLI")
    contract.add_argument("--json", action="store_true", help="salida JSON")
    contract.add_argument("--out", type=Path, default=None, help="escribe el informe en esta ruta")
    contract.set_defaults(func=cmd_contract)

    for name, func, help_text in (
        ("simulate", cmd_simulate, "simulación offline con semillas sintéticas"),
        ("pipeline", cmd_pipeline, "flujo de extremo a extremo con eventos reales"),
    ):
        flow = subparsers.add_parser(name, help=help_text)
        flow.add_argument("--scripts-dir", type=Path, default=None, help="directorio de módulos (por defecto `scripts/`)")
        flow.add_argument("--queue-dir", type=Path, default=None, help="cola temporal (por defecto, un `mkdtemp`)")
        flow.add_argument("--strict", action="store_true", help="sale 1 si hay hallazgos de evidencia")
        flow.add_argument("--json", action="store_true", help="salida JSON")
        flow.add_argument(
            "--max-events",
            type=int,
            default=2000,
            help="tope de eventos en el informe JSON (0 = sin tope; las cifras no cambian)",
        )
        flow.add_argument("--out", type=Path, default=None, help="escribe el informe en esta ruta")
        if name == "simulate":
            flow.add_argument("--tax-year", type=int, default=2026, help="ejercicio de las semillas")
            flow.add_argument(
                "--snapshot-base",
                default=None,
                help="id de la instantánea base en el MANIFEST (por defecto, el par que menos cambia)",
            )
            flow.add_argument(
                "--snapshot-head",
                default=None,
                help="id de la versión fijada que hace de cabeza del diff",
            )
        else:
            flow.add_argument("--events", type=Path, default=None, help="lista JSON de eventos o `-` para stdin")
        flow.set_defaults(func=func)

    evidence = subparsers.add_parser("evidence", help="valida las evidencias de una lista de eventos")
    evidence.add_argument("--events", type=Path, default=None, help="lista JSON de eventos o `-` para stdin")
    evidence.add_argument("--mode", choices=("fijada", "estructural"), default="fijada")
    evidence.add_argument("--max-findings", type=int, default=200)
    evidence.add_argument("--json", action="store_true")
    evidence.add_argument("--out", type=Path, default=None)
    evidence.set_defaults(func=cmd_evidence)

    report = subparsers.add_parser("report", help="cobertura e impacto de eventos o de un informe")
    report.add_argument("--events", type=Path, default=None, help="lista JSON de eventos o `-` para stdin")
    report.add_argument("--report", type=Path, default=None, help="informe JSON ya generado por `pipeline`")
    report.add_argument("--pending", nargs="*", default=[], help="etapas que faltan, para el informe")
    report.add_argument("--queue-dir", type=Path, default=None)
    report.add_argument("--synthetic", action="store_true", help="evidencias en modo estructural")
    report.add_argument("--json", action="store_true")
    report.add_argument("--out", type=Path, default=None)
    report.set_defaults(func=cmd_report)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    # `evidence` y `report` pueden leer de la entrada estándar; `pipeline` exige `--events`.
    if args.command in ("evidence", "report"):
        if getattr(args, "events", None) is None and getattr(args, "report", None) is None:
            args.events = Path("-")
    try:
        return args.func(args)
    except UsageError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return EXIT_USO


if __name__ == "__main__":
    raise SystemExit(main())
