# W4-IS-07 — Migración de las entregas #14/#15 y encargo de las dos suites nuevas

Estado: **el recongelado está hecho y las dos entregas anteriores quedan anuladas por la spec**. Este
documento es el puente entre lo entregado y lo que hay que volver a hacer. No implementa nada, no
fusiona nada y no marca ningún ticket como validado.

- Spec vigente: `docs/wave4_backlog/sociedades.json`, ticket `W4-IS-07`, huella
  `1edff446d12b9fb92dfbea169e4dbabb5c246ea039af8ae800a2838f0979a4be`.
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
| `LisDeferredPriceOperation` | Cambia todo el cuerpo: entran `operation_rent`, `instalments`, las dos fechas de cierre y `early_realisation_date`; salen `imputable_income` redefinido, `imputation_criterion` y `pending_rent_not_integrated` | Casos **nuevos**, calculados desde el BOE |
| `LisDeferredInstalmentCreditImpairment` | `income_not_yet_integrated` pasa a `receivable_not_yet_integrated_amount` y aparece `total_receivable_amount` | Casos **nuevos** con reparto proporcional |
| `LisAccountingImputation` | El booleano de registro pasa a la enumeración `LisAccountingRecord`; entran las fechas, los cierres de período y la prueba de no tributación inferior; salen `integrable_income` y `imputation_outcome` | Casos **nuevos** del ordinal 2.º |

Regla de migración, en una frase: **se reutiliza lo que el ADR 038 no enmienda y se recalcula lo que
sí**, y lo recalculado se recalcula a mano desde el texto fijado, no desde la entrega anterior.

## 3. ¿Hace falta una rama integrada de revisión?

**No para este cambio.** El recongelado se ha probado sobre `main` y no rompe ni consumidores ni
pruebas:

| Comprobación | Resultado |
| :--- | :--- |
| `python3 scripts/check_repo.py` | ok |
| `python3 scripts/check_contracts.py` | ok (106 `mismatch`, 716 `pending` y 28 avisos de fragmentos sin fusionar, todos registrados) |
| `python3 scripts/collect_reports.py --strict` | ok |
| `clerk typecheck` (global, con `scripts/clerk_slot.sh`) | ok |
| `clerk test --backend ocaml lis_2026` | 619/619 en verde |

Motivo: ningún módulo de `src/` consume las salidas de `W4-IS-07`, el esqueleto del módulo se ha
actualizado a la spec nueva y los tests de `lis_2026` son los de los otros siete tickets. Si en el
futuro un esqueleto o un consumidor rompiera con un recongelado de este tipo, la receta es la de
siempre: rama de revisión **sin fusionar**, esqueleto actualizado a la spec congelada, `clerk typecheck`
y `clerk test` del target afectado en verde, y el resultado en el cuerpo de la PR como evidencia.

## 4. Encargo del Coder nuevo

Se lanza sobre la spec recongelada, sin ver el trabajo de #14 (esa rama está anulada) y sin ver los
casos del Oracle nuevo.

1. **Pega la `catala-metadata` completa y sin cambios** desde `docs/wave4_backlog/sociedades.json`
   (huella `1edff446…`). Prohibido renombrar campos, reordenar salidas o añadir entradas que la spec no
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
2. **Varios períodos.** La misma operación en tres cierres consecutivos: la suma de las tres rentas
   imputadas iguala la renta total al céntimo y el importe aparece en un solo período por ítem.
3. **Frontera del año.** `devengo + 1 año` exacto (no es operación a plazos: el precepto exige
   «superior al año»), un día más (lo es) y un día menos.
4. **Opción por el devengo.** La misma operación con y sin la opción, para que el cambio se vea en
   `imputation_criterion` y en el importe.
5. **Endoso, descuento o cobro anticipado.** Un suceso en el segundo período imputa toda la renta
   pendiente allí y deja el tercero en cero; el importe del suceso no cambia el resultado.
6. **Divisores en cero.** `total_consideration = $0.00` y `total_receivable_amount = $0.00`.
7. **Renta negativa.** Pérdida imputada con signo, sin suelo.
8. **Ordinal 2.º del art. 11.3.1.º**, seis casos: gasto devengado en un período y contabilizado en el
   siguiente con la prueba superada (se imputa en el del registro); el mismo con la prueba no superada
   (se imputa en el del devengo); ingreso contabilizado antes de su devengo (excepción); gasto
   contabilizado antes (regla general); ingreso contabilizado después (regla general); gasto no
   registrado (no deducible) y la excepción del elemento amortizable libremente.
9. **Reservas.** Registro en reservas con respaldo legal o reglamentario y sin él.
10. **Cierres de período.** Ítem devengado exactamente el último día del período, el último del
    anterior y el primero del período.
11. **Deterioro.** Crédito del que una parte está integrada y deterioro que no coincide con el importe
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
   cuatro puntos del ADR 038 §14: renta no derivada de cobros, ningún acumulado publicado como importe
   del período, art. 28 fuera de la imputación y las tres dudas de §12 no cerradas por la puerta de
   atrás.
4. `W4-IS-07` sigue en `pendiente`: este recongelado no cambia el estado de ningún módulo y la Wave
   Gate 3 (≥ 15 golden, fuzzing y diferencial) sigue sin cumplir.
