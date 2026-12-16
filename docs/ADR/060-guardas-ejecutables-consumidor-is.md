# ADR-060: guardas ejecutables del consumidor de los arts. 15 y 26 — lista completa acreditada, auxiliares por clase y dominio determinista sin prorrata

- **Fecha:** 2026-12-15
- **Estado:** **Propuesta de guarda, no recongelado.** Lo motivan dos revisiones que no aprueban sus PR:
  `6361329017` de la PR #81 («revisar magnitudes auxiliares por clase (prior increases, indemnización,
  etc.) y acreditar ausencia de reversión de todos los gastos, no solo valor razonable; lista vacía
  acreditada debe distinguir no hay gastos de falta de datos, no forzar gasto positivo ficticio») y
  `6361329421` de la PR #82 («separar alcance determinista —un solo saldo o compensación total/nula;
  otros casos con asignación acreditada si existe contrato— de controversia explícitamente bloqueada,
  sin bajar severidad ni borrar evidencia»). **No valida nada ante la AEAT**, **no cierra D-11 a D-13 ni
  D-14** y **no convierte `W4-IS-03` ni `W4-IS-05` en tickets auditados**: las dos filas siguen en
  `pendiente`.
- **Ámbito:** dos módulos de guarda nuevos, sus cuatro ficheros de prueba y su registro en `clerk.toml` y
  `docs/COVERAGE.md`:
  - `src/lis/2026/lis_non_deductible_consumer_gate.catala_en.md` (`Lis_non_deductible_consumer_gate`),
    que envuelve los dos `scope` de `Lis_non_deductible_expenses` (`W4-IS-03`).
  - `src/lis/2026/lis_loss_offset_domain_gate.catala_en.md` (`Lis_loss_offset_domain_gate`), que
    envuelve `LisLossOffset` (`W4-IS-05`).
- **Lo que este ADR no toca:** la `catala-metadata` de `W4-IS-03` ni la de `W4-IS-05`, el fragmento
  `docs/wave4_backlog/sociedades.json`, `docs/ADR/059` ni la rama de la PR #82, `Lis_taxable_base`
  (`W4-IS-07`), `Lis_non_deductible_expense_reversal` (`W4-IS-11`, ADR 039), `Lis_gross_tax`,
  `Lis_net_tax`, `engine/`, el art. 25 y la ruta de transmisión.
- **Fuentes:**
  - LIS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIS_27_2014`:
    `sources/lis_27_2014/2026/BOE-A-2014-12328.md`, commit
    `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`; art. 15.e), párrafo tercero, en la línea 688; art. 15.i)
    en las líneas 700 a 704; art. 15.l) en la 716; art. 11.3.1.º en la 406; art. 26.1 a 26.5 en las
    líneas 1480 a 1512.
  - `docs/ADR/039-propuesta-techo-y-reversion.md` §1, §2 y §3 (reversión de los arts. 11.5 y 11.6 y techo
    del 1 por ciento con cifra de negocios negativa: dudas D-11 a D-13).
  - `docs/ADR/025-arbitraje-sociedades-is04-is05.md` §2.1 y **§2.4.3** (orden de imputación dentro de un
    mismo ejercicio, que este ADR **no** arbitra) y §2.5.
  - `docs/ADR/028` §7.1 y §7.2 (letra i) fuera del enumerado; letra l) deducible hasta el incremento
    previo).
  - `docs/ADR/003` §3.d (redondeo único), §3.e.2 (proporción acotada) y §4.1 (suelo de `$0`).

## 1. El defecto que las dos revisiones señalan

La PR #81 entregó una guarda correcta en su forma —`scope` separado, salida `optional`, cuatro hechos
acreditados— pero con tres huecos de contrato:

1. deducía «hay gasto del período» de que la suma de la lista fuera positiva, de modo que una lista
   vacía **acreditada** y una lista vacía **desconocida** producían el mismo `Absent`, y la única forma de
   publicar una cifra con la lista vacía era inventar un gasto positivo;
2. llamaba `fair_value_reversal_absent` al hecho de la ausencia de reversión, con lo que solo cubría la
   letra l) y dejaba fuera cualquier otra vuelta de un gasto del art. 15 o de un incremento previo;
3. no exigía nada sobre las magnitudes auxiliares de cada clase: el incremento previo de la letra l), la
   cuantía obligatoria del Estatuto y las cantidades del grupo de la letra i) viajaban como datos sin
   guarda, y un negativo en cualquiera de ellos se acotaba en `$0` en vez de rechazarse.

La PR #82 entregó el dominio estrecho del art. 26 con una sola condición —«una base por ejercicio y
ninguna cantidad negativa»— y con eso dejó fuera de la duda un caso que sí es controvertido: con **dos
ejercicios distintos y una compensación parcial**, imputar primero la base más antigua y repartir por orden
de lista dan saldos por ejercicio distintos, con la misma suma. La unicidad de año no basta, y el contraejemplo
de la D-14 no se agota en el mismo ejercicio.

## 2. Decisión 1 — la completitud de la lista es un hecho acreditado

`expenses_list_accredited` y `severance_list_accredited` son entradas de la guarda con los tres estados de
`LisConsumerAccreditation`:

| Estado | Significado | Lista vacía | Lista con partidas |
| :--- | :--- | :--- | :--- |
| `Accredited` | la lista es el conjunto completo del período y no falta ningún gasto | `Present` con `$0.00` y `$0.00` | `Present` con las cuantías |
| `NotAccredited` | el llamador sabe que faltan gastos | `Absent` | `Absent` |
| `Unknown` | el llamador no sabe si faltan | `Absent` | `Absent` |

Una lista vacía acreditada es «el período no tiene gastos del art. 15» y publica ceros; una lista vacía
desconocida es «faltan datos» y no publica nada. La guarda **no rellena** la lista con un gasto ficticio
para esquivar su propio hueco, y deja de exigir un total positivo: el cero acreditado es una cifra y el
hueco sin acreditar no lo es.

## 3. Decisión 2 — «no excluido» no es «deducible»

Las dos cuantías del bloque se llaman `expenses_not_excluded_by_article_15` y
`expenses_excluded_by_article_15`, y el hecho `general_deductibility_requirements_accredited` cubre lo que
el art. 15 no comprueba: la inscripción contable del art. 11.3.1.º, la calificación de la LSC y la
correlación con los ingresos. La guarda no dice «deducible» en ningún nombre ni en ninguna aserción.

## 4. Decisión 3 — las magnitudes auxiliares se exigen por clase y no se reconstruyen

| Magnitud auxiliar | Entrada | Qué hace la guarda |
| :--- | :--- | :--- |
| Incremento previo de valor de la letra l) | `LisExpenseItem.prior_increase_in_taxable_base` | exige que no sea negativo y deja el reparto del ADR 028 §7.2 al módulo del art. 15 |
| Cuantía obligatoria del Estatuto, ordinal 2.º | `mandatory_employment_statute_amount` y su acreditación | exige que conste y que no sea negativa; no supone el millón como sustituto |
| Cantidades satisfechas por otras entidades del grupo, párrafo final | `group_payments_included_accredited` | exige que ya estén computadas en cada importe por perceptor |
| Límite del 1 por ciento | `net_turnover_amount` y su acreditación | exige cifra determinada y no negativa |
| Ausencia de reversión de **todos** los gastos | `no_expense_reversal_accredited` | cubre la letra l), la vuelta de cualquier gasto del art. 15 y el incremento previo; el reparto del art. 11.5 sigue en `W4-IS-11` |

Ninguna de las tres primeras se calcula: ni el Estatuto ni las cuentas del grupo están fijados en
`sources/` y el reparto de la reversión no está modelado (ADR 039 §3). Pedirlas acreditadas es la única
forma de no inventarlas, y un negativo en cualquiera de ellas deja la salida en `Absent` en vez de publicar
una cifra acotada en `$0`.

## 5. Decisión 4 — el dominio determinista del art. 26 es el de los casos en que el orden no puede cambiar el saldo

`Lis_loss_offset_domain_gate` publica el bloque del art. 26 solo en uno de estos cuatro supuestos:

1. **Un solo saldo pendiente.** No hay alternativa de orden ni de prorrata: el saldo es la resta exacta.
2. **Compensación nula** (`applied_loss_offset = $0.00`). No hay reparto que hacer y los saldos vuelven tal
   como entraron. Es el caso ordinario y **no se bloquea**: sin bases negativas acreditadas, o sin renta
   positiva, no hay nada que acreditar.
3. **Compensación total** (`applied_loss_offset = saldo pendiente total`). Todos los ejercicios quedan a
   `$0.00`, cualquiera que sea el orden o la prorrata.
4. **Reparto acreditado por el llamador** (`per_year_applied` con `Accredited`). La guarda lo valida —cubre
   cada ejercicio de la lista exactamente una vez, suma exactamente el importe compensado, no es negativo y
   no excede el saldo de su ejercicio— y publica saldo menos importe imputado. No lo sustituye por la
   prorrata del módulo. La r3 de la guarda (corrección de la revisión de la PR #83) añade dos condiciones a
   esta rama: **ningún saldo de entrada negativo** (la lista no es un conjunto de saldos si alguna entrada lo
   es) y **ningún ejercicio de generación repetido**, porque el reparto acreditado es por ejercicio y no fija
   el saldo de cada entrada de un mismo año (§9). No exige que los ejercicios anteriores estén consumidos:
   imputar al ejercicio más moderno es una lectura del art. 26.1 que el llamador puede acreditar y la guarda
   no arbitra el orden (§9.3).

Fuera de esos cuatro supuestos, `outcome` es `Absent`. Quedan expresamente bloqueados, entre otros:

- dos ejercicios distintos con compensación parcial sin reparto acreditado (el caso que la r2 de la PR #82
  dejaba pasar por unicidad de año);
- dos entradas del mismo ejercicio de generación con compensación parcial, **también con reparto acreditado**:
  el reparto cubre el año una sola vez y no dice cuánto se imputa a cada entrada (§9);
- cualquier saldo negativo de entrada, en el dominio determinista y en la rama del reparto acreditado (§9.2),
  y un reparto que no suma, que no cubre un ejercicio, que excede su saldo o que imputa a un ejercicio que no
  está en la lista.

### 5 bis. La duda D-14 y su contraejemplo se conservan

Este ADR **no** arbitra el orden de imputación del art. 26.1, **no** aprueba la prorrata por conservar la
suma y **no** cambia ninguna severidad. La duda D-14 sigue con severidad `alta` y `needs_adr: true` en el
fragmento de la PR #82, y los dos contraejemplos se conservan como **rechazo** en el fichero de pruebas del
Coder:

- dos bases de `$400,000.00` del mismo ejercicio con `$400,000.00` compensados: la prorrata deja
  `$200,000.00`/`$200,000.00` y el orden deja `$0.00`/`$400,000.00`, y las dos conservan la suma;
- tres entradas de un céntimo del mismo ejercicio con dos céntimos compensados: la prorrata redondea cada
  entrada a `$0.00` y el orden concentra el céntimo en la última.

El fichero del Coder los asevera como `Absent` con el cálculo a la vista, y `Test_W4IS05GATE_Dos_Ejercicios_
Parcial_Sin_Reparto` asevera como `Absent` el caso de dos años distintos con parcial. Ninguna aserción usa
uno de los dos repartos como esperado.

## 6. Consumidores y forma del bloqueo

- **`W4-IS-03` y `W4-IS-05` no cambian de contrato.** Las guardas envuelven sus `scope` y no reescriben su
  `catala-metadata`; el fragmento del Planner no se toca y no hay recongelado. Un consumidor que hoy llame a
  `Lis_non_deductible_expenses` o a `LisLossOffset` directamente sigue compilando; el que quiera la cifra
  con la guarda tiene que abrir el `optional` de la guarda y acreditar los hechos, y ese es todo el bloqueo.
- **`Lis_taxable_base`, `Lis_gross_tax` y `Lis_net_tax` no se tocan.** No invocan las guardas ni leen sus
  salidas; `engine/vertical_ports.py` tampoco.
- **`W4-IS-11` sigue siendo el dueño de la reversión.** La guarda exige su ausencia acreditada y no modela
  el reparto del art. 11.5.

## 7. Lo que este ADR no decide

- No cierra D-11 a D-13 (reversión y techo del 1 por ciento con cifra negativa) ni D-14 (orden y prorrata).
- No recongela `W4-IS-03` ni `W4-IS-05`, ni cambia el estado de sus filas en `docs/COVERAGE.md`.
- No fija el reparto del art. 11.5, ni la composición de la base imponible del art. 10, ni la cuota íntegra
  o líquida.
- No declara ninguna fila `auditado` ni `validado_aeat`, no hay golden AEAT ni fuzzing sobre las guardas.

## 8. Evidencia

Ejecutada en este worktree con Catala 1.3.2 y una plaza de `scripts/clerk_slot.sh`, sobre la rama
`pazos/is-guardas-ejecutables-20261215` (`origin/main` `6a076f2ffcbe2ed5121dc0840d36d3fdd8596275`):

| Comprobación | Resultado |
| :--- | :--- |
| `clerk typecheck` | rc=0, «Typechecking successful» |
| `clerk test lis_2026` (interpret) | rc=0, **925/925** |
| `clerk test --backend ocaml lis_2026` | rc=0, **925/925** |
| `clerk test --backend python lis_2026` | rc=0, **925/925** |
| `clerk test --backend c lis_2026` | rc=0, **925/925** |
| `python3 scripts/check_repo.py` | rc=0 (58 avisos, ninguno de estos ficheros) |
| `python3 scripts/check_legal_text.py --file …` (los dos módulos) | rc=0, 0 avisos |
| `python3 scripts/generate_symbol_index.py` | rc=0, 355 módulos / 966 símbolos |

Casos: **40 del Coder** (`test_lis_non_deductible_consumer_gate.catala_en.md`, 23, y
`test_lis_loss_offset_domain_gate.catala_en.md`, 17) y **59 del Oracle independiente**
(`…_oracle.catala_en.md`, 30 y 29). El Oracle se escribió a ciegas, sin leer estos módulos ni los tests del
Coder, desde el texto fijado y la `catala-metadata` de este ADR; el cruce de las dos ramas da 925/925 en los
cuatro backends sin ajustar una sola expectativa. La ejecución antes de incorporar el Oracle daba 866/866, de
modo que los 59 casos del Oracle son exactamente los que añade el cruce.

Dudas del Oracle que este ADR **no** resuelve y que se dejan anotadas para el Planner: si el millón del art.
26.1, párrafo tercero, queda entero para el tramo ordinario o se minora con las bases compensadas por quitas;
que el modelo del art. 26.4 no representa las circunstancias c) 2.º (actividad diferente o adicional) ni
c) 4.º (baja en el índice de entidades); y que el art. 26.5 no filtra los saldos de más de diez años.
Ninguna de las tres se usa en una aserción: las tres quedan como duda y ninguna fila se declara auditada.

Lo que esta evidencia **no** acredita: no hay golden AEAT ni fuzzing sobre las guardas, no hay auditor
independiente de estos dos módulos y no se ha tocado la fila `pendiente` de `W4-IS-03` ni la de `W4-IS-05`.


## 9. Corrección de la revisión de la PR #83 (r3 de la guarda del art. 26)

Esta sección es una **corrección**, no una entrega nueva: no cambia la `catala-metadata` de `W4-IS-05` ni la
de `W4-IS-03`, no toca el fragmento del Planner ni las filas de `docs/COVERAGE.md` (siguen `pendiente`), no
reabre D-11 a D-13 y **no resuelve D-14**: el orden y la prorrata del art. 26.1 siguen sin arbitrar y con la
misma severidad en el fragmento de la PR #82. Solo `Lis_loss_offset_domain_gate` cambia.

### 9.1 El hueco que señala la revisión

La revisión de la PR #83 señala que la guarda **no rechaza dos entradas del mismo ejercicio de generación
cuando el reparto acreditado cubre ese año una sola vez**. Reproducido en este árbol sobre `50506608` con
`pending_negative_bases = [$400,000.00 (2020); $400,000.00 (2020)]`, base previa `$400,000.00` y
`per_year_applied = [{2020: $400,000.00}]` con `Accredited`, la guarda publicaba `Present` con
`$400,000.00` compensados y `[$0.00; $0.00]` de saldo.

El defecto es doble. De determinación: el reparto acreditado es **por ejercicio**, y el art. 26.1 («podrán ser
compensadas») no reparte el año entre sus entradas, así que `$200,000.00`/`$200,000.00` (prorrata) y
`$0.00`/`$400,000.00` (orden) siguen siendo las dos lecturas posibles y ninguna está acreditada por entrada. De
conservación: la resta se hacía con el importe del año **una vez por entrada**, de modo que el saldo publicado
sumaba `$0.00` cuando el texto exige `$800,000.00 − $400,000.00 = $400,000.00`. Publicar no era solo elegir
bando: era perder `$400,000.00`.

Corrección: la nueva condición `balances_have_unique_generation_years` exige **un saldo por ejercicio de
generación** y se exige en la rama del reparto acreditado, junto a la cobertura por ejercicio, la suma y el
tope del ejercicio. Es una condición de forma del dato, no una decisión legal: el contrato del campo ya dice
«saldo pendiente por ejercicio de generación» (art. 26.5) y el llamador puede consolidar dos entradas del
mismo año sin decidir nada. No se aplica al dominio determinista, de modo que un año repetido con compensación
nula o total —casos en los que no hay nada que repartir entre las entradas— **sigue publicando**: el hueco se
cierra sin bloquear de más. Pruebas: `Test_W4IS05GATE_Ejercicio_Repetido_Reparto_Acreditado_Absent` (rechazo)
frente a `..._Ejercicio_Repetido_Compensacion_Nula` y `..._Ejercicio_Repetido_Compensacion_Total` (publican), y
el caso ciego `Test_W4IS05ORACLE_D14_Reparto_Acreditado_Mismo_Ejercicio`, escrito por el Oracle sin leer la
implementación ni los tests del Coder.

### 9.2 Segundo hueco de la misma clase (hallazgo adversarial de esta rama, no de la revisión)

La caza adversarial de esta rama encontró que la rama del reparto acreditado **no exigía**
`balances_are_not_negative`: con `[$400,000.00 (2020); -$50,000.00 (2021)]`, base previa `$300,000.00` y
`per_year_applied = [{2020: $300,000.00}; {2021: $0.00}]` con `Accredited`, publicaba `Present` con
`$100,000.00` y `$0.00`, con el saldo negativo convertido en cero por el suelo de `remaining_negative_bases`.
La §5 bloquea «cualquier saldo negativo de entrada» desde el ADR original; la condición solo se comprobaba en
el dominio determinista. La r3 la exige en las dos ramas. Prueba:
`Test_W4IS05GATE_Saldo_Negativo_Reparto_Acreditado_Absent`. No se declara como hallazgo de la revisión porque
no lo es: la revisión de la PR #83 no lo señala y su corrección se hace constar aquí para que el revisor nuevo
la juzgue.

### 9.3 Lo que no es un defecto: imputar al ejercicio más moderno

Con `[$400,000.00 (2020); $400,000.00 (2021)]`, base previa `$400,000.00` y
`per_year_applied = [{2020: $0.00}; {2021: $400,000.00}]` con `Accredited`, la guarda publica
`$400,000.00` en 2020 y `$0.00` en 2021, mientras que `Lis_loss_offset` imputa primero el ejercicio más
antiguo (ADR 011 §5) y publicaría lo contrario. **Es diseño, no incoherencia**: el reparto acreditado es el
hecho del llamador con sus liquidaciones (art. 26.5) y el art. 26.1 no arbitra el orden, de modo que exigir que
los ejercicios anteriores estén consumidos sería arbitrar D-14 por la puerta de atrás. La guarda no publica la
distribución del módulo precisamente porque esa distribución es la lectura no arbitrada; el consumidor que
necesite la coherencia con `Lis_loss_offset` está fuera del dominio de esta guarda.

### 9.4 Evidencia de la corrección

Ejecutada en el worktree `night-fix/pr-83` sobre `origin/main` `6a076f2ffcbe2ed5121dc0840d36d3fdd8596275`, con
Catala 1.3.2 y una plaza de `scripts/clerk_slot.sh`:

| Comprobación | Resultado |
| :--- | :--- |
| `clerk typecheck` | rc=0, «Typechecking successful» |
| `clerk test lis_2026` (interpret) | rc=0, **930/930** |
| `clerk test --backend ocaml lis_2026` | rc=0, **930/930** |
| `clerk test --backend python lis_2026` | rc=0, **930/930** |
| `clerk test --backend c lis_2026` | rc=0, **930/930** |
| `python3 scripts/check_repo.py` | rc=0 (58 avisos, ninguno de estos ficheros) |
| `python3 scripts/check_legal_text.py --file src/lis/2026/lis_loss_offset_domain_gate.catala_en.md` | rc=0, 0 avisos |
| `python3 scripts/generate_symbol_index.py` + `--check` | rc=0, 355 módulos / 966 símbolos, índice verificado |

`check_legal_text.py` no revisa `src/lis/tests/` por diseño (rechaza el directorio con rc=2), así que la
comprobación de texto literal se limita al módulo. Casos: de esta guarda, **21 del Coder** (cuatro nuevos) y
**30 del Oracle** (uno nuevo); contando las dos guardas, los ficheros del Coder suman 44 casos (23 + 21) y los
del Oracle 60 (30 + 30), y esos cinco casos nuevos son los que llevan el total de `lis_2026` de 925 a 930. Antes
de la corrección,
`Test_W4IS05GATE_Ejercicio_Repetido_Reparto_Acreditado_Absent` fallaba con `Present ... [$0.00; $0.00]` y
`Test_W4IS05GATE_Saldo_Negativo_Reparto_Acreditado_Absent` con `Present ... [$100,000.00; $0.00]`: los dos
huecos están reproducidos, no descritos.

Lo que esta corrección **no** acredita: no hay validación AEAT, ni golden, ni fuzzing sobre la guarda, ni
auditor independiente de aceptación; las filas de `W4-IS-03` y de `W4-IS-05` siguen `pendiente` y D-14 sigue
abierta con severidad `alta`.
