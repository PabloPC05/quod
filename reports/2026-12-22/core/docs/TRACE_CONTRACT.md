# Contrato de trazabilidad de un cálculo Catala (`quod.trace_calculation/1`)

Piloto ejecutable que, para **un** cálculo ya escrito en el repo, produce un registro JSON con lo
que el compilador y el intérprete de Catala 1.3.2 afirman de verdad —reglas y excepciones
evaluadas, salidas, referencia legal que el propio compilador arrastra— separado de lo que el
script deduce por su cuenta.

Implementación: `scripts/trace_calculation.py`. Pruebas: `tests/trace/`.

## 1. Qué es y qué no es

**Es** un artefacto de auditoría por cálculo: dado un `#[test]` o un *scope* con entradas,
devuelve un JSON reproducible que dice qué versión del compilador lo ejecutó, con qué *commit* del
repo, qué reglas se activaron (cada una con su `label`, su posición y sus encabezados legales) y
qué parte de todo eso es traza del *runtime* frente a deducción del piloto.

**No es**:

- un cambio de semántica fiscal: no toca `src/`, ni el *engine*, ni los *bridges* compartidos; lee
  módulos y ejecuta el intérprete tal cual;
- un sustituto de los tests: el `#[test]` sigue siendo la verdad; el registro solo la documenta;
- una traza de los *backends* compilados (OCaml, Python, C): usa el intérprete, que es el que
  expone `--trace-format=json`;
- una herramienta que cruce Coder y Oracle: no sustituye a `scripts/cross_check_wave2.py`.

## 2. Capacidades reales del compilador que se usan

Todas comprobadas contra el binario `1.3.2` de `nix/catala.nix` (`nix develop`):

| Capacidad | Invocación | Qué aporta al registro |
| :--- | :--- | :--- |
| Traza del intérprete | `catala interpret --trace-format=json -t FILE …` | Nodos `scope_call`, `scope_var`, `local_var`, `function_call`, `exception`, `branch_condition`, `if_branching`, `assertion`, cada uno con `pos` y `law_headings`. |
| Excepciones evaluadas | nodos `exception` con `label` y `value` | Si una regla o excepción **se activó** (`true`) o no (`false`). |
| Salidas | `catala interpret -F json` | El objeto de salida del *scope* ejecutado. |
| Árbol de definiciones | `catala exceptions -s S -v V --output-format=json` | `label` de la base y de cada excepción encadenada, `condition_text` y posición. Es lo que está **disponible**, se haya ejercitado o no. |
| Capacidades del binario | `catala <cmd> --help=plain` | `--probe` informa de qué soporta este compilador antes de intentar nada. |

`law_headings` es la referencia legal disponible sin inventar nada: son los encabezados Markdown
del módulo (`## Artículo 57. …`) que el compilador asocia a cada posición. El registro añade,
cuando existe, el ticket del backlog que declara ese `target_file` (`docs/WAVE*_BACKLOG.json` y los
fragmentos de `docs/wave*_backlog/`), con evidencia `backlog`.

## 3. Uso

```bash
# ¿Qué puede hacer este binario?
python3 scripts/trace_calculation.py --probe

# Un caso ya declarado como #[test]
python3 scripts/trace_calculation.py \
  --file src/lirpf/tests/test_minimo_personal.catala_en.md \
  --scope Test_Art57_Age_66 --out _target/trace/art57_age66.json

# Un scope con entradas propias
python3 scripts/trace_calculation.py \
  --file src/lirpf/2026/minimo_personal.catala_en.md \
  --scope TaxpayerPersonalAllowance \
  --input-json '{"taxpayer_birth_date":"1956-06-01","accrual_date":"2026-12-31"}'
```

Antes de la primera ejecución hace falta el *runtime* de Catala que prepara `clerk start`
(`_build/libcatala`). El script lo detecta y se niega con un mensaje explícito si falta. En una
máquina compartida, el intérprete se lanza por `scripts/clerk_slot.sh` como cualquier otro paso de
compilación.

Códigos de salida: `0` registro escrito y válido; `1` falta el binario, el *runtime*, el fichero o
el *scope*; `2` el intérprete falló (el registro se escribe igual, en estado `error`); `3` el
registro no cumple este contrato.

## 4. El registro

```
schema                  "quod.trace_calculation/1"
generated_at            marca temporal ISO 8601 (fijable con --timestamp o SOURCE_DATE_EPOCH)
position_convention     líneas y columnas en base 1, rutas relativas a la raíz del repo
engine                  versión de catala y de clerk, sha256 del binario, pin de la fuente
repository              commit, fecha, rama, dirty, sha256 de flake.lock
case                    fichero y su sha256, scope, modo, comando redactado, código de salida, entradas
module                  módulo Catala al que pertenece el cálculo, si se puede deducir
legal_backlog           ticket del backlog que declara ese módulo (artículos, oleada)
legal_references        encabezados legales agrupados por artículo, con su evidencia
outputs                 salidas del scope ejecutado y de los sub-scopes
decisions               condiciones evaluadas y resultado de cada bifurcación
assertions              aserciones del caso, con su resultado
activated_rules         reglas y excepciones que el intérprete evaluó (label + status)
available_rules         definiciones del árbol estático, con su estado efectivo
inferences              deducciones del piloto, cada una con su basis
privacy                 modo, qué se retuvo y cuántos nodos
capabilities            capacidades detectadas del binario
stats                   recuento de nodos por tipo
warnings                lo que el compilador no pudo responder, con el motivo
```

### 4.1 Vocabulario de evidencia

Cada afirmación lleva `evidence`. Cinco valores son **hechos**; solo el último es una deducción:

| `evidence` | Origen |
| :--- | :--- |
| `catala_trace` | nodo del JSON de `catala interpret --trace-format=json` |
| `catala_output` | objeto de salida de `catala interpret -F json` |
| `catala_exceptions` | árbol de `catala exceptions --output-format=json` |
| `repository` | `git`, `flake.lock`, `nix/catala.nix`, `catala --version`, `catala --help` |
| `backlog` | `docs/WAVE*_BACKLOG.json` o `docs/wave*_backlog/*.json` |
| `inferred` | deducción del piloto; **exige** `basis` con los hechos en que se apoya |

### 4.2 Estados de una regla

`activated_rules` solo contiene nodos `exception` **con `label`**: son las únicas definiciones que
el compilador identifica con una regla legal. Los nodos `exception` sin `label` son definiciones
internas o de la biblioteca estándar y no se presentan como reglas.

`available_rules` cruza el árbol estático con la traza y deja un estado por definición:

| Estado | Evidencia | Significado |
| :--- | :--- | :--- |
| `activated` | `catala_trace` | el intérprete evaluó la excepción y la aplicó |
| `not_activated` | `catala_trace` | el intérprete la evaluó y no la aplicó |
| `not_observed_in_trace` | `catala_trace` | no hay nodo para esa etiqueta |
| `inferred_active_base` | `inferred` | ninguna excepción de la variable se activó, así que el valor sale de la base |
| `superseded` | `inferred` | una excepción de la misma variable se activó: la base no es el origen del importe (`superseded_by`) |

`not_observed_in_trace` **no** significa «no se aplicó». El intérprete solo emite el nodo
`exception` de la definición que decide el valor; la excepción padre de una cadena (por ejemplo
`over_65` cuando también se cumple `over_75`) puede haber concurrido sin aparecer. Por eso no se
afirma nada sobre ella.

## 5. Privacidad: nada personal por defecto

Modo por defecto, `strict`: el registro **no** copia entradas, importes intermedios ni valores de
función. Solo quedan salidas, etiquetas de regla, posiciones, encabezados legales y decisiones
booleanas —que son lo que hace auditable el cálculo y no identifica a nadie—.

| Bandera | Modo | Efecto |
| :--- | :--- | :--- |
| — | `strict` | ni entradas ni intermedios |
| `--include-intermediate-values` | `intermediate_values` | incluye `local_var`, `function_call`, `if_branching` |
| `--include-inputs` | `inputs_included` | incluye las entradas, enmascarando los campos personales |
| `--include-inputs --include-pii` | `raw_explicit` | incluye todo sin enmascarar; queda registrado y avisado |

El enmascarado es por nombre de campo (`PII_FIELD_PATTERNS`: `nif`, `nie`, `dni`, `cif`, `nombre`,
`apellido`, `name`, `surname`, `iban`, `cuenta`, `account`, `domicilio`, `direccion`, `address`,
`email`, `correo`, `telefono`, `phone`, `movil`, `mobile`, `birth`, `nacimiento`, `sexo`, `gender`,
`pasaporte`, `passport`, `tarjeta`, `card`, `matricula`, `plate`). Un campo que casa se sustituye
por `{"masked": "sha256:<16 hex>", "type": "str"}`, sin sal ni reverso, y su ruta aparece en
`case.inputs.pii_fields`.

### 5.1 La línea de órdenes y el stderr tampoco llevan entradas

`catala interpret` recibe las entradas con `--input '<json>'`, así que el payload viaja en la línea
de órdenes. `case.command` se publica **siempre redactado**: el argumento del `--input` se
sustituye por `<redacted:inputs sha256:…>`, se marca `case.command_inputs_redacted: true` y la
huella del payload queda en `case.command_inputs_sha256`. Las entradas, cuando se piden, salen por
`case.inputs` con su política (enmascaradas o en claro), nunca por el comando.

La huella SHA-256 **no anonimiza**: sirve para emparejar dos ejecuciones con la misma entrada. El
espacio de entradas de un caso es pequeño (una fecha, una base, un número de hijos), así que
cualquiera lo enumera; por eso el registro no la presenta como protección.

El mensaje de error del intérprete también puede repetir valores («invalid value …»), así que
`case.stderr` se publica como `{"lines": n, "sha256": …}` y solo incluye el final del texto con
`--include-stderr`. Esa bandera **no** aplica nunca en modo estricto (el de por defecto) ni sobre
un caso fallido: si el caso terminó con error, el registro da huella, número de líneas y el motivo,
y deja el texto para una depuración manual. El contrato lo verifica: `validate_record` rechaza un
registro estricto que publique `stderr.tail`.

La traza cruda del compilador (`_target/trace/<scope>.<aleatorio>.trace.json`, un fichero por
ejecución para que dos trazas no se pisen) sí lleva valores sin redactar. Por eso el script **la
borra** en un `finally`, así que desaparece también si el intérprete agota el tiempo (`código 4`),
si lanza una excepción o si se interrumpe; solo se conserva con `--keep-raw-trace` explícito.
`_target/` está en `.gitignore`, así que no se versiona en ningún caso.

## 6. Reproducibilidad

- `engine.version` sale de `catala --version`, no de una constante; el registro no afirma una
  versión que no haya ejecutado.
- El pin de la fuente (`github:CatalaLang/catala@1.3.2` y su `sha256`) y el `flake.lock` son
  `sha256` de fichero, `evidence: repository`.
- `repository.commit`, `commit_date`, `branch` y `dirty` describen el árbol exacto del que salió la
  traza; `case.file_sha256` fija el fichero del caso y `case.inputs.sha256` las entradas cuando no
  se copian.
- Las posiciones se normalizan a base 1 y a rutas relativas: el JSON de `catala interpret` cuenta
  desde 0 y el de `catala exceptions` desde 1.
- `--timestamp` o `SOURCE_DATE_EPOCH` fijan `generated_at`, de modo que dos ejecuciones del mismo
  caso solo difieren en lo que de verdad cambió.

## 7. Limitaciones comprobadas

1. **Solo hay árbol estático de *scopes* de módulo.** `catala exceptions -s` rechaza un *scope* de
   un fichero de tests (código 125) y una entrada del *scope*. El registro no inventa ese árbol:
   deja la variable en `warnings` y sigue con la traza.
2. **Nodos de la biblioteca estándar.** La traza incluye posiciones de `_build/libcatala/*` con
   encabezados como `Helper functions`. Se filtran por defecto (`--include-stdlib` los conserva) y
   no cuentan para `stats`.
3. **`if_branching` no dice qué rama se tomó**, solo el valor resultante. Las condiciones sí
   (`branch_condition` con su booleano); emparejar condición y rama por posición sería una
   inferencia y no se hace.
4. **El valor de un `scope_var` es el objeto de salida del *scope*,** no el de la variable suelta.
   Para importes, la fuente buena es `outputs`.
5. **Un *scope* de tests cualifica el sub-*scope*.** El *scope* ejecutado aparece como `value`
   anidado (`{"result": {...}}`); el registro conserva esa forma en lugar de aplanarla.
6. **Una sola ejecución por invocación.** El piloto traza un caso; barajas completas (golden,
   fuzzing) son otro trabajo.
7. **`catala interpret` falla con código 123 si las entradas no son las declaradas.** El registro
   se escribe igual, en estado `error`, con el final de `stderr` y sin salidas que atribuir.

## 8. Pruebas

```bash
LD_LIBRARY_PATH= nix develop --command bash -c '
  clerk start                       # una vez por checkout: prepara _build/libcatala
  python3 -m pytest tests/trace -q
'
```

- `tests/trace/test_trace_contract.py` — 30 pruebas sin compilador: contrato del registro,
  vocabulario de evidencia, estados de regla (incluida la base desplazada), filtrado de la
  biblioteca estándar, privacidad (estricto, intermedios, entradas enmascaradas, `--include-pii`),
  referencia legal y utilidades de posición.
- `tests/trace/test_trace_real_case.py` — 6 pruebas contra Catala 1.3.2: `Test_Art57_Age_0`
  (5.550 €, activa la regla general), `Test_Art57_Age_66` (6.700 €, activa solo `over_65` y
  desplaza la base), entradas que no llegan al registro, *scope* inexistente y `--probe`. Se
  **saltan** si no hay `catala` ni `_build/libcatala`.

Las fixtures de `tests/trace/fixtures/` guardan las rutas como `__ROOT__/…`, así que las pruebas no
dependen del directorio desde el que se lancen y no necesitan el compilador.
