# Contrato de cambio de la línea LG19 — segunda ronda (`LG19-R2`)

Esta ronda corrige el contrato entre el monitor y el grafo: la clase de cambio
(`payload.cambio`), su lectura anterior (`payload.change`) y la identificación real del precepto,
el ejercicio y el BOE. No toca `sources/`, `src/`, colas vivas ni procesos: se trabaja en un
`git worktree` propio sobre la base `ef1140a1` de `origin/feat/lg19-integracion` y el estado sigue
viviendo en `_target/`.

| Qué | Dónde |
| :--- | :--- |
| Corrección del contrato | [`scripts/lg_monitor.py`](../scripts/lg_monitor.py), [`scripts/lg_grafo.py`](../scripts/lg_grafo.py) |
| Tests de la ronda (24, offline) | [`tests/normative/test_lg_contrato_r2.py`](../tests/normative/test_lg_contrato_r2.py) |
| Contrato del monitor | [`docs/lg_monitor.md`](lg_monitor.md) |
| Contrato del grafo | [`docs/lg_grafo.md`](lg_grafo.md) |

## 1. Lo que estaba roto

La primera ronda documentó el contrato con dos nombres distintos y la cadena no funcionaba:

1. **La clase de cambio se emitía con el nombre anterior.** `lg_monitor.py` escribía
   `payload.change` y `lg_grafo.py` exigía `payload.cambio` (`_es_cambio`). Un evento del monitor
   nunca disparaba impacto: se descartaba en silencio.
2. **El precepto viajaba sin su norma.** El monitor emite la clave del precepto (`art-24`), que es
   lo que documenta `docs/lg_monitor.md`, pero los nodos del grafo son `NORMA#art-24`. Aun
   declarando `payload.cambio`, el impacto se calculaba sobre `art-24`, un nodo que no existe en el
   grafo: cero filas, otra vez en silencio.

Reproducción del «antes» sobre un corpus de juguete en un directorio temporal (dos leyes, un
módulo y su test; la ley 1/2020 con el art. 24 al 10 por ciento):

```bash
# 1. foto inicial y reforma del art. 24: 10 por ciento -> 12 por ciento
python3 scripts/lg_monitor.py --root "$TMP" --state-dir estado scan
sed -i 's/10 por ciento/12 por ciento/' "$TMP/sources/ley_a.md"
#    el SHA-256 del MANIFEST se vuelve a fijar, como haría el rol 3; sin refijarlo el monitor
#    informaría además `deriva_local` (que también es cierto: el fichero ya no es el fijado)
python3 - "$TMP" <<'PY'
import hashlib, json, pathlib, sys
root = pathlib.Path(sys.argv[1])
path = root / "sources" / "ley_a.md"
manifest = json.loads((root / "sources" / "MANIFEST.json").read_text(encoding="utf-8"))
for norm in manifest["norms"]:
    if norm["local_path"] == "sources/ley_a.md":
        norm["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        norm["bytes"] = path.stat().st_size
(root / "sources" / "MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
PY
python3 scripts/lg_monitor.py --root "$TMP" --state-dir estado scan --no-write --all > estado/scan.json
# 2. el evento del monitor, al grafo
python3 scripts/lg_grafo.py --root "$TMP" --no-cache impacto --events estado/scan.json
```

| Medición | Antes | Después |
| :--- | ---: | ---: |
| `payload.cambio` en el evento del monitor | ausente | `modificacion` |
| `payload.change` en el evento del monitor | `modificacion` | `modificacion` |
| Precepto identificado para el impacto | `art-24` (sin norma) | `LEY_A#art-24` |
| Eventos de impacto del grafo | **0** | **4** |
| `nodos_impactados` del grafo | **0** | **4** (1 módulo, 1 test y 2 reglas) |
| Código de salida de `lg_grafo.py impacto` | `2` («sin cambios que impactar») | `0` |

Después, la misma orden imprime `"identificacion": [{"nodo": "LEY_A#art-24", "por":
"payload.source_id", "cambio": "modificacion"}]` y cada evento de impacto sale con
`"boe_id": "BOE-A-2020-0001"`, `"tax_year": 2026` y el commit fijado de la fuente.

## 2. El contrato

`payload.cambio` es la clave canónica y solo admite tres valores:

| Valor | Cuándo |
| :--- | :--- |
| `alta` | el precepto o la fuente aparece |
| `modificacion` | el texto cambia |
| `baja` | el precepto o la fuente desaparece |

Reglas, idénticas en los dos módulos:

1. **Se lee la canónica y la anterior.** `payload.cambio` manda; `payload.change` se sigue leyendo
   porque los eventos ya guardados en `_target/lg_monitor/events.json` solo lo traen. El lector es
   `cambio_de_payload()` en cada módulo (`lg_monitor` levanta `MonitorError`, `lg_grafo`
   `GrafoError`).
2. **Se emiten las dos, con el mismo valor.** El monitor escribe `cambio` **y** `change` en cada
   evento que declara clase de cambio (`cambio_articulo`, `cambio_fichero`, `alta_fuente`,
   `baja_fuente`). Un consumidor antiguo que lea `change` no se rompe y uno nuevo lee la canónica.
3. **Una contradicción se rechaza, no se resuelve.** Si el payload trae las dos claves con valores
   distintos, o un valor fuera de `alta`/`modificacion`/`baja`, el evento no se procesa: el monitor
   levanta `MonitorError` al emitirlo y su `validate_event()` lo devuelve como incumplimiento; el
   grafo levanta `GrafoError` y su CLI sale con código 2. No hay «gana la última».
4. **Un evento sin clase de cambio no se toca.** Los códigos que no declaran cambio
   (`cobertura`, `manifiesto_sin_pin`, `deriva_local`…) siguen sin `cambio` y el lector devuelve
   `None` sin quejarse.

## 3. Identificación del precepto, el ejercicio y el BOE

### En el monitor (emisión)

- `article` es la **clave** del precepto (`art-24`, `da-61`), tal como la da el índice de
  `normative_impact.py`; `validate_event()` rechaza una etiqueta (`art. 24`) o su ausencia en un
  `cambio_articulo`.
- `payload.source_id` y `payload.entry_id` dicen de qué fuente sale el cambio; sin `source_id` el
  evento no se acepta.
- `boe_id`, `tax_year` y `source_commit` se copian del `MANIFEST` (nunca se rellenan a ojo): son los
  del ejercicio fijado, y las fuentes forales siguen con `boe_id: null`.

### En el grafo (consumo)

El evento de otro módulo puede traer el precepto cualificado o solo su clave. La norma se resuelve
por este orden, y solo con evidencia del corpus:

| Orden | Evidencia | `identificacion.por` |
| :--- | :--- | :--- |
| 1 | el precepto ya viene con su norma (`LEY_A#art-24`) y la fuente indexa ese precepto | `cualificado` |
| 2 | `payload.source_id` / `payload.entry_id` nombra una fuente del corpus que indexa el precepto | `payload.source_id` |
| 3 | el `boe_id` del evento casa con una sola fuente que indexa el precepto | `boe_id` |
| 4 | una sola fuente del corpus indexa ese precepto | `precepto_unico` |

En los dos últimos casos puede haber varias candidatas: entonces decide la **principal** (la que no
declara `snapshot_of` ni `historical_of`), porque una instantánea no desplaza a la ley de la que
sale. Si hay más de una principal, el cambio queda ambiguo y se informa como tal. En el corpus real
esto importa: `BOE-A-2006-20764` lo comparten `LIRPF_35_2006`, su instantánea `PRE2027_A` y su
versión `PRE2013`, y el evento de la integración (que no trae `source_id`) resuelve a
`LIRPF_35_2006#art-24` por la principal, no por orden alfabético.

- El evento de impacto sale con el `boe_id`, el `tax_year` y el `source_commit` **reales de esa
  fuente** (el `tax_year` se lee como número aunque el `MANIFEST` lo declare como texto).
- Si el evento declara un `boe_id` y la fuente del precepto tiene otro, se **rechaza** con
  `GrafoError`: no se impacta media verdad.
- Lo que no se puede identificar **no se impacta, pero tampoco desaparece**: se emite un evento
  `no_resuelto` con `motivo` (`precepto_no_indexado`, `precepto_ambiguo`, `boe_ambiguo`,
  `sin_precepto`, `sin_clase_de_cambio`), el `boe_id` y el ejercicio declarados, y el detalle de lo
  que se buscó. La CLI `impacto` los escribe en `stderr` y en `sin_identificar` del JSON.

### Comprobado con el corpus real: la sonda de la integración

`python3 scripts/lg_integracion.py contract` ejecuta la CLI de cada módulo con el primer evento
sintético (`art-24`, `BOE-A-2006-20764`, sin `source_id`). Antes del desempate por principal esa
sonda salía `2` —«varias fuentes con ese BOE ID indexan el precepto»— y el contrato marcaba
`incumplen: ['grafo']`; ahora resuelve a `LIRPF_35_2006#art-24` (`identificacion.por: boe_id`) y el
contrato sale con los seis módulos en `ok`, `pendientes: []` e `incumplen: []`. Es la comprobación
de que la corrección no solo funciona en el corpus de juguete.

## 4. La reforma del art. 24 del 10 al 12 por ciento

El escenario de esta ronda es el art. 24 de la ley de prueba del corpus sintético de los tests,
con «no podrá ser inferior al **10 por ciento** del valor catastral», reformado a **12 por ciento**
(el art. 24 real de la LIRPF fijada no lleva un porcentaje literal: habla del «porcentaje medio
efectivo»). La prueba
[`tests/normative/test_lg_contrato_r2.py`](../tests/normative/test_lg_contrato_r2.py) lo
ejecuta con la **salida directa del monitor** (`scan` por su CLI, JSON por `stdout`) y con el
**efecto real en el grafo** (`impacto --events` por su CLI):

1. La foto inicial (`scan`) fija el corpus con el 10 por ciento y su huella.
2. El texto se reforma al 12 por ciento y se vuelve a fijar su SHA-256, como haría el `MANIFEST`.
3. El segundo `scan --no-write --all` emite un único `cambio_articulo`:
   `article: "art-24"`, `boe_id: "BOE-A-2020-0001"`, `tax_year: 2026`,
   `payload.cambio == payload.change == "modificacion"`, con las huellas del precepto antes y
   después en `payload.article_sha256` y en `evidence`.
4. Ese evento, tal cual, entra en `lg_grafo.py impacto --events` y produce los nodos alcanzados
   (`rule:Parentesco.Limite`, `module:Parentesco`, el test del módulo…) con `articulo:
   "LEY_A#art-24"`, el BOE y el ejercicio de la fuente.

El mismo evento con el nombre anterior (`payload.change`, sin `cambio`) produce el mismo impacto:
la compatibilidad se prueba, no se supone. Y un evento con las dos claves contradictorias deja el
impacto vacío y la CLI en código 2: no hay impacto parcial.

## 5. Qué no cambia

- **No se toca el corpus:** el monitor no edita `sources/` ni `src/`, el grafo tampoco, y las
  pruebas construyen su repositorio en un directorio temporal.
- **No se inventa identidad:** un `null` sigue siendo un dato que falta; no se rellena con el BOE
  de otra fuente ni con el ejercicio de hoy.
- **El impacto sigue siendo «posible»:** que un módulo cite el art. 24 no demuestra que lo
  implemente; `review_required` no cambia de significado.
- **`change` sigue emitiéndose.** Se retirará cuando ningún consumidor lo lea; mientras tanto las
  dos claves van juntas y una discrepancia es un error.

## 6. Puerta de alcance de la CI

`.github/workflows/legalize.yml` solo admite ficheros de la línea, y su patrón de nombre era
`[a-z]+`: los nombres de esta ronda (`test_lg_contrato_r2.py`, `docs/lg_contrato_r2.md`) llevan
dígitos y guion bajo. Se amplía **solo el juego de caracteres del nombre** a `[a-z0-9_]+`; el sitio
—`scripts/lg_*`, `tests/normative/test_lg_*`, `docs/lg_*`, el ADR de la línea y el propio
workflow— no se relaja, y el paso de `sources/`/`src/` queda igual.

## 7. Tests

```bash
python3 -m unittest tests.normative.test_lg_contrato_r2      # 24 tests, sin red y sin Catala
python3 -m unittest discover -s tests/normative -p "test_lg_*.py"   # la línea entera
```

Cubren: la emisión de las dos claves, las tres clases de cambio (`alta`, `modificacion`, `baja`),
la lectura del `change` anterior, el rechazo de una contradicción en la emisión y en el consumo, la
identificación del precepto por fuente/BOE/precepto único, la ambigüedad informada, el BOE
contradicho, el ejercicio declarado como texto, la cadena real del 10 al 12 por ciento y el mismo
evento con el payload anterior.

## 7.b Verificación ejecutada (offline, en el worktree `feat/lg19-r2-contrato`)

| Comprobación | Comando | Resultado |
| :--- | :--- | :--- |
| Suite de la línea, 7 módulos | `python3 -m unittest discover -s tests/normative -p "test_lg_*.py"` | **393 tests, OK** |
| Tests de esta ronda | `python3 -m unittest tests.normative.test_lg_contrato_r2` | **24 tests, OK** |
| Integridad del repositorio | `python3 scripts/check_repo.py` | **OK** (152 avisos preexistentes) |
| Contrato de los seis módulos | `python3 scripts/lg_integracion.py contract --json --out …` | `pendientes: []`, `incumplen: []`, grafo `ok` |
| Flujo completo (seis etapas) | `python3 scripts/lg_integracion.py simulate --json --out …` | `estado: completo`, 1 971 tareas en la cola temporal |

El flujo se ejecutó con su cola en un directorio temporal (`/tmp/lg19-cola-*`); el estado derivado
(`_target/`) no se versiona.

## 8. Pendientes

- **Medir el efecto en el corpus real.** El art. 24 de la LIRPF fijada no lleva un porcentaje
  literal (habla del «porcentaje medio efectivo»), así que la reforma 10 → 12 se prueba sobre el
  corpus de juguete. Falta una pasada con una reforma real de `sources/` copiada a un temporal para
  publicar el número de nodos impactados a escala (el `art-24` real tiene 419 nodos según
  `docs/lg_grafo.md`). Lo que sí está comprobado en el corpus real es la **identificación**: el
  evento sintético de la integración (`art-24`, `BOE-A-2006-20764`) resuelve a
  `LIRPF_35_2006#art-24` por la principal.
- **La identificación no mira el ejercicio todavía**: si un evento nombra un precepto que existe en
  dos normas distintas con el mismo BOE ID y las dos son principales, el `tax_year` del evento no se
  usa para desempatar (hoy se informa `boe_ambiguo`). Es la siguiente pista natural.
- **`payload.change` sigue emitiéndose**; la retirada depende de los consumidores, no de este
  cambio.
