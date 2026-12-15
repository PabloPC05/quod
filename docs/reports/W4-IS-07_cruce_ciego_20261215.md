# W4-IS-07 (r5) — cruce ciego de los dos roles y revisión independiente

Informe del Integrador sobre el ticket `W4-IS-07` del fragmento
`docs/wave4_backlog/sociedades.json`. Fecha del trabajo: 2026-12-15.

## 0. Resumen en una tabla

| Pregunta | Respuesta |
| :--- | :--- |
| ¿Se recuperaron los dos commits de rol? | Sí, los dos, sin reescribirlos y sin revertir #54 ni #55 |
| ¿El cruce ciego de los 98 casos originales pasa? | Sí: 44 del Coder y 54 del Oracle, en `interpret`, `ocaml`, `python` y `c` |
| ¿La revisión independiente encontró desfases? | Sí, un defecto material: la materialidad del ordinal 2.º se decidía por fecha y no por período impositivo |
| ¿Se cambió el Oracle para ponerlo en verde? | No. El fichero del Oracle no se ha tocado |
| ¿Se corrigió el defecto? | Sí, por el rol Coder en hijo aislado; el Oracle no vio su código |
| ¿Los 98 casos originales siguen pasando tras la corrección? | Sí, y el Coder añade 3 casos de la frontera corregida (47 en total) |
| ¿El módulo queda auditado o validado? | **No.** Sigue `pendiente`, sin auditoría independiente, sin golden AEAT y sin fuzzing |
| ¿Se tocó `launch`, la cola, el pool o `engine/`? | No |

Base: `origin/main` en `a8471d189579f606676cf858261023f6b9434df8` (descendiente comprobado de la
base pedida `a8471d18`, que ya trae #31, #54 y #55).

Commits de rol recuperados, con su identidad original intacta:

| Rol | Commit | Rama | Contenido |
| :--- | :--- | :--- | :--- |
| Coder (#51) | `bd4d8e500ba91953196acc4333de0e9586fa548b` | `pazos/pazos-is07-coder-20261215` | Módulo y 44 pruebas propias |
| Oracle (#48) | `7d46fff966c8eb12edf9815dd4ceee877b6ab840` | `pazos/pazos-is07-oracle-20261215` | 54 escenarios ciegos y su cierre |

Los dos comparten el padre `f65583416c9bafbf475933447e632c4f1f9a8518`, que es ancestro de
`a8471d18`, así que la fusión es limpia. Huella de la `catala-metadata` congelada:
`81f6cd09e788203e7ce8c1c001fe8010c97f39f3689a6a2d1086a5f8af4d7c89` (coincide con la que declara el
ticket en `docs/wave4_backlog/sociedades.json`, verificada como SHA-256 del texto). Revisiones
citadas en el encargo: `6356625298` y `6356625877`; no son resolubles por la API de GitHub desde este
entorno, así que se citan como referencia y **no** se les atribuye contenido.

## 1. Qué se recuperó y con qué alcance

Merges con `--no-ff` sobre la base, que es lo que conserva los SHA y la autoría de los dos roles
(reescribirlos con `cherry-pick` habría perdido la trazabilidad de la tanda):

| Commit de fusión | Qué entra |
| :--- | :--- |
| `5236f779` | Coder #51 |
| `d3aea436` | Oracle #48 |
| `ab102bf0` | Corrección del defecto por el rol Coder (ver §4) |

Alcance del diff completo contra `a8471d18` — solo los ficheros del ticket:

```
 docs/ticket_reports/W4-IS-07__coder.json                            |  164 +
 docs/ticket_reports/W4-IS-07__oracle.json                           |  135 +
 src/lis/2026/lis_taxable_base.catala_en.md                          |  511 +
 src/lis/tests/test_lis_taxable_base.catala_en.md                    | 1293 +
 src/lis/tests/test_lis_taxable_base_oracle.catala_en.md             | 1845 +
 5 files changed, 3945 insertions(+), 3 deletions(-)
```

`git diff a8471d18 HEAD -- src/iva docs/AUDIT_W4-IVA-01_2026-12-15.md docs/ADR` está vacío: #54
(IVA-01) y #55 (PF-03) siguen como estaban. Ningún otro módulo se toca.

El bloque ```` ```catala-metadata ```` del módulo es byte a byte el congelado, comparado
programáticamente contra `HEAD` y contra el texto del backlog, con la huella declarada. No se
renombró ningún campo ni se reordenó ninguna salida.

## 2. Cruce ciego de los 98 casos originales

```
python3 scripts/cross_check_wave2.py W4-IS-07 \
  --coder-branch pazos/pazos-is07-coder-20261215 \
  --oracle-branch pazos/pazos-is07-oracle-20261215 \
  --base origin/main --json
```

Resultado real, sobre los commits de rol **antes** de la corrección:

| Backend | Coder | Oracle | `typecheck` | Salida |
| :--- | :--- | :--- | :--- | :--- |
| `interpret` | 44 / 0 | 54 / 0 | — | Ejecutado aparte, ver nota |
| `ocaml` | 44 / 0 | 54 / 0 | ok | `ok: true` |
| `python` | 44 / 0 | 54 / 0 | ok | `ok: true` |
| `c` | 44 / 0 | 54 / 0 | ok | `ok: true` |

`boundaries.problems` vacío: las fronteras `$0` y `1 año` y las cuatro clases de entrada del ticket
están cubiertas en los dos ficheros. Ningún backend devolvió `total == 0`, que el script trata como
rojo.

**Nota sobre `interpret`.** `clerk test` admite `interpret`, pero la tupla `BACKENDS` de
`cross_check_wave2.py` solo valida `ocaml`, `python` y `c`, y con `--backends interpret,…` el script
sale con «Backend desconocido». No he modificado el script compartido: el backend `interpret` se
ejecutó con `clerk test --backend interpret` sobre el mismo árbol fusionado (base + las dos ramas),
que es exactamente el árbol que arma el cruce. Los recuentos de arriba son los que imprimió `clerk`,
no una deducción.

## 3. Revisión independiente: 21 casos calculados desde el BOE

Después del cruce, y sin leer el fichero de tests de ninguno de los dos roles, escribí 21 casos con
las cifras calculadas a mano desde `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (arts. 10.1, 10.3,
11.3.1.º y 11.4) y desde las declaraciones de tipo del contrato congelado. Se ejecutaron como fichero
temporal dentro de `src/lis/tests/` y se borraron del árbol antes del commit; quedan copiados, como
evidencia reproducible, en
[`docs/reports/W4-IS-07_revision_independiente_casos_20261215.catala_en.md`](W4-IS-07_revision_independiente_casos_20261215.catala_en.md).

| Área que pedía el encargo | Casos | Resultado |
| :--- | :--- | :--- |
| Calendarios cero (divisor cero, lista vacía, cobros exigibles cero) | R3, R15b | Conforme: `NotADeferredPriceOperation` sin importe; y renta del período `$0.00` con la renta pendiente intacta cuando no vence nada |
| Cierres consecutivos | R8, R12 | Conforme: cierre anterior igual al actual da `DeferredPriceInputsIncoherent` / `ImputationDatesIncoherent`, sin cifra |
| Pruebas de tributación inferior | R9, R10, R11 | Conforme en los tres: cuotas iguales aplican la excepción, cuota inferior la rechaza y evidencia incompleta deja `Absent` |
| Fechas incoherentes | R12 | Conforme |
| Eventos anticipados (art. 11.4 ¶3) | R7, R7b | Conforme: toda la renta pendiente en el período del suceso y cero después |
| Ajuste contable (delta) | R5, R6, R16, R17 | Conforme: renta ≠ contraprestación, delta con su signo y serie que suma cero |
| Conservación | R6, R7, R7b, R17 | Conforme con dos, tres y cuatro plazos y con anticipo total |
| Base imponible (art. 10.1/10.3) | R1, R2, R2b | Conforme, incluida la base negativa conservada y las fronteras `$0.00` / `$0.01` |
| Corte del año | R4, R4b, R15 | Conforme: aniversario exacto no es operación a plazos, un día más sí, y el 29 de febrero redondea a fin de mes |

19 de 21 pasaron a la primera y **2 fallaron**:

```
Test_Review_IS07_R13_Mismo_Periodo_Sin_Evidencia
  Assertion failed: ImputationEvidenceIncomplete ≠ ImputationDetermined
  Assertion failed: Absent ≠ Present content LisAccountingImputationDetermination { … }

Test_Review_IS07_R14_Ingreso_Mismo_Periodo
  Assertion failed: ImputationEvidenceIncomplete ≠ ImputationDetermined
  Assertion failed: Absent ≠ Present content LisAccountingImputationDetermination { … }
```

Honestidad sobre el método: otros dos casos fallaron por **errores míos de aritmética** (R15b y R17;
conté un plazo de menos y esperé una renta que el módulo calculaba bien). Los corregí a lo que dice el
BOE y entonces pasaron. El módulo me corrigió a mí, no al contrario.

### 3.1 El defecto, con la fuente

`exception_is_material` decidía la materialidad del par asimétrico comparando **fechas**
(`accounting_record_date > accrual_date` / `<`). El texto fijado compara **períodos impositivos**:

> «Los ingresos y los gastos imputados contablemente en la cuenta de pérdidas y ganancias o en una
> cuenta de reservas **en un período impositivo distinto** de aquel en el que proceda su imputación
> temporal […] No obstante, tratándose de **gastos imputados contablemente en dichas cuentas en un
> período impositivo posterior** a aquel en el que proceda su imputación temporal o de **ingresos
> imputados en las mismas en un período impositivo anterior** […]»
> — art. 11.3.1.º, párrafo segundo, `sources/lis_27_2014/2026/BOE-A-2014-12328.md:410`

ADR 038 §17.9 punto 3 lo fija en los mismos términos («gasto contabilizado en un **período** posterior
al del devengo o ingreso contabilizado en uno anterior»), y el comentario congelado de
`affected_period_ends` también. Es decir: el código se apartaba del contrato que decía respetar, no al
revés.

Consecuencia, y por eso el defecto es material y no cosmético: cuando el devengo y el registro
contable caen **los dos dentro del período que se calcula** —el caso ordinario de un gasto devengado
en marzo y contabilizado en noviembre del mismo ejercicio— el módulo declaraba material el par,
exigía la prueba de cuotas de **dos** períodos afectados y devolvía `ImputationEvidenceIncomplete`
con `determination` `Absent`. El llamador no podía satisfacerlo: declarar el mismo período dos veces
rompe `affected_periods_are_distinct`, y declarando uno solo no se cumple «al menos dos» (§17.9.2).
Un bloqueo estructural sobre el caso normal, que además contradice la decisión 11 que el propio Coder
había escrito en su cierre.

Que el cruce saliera verde no lo absuelve: **la cobertura del Oracle no incluye ningún par material
con las dos fechas dentro del mismo período**. Sus únicos casos con un solo período afectado son
`Reserve_With_Norm`, `Reserve_Without_Norm`, `Expense_Not_Recorded`, `Freely_Depreciable_Exception`,
`Zero_Amount`, `One_Cent_Amount`, `Dates_Incoherent` e `Item_In_Previous_Period`, y en todos ellos la
excepción no es material por otra razón. Es un hueco de cobertura del Oracle, no un esperado erróneo:
por eso no se ha tocado su fichero.

## 4. Corrección por el rol Coder y verificación

El defecto se entregó al rol que debía corregirlo (rol 2, Catala Coder), en hijo aislado y **solo con
el defecto y los invariantes**: no se le pasaron los esperados del Oracle ni su fichero, y el Oracle no
vio el código del Coder en ningún momento. La corrección añade la guarda del mismo período a las dos
direcciones asimétricas, con la cita del texto en el comentario, y **no** toca el bloque congelado ni
ninguna otra semántica (`ImputationEvidenceIncomplete`, `ProvenLowerTaxation`, `ProofNotAvailable` y
`ExpenseNotDeductible` siguen igual; los otros dos scopes no se tocan).

Verificación final, ejecutada por el Integrador sobre el árbol definitivo:

| Backend | Coder (44 originales + 3 nuevas) | Oracle (54, intactas) | Revisión independiente (21) |
| :--- | :--- | :--- | :--- |
| `interpret` | 47 / 0 | 54 / 0 | 21 / 0 |
| `ocaml` | 47 / 0 | 54 / 0 | 21 / 0 |
| `python` | 47 / 0 | 54 / 0 | 21 / 0 |
| `c` | 47 / 0 | 54 / 0 | 21 / 0 |

Cruce ciego repetido con la corrección dentro de la rama del Coder
(`is07-coder-fix` = #51 + corrección) y el Oracle original: `ok: true`, `typecheck` ok,
`boundaries.problems` vacío, y los seis recuentos de 47 y 54 en verde. Esa rama es local y de
evidencia: se reproduce con `git branch -f is07-coder-fix bd4d8e50` y
`git cherry-pick ab102bf0`, que es exactamente lo que se ejecutó.

Puertas del repositorio sobre el árbol final:

| Puerta | Resultado |
| :--- | :--- |
| `clerk typecheck` (global) | `Typechecking successful!` |
| `python3 scripts/check_repo.py` | OK, 58 avisos, todos preexistentes y ajenos a este ticket |
| `python3 scripts/collect_reports.py --strict` | OK: 799 informes, 0 errores, 0 avisos, 0 dudas `alta`, 0 `needs_adr` |

Los 44 casos originales del Coder y las 54 del Oracle siguen pasando sin haber sido editados: el
`git diff` de los dos ficheros de tests del Oracle es vacío respecto de `7d46fff9`.

## 5. Lo que queda abierto

1. **Resto de la misma clase, en un rincón.** Si el devengo y el registro contable caen **los dos
   fuera** del período que se calcula, el scope solo conoce los dos cierres del período que calcula y
   no puede afirmar si esas dos fechas están en el mismo período anterior o en dos distintos. Ahí
   conserva la comparación por fechas y puede publicar `ImputationEvidenceIncomplete` / `Absent`
   donde la calificación (`ImputedInAnotherPeriod`, `$0.00`) sería la misma. Cerrarlo exige un dato
   más en el contrato —el cierre del período vecino—, que es decisión del Planner sobre la metadata
   congelada y no una lectura legal nueva. Está registrado como duda de severidad `media` con
   `needs_adr: false` en el cierre del Coder, con el razonamiento de que ADR 038 §17.9 ya fija la
   lectura y lo que falta es un campo, no un ADR. **Mi posición como Integrador**: de acuerdo en que
   no es un ADR nuevo, y por eso la puerta estricta pasa; pero es un bloqueo para cualquier
   declaración futura de validación y quien lo cierre es el Planner. Si el Planner considera que sí
   exige enmienda del ADR, la duda tiene que pasar a `needs_adr: true` y la puerta estricta fallará:
   eso es lo correcto y no se ha ocultado.
2. **Sin auditoría independiente.** No hay revisión del rol 3 sobre este módulo. El cierre del Coder
   lo firma el mismo agente que corrigió el módulo, así que no cuenta como auditoría.
3. **Sin golden AEAT ni fuzzing.** No hay casos del Manual Práctico ni de Renta WEB Open, ni ejecución
   de `tests/fuzzing/` sobre este módulo. Por tanto no hay `validado_aeat` y la fila de
   `docs/COVERAGE.md` sigue en `pendiente`.
4. **Exclusiones que siguen siendo del contrato, no de la implementación.** O-1 (componente
   financiero), O-2 (medición del «importe no integrado» y deterioro), O-3 (opción por el devengo) y
   O-4 (anticipo parcial) devuelven estado no determinista por diseño; el art. 11.5 y 11.6 son de
   `W4-IS-11`, bloqueado por D-11 a D-13. `W4-IS-10` e `W4-IS-11` siguen bloqueados.
5. **`launch: false` no se ha tocado**, ni la cola, ni el pool, ni `PLAN.md`, ni el scheduler.

## 6. Lo que este informe no afirma

Que el módulo esté auditado, validado, listo para AEAT o cerrado como base certificada. Una
implementación determinista cuyos tests pasan **no** es una base completa certificada: el propio
contrato deja la base sin cifra mientras el agregado de correcciones de W4-IS-01, 03 y 04 no esté
certificado completo y la compensación de W4-IS-05 no traiga su límite acreditado. Todo lo que se
afirma aquí está ejecutado; lo que no se pudo ejecutar se dice.
