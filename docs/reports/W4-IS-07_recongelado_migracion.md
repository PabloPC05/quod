# W4-IS-07 — Migración de las entregas #14/#15 y encargo de las dos suites nuevas

Estado: **el recongelado está hecho y las dos entregas anteriores quedan anuladas por la spec**. Este
documento es el puente entre lo entregado y lo que hay que volver a hacer. No implementa nada, no
fusiona nada y no marca ningún ticket como validado.

- Spec vigente: `docs/wave4_backlog/sociedades.json`, ticket `W4-IS-07`, huella
  `e01b3ecfe4271bda1a4a6472c8da2c8eb5276daf0ac20d3d3a6c5d056bab8545` (revisión r2 del 2026-12-15 sobre
  la revisión GitHub `6350916191`).
- Razón y decisiones: `docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md`.
- Entregas afectadas: PR #14 (Coder, borrador) y PR #15 (Oracle, borrador). **Siguen abiertas.**

## 1. Por qué no se rebasa ninguna de las dos ramas

El defecto no es de implementación, es de contrato: el `catala-metadata` anterior publicaba
`imputable_income` como `total_consideration × collected_share`, que se cancela y devuelve la suma de
cobros, y lo publicaba acumulado. Ninguna de las dos suites antiguas puede migrarse mecánicamente
porque:

1. **Se calculó sobre entradas que ya no existen.** `collected_instalments: list of money` no tiene
   vencimientos, así que ninguna aserción suya se puede reexpresar: hay que rehacer el caso con fechas.
2. **La magnitud cambió de significado.** `imputable_income` ya no es «lo cobrado hasta hoy», es «la
   renta del período». Toda aserción sobre esa salida es inválida como tal, aunque el número coincida
   por casualidad en un caso con coste cero.
3. **Un rebase silencioso es exactamente lo que `AGENTS.md` §5.2 prohíbe al Oracle.** Ajustar el caso
   para que cuadre con el código nuevo es lo mismo que ajustar el código al caso viejo: invierte la
   dirección de la prueba.

Las dos PR quedan como **evidencia del defecto** y como registro de la revisión. No se cierran hasta
que exista la revisión nueva y la migración esté verificada; cerrarlas antes dejaría el motivo del
recongelado sin rastro en el historial.

## 2. Qué se conserva y qué se rehace

| Bloque del contrato | Qué pasa | Qué hay que hacer |
| :--- | :--- | :--- |
| `LisTaxableBase` (`accounting_result`, `tax_adjustments`, `prior_period_loss_offset`, `taxable_base`) | **Sin cambios**: mismos nombres y tipos | Sus casos se conservan tal cual, incluidos los de base negativa y el de signo |
| Bloque de reversión (`reversal_amount`, `reversal_of_non_deductible_expense`, `imputable_reversal_income`) | **Sin cambios** | Sus casos se conservan |
| `LisDeferredPriceOperation` | Cambia todo el cuerpo: entran `operation_rent`, `instalments`, las dos fechas de cierre, `early_realisation_date`, `accounting_rent_in_period`, el hecho del anticipo total y la estabilidad de la opción; salen `imputable_income` redefinido, `imputation_criterion`, `pending_rent_not_integrated`, `tax_adjustment_amount` y `deferred_price_input_status` | Casos **nuevos**, calculados desde el BOE, con el delta fiscal-contable y la entrada incoherente |
| `LisDeferredInstalmentCreditImpairment` | `income_not_yet_integrated` pasa a `receivable_not_yet_integrated_amount` y aparece `total_receivable_amount` | Casos **nuevos** con reparto proporcional |
| `LisAccountingImputation` | El booleano de registro pasa a la enumeración `LisAccountingRecord`; entran las fechas, los cierres de período, la prueba de no tributación inferior con tres estados y los cierres comparados; salen `integrable_income`, `imputation_outcome` y `accounting_record_exception_status` | Casos **nuevos** del ordinal 2.º, con `ProofNotAvailable` |

Regla de migración, en una frase: **se reutiliza lo que el ADR 038 no enmienda y se recalcula lo que
sí**, y lo recalculado se recalcula a mano desde el texto fijado, no desde la entrega anterior.

## 3. ¿Hace falta una rama integrada de revisión?

**No para este cambio.** El recongelado se ha probado sobre `main` y no rompe ni consumidores ni
pruebas:

| Comprobación | Resultado |
| :--- | :--- |
| `python3 scripts/check_repo.py` | **fail** por las dos dudas de severidad alta de `W4-IS-07` (O-1 y O-2); el resto de la estructura, el texto legal, las fronteras y el índice de símbolos, en orden (50 avisos) |
| `python3 scripts/check_contracts.py` | ok (105 `mismatch`, 721 `pending` y 28 avisos de fragmentos sin fusionar, todos registrados; el `mismatch` del deterioro desaparece y entran cinco `pending` nuevos) |
| `python3 scripts/collect_reports.py --strict` | **fail** con 2 errores y 0 avisos: las dudas de severidad alta O-1 (componente financiero) y O-2 (magnitud del importe no integrado) de `W4-IS-07:planner` |
| `python3 scripts/generate_symbol_index.py --check` | ok |
| `clerk typecheck` (global, con `scripts/clerk_slot.sh`) | ok («Typechecking successful!») |
| `clerk test --backend ocaml lis_2026` | 619/619 en verde |
| `python3 scripts/check_legal_text.py` | ok (9233 párrafos, 28 avisos; ninguno nuevo) |

El rojo de las dos primeras filas es **deliberado**: el cierre del Planner de la ronda anterior había
anotado O-1 y O-2 con severidad `media` aunque el fragmento las registra `alta` (D-7 y D-8) y las dos
pueden cambiar un resultado. Este cambio no rebaja ninguna severidad para dejar la puerta en verde, así
que `collect_reports --strict` —y `check_repo`, que lo ejecuta— siguen señalando que el ticket no se
puede cerrar hasta que haya firma jurídica. La spec y el modelado no dependen de esa firma; el cierre,
sí. El cierre JSON no declara esas dos comprobaciones con estado `fail` porque el esquema prohíbe un
cierre con checks en rojo y el error sería redundante con las dos dudas que ya constan; el código de
salida real de cada comando queda en esta tabla y en el cuerpo de la PR.

Motivo: ningún módulo de `src/` consume las salidas de `W4-IS-07`, el esqueleto del módulo se ha
actualizado a la spec nueva y los tests de `lis_2026` son los de los otros siete tickets. Si en el
futuro un esqueleto o un consumidor rompiera con un recongelado de este tipo, la receta es la de
siempre: rama de revisión **sin fusionar**, esqueleto actualizado a la spec congelada, `clerk typecheck`
y `clerk test` del target afectado en verde, y el resultado en el cuerpo de la PR como evidencia.

## 4. Encargo del Coder nuevo

Se lanza sobre la spec recongelada, sin ver el trabajo de #14 (esa rama está anulada) y sin ver los
casos del Oracle nuevo.

1. **Pega la `catala-metadata` completa y sin cambios** desde `docs/wave4_backlog/sociedades.json`
   (huella `e01b3ecf…`). Prohibido renombrar campos, reordenar salidas o añadir entradas que la spec no
   tenga. Si el tipo no compila, se escala: no se toca la spec.
2. **Separación renta / contraprestación (ADR 038 §1).** `total_consideration` es el denominador y
   `operation_rent` lo que se imputa. Si en algún punto aparece `total_consideration * algo` como
   renta, la implementación es la vieja y está mal.
3. **Exigibilidad, no cobro (§3).** Se suman los `instalment_amount` cuyo `instalment_due_date` es
   anterior o igual al cierre. La fecha de cobro efectivo no es una entrada y no puede inventarse.
4. **Período, no acumulado (§4).** `imputable_income` es
   `rent_imputable_through_period_end − rent_imputable_through_previous_period_end`, y
   `pending_rent_not_integrated` es `operation_rent − rent_imputable_through_period_end`.
5. **Corte del año (§2).** `last_or_only_instalment_due_date > (Date.add_round_down of
   operation_accrual_date, 1 year)`, con la comparación estricta de ADR 003 §2.1. El art. 28 no
   interviene en la imputación.
6. **Opción por el devengo (§5).** Si la entidad opta, la renta se imputa en el período que contiene
   `operation_accrual_date` y los demás períodos publican cero; `imputation_criterion` lo dice.
7. **Endoso, descuento o cobro anticipado (§6).** Un `early_realisation_date` `Present` anterior o
   igual al cierre lleva el acumulado al 100 % de `operation_rent` en ese período; el importe no entra
   en el cálculo.
8. **Divisores blindados (§10.5).** `total_consideration` y `total_receivable_amount` nunca se usan sin
   guarda. Con `$0.00` no hay división: el criterio es `AccrualNotADeferredOperation` y la deducción
   del deterioro es `$0.00`.
9. **Signo conservado (§10.4).** Una renta negativa se imputa negativa; no se acota en cero.
10. **Registro y ordinal 2.º (§8).** Tres registros, respaldo legal del registro en reservas, excepción
    del elemento amortizable libre o acelerado, dos direcciones asimétricas y la prueba de no
    tributación inferior como condición de la excepción. Un gasto no registrado no es deducible nunca;
    un ingreso no registrado se imputa por su devengo.
11. **Un período por evaluación.** Nada de publicar dos períodos en una salida: el llamador repite la
    evaluación con otros cierres y el importe aparece en uno solo.
12. **Tests de frontera obligatorios** (4 puntos por umbral: `0`, `u−0.01`, `u`, `u+0.01`; para `$0`,
    `$0` y `$0.01`) y las clases de entrada del ticket:
    - `negative_money`: renta negativa de una operación a plazos y cargo negativo a reservas.
    - `zero_divisor`: `total_consideration = $0.00` y `total_receivable_amount = $0.00` sin abortar.
    - `empty_and_singleton_list`: `instalments` vacía y con un solo vencimiento.
    - `boundary_dates`: el corte del año en `devengo + 1 año` exacto y un día a cada lado, con fechas
      de cierre de mes; y el ítem devengado justo en el cierre del período y justo en el cierre
      anterior.
    Y los casos propios del recongelado: **coste distinto de cero** (`operation_rent ≠
    total_consideration`) en al menos dos casos, **varios períodos** de la misma operación con la suma
    telescópica exacta, y el ordinal 2.º en sus seis variantes (gasto devengado antes y contabilizado
    después con y sin la prueba; ingreso contabilizado antes; las dos direcciones contrarias; reservas
    con y sin norma; elemento amortizable libre).
13. **Cierre.** `docs/ticket_reports/W4-IS-07__coder.json` con el esquema de
    `docs/ticket_reports/schema.json`, `clerk test` del target `lis_2026` en los tres backends y
    `python3 scripts/check_repo.py` en verde. Códigos de salida y comandos exactos, sin «en verde»
    declarado a mano.

## 4 bis. Delta fiscal-contable, validación y prueba (revisión r2)

Tres reglas más que el Coder no puede saltarse y que el primer encargo no cubría:

1. **El ajuste es el delta, no la renta.** `tax_adjustment_amount = imputable_income −
   accounting_rent_in_period`. Prohibido pasar `imputable_income` como corrección al resultado contable:
   duplica la renta. Caso de referencia: resultado contable 400 en Y y 0 en Y+1, renta fiscal 200 + 200 →
   ajustes −200 y +200, base imponible 200 en cada período y suma de ajustes de la serie igual a cero.
2. **La entrada incoherente no da cifra.** `deferred_price_input_status` distingue
   `DeferredPriceInputsCoherent`, `DeferredPriceInputsIncoherent` y
   `PartialEarlyRealisationNotDeterminable`. El tope del 100 % no es una licencia: con un estado distinto
   del primero no se publica renta ni ajuste. Las variantes incoherentes que hay que probar son las de
   §13.5 del ADR 038.
3. **La prueba tiene tres estados.** `LisLowerTaxationProof` con `ProvenNoLowerTaxation`,
   `ProvenLowerTaxation` y `ProofNotAvailable`; la evidencia va en `no_lower_taxation_evidence_periods`
   (al menos dos cierres) y el motivo del rechazo se publica en `accounting_record_exception_status`.
   `ProofNotAvailable` no es la prueba negativa y no aplica la excepción.

## 5. Encargo del Oracle nuevo (ciego)

Se le entrega **solo**: la `catala-metadata` congelada, el texto fijado de los arts. 10, 11 y 28 de la
LIS (con sus líneas) y la ruta de su fichero. Nada más.

**Prohibido:** leer `src/lis/2026/lis_taxable_base.catala_en.md`, leer
`src/lis/tests/test_lis_taxable_base.catala_en.md`, leer la rama de #14 y leer los valores esperados de
#15. Si un caso suyo discrepa del Coder, se escala en el cierre; no se ajusta el caso.

Cálculo a mano desde el BOE, con esta matriz mínima:

1. **Coste distinto de cero.** Operación de contraprestación conocida con renta menor que la
   contraprestación, dos vencimientos; el resultado tiene que ser la parte proporcional de la **renta**,
   no de los cobros. Es el caso que el contrato viejo no podía acertar.
2. **Delta fiscal-contable.** La misma operación con el resultado contable ya cargado de la renta:
   comprobar el ajuste negativo del primer período y el positivo del segundo, y que la suma de la serie
   sea cero. Se calcula a mano, sin ver el módulo del Coder.
3. **Entrada incoherente.** Una lista que no suma la contraprestación y otra con un vencimiento anterior
   al devengo: el estado tiene que ser `DeferredPriceInputsIncoherent` y no se acepta ninguna cifra.
4. **Anticipo parcial.** Un suceso que no alcanza a todos los importes aplazados:
   `PartialEarlyRealisationNotDeterminable`, sin renta publicable (ADR 038 §12 O-4).
5. **Varios períodos.** La misma operación en tres cierres consecutivos: la suma de las tres rentas
   imputadas iguala la renta total al céntimo y el importe aparece en un solo período por ítem.
6. **Frontera del año.** `devengo + 1 año` exacto (no es operación a plazos: el precepto exige
   «superior al año»), un día más (lo es) y un día menos.
7. **Opción por el devengo.** La misma operación con y sin la opción, para que el cambio se vea en
   `imputation_criterion` y en el importe.
8. **Endoso, descuento o cobro anticipado total.** Un suceso en el segundo período imputa toda la renta
   pendiente allí y deja el tercero en cero; el importe del suceso no cambia el resultado.
9. **Divisores en cero.** `total_consideration = $0.00` y `total_receivable_amount = $0.00`.
10. **Renta negativa.** Pérdida imputada con signo, sin suelo.
11. **Ordinal 2.º del art. 11.3.1.º**, ocho casos: gasto devengado en un período y contabilizado en el
    siguiente con la prueba superada (se imputa en el del registro); el mismo con la prueba negativa (se
    imputa en el del devengo y `accounting_record_exception_status` lo dice); el mismo con
    `ProofNotAvailable` (regla general y motivo propio, no confundido con el anterior); ingreso
    contabilizado antes de su devengo (excepción); gasto contabilizado antes (regla general); ingreso
    contabilizado después (regla general); gasto no registrado (no deducible) y la excepción del elemento
    amortizable libremente.
12. **Reservas.** Registro en reservas con respaldo legal o reglamentario y sin él.
13. **Cierres de período.** Ítem devengado exactamente el último día del período, el último del
    anterior y el primero del período.
14. **Deterioro.** Crédito del que una parte está integrada y deterioro que no coincide con el importe
    pendiente: el reparto proporcional da una deducción que la resta simple no da.

Las fronteras de `$0` se prueban en `$0` y `$0.01`; las demás, en los cuatro puntos. Cada caso lleva su
cita del texto fijado con la línea de `sources/lis_27_2014/2026/BOE-A-2014-12328.md`. El cierre va en
`docs/ticket_reports/W4-IS-07__oracle.json`.

## 6. Cruce y auditoría

1. Cruce ciego con `python3 scripts/cross_check_wave2.py W4-IS-07 --coder-branch <b1> --oracle-branch
   <b2> --json`: fusiona en un worktree temporal, comprueba el `> Using`, corre `clerk typecheck` y
   `clerk test` de los tres backends y borra el worktree. No abre el código del Coder al Oracle.
2. Cualquier discrepancia se escala con el cierre JSON. **No se ajusta ningún caso.**
3. La auditoría es de un agente que no haya escrito ni corregido el módulo, y revisa en el diff los
   puntos del ADR 038 §14: renta no derivada de cobros, ajuste igual al delta y no a la renta fiscal,
   ningún acumulado publicado como importe del período, art. 28 fuera de la imputación, el tope del
   100 % sin usarse para publicar una entrada incoherente y las cuatro dudas de §12 no cerradas por la
   puerta de atrás (`ProofNotAvailable` convertido en prueba negativa, crédito cableado a
   `pending_rent_not_integrated` o anticipo parcial resuelto por conveniencia).
4. `W4-IS-07` sigue en `pendiente`: este recongelado no cambia el estado de ningún módulo y la Wave
   Gate 3 (≥ 15 golden, fuzzing y diferencial) sigue sin cumplir.
5. La revisión r2 no cierra ninguna duda de §12 y no rebaja ninguna severidad: O-1 y O-2 quedan en
   `alta` (como las registraba el fragmento en D-7 y D-8), O-3 en `media` y O-4 en `media`. Por eso
   `python3 scripts/collect_reports.py --strict` y `check_repo.py` **fallan a propósito** con dos dudas
   de severidad alta de este ticket: es la señal de que el cierre no está autorizado, no un defecto de
   la spec. `W4-IS-09` sigue bloqueado con `needs_adr: true` y sin lanzar.
