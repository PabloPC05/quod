# Línea LG19 — integración de extremo a extremo (reforma → impacto → tickets)

`scripts/lg_integracion.py` es el integrador de la línea Legalize LG19: comprueba el contrato de los
seis módulos de la línea, los encadena en el orden Reforma → Impacto → Tickets, valida sus
evidencias y deja los tickets en una **cola temporal**. No reimplementa ninguno de los seis módulos
y no toca `sources/`, `src/` ni `main`.

| Módulo | Etapa | Qué aporta al flujo |
| :--- | :--- | :--- |
| `scripts/lg_monitor.py` | `monitor` | detecta la reforma publicada |
| `scripts/lg_temporal.py` | `temporal` | fija la vigencia por ejercicio |
| `scripts/lg_grafo.py` | `grafo` | impacto artículo → módulo/test/ADR |
| `scripts/lg_auditoria.py` | `auditoria` | revisión de texto literal y evidencias |
| `scripts/lg_backlog.py` | `backlog` | convierte el impacto en peticiones de ticket |
| `scripts/lg_cola.py` | `cola` | encola los tickets en la cola temporal |

`integracion` no es una etapa más: es el `kind` del evento de cierre que emite la función `run()` de
este script, con el informe del flujo en su `payload`.

## 1. El contrato común

Todo `scripts/lg_<nombre>.py` de la línea cumple dos cosas.

### `run(root, events) -> list[dict]`, offline

```python
def run(root: pathlib.Path, events: list[dict]) -> list[dict]:
    """Recibe la historia acumulada y devuelve los eventos que aporta la etapa."""
```

- **Offline**: no lee la red, no consulta servicios y no necesita `clerk` ni Catala.
- **Determinista**: la misma entrada da la misma salida; la fecha de hoy no entra en el cálculo.
- **Sin efectos fuera de la cola**: no escribe en `sources/`, ni en `src/`, ni en `docs/`.
- **Sin mutar la entrada**: la lista y los eventos que recibe se tratan como de solo lectura. El
  integrador compara una copia antes y después y lo informa como aviso `muta_entrada`.

`root` es la raíz del repositorio. La cola temporal se anuncia por la variable de entorno
`QUOD_LG19_QUEUE_DIR` (y, en los eventos de ticket, en `payload.queue_dir`); no hay ningún otro
canal de configuración, y `run()` no recibe argumentos de más.

### CLI JSON

```bash
python3 scripts/lg_<nombre>.py [--root RAIZ] [--events FICHERO|-] [--json]
```

Imprime **un único array JSON de eventos** en la salida estándar y sale `0`. Sin `--events` lee la
lista de la entrada estándar. `--json` se acepta por simetría con el resto de scripts del repo; la
salida ya es JSON.

## 2. El evento

```json
{
  "kind": "monitor",
  "boe_id": "BOE-A-2006-20764",
  "article": "art-24",
  "tax_year": 2026,
  "source_commit": "688dc2066620c95c604b1d2673bcc8e1b8c5386b",
  "evidence": ["sources/lirpf_35_2006/2026/BOE-A-2006-20764.md#art-24", "commit:688dc20…"],
  "review_required": false,
  "payload": {"tipo": "reforma_publicada"}
}
```

| Campo | Tipo | Regla que comprueba el integrador |
| :--- | :--- | :--- |
| `kind` | `str` | el nombre del módulo sin `lg_`; `integracion` solo aparece en el cierre |
| `boe_id` | `str` o `null` | si viene, cadena no vacía; la forma `BOE-X-AAAA-N` solo se avisa |
| `article` | `str` o `null` | precepto (`art-24`, `da-61`); `null` si el cambio es de fichero entero |
| `tax_year` | `int` o `null` | entero entre 1900 y 2100, nunca una cadena ni un booleano; `null` si no aplica |
| `source_commit` | `str` o `null` | SHA-1 de 40 hex en minúsculas; `null` si no se conoce |
| `evidence` | `list[str]` | lista de cadenas no vacías; vacía se avisa (`sin_evidencia`) |
| `review_required` | `bool` | **no** admite `null`: es una decisión, no un dato que falte |
| `payload` | `object` | lo que necesite cada módulo (ver §3) |

Reglas de honestidad:

1. Un dato que falta va a `null`. No se rellena con `0`, `""`, `"desconocido"` ni con la fecha de
   hoy.
2. Un evento sin evidencia se acepta, pero **se avisa y se cuenta**; el informe dice cuántos son.
3. Un campo de más no rompe el contrato (`campo_desconocido`, aviso), para que un módulo pueda
   llevar contexto propio sin renegociar el esquema.
4. Una etapa que devuelve eventos inválidos deja el flujo en `fallido`: no se descartan en silencio.

## 3. `payload` de cada etapa

`payload` es del módulo que lo emite; el integrador solo reserva claves y no lo interpreta. Lo que
está reservado y documentado:

| Etapa | Claves reservadas | Contenido |
| :--- | :--- | :--- |
| `monitor` | `sintetico`, `tipo`, `titulo`, `motivo` | `sintetico: true` en las semillas de prueba (nunca en una reforma real); `tipo` describe la detección |
| `temporal` | `vigencia`, `ejercicio_declarado` | la fecha de vigencia y el ejercicio desde el que aplica; `null` si el texto no lo dice |
| `grafo` | `modulos`, `tests`, `adrs`, `modo`, `confianza` | el impacto con su evidencia y cómo se atribuyó cada vínculo |
| `auditoria` | `hallazgos`, `revision`, `texto_literal` | lo que el auditor ha mirado y lo que ha rechazado |
| `backlog` | `ticket`, `origen`, `edge_classes`, `boundary_thresholds` | la petición de ticket derivada del impacto |
| `cola` | `ticket_id`, `queue_dir`, `estado_cola`, `encolado` | el ticket encolado, su fichero y dónde vive la cola |
| `integracion` | `schema`, `estado`, `resumen`, `etapas`, `pendientes`, `queue_dir` | el informe del flujo (ver §4) |

Ninguna de estas claves es obligatoria: si un módulo necesita otra cosa, la pone con su nombre. Lo
único que el flujo exige es que `cola` escriba en `QUOD_LG19_QUEUE_DIR` los tickets que dice haber
encolado, para que el integrador pueda comprobar el directorio y no fiarse del evento.

## 4. El flujo

Cada etapa recibe **la historia acumulada** —la semilla más lo que han devuelto las anteriores— y su
salida se añade a la historia. Las tres cifras del cierre:

| Cifra | Cuenta los eventos de |
| :--- | :--- |
| **reforma** | `monitor` y `temporal` (la semilla incluida, y por eso se informa aparte en `semilla`) |
| **impacto** | `grafo` |
| **tickets** | `backlog` y `cola` |

Estados posibles del flujo:

| `estado` | Cuándo | Salida de la CLI |
| :--- | :--- | :--- |
| `completo` | las seis etapas se ejecutaron y ninguna devolvió errores | `0` |
| `incompleto` | falta un módulo, pero lo que hay se ejecutó | `3` |
| `fallido` | una etapa revienta o devuelve eventos que no cumplen el contrato | `1` |

Y las etapas, vistas por separado: `ejecutada`, `ausente` (no hay fichero o no expone `run`),
`fallo` (`run` lanzó), `salida_invalida` (devolvió algo que no es `list[dict]` válida) y
`no_ejecutada` (no se llegó a ella porque una anterior falló). Un flujo `incompleto` **no** es un
éxito parcial: el 3 lo dice y el informe lista en `pendientes` lo que no corrió.

## 5. Evidencias

`evidence` es una lista de cadenas y cada una tiene que poder atribuirse a algo. Gramática:

| Forma | Significado | `fijada` | `estructural` |
| :--- | :--- | :--- | :--- |
| `sources/<ruta>[#<precepto>]` | fuente de `sources/` | el fichero existe **y** su `local_path` está en `sources/MANIFEST.json` | `forma_ok` |
| `commit:<40 hex>` | commit de origen | es el `commit` de alguna entrada del `MANIFEST` | `forma_ok` |
| `boe:BOE-…` | norma por identificador | el `boe_id` está en el `MANIFEST` | `forma_ok` |
| `sha256:<64 hex>` | huella de un fichero fijado | la huella está en el `MANIFEST` | `forma_ok` |
| `src/…`, `docs/…`, `tests/…`, `scripts/…` | ruta del repo | el fichero existe | `forma_ok` |
| cualquier otra cosa | prosa, URL, recuerdo | `sin_esquema`: no verifica | `sin_esquema` |

Estados posibles de una evidencia: `ok`, `forma_ok`, `sin_esquema`, `ruta_ausente`,
`fuente_no_fijada`, `commit_no_fijado`, `commit_invalido`, `boe_no_fijado`, `sha256_no_fijado`. Solo
`ok` (modo `fijada`) y `forma_ok` (modo `estructural`) cuentan como verificadas; el resto se lista
con su motivo en el informe y marca el evento como pendiente de revisión.

`estructural` es el modo de la **simulación sintética**: comprueba la forma y dice en el informe que
no se verificó contra el `MANIFEST`. `fijada` es el modo de un flujo con eventos reales.

## 6. La cola es un directorio temporal

- Sin `--queue-dir`, cada ejecución crea un `mkdtemp()` y lo informa en `queue_dir`. Nada persiste
  entre ejecuciones.
- `--queue-dir` se acepta, pero se rechaza si cae dentro de `sources/` o `src/`: esta línea no
  escribe fuentes ni módulos.
- El informe publica `cola_ficheros`, el listado **real** de ficheros del directorio. Que `cola`
  diga que encoló dos tickets y el directorio esté vacío es un hallazgo, no un detalle.
- **Ninguna tarea real se activa**: no hay cron, ni systemd, ni servicio, ni scheduler. La cola es un
  directorio que sirve para probar el flujo.

## 7. Comandos

```bash
# 1. Contrato de los seis módulos. Sale 0 si están y cumplen, 3 si falta alguno, 1 si alguno incumple.
python3 scripts/lg_integracion.py contract
python3 scripts/lg_integracion.py contract --json --out _target/lg19/contrato.json
python3 scripts/lg_integracion.py contract --no-cli        # sin lanzar la CLI de cada módulo

# 2. Simulación offline con semillas sintéticas (sin red, sin corpus nuevo, marcada como sintética).
python3 scripts/lg_integracion.py simulate --tax-year 2026
python3 scripts/lg_integracion.py simulate --json --out _target/lg19/simulacion.json

# 3. Flujo de extremo a extremo con eventos reales.
python3 scripts/lg_integracion.py pipeline --events eventos.json --queue-dir /tmp/cola-lg19
python3 scripts/lg_integracion.py pipeline --events eventos.json --strict   # evidencia obligatoria

# 4. Evidencias de una lista de eventos.
python3 scripts/lg_integracion.py evidence --events eventos.json
python3 scripts/lg_integracion.py evidence --events eventos.json --mode estructural

# 5. Cobertura e impacto de un flujo ya ejecutado (o de una lista de eventos).
python3 scripts/lg_integracion.py report --report _target/lg19/simulacion.json
python3 scripts/lg_integracion.py report --events eventos.json --json
```

`--events -` (o sin `--events` en `evidence` y `report`) lee la lista de la entrada estándar. Un
fichero de eventos puede ser la lista o un objeto `{"events": [...]}`.

Códigos de salida: `0` correcto; `1` contrato incumplido, etapa fallida o hallazgo de evidencia con
`--strict`; `2` error de uso; `3` pendiente (falta un módulo o una etapa no se ejecutó).

### Informe

`--json` da el informe completo (`schema: quod.lg19.integracion/1`) con `estado`, `etapas`,
`resumen`, `impacto`, `cobertura`, `evidencia`, `cola_ficheros`, `pendientes` y `eventos`. Sin
`--json` sale un Markdown con las secciones:

1. **Etapas** — estado, entrada, salida, segundos y el motivo de cada etapa no ejecutada.
2. **Impacto posible** — por norma, precepto y ejercicio: etapas que lo tocan, eventos, si pide
   revisión y si su evidencia verifica. Es impacto de **citas**: sale de lo que devuelve `grafo` y
   no acredita que el módulo implemente el precepto.
3. **Cobertura por etapa** — módulo presente, contrato, eventos, normas, preceptos y revisiones.
4. **Evidencias** — modo, estados y cada hallazgo con su motivo.
5. **Cola temporal** — los ficheros que hay de verdad.
6. **Pendientes** — lo que no se ejecutó y por qué.

## 8. Cómo se integraron las seis ramas

La línea se publica en seis ramas (`origin/feat/lg19-{monitor,temporal,grafo,backlog,auditoria,cola}`)
y este integrador las incorpora **solo a la rama de integración**, con `git fetch` y `git merge`; no
se toca `main`, ni las fuentes, ni otros trabajos. El orden de fusión es el del flujo
(`monitor → temporal → grafo → auditoria → backlog → cola`), y después se corren los tests, el
contrato y la simulación sobre el resultado.

Las incompatibilidades se corrigen en el sitio donde aparecen: si un módulo devuelve un campo con
otro tipo, si su CLI no imprime el array JSON o si su `run` firma distinto, se ajusta **ese** fichero
`lg_<nombre>.py` —es la excepción de archivos que el integrador tiene para esta línea— y se anota en
el informe de la integración. Lo que no se hace nunca: relajar una comprobación del integrador, borrar
un caso o dar por bueno un evento sin evidencia para que el flujo salga verde.

## 9. CI aislada

`.github/workflows/legalize.yml` corre solo esta línea, con `permissions: contents: read` (sin
permisos de escritura en el repositorio), sin Nix, sin Catala, sin secretos y sin programación:

1. `python3 tests/normative/test_lg_integracion.py` — los tests de contrato y de flujo.
2. `python3 scripts/lg_integracion.py contract` — falla si un módulo incumple; un módulo ausente se
   anuncia como `warning` y **no** se convierte en verde silencioso.
3. `python3 scripts/lg_integracion.py simulate` — el flujo entero con semillas sintéticas; mismo
   criterio: incumplimiento falla, ausencia se anuncia.

El informe y la simulación se publican como artefacto del job. Nada de eso escribe en el repositorio.

## 10. Límites conocidos

- **No valida el fondo jurídico.** Comprueba forma, contrato y trazabilidad de la evidencia; que un
  evento salga limpio no acredita que el precepto esté bien transcrito. Eso es la revisión del rol 3
  de `AGENTS.md` §2.
- **El impacto es de citas.** Sale de `lg_grafo.py`; el informe lo llama «impacto posible» y da la
  evidencia para que lo juzgue un humano.
- **Un módulo corre en el proceso del integrador.** Que no llame a la red no se puede impedir desde
  aquí: la comprobación de imports de red es estática y se informa como aviso.
- **La cola no es una cola de producción.** Es un directorio temporal para probar el flujo; no hay
  tareas programadas y no se activa nada.
- **`simulate` no demuestra que exista una reforma.** Las semillas son sintéticas y el informe lo
  dice en la primera línea.

## Tests

```bash
python3 tests/normative/test_lg_integracion.py       # 67 tests, sin red, sin Catala y sin los seis módulos reales
```

Los tests construyen un repo mínimo (`sources/MANIFEST.json`, una fuente fijada, un ADR) y escriben
sus propios `scripts/lg_<kind>.py` de mentira, así que fijan la orquestación y no el contenido de los
módulos reales: contrato (firma, retorno, no mutación, eventos, CLI), las cuatro formas de romper una
etapa, la cadena Reforma → Impacto → Tickets con su cola en disco, la clasificación de evidencias con
sus motivos, el informe de cobertura e impacto y los códigos de salida de la CLI.
