# LG19 ronda 2 — bitácora de la simplificación (`scripts/lg_temporal.py`)

Documento de alcance, decisiones y evidencia de la ronda 2. El **análisis** (medición, solapamientos
entre módulos y recomendaciones priorizadas para el Integrador) está en
[`lg_simplifica.md`](lg_simplifica.md); aquí va lo que hace falta para revisar el cambio y para
repetir la verificación.

- **Base**: `ef1140a1` = `origin/feat/lg19-integracion` (verificado con
  `git merge-base HEAD origin/feat/lg19-integracion` antes de tocar nada).
- **Rama**: `feat/lg19-r2-simplifica`, un worktree propio. Sin force push, sin PR, sin merge.
- **Módulo tocado**: `scripts/lg_temporal.py` y nada más de producción. Los otros seis `lg_*.py`, el
  registro `normative_impact.py`, `sources/` y `src/` quedan intactos.
- **Ficheros de la ronda**:

| Ruta | Papel |
| :--- | :--- |
| `scripts/lg_temporal.py` | Las seis simplificaciones de §6 de `lg_simplifica.md` |
| `tests/normative/test_lg_simplifica_r2.py` | El medidor, sus autopruebas, el presupuesto del módulo, la equivalencia de cada ayudante y el alcance de la CI |
| `docs/lg_simplifica.md` | Auditoría y recomendaciones por riesgo |
| `docs/lg_simplifica_r2.md` | Este documento |
| `.github/workflows/legalize.yml` | Un cambio de una línea: el patrón de nombres permitidos (§2) |

## 1. Qué se ha simplificado y por qué es seguro

Las seis acciones están detalladas en §6 de `lg_simplifica.md`. La regla que se ha seguido, en línea
con `AGENTS.md` §14 (*reparar sin debilitar*), es: **solo se junta lo que ya era idéntico**. No hay
ningún cambio de comportamiento, ningún caso relajado y ninguna aserción ajustada.

- Lo que se ha juntado son **registros escritos N veces**: la laguna (`desde/hasta/motivo/detalle/
  afecta_al_devengo/review_required`) pasa de 8 copias a 2, y la fase, de 7 a 4.
- No se ha tocado el **contrato de eventos**, ni el vocabulario del `payload`, ni la selección de
  redacción, ni la deducción de fases, ni la retroactividad, ni la simulación.
- No se ha partido `resolve` en diez funciones: sigue siendo la misma secuencia de decisión, con 77
  líneas menos porque cuatro de sus tramos eran el mismo registro y un quinto era la construcción de
  la evidencia, que ahora es `_evidencia_de_la_redaccion`. Reordenarla sería otra ronda y otro
  riesgo; ver `lg_simplifica.md` §6 y las recomendaciones R6 (pendientes, riesgo alto).

### 1.1 El detalle que casi se rompe

La CLI imprime el JSON **sin ordenar claves**, así que el orden de inserción de un diccionario es
parte del fichero que lee el Integrador. Al extraer el registro de la laguna a un ayudante, el orden
de las claves tenía que ser exactamente el de los siete bloques originales. Está fijado por dos
tests (`test_anotar_laguna_escribe_el_mismo_registro_y_en_el_mismo_orden` y
`test_las_fases_sin_redaccion_llevan_su_laguna_y_piden_revision`) y comprobado además byte a byte
(§3.1). Es el sitio donde una simplificación «inocente» habría cambiado la salida sin romper ningún
test existente: los 369 tests de la línea comparan valores, no el orden de las claves.

## 2. El patrón de la CI (`.github/workflows/legalize.yml`)

El paso *Alcance del cambio* solo admite ficheros de la línea, con este patrón:

```
^(scripts/lg_[a-z]+\.py|tests/normative/test_lg_[a-z]+\.py|docs/lg_[a-z]+\.md|...)$
```

`[a-z]+` **no admite dígitos**, así que los dos ficheros que pide esta ronda —
`tests/normative/test_lg_simplifica_r2.py` y `docs/lg_simplifica_r2.md`— se habrían leído como
«código inesperado» y el job habría hecho `exit 1` en cualquier contexto, también en rama de módulo:

```bash
$ printf '%s\n' tests/normative/test_lg_simplifica_r2.py docs/lg_simplifica_r2.md \
  | grep -vE '^(scripts/lg_[a-z]+\.py|tests/normative/test_lg_[a-z]+\.py|docs/lg_[a-z]+\.md)$'
tests/normative/test_lg_simplifica_r2.py
docs/lg_simplifica_r2.md
```

El cambio es de una línea del propio workflow (que ya está en la lista de ficheros permitidos): el
sufijo pasa a `[a-z0-9_]+` en los tres patrones `lg_`. **No debilita la puerta**: sigue aceptando solo
`scripts/lg_*`, `tests/normative/test_lg_*` y `docs/lg_*`, y sigue rechazando `sources/` y `src/`.
`AlcanceCiTests` en el test de la ronda lo comprueba en los dos sentidos (acepta los cuatro ficheros
de la ronda, rechaza `sources/MANIFEST.json` y `src/core/fiscal_types.catala_en.md`).

## 3. Evidencia de verificación

Toda la verificación es offline y stdlib pura. Nada de red, Catala, ni escritura fuera de `/tmp`.

### 3.1 Igualdad de bytes con la base (la prueba fuerte)

```bash
R=$(git rev-parse --show-toplevel)
mkdir -p /tmp/base/scripts
git show HEAD:scripts/lg_temporal.py       > /tmp/base/scripts/lg_temporal.py
git show HEAD:scripts/normative_impact.py  > /tmp/base/scripts/normative_impact.py

(cd /tmp/base && python3 scripts/lg_temporal.py --root "$R" --cases --pretty > /tmp/base.json)
python3 scripts/lg_temporal.py --root . --cases --pretty > /tmp/nuevo.json
cmp /tmp/base.json /tmp/nuevo.json && echo IDENTICO
# IDENTICO    (106 929 bytes, incluidos el orden de claves y los acentos)
```

### 3.2 Casos de frontera que los seis casos de referencia no tocan

Los casos de `casos()` son seis y todos «razonables». La simplificación toca los caminos de error
(`tax_year` no entero, precepto ilegible, norma no fijada, reforma ilegible, reformas que no son
lista, `as_enacted`, `DA 61.ª`), así que se ejecutaron contra las dos implementaciones con este
runner desechable (en `/tmp`, no se versiona):

```python
# /tmp/extra_cases.py  <dir-de-scripts> <raiz-del-repo>
import json, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import lg_temporal
root = Path(sys.argv[2])
extra = [
  {"kind":"temporal","boe_id":"BOE-A-2006-20764","article":"art. 24","tax_year":None,"payload":{}},
  {"kind":"temporal","boe_id":"BOE-A-2006-20764","article":"art. 24","tax_year":"2026","payload":{"as_of":"2026-06-30"}},
  {"kind":"temporal","boe_id":"BOE-A-2006-20764","article":"art. 68.1","tax_year":2012,"payload":{"knowledge_date":"2011-01-01","reformas":[{"norma":"Ley 16/2012","publicacion":"2012-12-28","efectos_desde":"2013-01-01","preceptos":["art. 68.1"]}]}},
  {"kind":"temporal","boe_id":"BOE-A-2024-6951","article":"art. 684-2","tax_year":2026,"payload":{"requiere_as_enacted":True,"etiqueta":"x"}},
  {"kind":"temporal","boe_id":"BOE-A-2024-6951","article":"art. 684-2","tax_year":2027,"payload":{"as_of":"2027-12-31"}},
  {"kind":"temporal","boe_id":"NO-EXISTE","article":"art. 1","tax_year":2026,"payload":{}},
  {"kind":"temporal","boe_id":"BOE-A-2006-20764","article":"basura","tax_year":"no","payload":{"reformas":"no-lista"}},
  {"kind":"temporal","boe_id":"BOE-A-2006-20764","article":"art. 24","tax_year":2026,"payload":{"reformas":[{"publicacion":None,"efectos_desde":None},"no-dict"]}},
  {"kind":"temporal","boe_id":"BOE-A-2006-20764","article":"DA 61.ª","tax_year":2026,"payload":{}},
]
print(json.dumps(lg_temporal.run(root, extra), ensure_ascii=False))
```

```bash
python3 /tmp/extra_cases.py /tmp/base/scripts "$R" > /tmp/extra_base.json
python3 /tmp/extra_cases.py scripts           "$R" > /tmp/extra_nuevo.json
cmp /tmp/extra_base.json /tmp/extra_nuevo.json && echo IDENTICO
# IDENTICO    (82 545 bytes)
```

### 3.3 Las suites, ejecutadas

| Orden | Resultado |
| :--- | :--- |
| `python3 -m unittest discover -s tests/normative -p "test_lg_*.py"` | **369 tests, OK** |
| `python3 -m unittest tests.normative.test_lg_simplifica_r2 -v` | **22 tests, OK** |
| `python3 tests/normative/test_lg_simplifica_r2.py` | Informe de los siete módulos (§2 de `lg_simplifica.md`) |
| `python3 scripts/lg_temporal.py --cases --pretty` vs base | **idéntico byte a byte** |

Los 369 son los de la línea tal como estaban: **no se ha borrado, comentado ni relajado ningún caso**
(`AGENTS.md` §14). Los 22 nuevos cubren el medidor y la equivalencia de lo simplificado.

### 3.4 Lo que no se ha podido ejecutar

Las puertas que necesitan el `devShell` de Nix (`clerk typecheck`/`clerk test`) y el fuzzing **no
aplican** a esta ronda: no se ha tocado ni un `.catala_en.md` ni `src/`, y la línea LG19 es stdlib
pura por contrato. El paso de alcance de la CI se ha reproducido a mano contra `origin/main` (§2) en
lugar de esperar a Actions, que está bloqueado por facturación (política de verificación vigente,
`AGENTS.md`).

## 4. Pendientes

1. **R1.1–R3.1 de `lg_simplifica.md` §5** — los cuatro tests de bajo riesgo (paridad de los tres
   `validate_event`, contrato de ausencia del `MANIFEST`, comparación de las tres `strip_accents`).
   Son los que el Integrador puede aplicar sin decisión previa, y son los que convierten la
   divergencia de §4 en un fallo visible en vez de un accidente latente.
2. **R1.2 / R3.2** — unificar los tres validadores del sobre y las tres normalizaciones de acentos.
   Necesita un ADR que decida tres cosas que hoy son accidentes: si el rango de `tax_year`
   (`1900..2100`, solo en Integración) es del contrato; si `evidence` vacía bloquea (cola) o avisa
   (Integración); y si `review_required` admite `null` (cola lo lee como `False`).
3. **R6.1 / R6.2** — `lg_auditoria.py:1305 auditar_articulo` (CC 128, 573 líneas) y
   `lg_backlog.py:1601 build_inventory` (CC 98, 432 líneas) con el método de esta ronda: golden byte
   a byte primero, ayudantes de registro después. Ronda 3, con ticket propio.
4. **`resolve` sigue en CC 79 / 381 líneas** (era 96/458). Bajarla más exige partirlo por fases
   (selección / fases / retroactividad / evidencia / payload) y esa decisión cambia la forma del
   módulo, no solo su longitud: no cabe en una ronda de «simplificación segura» sin un golden del
   corpus entero y una revisión del rol 3.

## 5. Cómo se extiende el medidor

El medidor es `tests/normative/test_lg_simplifica_r2.py` y no depende de nada del repo:

- `code_lines(path)` — líneas significativas con huella exacta y normalizada (tipo 1 / tipo 2).
- `duplicated_windows(paths)` — ventanas de `WINDOW` líneas repetidas y líneas cubiertas por fichero.
- `cyclomatic(node)` / `max_nesting(node)` / `function_metrics(path)` — complejidad por función.
- `repeated_schemas(path)` — esquemas de diccionario (mismo juego de claves) repetidos.
- `measure(paths)` — el informe completo; `python3 tests/normative/test_lg_simplifica_r2.py` lo imprime.

Para medir un módulo nuevo o un fichero que aún no está, basta añadirlo a `SCRIPTS` en `measure(...)`.
Si se cambia `WINDOW` o `MIN_WINDOW_TOKENS`, hay que volver a medir y actualizar §2 de
`lg_simplifica.md`: el test fija la composición de la ventana, no las cifras, así que no avisará de
la desincronización — es responsabilidad de quien cambia el parámetro.
