# QFAST19 — reintento de los 9 tests y los 6 fuzz escalados (2026-12-19)

Nota del Integrador. **No es un ADR.** Recoge qué se ha vuelto a medir de los quince escalados de
`auto/staging`, qué defectos técnicos había en el arnés y en la receta de reproducción, y qué
tiene que hacer cada ticket para reintentarse. Ningún caso, umbral ni aserción se ha tocado: el
recuento de casos de abajo es el que sale hoy del código, medido de dos maneras.

Base de la reproducción: `auto/staging` = `a696b15585cff7be2bad0545780f8ec2af1a7b83`
(2026-12-19 22:22 +0100), leída por SSH en **solo lectura** desde `dev-machine`. La cola no se ha
tocado: ni `tasks retry`, ni el estado, ni las ramas. No hay `main`, ni `staging`, ni otra rama
modificada por esta nota.

## 1. Cómo se reproduce (y qué se midió mal antes)

Cada ticket se arma en un `git worktree` temporal sobre esa copia y se borra al terminar. La
receta vive en `patches/qnext19-tests/` (manifiesto) y `scripts/reproduce_escalations.py`:

```sh
nix develop --command python3 scripts/reproduce_escalations.py \
  --manifest patches/qnext19-tests/reproduce.json --all
```

La nota de QNEXT19 publicó como comando de la cola un `clerk build` sin targets y sin
`nix develop`, así que tal cual no se podía ejecutar; el manifiesto fija la base, el parche o las
ramas de cada ticket y **las cifras que la reproducción tiene que dar**, y el script sale con 1
si alguna no cuadra. Esa es la diferencia entre una receta y una transcripción de comandos.

Lo segundo que estaba mal medido es el recuento. El artefacto de Python ejecuta todos los tests
de un fichero en un módulo y **el primer `assert` que falla aborta el resto**; `clerk` cuenta
como fallidos los casos que ni siquiera se han ejecutado. El intérprete de Catala evalúa cada
`scope` de test por separado, así que sus fallidos **sí** son casos. Por eso la cola decía «31
fallidos de 34» en `W2-BI-08` cuando hay **cuatro** casos divergentes.

## 2. Las quince medidas

### 2.1 Los seis `fuzz` (perfil `fast`, `-n 4`)

| Tarea | Módulo | Resultado | Clasificación |
| :--- | :--- | :--- | :--- |
| `W2-IB-01` | `BalearicIslands_scale` | **4 passed** | arnés corregido (`ed32cc7a`, en esta rama y todavía **no** en `main`) |
| `W2-IB-02` | `BalearicIslands_minimum` | **5 passed** | ídem |
| `W2-LR-01` | `LaRioja_scale` | **4 passed** | ídem |
| `W2-LR-02` | `LaRioja_minimum` | **2 passed** | ídem |
| `W5-IP-13` | `Ip_rights_and_options` | **1 passed** (1 *scope* omitido: fronteras de fragmento estatal) | obsoleto: el módulo ya está registrado y construido |
| `W5-IP-15` | `Ip_assessment_regime` | **1 passed** | obsoleto |

Los cuatro autonómicos vuelven a escalar si la copia es `auto/staging` sin el arnés de
`fix/qfix19-fiscal`: la corrección del sorteo no está en staging, y la nota de QNEXT19 midió con
el arnés viejo 43 fallos en las quince comunidades. No es un defecto del modelo ni de estos cuatro
tickets.

### 2.2 Los nueve tests

| Ticket | Puerta `python` (lo que vio la cola) | Casos divergentes (`interpret`) | ¿Cuadra con la cola? |
| :--- | :--- | ---: | :--- |
| `W2-BI-08:oracle` | 31 fallidos de 34 | **4** | sí |
| `W2-BI-10:oracle` | 13 de 32 | **1** | sí |
| `W2-BI-13:oracle` | 5 de 53 | **4** | sí |
| `W5-IP-04:oracle` | 2 de 36 | **2** | sí |
| `W5-IP-08:oracle` | 10 de 30 | **3** | sí |
| `W4-SS-04:oracle` | 7 de 51 | **5** | sí |
| `W4-SS-03:fix2` | 16 de 50 | **2** | sí |
| `W2-LR-11:fix1` | 5 de 54 | **1** | sí |
| `W4-SS-07:oracle` | — | **no reproducible** | la rama del Coder no fusiona (§4.9) |

La cifra de la puerta coincide al caso con la de la cola; la del intérprete es la que dice
cuántos casos hay que decidir. Los dos cocientes son medidas distintas del mismo fichero, no dos
reproducciones.

## 3. Defectos técnicos encontrados y corregidos

### 3.1 El fichero de `fuzz` se saltaba entero (y pedía paquetes de otras oleadas)

La cabecera del fichero generado hacía `pytest.skip(..., allow_module_level=True)` cuando faltaba
`_target/python` con **`lirpf_2026` y `ccaa_2026`**, aunque el fichero solo importara `ip_2026`.
Un módulo saltado no es un test fallido: la puerta salía por 5 («nada ejecutado») con un mensaje
genérico que no decía qué construir, y con un build parcial del paquete correcto tampoco corría.

| Escenario | Antes | Ahora |
| :--- | :--- | :--- |
| Solo `ccaa_2026` construido, fichero de La Rioja | `1 skipped`, exit 5 | **4 passed**, exit 0 |
| Sin `ccaa_2026`, fichero de La Rioja | `1 skipped`, exit 5 | exit 1: «Falta en `_target/python`: ccaa_2026; ejecuta …» |

`tests/fuzzing/_bridge.py` gana `missing_artifacts(packages)` —el runtime y cada paquete ausente,
pedidos solo por el fichero que los usa— y la cabecera lo usa en la recogida. Regresiones:
`scripts/tests/test_generate_ccaa_fuzzing.py` (3 casos, uno de ellos para un fragmento estatal con
`lis_2026`) y `tests/fuzzing/test_shard_collection.py` (1 caso, declarado en los shards `lirpf` e
`isd` como el resto de la recogida). No se retira ninguna aserción: el fichero sigue fuzzeando lo
mismo cuando el artefacto está.

### 3.2 La receta de reproducción

No se podía ejecutar (faltaba `nix develop` y los targets de `clerk build`, y `clerk test` no
acumula `--backend`). Ahora hay manifiesto con cifras esperadas, un script que arma la copia
aislada por ticket y las dos medidas, y el `README.md` de `patches/qnext19-tests/` con la receta
que sí corre. Los cinco parches siguen aplicando con `git apply --check` sobre la copia.

### 3.3 El recuento de fallidos no es el número de casos

No se puede arreglar en `clerk` (vive en el artefacto de Python que genera), así que se arregla en
la medida: la receta mide la puerta y el intérprete, y la matriz de abajo usa la segunda cifra. La
nota de QNEXT19 ya avisaba de que los recuentos eran «los que salen hoy del código»; lo que
faltaba era decir que no son casos.

## 4. Qué le pasa a cada ticket

Los importes entre paréntesis son `real del módulo ≠ esperado por el Oracle`, tal como los imprime
el intérprete.

1. **`W2-BI-08` (4 casos, una sola causa).** El módulo devuelve el bruto y **no aplica el art.
   39.2**: ni resta gastos necesarios y deterioro (párr. 1.º: `$1.000,00 ≠ $750,00`), ni acota el
   neto en `$0` (párr. 2.º: `$1.000,00 ≠ $0,00`), ni conserva el signo del bruto negativo
   (`-$1.000,00 ≠ $0,00`). Casos: `Ordinary_Expenses_And_Deterioration` (L178),
   `Ordinary_Expenses_Exceed_Gross` (L199), `Ordinary_Expenses_Equal_Gross` (L220),
   `Ordinary_Negative_Gross` (L242). Es cálculo del Coder con el texto fijado; no es una duda
   jurídica.
2. **`W2-BI-10` (1 caso).** Art. 42.g) párr. 5.º: el módulo usa el 0,75 de la cuota reinvertida;
   el Oracle pide `0,5 + 0,5 × 0,75 = 0,875` (`$60.000,00 ≠ $70.000,00` en la exención y
   `$20.000,00 ≠ $10.000,00` en la parte gravable, L637-638). **El propio cierre del Oracle lo
   marca como `needs_adr`.**
3. **`W2-BI-13` (4 casos, una sola causa).** El módulo acota en `$0` las aportaciones negativas;
   el Oracle pide no acotarlas y conservar el signo (ADR 052 §1, ADR 003 §1.2.6): `$0,00 ≠
   -$100,00` (L1279), `$0,00 ≠ -$1.000,00` (L1316), `$0,00 ≠ -$100,00` (L1334) y, por la misma
   razón, `$200,00 ≠ $150,00` en el caso que compensa letras (L1297). Es una decisión de modelado,
   no un error de transcripción.
4. **`W2-LR-11` (1 caso).** El suelo del art. 32.16 aplicado al **resultado** (`0,00`) frente a
   por sumando (`$400,00 ≠ $0,00`, L929-930). El comentario del caso cita el art. 32.16 y el
   art. 77.2 LIRPF. Decisión del Planner.
5. **`W4-SS-03` (2 casos).** Deducción por gastos genéricos sobre base negativa: el módulo publica
   la deducción con signo (`-$70,00 ≠ $0,00` y `-$30,00 ≠ $0,00`, L789 y L803) y el neto
   `-$930,00 ≠ -$1.000,00` (L790, L804). Es la duda que el propio `fix2` escala en su cierre.
6. **`W4-SS-04` (5 casos, una sola causa).** El módulo aplica **solo la aportación obrera**: con
   base `$1.000,00` da `[$47,00; $2,00; $0,40]` donde el Oracle pide `[$283,00; $9,00; $1,00]`,
   que son los tipos totales (`23,6 + 4,7 = 28,3 %`, `0,7 + 0,2 = 0,9 %`, `0,06 + 0,04 = 0,1 %`).
   Los cinco casos se explican con esa única diferencia (L1300-1400), incluidos el de base de un
   céntimo y el del redondeo único. El Oracle lo razona con el art. 308.1.b) y ADR 028 §1.2.
7. **`W5-IP-04` (2 casos).** Los dos que el cierre del Oracle ya marca con `needs_adr: true`: la
   dirección ejercida por un familiar del grupo (art. 4.8.Dos.c, párr. 3; `false ≠ true` y
   `$0,00 ≠ $300.000,00`, L1473-1475) y una remuneración positiva sobre una totalidad nula
   (divisor cero, ADR 003 §3.e.4; `true ≠ false` y `$300.000,00 ≠ $0,00`, L1516-1517).
8. **`W5-IP-08` (3 casos).** Art. 11: el módulo suma la diferencia contable **y** el valor del
   art. 10, así que cuenta el inmueble afecto dos veces (`$500.000,00 ≠ $250.000,00` L848;
   `$520.000,00 ≠ $320.000,00` L908; `-$100.000,00 ≠ -$50.000,00` L1040). El párrafo 2 sustituye
   la magnitud contable, no la suma.
9. **`W4-SS-07` (bloqueante, no medible).** Las ramas del Coder y del Oracle **no fusionan** con
   la copia: tres conflictos con la del Coder (`ss_autonomo_societario.catala_en.md`, su test y
   el cierre del rol) y dos con la del Oracle. El fichero del Oracle cita la congelación
   `2cdb405d…`; el fragmento `docs/wave4_backlog/cotizaciones.json` declara hoy `96ff8337…`. El
   `53 de 53` de la cola se midió el 13-12 sobre una base en la que la fusión entraba. Primero el
   Planner fija la congelación y después el Coder rebasa; sin eso, medir es inventar.

## 5. Matriz de reintento por ticket

| Ticket | Tarea | Estado tras QFAST19 | Acción de reintento | Bloqueo |
| :--- | :--- | :--- | :--- | :--- |
| `W2-IB-01` | `fuzz` | verde con el arnés | reencolar cuando el arnés esté en staging | — |
| `W2-IB-02` | `fuzz` | verde | ídem | — |
| `W2-LR-01` | `fuzz` | verde | ídem | — |
| `W2-LR-02` | `fuzz` | verde | ídem | — |
| `W5-IP-13` | `fuzz` | verde | reencolar ya: no hace falta cambio de código | — |
| `W5-IP-15` | `fuzz` | verde | reencolar ya | — |
| `W2-BI-08` | `oracle` | 4 casos, cálculo | reencolar al `coder` con el art. 39.2 y el caso por caso | Coder |
| `W2-BI-10` | `oracle` | 1 caso | ADR del art. 42.g) párr. 5.º; después reencolar | ADR (`needs_adr`) |
| `W2-BI-13` | `oracle` | 4 casos, modelado | decidir si se acota en `0` (ADR 052 §1); después reencolar | Planner/ADR |
| `W2-LR-11` | `fix1` | 1 caso | decidir el suelo del art. 32.16; después reencolar | Planner |
| `W4-SS-03` | `fix2` | 2 casos | decidir la deducción con signo; después reencolar | Planner/ADR |
| `W4-SS-04` | `oracle` | 5 casos, una causa | reencolar al `coder` con el tipo total del art. 308.1.b) | Coder + Auditor |
| `W5-IP-04` | `oracle` | 2 casos | ADR de las dos dudas; después reencolar | ADR (`needs_adr`) |
| `W5-IP-08` | `oracle` | 3 casos | reencolar al `coder` con el art. 11 párr. 2 | Coder + Planner |
| `W4-SS-07` | `oracle` | no fusiona | fijar la congelación y rebasar la rama; después medir | Planner |

Ninguno se cierra en esta rama: reproducir un escalado no es validarlo.

## 6. Límites de esta nota

- Backends `python` (la puerta de la cola) e `interpret` (los casos). **No** se han vuelto a
  correr `ocaml` ni `c`; la cola informó los mismos recuentos de puerta en los tres.
- Perfil `QUOD_FUZZ_PROFILE=fast` (200 ejemplos) y `pytest -n 4`; `default` (10.000), `ci` y
  `-n auto` no se han ejecutado (presión de memoria).
- No se ha ejecutado el piloto completo, ni `clerk typecheck` global sobre la copia de staging, ni
  `check_repo.py` sobre ella. Los quince se miden con `clerk test` del fichero del ticket.
- No se ha decidido qué lectura es la correcta en ningún caso: la nota dice qué mide cada uno y a
  quién le toca. Ningún ADR se ratifica aquí.
- La copia es la de las 22:22 del 19-12. Si staging avanza, el manifiesto puede no cuadrar; el
  script sale con 1 y las cifras de §2.2 hay que volver a medirlas.

## 7. Qué se ha tocado en esta rama

- `scripts/generate_ccaa_fuzzing.py` y `tests/fuzzing/_bridge.py`: el artefacto ausente se ve en
  la recogida, con el paquete correcto y un mensaje que dice qué construir.
- `scripts/tests/test_generate_ccaa_fuzzing.py`, `scripts/tests/test_reproduce_escalations.py`,
  `tests/fuzzing/test_shard_collection.py`, `tests/fuzzing/conftest.py`: las regresiones.
- `scripts/reproduce_escalations.py`, `patches/qnext19-tests/reproduce.json` y
  `patches/qnext19-tests/README.md`: la receta.
- `docs/reports/qnext19_escalations_20261219.md`: una línea que apunta a la receta corregida.
