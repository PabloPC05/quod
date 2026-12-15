# W4-IS-07 — Migración de las entregas #14/#15, encargo de las dos suites y exclusiones exigibles

Estado: **el recongelado r5 está hecho y las dos entregas anteriores quedan anuladas por la spec**. Este
documento es el puente entre lo entregado y lo que hay que volver a hacer. No implementa nada, no fusiona
nada y no marca ningún ticket como validado.

- Spec vigente: `docs/wave4_backlog/sociedades.json`, ticket `W4-IS-07`, huella
  `81f6cd09e788203e7ce8c1c001fe8010c97f39f3689a6a2d1086a5f8af4d7c89` (revisión r5 del 2026-12-15, sobre
  la r4 `09e9e24…`, que coordinó las revisiones `6353590828` de #29, `6353591405` de #28 y `6353591963` de
  #26; la r5 incorpora la revisión principal `6354542133` de #31).
- Razón y decisiones: `docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md` §1 a §17.
- Entregas afectadas: PR #14 (Coder, borrador) y PR #15 (Oracle, borrador). **Siguen abiertas.**
- Tickets bloqueados que nacen de este recongelado: `W4-IS-09` (art. 11.3.2.º), `W4-IS-10` (O-1 a O-4) y
  `W4-IS-11` (art. 11.5), los tres con `contract_state: bloqueado` y `launch: false`.

## 1. Por qué no se rebasa ninguna de las dos ramas

El defecto original no era de implementación, era de contrato: el `catala-metadata` anterior publicaba
`imputable_income` como `total_consideration × collected_share`, que se cancela y devuelve la suma de
cobros, y lo publicaba acumulado. Ninguna de las dos suites antiguas puede migrarse mecánicamente
porque:

1. **Se calculó sobre entradas que ya no existen.** `collected_instalments: list of money` no tiene
   vencimientos, así que ninguna aserción suya se puede reexpresar: hay que rehacer el caso con fechas.
2. **La magnitud cambió de significado.** `imputable_income` ya no es «lo cobrado hasta hoy», es «la
   renta del período» y vive dentro de `outcome.amounts.period_rent`, opcional y solo presente con
   estado determinista.
3. **Un rebase silencioso es exactamente lo que `AGENTS.md` §5.2 prohíbe al Oracle.** Ajustar el caso
   para que cuadre con el código nuevo es lo mismo que ajustar el código al caso viejo.

Las dos PR quedan como **evidencia del defecto** y como registro de la revisión.

## 2. Qué se conserva, qué se rehace y qué no se implementa

| Bloque del contrato | Qué pasa | Qué hay que hacer |
| :--- | :--- | :--- |
| `LisTaxableBase` (`accounting_result`, `tax_adjustments`, `prior_period_loss_offset`, `taxable_base`) | **Cambia la salida**: entra `adjustments_certification` y `loss_offset_limit_certification`, y `taxable_base` desaparece como cifra suelta: la salida es `outcome` con `base_status` y `amounts` `optional` (ADR 038 §17.2) | Casos **nuevos** de los tres estados: base determinada, agregado sin certificar y compensación sin límite acreditado. Los de base negativa y signo se rehacen leyendo `amounts` |
| Bloque de reversión (`reversal_amount`, `reversal_of_non_deductible_expense`, `imputable_reversal_income`) | **Sale de este ticket**: no hay nombres que conservar. La reversión del art. 11.5 es `W4-IS-11` y este contrato no la recibe (ADR 038 §17.3) | Sus casos **no** se migran aquí: se recalcularán contra el contrato de `W4-IS-11` cuando se congele. Ninguno se conserva como «sin cambios» |
| `LisDeferredPriceOperation` | Cambia el cuerpo y la salida: entran `operation_rent`, `instalments`, las dos fechas de cierre, el hecho del componente financiero, la opción y el suceso; sale `outcome` discriminado y desaparecen `imputable_income`, `pending_rent_not_integrated`, `tax_adjustment_amount`, `deferred_price_input_status`, `imputation_criterion` y `deferral_applies` como salidas sueltas | Casos **nuevos**, calculados desde el BOE, con coste distinto de cero, varios períodos y los estados no deterministas |
| `LisAccountingImputation` | La prueba de no tributación inferior pasa de fechas a cuotas comparadas; la salida es `outcome` discriminado con `determination` opcional y, desde la r5, el estado `ImputationEvidenceIncomplete` cuando la excepción es material y la evidencia no cubre todos los períodos afectados (ADR 038 §17.9) | Casos **nuevos** del ordinal 2.º, con los tres desenlaces de la prueba y los de la evidencia incompleta: período ausente, período repetido y prueba negativa |
| `LisDeferredInstalmentCreditImpairment` | **Sale de este ticket**: se modela en `W4-IS-10`, bloqueado, con salida discriminada | No se implementa hasta que O-2 se cierre |
| Componente financiero (O-1), opción por el devengo (O-3) y anticipo parcial (O-4) | **Excluidos**: el núcleo devuelve estado no determinista y `amounts` `Absent` | No se implementan hasta que se cierren las dudas; su contrato vive en `W4-IS-10` |

Regla de migración, en una frase: **se reutiliza lo que el ADR 038 no enmienda y se recalcula lo que sí**,
y lo recalculado se recalcula a mano desde el texto fijado, no desde la entrega anterior.

## 3. Exclusiones exigibles por el consumidor y el optimizador

La revisión r3 pide que las exclusiones sean exigibles, no una nota. Se cumplen por tres vías:

1. **En el contrato.** `LisDeferredRentOutcome` y `LisAccountingImputationOutcome` publican un estado
   obligatorio y un bloque opcional (`amounts` en la renta y en la base, `determination` en el contable).
   Con un estado distinto del determinista el bloque es `Absent`: no hay `$0.00` que pueda pasar por renta
   cero, por deducción cero ni por base cero.
2. **En el backlog.** `W4-IS-07` declara `scope_states` (los tres scopes deterministas), `exclusions`
   (los cuatro casos del art. 11.4 más la reversión del 11.5 como `out_of_scope`), `validation_blockers`
   (D-7 a D-10) y `dependency_effects`. `W4-IS-10` declara sus cuatro scopes `bloqueado` con `blocked_by`,
   y `W4-IS-11` su scope de reversión `bloqueado` por D-11 a D-13.
3. **En la puerta.** `scripts/check_repo.py` comprueba que cada scope bloqueado cite una duda abierta de
   severidad `alta` o con `needs_adr`, que cada exclusión y cada `validation_blockers` exista y siga
   abierta, que un `produces` no publique un scope bloqueado, que una duda abierta `alta`/`needs_adr` no
   quede sin efecto y que un ticket con dudas bloqueantes no esté `validado_aeat` en
   `docs/COVERAGE.md`. `collect_reports.py --strict` no se toca.

Consecuencia para el optimizador de `docs/CASE_JOINT_TAX_OPTIMIZATION.md`: mientras el estado no sea
determinista o falte un productor de `tax_adjustments`, el escenario se publica **desglosado y con el
hueco marcado `fuera_de_alcance`**, sin orden óptimo y sin carga cero inventada.

## 4. Encargo del Coder nuevo

Se lanzará sobre la spec r5 **solo después de la revisión personal del diff por ChatGPT**, sin ver el
trabajo de #14 (esa rama está anulada) y sin ver los casos del Oracle nuevo.

1. **Pega la `catala-metadata` completa y sin cambios** desde `docs/wave4_backlog/sociedades.json`
   (huella `81f6cd09e788203e7ce8c1c001fe8010c97f39f3689a6a2d1086a5f8af4d7c89`). Prohibido renombrar campos, reordenar salidas o
   añadir entradas que la spec no tenga. Si el tipo no compila, se escala: no se toca la spec.
2. **Separación renta / contraprestación (ADR 038 §1).** `total_consideration` es el denominador y
   `operation_rent` lo que se imputa. Si aparece `total_consideration * algo` como renta, es la
   implementación vieja.
3. **Exigibilidad, no cobro (§3).** Se suman los `instalment_amount` cuyo `instalment_due_date` es
   anterior o igual al cierre. La fecha de cobro efectivo no es una entrada.
4. **Período, no acumulado (§4).** `period_rent` es
   `rent_imputable_through_period_end − rent_imputable_through_previous_period_end`, y
   `pending_rent_not_integrated` es `operation_rent − rent_imputable_through_period_end`.
5. **Corte del año (§2).** `last_or_only_instalment_due_date > (Date.add_round_down of
   operation_accrual_date, 1 year)`, con la comparación estricta de ADR 003 §2.1. El art. 28 no
   interviene en la imputación.
6. **Estados (§10.8, §16.2 y §17.9).** Los seis estados del contrato de renta y los tres del contable
   —`ImputationDetermined`, `ImputationDatesIncoherent` e `ImputationEvidenceIncomplete`— se publican
   siempre. Con estado no determinista o con la evidencia de cuotas incompleta, `amounts`/`determination`
   son `Absent`: prohibido rellenarlos con `$0.00`. La comparación de cuotas cubre todos los períodos que
   declare `affected_period_ends`, sin duplicados ni ausencias (ADR 038 §17.9).
7. **Delta fiscal-contable (§4 bis).** `tax_adjustment_amount = period_rent − accounting_rent_in_period`,
   con el signo que resulte. Prohibido pasar `period_rent` como corrección.
8. **Divisores blindados (§10.5).** `total_consideration` nunca se usa sin guarda. Con `$0.00` no hay
   división: el estado es `NotADeferredPriceOperation`.
9. **Signo conservado (§10.4).** Una renta negativa se imputa negativa; no se acota en cero.
10. **Registro y ordinal 2.º (§8 y §17.3).** Tres registros, respaldo legal del registro en reservas,
    excepción del elemento amortizable libre o acelerado, dos direcciones asimétricas y la prueba de no
    tributación inferior **derivada de las cuotas** de `no_lower_taxation_evidence`, nunca de las fechas.
    El scope no recibe ninguna reversión y no publica `imputable_reversal_income`: si aparece, es la
    implementación de la r3.
11. **Base con certificación (§17.2).** `LisTaxableBase` publica cifra solo con
    `AdjustmentsCertifiedComplete` y `LossOffsetLimitCertified`, y `amounts` `Absent` en los otros dos
    estados. Prohibido devolver `$0.00` por una entrada sin certificar o recalcular el límite del
    art. 26.1, que es de `W4-IS-05`.
12. **Un período por evaluación.** Nada de publicar dos períodos en una salida.
13. **Tests obligatorios.** Las fronteras de `$0` (`$0` y `$0.01`) y las demás en los cuatro puntos; las
    clases `negative_money`, `zero_divisor`, `empty_and_singleton_list` y `boundary_dates`; y los casos
    propios del recongelado: coste distinto de cero, varios períodos con suma telescópica exacta, delta
    fiscal-contable con la base compuesta, los cinco estados no deterministas y el ordinal 2.º en sus
    seis variantes.
14. **Cierre.** `docs/ticket_reports/W4-IS-07__coder.json` con el esquema de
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
   contraprestación, dos vencimientos.
2. **Delta fiscal-contable.** La misma operación con el resultado contable ya cargado de la renta:
   ajuste negativo del primer período, positivo del segundo y suma de la serie cero.
3. **Estado incoherente.** Una lista que no suma la contraprestación y otra con un vencimiento anterior
   al devengo: `DeferredPriceInputsIncoherent` y ninguna cifra.
4. **Componente financiero.** El hecho a `true`: `FinancialComponentNotSeparable`, sin cifra (O-1).
5. **Opción por el devengo.** El hecho a `true`: `AccrualElectionNotAccredited`, sin cifra (O-3).
6. **Anticipo parcial.** Suceso que no alcanza a todos los importes:
   `PartialEarlyRealisationNotDeterminable`, sin cifra (O-4).
7. **Anticipo total.** Suceso que alcanza a todos: toda la renta pendiente en ese período y cero en los
   posteriores.
8. **Operación no aplazada.** Vencimiento a un año o menos: `NotADeferredPriceOperation`, sin cifra.
9. **Varios períodos.** La misma operación en tres cierres consecutivos: suma telescópica exacta y el
   importe en un solo período por ítem.
10. **Frontera del año.** `devengo + 1 año` exacto, un día más y un día menos.
11. **Divisores en cero.** `total_consideration = $0.00`.
12. **Renta negativa.** Pérdida imputada con signo, sin suelo.
13. **Ordinal 2.º del art. 11.3.1.º**, ocho casos: gasto devengado antes y contabilizado después con la
    prueba positiva, con la negativa y con `ProofNotAvailable`; ingreso contabilizado antes; gasto
    contabilizado antes; ingreso contabilizado después; gasto no registrado; y la excepción del elemento
    amortizable libremente. Las cuotas de la prueba se calculan a mano por período. **Ninguno de estos
    casos es una reversión**: el art. 11.5 es de `W4-IS-11`.
14. **Base con certificación (art. 10.1 y 10.3).** Tres casos: los dos hechos certificados; el agregado
    declarado incompleto; y la compensación sin límite acreditado. En los dos últimos no hay cifra y el
    bloque es `Absent`.
15. **Reservas.** Registro en reservas con respaldo legal o reglamentario y sin él.
16. **Cierres de período.** Ítem devengado exactamente el último día del período, el último del anterior
    y el primero del período.

Las fronteras de `$0` se prueban en `$0` y `$0.01`; las demás, en los cuatro puntos. Cada caso lleva su
cita del texto fijado con la línea de `sources/lis_27_2014/2026/BOE-A-2014-12328.md`. El cierre va en
`docs/ticket_reports/W4-IS-07__oracle.json`.

## 6. Cruce y auditoría

1. Cruce ciego con `python3 scripts/cross_check_wave2.py W4-IS-07 --coder-branch <b1> --oracle-branch
   <b2> --json`: fusiona en un worktree temporal, comprueba el `> Using`, corre `clerk typecheck` y
   `clerk test` de los tres backends y borra el worktree. No abre el código del Coder al Oracle.
2. Cualquier discrepancia se escala con el cierre JSON. **No se ajusta ningún caso.**
3. La auditoría es de un agente que no haya escrito ni corregido el módulo, y revisa en el diff los
   puntos del ADR 038 §14.
4. `W4-IS-07` sigue en `pendiente`: este recongelado no cambia el estado de ningún módulo y la Wave Gate
   3 sigue sin cumplir.
5. Las siete dudas siguen abiertas y con su severidad original: D-7 y D-8 en `alta`, D-9 y D-10 en
   `media`, las cuatro con `needs_adr: true` y bloqueando `W4-IS-10`; y D-11 a D-13 en `alta` con
   `needs_adr: true`, bloqueando `W4-IS-11`. Las de `W4-IS-07` bloquean el `validado_aeat` del módulo y
   no el modelado del núcleo. Ninguna se ha rebajado para que una puerta salga en verde.

## 7. Qué queda pendiente de decisión

- **Revisión personal del diff por ChatGPT** antes de emitir cualquier prompt de Coder u Oracle
  (`W4-IS-07` está con `launch: false`).
- **Cierre de O-1 a O-4** con fuente fijada o firma de revisor jurídico. Mientras no ocurra, `W4-IS-10`
  no se implementa y no se autoriza ninguna recomendación de escenario que dependa de esas lecturas.
- **Arbitraje de D-11 a D-13** (reversión del art. 11.5: evidencia de origen, atenciones e
  indemnizaciones, disminuciones de valor de la letra l) y cota del abono). Mientras no ocurra,
  `W4-IS-11` no se congela, no se lanza y ninguna cifra de reversión se declara auditada.
- **Efectos de IS-01, IS-03 e IS-04**: sus correcciones entran como entradas de `tax_adjustments`. Hasta
  que sus contratos no estén cerrados, la base compuesta no se cita como final.
