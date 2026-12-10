# Informes de cierre de ticket

Cada rol del flujo de cuatro fases (`AGENTS.md` §2) deposita aquí **un** JSON de cierre por
ticket antes de devolver la rama al Integrador. Los valida y agrega
`scripts/collect_reports.py`; el esquema obligatorio es [`schema.json`](schema.json) (JSON
Schema 2020-12).

El objetivo es que la duda de un agente no se pierda en el hilo de un agente efímero: al
cerrar la tanda, `python3 scripts/collect_reports.py --strict` enumera de una vez todas las
dudas abiertas, las que exigen ADR y las decisiones de modelado de todos los módulos.

## 1. Convención de nombres

```
docs/ticket_reports/<ticket_id>__<role>.json
```

- `<ticket_id>`: el identificador del backlog (`W1-04`, `B0-02`, `F3-02`, …).
- `<role>`: `planner`, `coder`, `oracle` o `auditor`.

Ejemplo: `docs/ticket_reports/W1-04__coder.json`. El nombre es parte del contrato: evita que
dos agentes del mismo rol escriban el mismo fichero y que un merge silencie un informe. El
colector rechaza un nombre distinto y más de un informe del mismo rol para el mismo ticket.
`schema.json` no es un informe y queda excluido del barrido.

## 2. Campos obligatorios

| Campo | Tipo | Obligatorio | Contenido |
| :--- | :--- | :---: | :--- |
| `ticket_id` | string (`^[A-Za-z][A-Za-z0-9]*(-[A-Za-z0-9]{1,3}){1,3}$`) | sí | Ticket del backlog (`W1-04`, `B0-02`, `F3-02`, `W2-GA-01`). |
| `role` | `planner` \| `coder` \| `oracle` \| `auditor` | sí | Rol que firma el cierre. |
| `module` | string | sí | Módulo Catala cerrado, tal como figura en `> Module`. |
| `thresholds_verified` | array de string único | sí | Umbrales del texto legal probados, con su literal (`"$17,673.52"`, `"65 años"`, `"50%"`). |
| `edge_classes_verified` | array de string único | sí | Clases de entrada cubiertas. La lista es **cerrada** y es la misma de `scripts/check_boundaries.py` (`EDGE_CLASSES`): `negative_money`, `zero_divisor`, `empty_and_singleton_list` y `boundary_dates`. Un valor fuera de esa lista invalida el informe. |
| `decisions` | array de objeto | sí | `{article, summary, adr}`: qué se decidió y con qué respaldo. |
| `open_doubts` | array de objeto | sí | `{article, summary, severity, needs_adr}`: la duda y si bloquea el cierre. |
| `checks_run` | array de objeto | sí | `{command, status, duration_seconds}` con `status` en `ok` \| `fail` \| `skipped`. |

Detalles que fija el esquema:

- `edge_classes_verified` solo admite las cuatro clases de `EDGE_CLASSES`
  (`scripts/check_boundaries.py`); si el backlog estrena una clase, se añade primero al
  comprobador y al esquema en el mismo ticket.
- `decisions[].summary` es obligatorio; `article` y `adr` admiten `null` (una decisión de
  texto legal directo no necesita ADR).
- `open_doubts[].severity` admite `alta` (puede cambiar un resultado), `media` (caso límite)
  o `baja` (duda documental). `needs_adr` es obligatorio y booleano.
- `checks_run[].duration_seconds` es opcional (`null` si no se midió).
- No se admiten campos adicionales en ningún nivel: un campo nuevo se añade primero al
  esquema, para que el contrato no se bifurque entre agentes.

## 3. Ejemplo

```json
{
  "ticket_id": "W1-04",
  "role": "coder",
  "module": "Real_estate_income",
  "thresholds_verified": ["$0", "3%", "$1,800"],
  "edge_classes_verified": ["negative_money", "zero_divisor", "boundary_dates"],
  "decisions": [
    {
      "article": "24",
      "summary": "La reducción del art. 23.2 se aplica antes que la del art. 24; la cadena se reescribió en decimal (ADR 003 §3.c).",
      "adr": "003"
    }
  ],
  "open_doubts": [
    {
      "article": "23.2.a)",
      "summary": "El reparto del exceso del art. 46.a) es un prorrateo por capital según el Manual, pero la ley no lo dice.",
      "severity": "media",
      "needs_adr": false
    }
  ],
  "checks_run": [
    { "command": "clerk typecheck", "status": "ok", "duration_seconds": 12.4 },
    { "command": "clerk test --backend all", "status": "ok", "duration_seconds": 31.0 },
    { "command": "python3 scripts/check_repo.py", "status": "ok", "duration_seconds": 1.2 }
  ]
}
```

## 4. Validación y agregación

```bash
# Valida y agrega; las dudas bloqueantes solo se avisan
python3 scripts/collect_reports.py

# Modo de puerta de tanda: falla si algo impide el cierre
python3 scripts/collect_reports.py --strict
```

`--strict` devuelve código 1 cuando ocurre cualquiera de estas cuatro cosas:

1. Un informe incumple el esquema o el protocolo de nombres.
2. Hay dos informes del mismo rol para el mismo ticket.
3. Una duda abierta declara `needs_adr: true` o `severity: "alta"`.
4. Un `checks_run` declara `status: "fail"`.

Sin `--strict`, los puntos 3 y 4 se imprimen como `WARNING` y el código de salida sigue
siendo 1 solo por los puntos 1 y 2. Las dudas y decisiones se listan siempre, ordenadas por
severidad y ticket, para que el Integrador de la tanda las lea de una pasada.

No hay dependencias externas: `scripts/collect_reports.py` implementa el subconjunto de JSON
Schema que usa `schema.json` (`type`, `required`, `properties`, `additionalProperties`,
`items`, `minItems`, `maxItems`, `uniqueItems`, `enum`, `const`, `pattern`, `minLength`,
`anyOf`). Si el esquema empieza a usar otra palabra clave, hay que ampliar el validador en el
mismo ticket y añadir su test en `scripts/tests/test_collect_reports.py`.
